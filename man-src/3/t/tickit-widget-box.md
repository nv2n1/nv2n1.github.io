---
title: "Tickit::Widget::Box(3)"
name: "tickit-widget-box"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit-widget-box/"
description: "\"Tickit::Widget::Box\" – apply spacing and positioning to a widget"
---

<p>&quot;Tickit::Widget::Box&quot; – apply spacing and positioning to a widget</p> <h2>SYNOPSIS</h2>
<pre><code>   use Tickit;
   use Tickit::Widget::Box;
   use Tickit::Widget::Static;
   my $box = Tickit::Widget::Box-&gt;new(
      bg =&gt; "green",
      child_lines =&gt; "80%",
      child_cols  =&gt; "80%",
   )
      -&gt;set_child(
         Tickit::Widget::Static-&gt;new(
           text   =&gt; "Hello, world!",
           bg     =&gt; "black",
           align  =&gt; "centre",
           valign =&gt; "middle",
         )
      );
   Tickit-&gt;new( root =&gt; $box )-&gt;run;</code></pre><h2>DESCRIPTION</h2>
<p>This subclass of Tickit::SingleChildWidget can apply spacing around the outside of a given child widget. The size of the Box is controlled by the size of the child widget bounded by the given limits, allowing it to enforce a given minimum or maximum size in each of the horizontal and vertical directions. By setting both the minimum and maximum size to the same value, the exact size of the child widget can be controlled.</p>
<p>Limits can be specified either as absolute values, or as a percentage of the maxmium available space.</p>
<p>If the Box is given more space to use than the child widget will consume, the child will be placed somewhere within the space, at a position that is controllable using the &quot;align&quot; and &quot;valign&quot; properties, as defined by Tickit::WidgetRole::Alignable.</p> <h2>STYLE</h2>
<p>The default style pen is used as the widget pen.</p>
<p>Note that while the widget pen is mutable and changes to it will result in immediate redrawing, any changes made will be lost if the widget style is changed.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre>   $box = Tickit::Widget::Box-&gt;new( %args );
</pre>
<p>In addition to the constructor arguments allowed by &quot;Tickit::Widget&quot; and &quot;Tickit::SingleChildWidget&quot;, this constructor also recognises the following named arguments:</p>
<dl> 
<dt>child_{lines,cols}_{min,max} =&gt; NUM or STRING</dt> 
<dd>Initial values for size limit options.</dd> 
<dt>child_{lines,cols} =&gt; NUM or STRING</dt> 
<dd>Initial values for size forcing options.</dd> 
<dt>align =&gt; NUM or STRING</dt> 
 
<dt>valign =&gt; NUM or STRING</dt> 
<dd>Initial values for alignment options.</dd>
</dl> <h2>METHODS</h2>
<p>The following methods all accept either absolute sizes, specified in integers, or percentages, specified in strings of the form &quot;10%&quot;. If a percentage is given it specifies a size that is a fraction of the total amount that is available to the Box.</p> <h3>child_lines_min</h3> <h3>set_child_lines_min</h3> <h3>child_cols_min</h3> <h3>set_child_cols_min</h3>
<pre>   $min = $box-&gt;child_lines_min;
   $box-&gt;set_child_lines_min( $min );
   $min = $box-&gt;child_cols_min;
   $box-&gt;set_child_cols_min( $min );
</pre>
<p>Accessors for the child size minimum limits. If the child widget requests a size smaller than these limits, the allocated Window will be resized up to at least these sizes.</p> <h3>child_lines_max</h3> <h3>set_child_lines_max</h3> <h3>child_cols_max</h3> <h3>set_child_cols_max</h3>
<pre>   $max = $box-&gt;child_lines_max;
   $box-&gt;set_child_lines_max( $max );
   $max = $box-&gt;child_cols_max;
   $box-&gt;set_child_cols_max( $max );
</pre>
<p>Accessors for the child size maximum limits. If the child widget requests a size larger than these limits, the allocated Window will be resized down to at most these sizes.</p> <h3>set_child_lines</h3> <h3>set_child_cols</h3>
<pre>   $box-&gt;set_child_lines( $size );
   $box-&gt;set_child_cols( $size );
</pre>
<p>Convenient shortcut mutators that set both the minimum and maximum limit to the same value. This has the effect of forcing the size of the child widget.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
