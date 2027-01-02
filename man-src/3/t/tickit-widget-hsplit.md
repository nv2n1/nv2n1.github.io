---
title: "Tickit::Widget::HSplit(3)"
name: "tickit-widget-hsplit"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit-widget-hsplit/"
description: "\"Tickit::Widget::HSplit\" – an adjustable horizontal split between two widgets"
---

<p>&quot;Tickit::Widget::HSplit&quot; – an adjustable horizontal split between two widgets</p> <h2>SYNOPSIS</h2>
<pre><code>   use Tickit;
   use Tickit::Widget::HSplit;
   use Tickit::Widget::Static;
   my $hsplit = Tickit::Widget::HSplit-&gt;new
      -&gt;set_top_child   ( Tickit::Widget::Static-&gt;new( text =&gt; "Text above" ) )
      -&gt;set_bottom_child( Tickit::Widget::Static-&gt;new( text =&gt; "Text below" ) );
   Tickit-&gt;new( root =&gt; $hsplit )-&gt;run;</code></pre><h2>DESCRIPTION</h2>
<p>This container widget holds two child widgets, displayed one above the other. The two widgets are displayed with a horizontal split bar between them, which reacts to mouse click-drag events, allowing the user to adjust the proportion of space given to the two widgets.</p> <h2>STYLE</h2>
<p>The default style pen is used as the widget pen. The following style pen prefixes are also used:</p>
<dl> 
<dt>split =&gt; PEN</dt> 
<dd>The pen used to render the horizontal split area</dd>
</dl>
<p>The following style keys are used:</p>
<dl> 
<dt>spacing =&gt; INT</dt> 
<dd>The number of lines of spacing between the top and bottom child widgets</dd>
</dl>
<p>The following style tags are used:</p>
<dl> 
<dt>:active</dt> 
<dd>Set when a mouse drag resize operation is occurring</dd>
</dl> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre>   $hsplit = Tickit::Widget::HSplit-&gt;new( %args );
</pre>
<p>Constructs a new &quot;Tickit::Widget::HSplit&quot; object.</p> <h2>ACCESSORS</h2> <h3>top_child</h3> <h3>set_top_child</h3>
<pre>   $child = $hsplit-&gt;top_child;
   $hsplit-&gt;set_top_child( $child );
</pre>
<p>Accessor for the child widget used in the top half of the display.</p> <h3>bottom_child</h3> <h3>set_bottom_child</h3>
<pre>   $child = $hsplit-&gt;bottom_child;
   $hsplit-&gt;set_bottom_child( $child );
</pre>
<p>Accessor for the child widget used in the bottom half of the display.</p>
<p>These mutators returning the container widget itself making them suitable to use as chaining mutators; e.g.</p>

<pre>   my $container = Tickit::Widget::HSplit-&gt;new( ... )
      -&gt;set_top_child   ( Tickit::Widget::Box-&gt;new ... )
      -&gt;set_bottom_child( Tickit::Widget::Box-&gt;new ... );
</pre> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
