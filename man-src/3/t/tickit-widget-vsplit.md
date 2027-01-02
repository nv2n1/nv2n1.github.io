---
title: "Tickit::Widget::VSplit(3)"
name: "tickit-widget-vsplit"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit-widget-vsplit/"
description: "\"Tickit::Widget::VSplit\" – an adjustable vertical split between two widgets"
---

<p>&quot;Tickit::Widget::VSplit&quot; – an adjustable vertical split between two widgets</p> <h2>SYNOPSIS</h2>
<pre><code>   use Tickit;
   use Tickit::Widget::VSplit;
   use Tickit::Widget::Static;
   my $vsplit = Tickit::Widget::VSplit-&gt;new
      -&gt;set_left_child ( Tickit::Widget::Static-&gt;new( text =&gt; "Text above" ) ),
      -&gt;set_right_child( Tickit::Widget::Static-&gt;new( text =&gt; "Text below" ) );
   Tickit-&gt;new( root =&gt; $vsplit )-&gt;run;</code></pre><h2>DESCRIPTION</h2>
<p>This container widget holds two child widgets, displayed side by side. The two widgets are displayed with a vertical split bar between them, which reacts to mouse click-drag events, allowing the user to adjust the proportion of space given to the two widgets.</p> <h2>STYLE</h2>
<p>The default style pen is used as the widget pen. The following style pen prefixes are also used:</p>
<dl> 
<dt>split =&gt; PEN</dt> 
<dd>The pen used to render the vertical split area</dd>
</dl>
<p>The following style keys are used:</p>
<dl> 
<dt>spacing =&gt; INT</dt> 
<dd>The number of columns of spacing between the left and right child widgets</dd>
</dl>
<p>The following style tags are used:</p>
<dl> 
<dt>:active</dt> 
<dd>Set when a mouse drag resize operation is occurring</dd>
</dl> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre>   $vsplit = Tickit::Widget::VSplit-&gt;new( %args );
</pre>
<p>Constructs a new &quot;Tickit::Widget::VSplit&quot; object.</p> <h2>ACCESSORS</h2> <h3>left_child</h3> <h3>set_left_child</h3>
<pre>   $child = $hsplit-&gt;left_child;
   $vsplit-&gt;set_left_child( $child );
</pre>
<p>Accessor for the child widget used in the left half of the display.</p> <h3>right_child</h3> <h3>set_right_child</h3>
<pre>   $child = $hsplit-&gt;right_child;
   $vsplit-&gt;set_right_child( $child );
</pre>
<p>Accessor for the child widget used in the right half of the display.</p>
<p>These mutators returning the container widget itself making them suitable to use as chaining mutators; e.g.</p>

<pre>   my $container = Tickit::Widget::VSplit-&gt;new( ... )
      -&gt;set_left_child ( Tickit::Widget::Box-&gt;new ... )
      -&gt;set_right_child( Tickit::Widget::Box-&gt;new ... );
</pre> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
