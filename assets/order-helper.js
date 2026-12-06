// Order helper: a guided chat that walks a customer from "what do I have?" to the right product,
// copy method and page. It keeps the conversation in sessionStorage, so it follows the customer
// from page to page and picks up where they left off.
// Settings come from the JSON in <script type="application/json" data-order-helper-config>.
(() => {
  if (customElements.get('order-helper')) return;

  const STORE_KEY = 'digiOrderHelper.v1';

  const zipServed = (zip, prefixes) => {
    if (window.DigiLocalZip) return window.DigiLocalZip.isServed(zip, prefixes);
    if (!/^\d{5}$/.test(zip)) return null;
    const zip3 = parseInt(zip.slice(0, 3), 10);
    return (prefixes || '')
      .split(/[\s,]+/)
      .filter(Boolean)
      .some((part) => {
        const [from, to] = part.split('-').map((n) => parseInt(n, 10));
        return zip3 >= from && zip3 <= (Number.isNaN(to) ? from : to);
      });
  };

  const TYPES = [
    { id: 'fob', label: 'Key fob', other: 'Other key fob' },
    { id: 'card', label: 'Key card', other: 'General building or office card' },
    { id: 'uhf', label: 'Windshield parking tag', other: 'Other parking tag' },
    { id: 'remote', label: 'Garage or gate remote', other: 'the remote that matches yours' },
    { id: 'unsure', label: 'Not sure', other: 'Other key fob' },
  ];

  class OrderHelper extends HTMLElement {
    connectedCallback() {
      const raw = this.querySelector('[data-order-helper-config]');
      this.config = raw ? JSON.parse(raw.textContent) : {};
      this.config.collections = this.config.collections || {};
      this.toggle = this.querySelector('[data-helper-toggle]');
      this.panel = this.querySelector('[data-helper-panel]');
      this.log = this.querySelector('[data-helper-log]');
      this.choices = this.querySelector('[data-helper-choices]');
      this.form = this.querySelector('[data-helper-form]');
      this.input = this.form.querySelector('input');
      this.progress = this.querySelector('[data-helper-progress]');

      this.toggle.addEventListener('click', () => this.setOpen(this.panel.hidden));
      this.querySelector('[data-helper-close]').addEventListener('click', () => this.setOpen(false));
      this.querySelector('[data-helper-restart]').addEventListener('click', () => this.restart());
      this.form.addEventListener('submit', (e) => {
        e.preventDefault();
        this.onText(this.input.value.trim());
      });
      this.addEventListener('keydown', (e) => {
        if (e.key === 'Escape' && !this.panel.hidden) this.setOpen(false);
      });
      document.addEventListener('click', (e) => {
        const opener = e.target.closest('[data-open-order-helper]');
        if (opener) {
          e.preventDefault();
          this.setOpen(true);
        }
      });

      this.state = this.load();
      if (this.state.messages.length) {
        this.state.messages.forEach((m) => this.render(m));
        this.arrived();
        this.show(this.state.step, false);
      } else {
        this.show('start');
      }
      if (this.state.open) this.setOpen(true, false);
      window.addEventListener('hashchange', () => this.arrived());
    }

    load() {
      try {
        const saved = JSON.parse(sessionStorage.getItem(STORE_KEY));
        if (saved && Array.isArray(saved.messages)) return saved;
      } catch (e) {}
      return { messages: [], step: 'start', open: false };
    }

    save() {
      try {
        sessionStorage.setItem(STORE_KEY, JSON.stringify(this.state));
      } catch (e) {}
    }

    setOpen(open, focus = true) {
      this.panel.hidden = !open;
      this.toggle.setAttribute('aria-expanded', String(open));
      this.classList.toggle('is-open', open);
      this.state.open = open;
      this.save();
      if (open && focus) (this.choices.querySelector('button') || this.input).focus();
      if (open) this.log.scrollTop = this.log.scrollHeight;
    }

    restart() {
      this.state = { messages: [], step: 'start', open: true };
      this.log.innerHTML = '';
      this.show('start');
    }

    // m = { from: 'bot'|'me', text, link?: {label, url} }
    render(m) {
      const row = document.createElement('div');
      row.className = `order-helper__msg order-helper__msg--${m.from}`;
      const bubble = document.createElement('p');
      bubble.textContent = m.text;
      row.appendChild(bubble);
      if (m.link) {
        const a = document.createElement('a');
        a.className = 'order-helper__link';
        a.href = m.link.url;
        a.textContent = m.link.label;
        row.appendChild(a);
      }
      this.log.appendChild(row);
      this.log.scrollTop = this.log.scrollHeight;
    }

    say(text, link) {
      const m = { from: 'bot', text, link };
      this.state.messages.push(m);
      this.render(m);
    }

    me(text) {
      const m = { from: 'me', text };
      this.state.messages.push(m);
      this.render(m);
    }

    // Each brand is its own product, so the helper sends the customer to the list for their key type.
    listUrl() {
      const c = this.config.collections || {};
      return c[this.state.type] || c.unsure || '/collections/all';
    }

    typeInfo() {
      return TYPES.find((x) => x.id === this.state.type) || TYPES[TYPES.length - 1];
    }

    typeLabel() {
      const t = this.typeInfo();
      return t.id !== 'unsure' ? t.label.toLowerCase() : 'key';
    }

    // Follow the customer: on the list page the helper sent them to, say how to pick their brand;
    // on any product page after that, say which fields to fill in for the copy method they chose.
    arrived() {
      const target = this.state.sentTo;
      if (!target) return;
      const hashMode = target.startsWith('#');
      const here = hashMode ? location.hash : location.pathname.replace(/\/$/, '');
      if (this.state.arrivedAt === here) return;
      const want = hashMode ? target : new URL(target, location.href).pathname.replace(/\/$/, '');
      const onProduct = hashMode ? here.startsWith('#product-') : /\/products\//.test(here);

      let tip = '';
      if (here === want) {
        tip =
          this.state.route === 'bulk'
            ? 'This is the bulk form. Add your contact details, what you need and roughly how many, and attach photos of your tags.'
            : `Find the brand printed on your ${this.typeLabel()} and open it. Can't find it? Choose "${this.typeInfo().other}".`;
      } else if (onProduct && this.state.route && this.state.route !== 'bulk') {
        tip = {
          'Serial number':
            'Upload your photo, keep "I\'ll give you the serial number" selected and type the number. Then tick the authorization box and add to cart.',
          'Mail in my key':
            'Upload your photo, choose "I\'ll mail in my key", tick the authorization box and add to cart. Your order confirmation says where to send it.',
          'Local visit':
            'Upload your photo, choose "Local visit" and enter your ZIP. After checkout we contact you to set a time.',
        }[this.state.route];
      }
      if (!tip) return;
      this.state.arrivedAt = here;
      this.say(tip);
      this.save();
    }

    steps() {
      return {
        start: {
          progress: 1,
          say: () =>
            this.say(
              "Hi! I'll walk you through getting a copy, one step at a time. What does your key look like?"
            ),
          choices: [
            ...TYPES.map((t) => ({
              label: t.label,
              go: () => {
                this.state.type = t.id;
                return t.id === 'unsure' ? 'unsure' : 'quantity';
              },
            })),
            { label: 'I have a question', go: () => 'questions' },
          ],
        },
        unsure: {
          progress: 1,
          say: () =>
            this.say(
              "No problem. Most building keys are a plastic fob or a card. Choose \"Other key fob\" and upload a photo: we identify it and confirm the price before we start. If we can't copy it, you get a full refund."
            ),
          choices: [{ label: 'OK, continue', go: () => 'quantity' }],
        },
        quantity: {
          progress: 2,
          say: () => this.say(`Got it, a ${this.typeLabel()}. How many copies do you need?`),
          choices: [
            { label: '1', go: () => 'serial' },
            { label: '2 to 9', go: () => 'serial' },
            { label: '10 or more', go: () => 'bulk' },
          ],
        },
        bulk: {
          progress: 4,
          say: () => {
            this.state.route = 'bulk';
            this.state.sentTo = this.config.bulkUrl;
            this.say(
              'For 10 or more we send a bulk quote, usually within one business day. Fill in the bulk form and attach photos of your tags.',
              { label: 'Open the bulk order form', url: this.config.bulkUrl }
            );
          },
          choices: [{ label: 'Start over', go: () => 'restart' }],
        },
        serial: {
          progress: 3,
          say: () =>
            this.say(
              'Is there a number printed on it? Check the back and the edge. It is often 5 to 10 digits, sometimes with a comma or letters.'
            ),
          choices: [
            { label: "Yes, there's a number", go: () => this.route('Serial number') },
            { label: 'No number', go: () => 'noserial' },
            { label: 'Not sure', go: () => 'noserial' },
          ],
        },
        noserial: {
          progress: 3,
          say: () =>
            this.say(
              `Then we need the key itself. You can mail it in, or, if you're within ${this.config.radius} of ${this.config.centerZip}, we can copy it on the spot.`
            ),
          choices: [
            { label: 'Mail it in', go: () => this.route('Mail in my key') },
            { label: 'Check for a local visit', go: () => 'zip' },
          ],
        },
        zip: {
          progress: 3,
          input: 'ZIP code',
          say: () => this.say("What's your ZIP code?"),
          choices: [{ label: 'Mail it in instead', go: () => this.route('Mail in my key') }],
        },
        done: {
          progress: 4,
          say: () => {},
          choices: [
            { label: 'I have a question', go: () => 'questions' },
            { label: 'Start over', go: () => 'restart' },
          ],
        },
        questions: {
          progress: 0,
          say: () => this.say('Sure. What would you like to know?'),
          choices: [
            { label: 'How much is it?', go: () => this.answer('price') },
            { label: 'How long does it take?', go: () => this.answer('time') },
            { label: "What if it can't be copied?", go: () => this.answer('refund') },
            { label: 'Is this allowed?', go: () => this.answer('legal') },
            { label: 'Talk to a person', go: () => this.answer('human') },
            { label: 'Start my order', go: () => 'start' },
          ],
        },
      };
    }

    answer(topic) {
      const c = this.config;
      const text = {
        price:
          'Each copy is priced by brand, from $20 for common fobs and cards to $80 for some parking tags and remotes. Bulk orders of 10 or more get a quote.',
        time: 'Serial-number orders usually ship in 1 to 2 business days. Mail-in orders ship back 1 to 2 business days after your key arrives. Local visits are scheduled with you.',
        refund:
          "You get a full refund of the tag price, and if you mailed your key in we send it back at our cost.",
        legal:
          'You need to own the key or have permission from your building or property manager. Every order asks you to confirm this.',
        human: c.email
          ? `Email us at ${c.email} or use the contact page and a person will reply.`
          : 'Use the contact page and a person will reply.',
      }[topic];
      this.say(text, topic === 'human' ? { label: 'Contact us', url: c.contactUrl } : undefined);
      return 'questions-more';
    }

    route(method) {
      this.state.route = method;
      const url = this.listUrl();
      this.state.sentTo = url;
      this.state.arrivedAt = null;
      const text = {
        'Serial number': "That's the fastest way, and you keep your original.",
        'Mail in my key': 'We ship your copy and your original back together.',
        'Local visit': "We'll contact you after checkout to set a time.",
      }[method];
      this.say(`${text} Next, pick your brand. Each brand has its own price.`, {
        label: `See ${this.typeLabel()} brands`,
        url,
      });
      return 'done';
    }

    onText(value) {
      if (!value || this.state.step !== 'zip') return;
      this.input.value = '';
      this.me(value);
      const served = zipServed(value, this.config.zipPrefixes);
      if (served === null) {
        this.say('That doesn\'t look like a 5-digit ZIP code. Try again?');
        this.save();
        return;
      }
      if (served) {
        this.say(`Good news, ${value} is in our local area.`);
        this.show(this.route('Local visit'));
      } else {
        this.say(`Sorry, ${value} is outside our local area. Mail-in works anywhere in the US.`);
        this.show(this.route('Mail in my key'));
      }
    }

    show(stepName, speak = true) {
      if (stepName === 'restart') return this.restart();
      const all = this.steps();
      if (stepName === 'questions-more') {
        all['questions-more'] = { ...all.questions, say: () => this.say('Anything else?') };
      }
      const step = all[stepName] || all.start;
      this.state.step = stepName;
      if (speak) step.say();

      this.choices.innerHTML = '';
      step.choices.forEach((choice) => {
        const b = document.createElement('button');
        b.type = 'button';
        b.className = 'order-helper__chip';
        b.textContent = choice.label;
        b.addEventListener('click', () => {
          this.me(choice.label);
          this.show(choice.go());
        });
        this.choices.appendChild(b);
      });

      this.form.hidden = !step.input;
      if (step.input) {
        this.input.placeholder = step.input;
        if (!this.panel.hidden) this.input.focus();
      }
      if (this.progress) {
        this.progress.hidden = !step.progress;
        this.progress.textContent = step.progress ? `Step ${step.progress} of 4` : '';
      }
      this.save();
    }
  }

  customElements.define('order-helper', OrderHelper);
})();
