---
title: "Tickit::Widget::Spinner(3)"
name: "tickit-widget-spinner"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit-widget-spinner/"
description: "\"Tickit::Widget::Spinner\" – a widget displaying a small text animation"
---

<p>&quot;Tickit::Widget::Spinner&quot; – a widget displaying a small text animation</p> <h2>SYNOPSIS</h2>
<pre><code>   use Tickit;
   use Tickit::Widget::Spinner;
   my $spinner = Tickit::Widget::Spinner-&gt;new(
      chars =&gt; [ "&lt;X&gt;  ", " &lt;X&gt; ", "  &lt;X&gt;", "&gt;  &lt;X", "X&gt;  &lt;" ],
   );
   Tickit-&gt;new( root =&gt; $spinner )-&gt;run;</code></pre><h2>DESCRIPTION</h2>
<p>This class provides a widget which displays a simple animation, cycling through a fixed set of strings with a fixed interval.</p> <h2>STYLE</h2>
<p>The default style pen is used as the widget pen.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre>   $spinner = Tickit::Widget::Spinner-&gt;new( %args );
</pre>
<p>Constructs a new &quot;Tickit::Widget::Spinner&quot; object.</p>
<p>Takes the following named arguments:</p>
<dl> 
<dt>chars =&gt; ARRAY</dt> 
<dd>Optional. An ARRAY reference containing the text strings to use.</dd> 
<dt>interval =&gt; NUM</dt> 
<dd>Optional. The time each string is displayed for. Defaults to 0.5.</dd>
</dl> <h2>METHODS</h2> <h3>start</h3>
<pre>   $spinner-&gt;start;
</pre>
<p>Starts the animation effect.</p> <h3>stop</h3>
<pre>   $spinner-&gt;stop;
</pre>
<p>Stops the animation effect.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
