/* Motor pequeño para pintar la web a partir de la plantilla de index.html.
   Entiende {{valor}}, <sc-for list as>, <sc-if value> y onClick/onSubmit/onKeyDown.
   Cada cambio de estado vuelve a pintar y solo toca lo que ha cambiado. */
(function () {
  'use strict';

  function DCLogic(props) { this.props = props || {}; this.state = {}; }
  DCLogic.prototype.setState = function (part) {
    var next = typeof part === 'function' ? part(this.state) : part;
    this.state = Object.assign({}, this.state, next);
    if (this.__schedule) this.__schedule();
  };
  window.DCLogic = DCLogic;

  var HOLE = /\{\{\s*([^}]+?)\s*\}\}/g;
  var ONLY = /^\{\{\s*([^}]+?)\s*\}\}$/;
  var EVENTS = { onclick: 'click', onsubmit: 'submit', onkeydown: 'keydown' };

  function lookup(path, scopes) {
    if (path === 'true') return true;
    if (path === 'false') return false;
    if (/^-?\d+(\.\d+)?$/.test(path)) return Number(path);
    var parts = path.split('.');
    for (var i = scopes.length - 1; i >= 0; i--) {
      var s = scopes[i];
      if (s && Object.prototype.hasOwnProperty.call(s, parts[0])) {
        var v = s[parts[0]];
        for (var k = 1; k < parts.length; k++) v = v == null ? undefined : v[parts[k]];
        return v;
      }
    }
    return undefined;
  }
  function text(v) { return v == null || v === false ? '' : String(v); }
  function fill(str, scopes) { return str.replace(HOLE, function (_, p) { return text(lookup(p, scopes)); }); }

  function build(node, scopes, handlers, out) {
    if (node.nodeType === 3) { out.appendChild(document.createTextNode(fill(node.data, scopes))); return; }
    if (node.nodeType !== 1) return;
    var tag = node.localName;
    if (tag === 'sc-for') {
      var list = lookup((node.getAttribute('list') || '').replace(/^\{\{\s*|\s*\}\}$/g, ''), scopes) || [];
      var as = node.getAttribute('as') || 'item';
      list.forEach(function (item, i) {
        var sc = {}; sc[as] = item; sc.index = i;
        kids(node, scopes.concat([sc]), handlers, out);
      });
      return;
    }
    if (tag === 'sc-if') {
      var val = lookup((node.getAttribute('value') || '').replace(/^\{\{\s*|\s*\}\}$/g, ''), scopes);
      if (val) kids(node, scopes, handlers, out);
      return;
    }
    var el = node.namespaceURI === 'http://www.w3.org/2000/svg'
      ? document.createElementNS(node.namespaceURI, node.tagName)
      : document.createElement(tag);
    for (var a = 0; a < node.attributes.length; a++) {
      var at = node.attributes[a], name = at.name;
      if (name.indexOf('hint-') === 0) continue;
      if (EVENTS[name]) {
        var m = ONLY.exec(at.value);
        var fn = m && lookup(m[1], scopes);
        if (typeof fn === 'function') {
          handlers.push(fn);
          el.setAttribute('data-on-' + EVENTS[name], String(handlers.length - 1));
        }
        continue;
      }
      el.setAttribute(name, fill(at.value, scopes));
    }
    kids(node.content || node, scopes, handlers, el);
    out.appendChild(el);
  }
  function kids(node, scopes, handlers, out) {
    for (var c = node.firstChild; c; c = c.nextSibling) build(c, scopes, handlers, out);
  }

  // Actualiza "from" para que sea igual que "to", reutilizando nodos.
  function patch(from, to) {
    var b = Array.prototype.slice.call(to.childNodes);
    for (var i = 0; i < b.length; i++) {
      var t = b[i], f = from.childNodes[i];
      if (!f) { from.appendChild(t); continue; }
      if (f.nodeType !== t.nodeType || f.nodeName !== t.nodeName) { from.replaceChild(t, f); continue; }
      if (f.nodeType === 3) { if (f.data !== t.data) f.data = t.data; continue; }
      if (f.nodeType === 1) {
        var k, at;
        for (k = f.attributes.length - 1; k >= 0; k--) {
          at = f.attributes[k];
          if (!t.hasAttribute(at.name)) f.removeAttribute(at.name);
        }
        for (k = 0; k < t.attributes.length; k++) {
          at = t.attributes[k];
          if (f.getAttribute(at.name) !== at.value) f.setAttribute(at.name, at.value);
        }
        patch(f, t);
      }
    }
    while (from.childNodes.length > b.length) from.removeChild(from.lastChild);
  }

  window.montarVista = function (Component, root, tpl) {
    var comp = new Component({});
    var handlers = [], queued = false, mounted = false;
    function render() {
      queued = false;
      var vals = comp.renderVals ? comp.renderVals() : {};
      var next = [];
      var frag = document.createElement('div');
      kids(tpl.content, [vals], next, frag);
      handlers = next;
      patch(root, frag);
      if (!mounted) { mounted = true; if (comp.componentDidMount) comp.componentDidMount(); }
      else if (comp.componentDidUpdate) comp.componentDidUpdate();
    }
    comp.__schedule = function () { if (!queued) { queued = true; Promise.resolve().then(render); } };
    Object.keys(EVENTS).forEach(function (k) {
      var type = EVENTS[k];
      root.addEventListener(type, function (e) {
        var el = e.target.closest ? e.target.closest('[data-on-' + type + ']') : null;
        while (el && root.contains(el)) {
          var fn = handlers[+el.getAttribute('data-on-' + type)];
          if (fn) fn(e);
          if (e.cancelBubble) break;
          el = el.parentElement && el.parentElement.closest('[data-on-' + type + ']');
        }
      });
    });
    root.textContent = '';
    render();
    return comp;
  };
})();
