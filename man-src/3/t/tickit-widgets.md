---
title: "Tickit::Widgets(3)"
name: "tickit-widgets"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit-widgets/"
description: "\"Tickit::Widgets\" – load several Tickit::Widget classes at once"
---

<p>&quot;Tickit::Widgets&quot; – load several Tickit::Widget classes at once</p> <h2>SYNOPSIS</h2>
<pre><code>   use Tickit::Widgets qw( Static VBox HBox );</code></pre><p>Equivalent to</p><pre><code>   use Tickit::Widget::Static;
   use Tickit::Widget::VBox;
   use Tickit::Widget::HBox;</code></pre><h2>DESCRIPTION</h2>
<p>This module provides an &quot;import&quot; utility to simplify code that uses many different Tickit::Widget subclasses. Instead of a &quot;use&quot; line per module, you can simply &quot;use&quot; this module and pass it the base name of each class. It will &quot;require&quot; each of the modules.</p>
<p>Note that because each Widget module should be a pure object class with no exports, this utility does not run the &quot;import&quot; method of the used classes.</p>
<p>An optional version check may be supplied using a &quot;=&quot; sign:</p>

<pre>   use Tickit::Widgets qw( HBox=0.48 VBox=0.48 );
</pre> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
