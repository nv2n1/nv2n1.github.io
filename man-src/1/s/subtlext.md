---
title: "subtlext(1)"
name: "subtlext"
section: "1"
letter: "s"
url: "/docs/linux/man/1-subtlext/"
description: "subtlext – a ruby extension for subtle"
---

<p><b>subtlext</b> - a ruby extension for subtle</p> <h2>SYNOPSIS</h2>
<pre><code>subtlext</code></pre><h2>DESCRIPTION</h2>
<p><b>subtlext</b> is an extension that brings the power of <b>subtler</b> to Ruby.</p>
<p>A compending list of the classes with it´s functionality can be found in rdoc and informations about the available unit tests in the development section.</p> <h2>EXAMPLE</h2>
<pre>require(&quot;subtle/subtlext&quot;)
puts &quot;subtle %s on %s&quot; %
  [Subtlext::Subtle.version, Subtlext::Subtle.running? ?
  Subtlext::Subtle.display : &quot;none&quot;]
puts &quot;Tags: %s&quot; % [Subtlext::Tag[:all].join(&quot;, &quot;)]
# Views
views = []
Subtlext::View[:all].each do |v|
  views.push(&quot;%s (%s)&quot; % [v.current? ? &quot;[#{v}]&quot; : v, v.tags.join(&quot;, &quot;)])
end
puts &quot;Views: %s&quot; % [views.join(&quot;, &quot;)]
# Clients
clients = []
Subtlext::Client[:all].each do |c|
  clients.push(&quot;%s (%s)&quot; % [c, c.tags.join(&quot;, &quot;)])
end
puts &quot;Clients: %s&quot; % [clients.join(&quot;, &quot;)]</pre> <h2>OUTPUT</h2>
<pre>subtle 0.8.1684 on :0.0
Tags: default, test, void, terms, browser, editor, stick, float, eight,
  two, seven, one, bashrun, sakura, python
Views: terms (terms, eight, two), [www] (browser, eight, two),
void (default, void, eight, two), editor (test, editor, seven, one)
Clients: urxvt2 (two, one), urxvt1 (eight, seven),
  subtle - Subtlext - Redmine - Vimperator (browser),
  Xephyr on :2.0 (ctrl+shift grabs mouse and keyboard) (test, float),
  event.c (~/projects/subtle/src/subtle) - GVIM (editor)</pre> <h2>BUGS</h2>
<p>Report bugs at http://subforge.org/projects/subtle/issues <br/> Homepage: http://subtle.subforge.org</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) Christoph Kappel <i>unexist@subforge.org</i></p> <h2>SEE ALSO</h2>
<p>subtle(1), subtler(1), sur(1), surserver(1)</p>
