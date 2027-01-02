---
title: "Tickit::SingleChildWidget(3)"
name: "tickit-singlechildwidget"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit-singlechildwidget/"
description: "\"Tickit::SingleChildWidget\" – abstract base class for widgets that contain a single other widget"
---

<p>&quot;Tickit::SingleChildWidget&quot; – abstract base class for widgets that contain a single other widget</p> <h2>SYNOPSIS</h2>
<pre><code> TODO</code></pre><h2>DESCRIPTION</h2>
<p>This subclass of Tickit::ContainerWidget acts as an abstract base class for widgets that contain exactly one other widget. It enforces that only one child widget may be contained at any one time, and provides a convenient accessor to obtain it.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre>   $widget = Tickit::SingleChildWidget-&gt;new( %args );
</pre>
<p>Constructs a new &quot;Tickit::SingleChildWidget&quot; object.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
