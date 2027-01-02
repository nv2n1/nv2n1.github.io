---
title: "Tickit::Widget::LinearBox(3)"
name: "tickit-widget-linearbox"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit-widget-linearbox/"
description: "\"Tickit::Widget::LinearBox\" – abstract base class for \"HBox\" and \"VBox\""
---

<p>&quot;Tickit::Widget::LinearBox&quot; – abstract base class for &quot;HBox&quot; and &quot;VBox&quot;</p> <h2>DESCRIPTION</h2>
<p>This class is a base class for both Tickit::Widget::HBox and Tickit::Widget::VBox. It is not intended to be used directly.</p>
<p>It maintains an ordered list of child widgets, and implements the following child widget options:</p>
<dl> 
<dt>expand =&gt; NUM</dt> 
<dd>A number used to control how extra space is distributed among child widgets, if the window containing this widget has more space available to it than the children need. The actual value is unimportant, but extra space will be distributed among the children in proportion with their &quot;expand&quot; value. <p>For example, if all the children have a &quot;expand&quot; value of 1, extra space is distributed evenly. If one child has a value of 2, it will gain twice as much extra space as its siblings. Any child with a value of 0 will obtain no extra space.</p> </dd> 
<dt>force_size =&gt; NUM</dt> 
<dd>If provided, forces the size of this child widget, overriding the value returned by &quot;get_child_base&quot;.</dd>
</dl> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre>   $widget = Tickit::Widget::LinearBox-&gt;new( %args );
</pre>
<p>Returns a new &quot;Tickit::Widget::LinearBox&quot;.</p> <h2>METHODS</h2> <h3>children</h3>
<pre>   @children = $widget-&gt;children;
</pre>
<p>In scalar context, returns the number of contained children. In list context, returns a list of all the child widgets.</p> <h3>child_opts</h3>
<pre>   %opts = $widget-&gt;child_opts( $child_or_index );
</pre>
<p>Returns the options currently set for the given child, specified either by reference or by index.</p> <h3>set_child</h3>
<pre>   $widget-&gt;set_child( $index, $child );
</pre>
<p>Replaces the child widget at the given index with the given new one; preserving any options that are set on it.</p> <h3>set_child_opts</h3>
<pre>   $widget-&gt;set_child_opts( $child_or_index, %newopts );
</pre>
<p>Sets new options on the given child, specified either by reference or by index. Any options whose value is given as &quot;undef&quot; are deleted.</p> <h3>add</h3>
<pre>   $widget-&gt;add( $child, %opts );
</pre>
<p>Adds the widget as a new child of this one, with the given options.</p>
<p>This method returns the container widget instance itself making it suitable to use as a chaining mutator; e.g.</p>

<pre>   my $container = Tickit::Widget::LinearBox-&gt;new( ... )
      -&gt;add( Tickit::Widget::Static-&gt;new( ... ) )
      -&gt;add( Tickit::Widget::Static-&gt;new( ... ) );
</pre> <h3>add_children</h3>
<pre>   $widget-&gt;add_children( @children );
</pre>
<p>Adds each of the given widgets as a new child of this one. Each element of the list should either be a widget object reference directly, or an unblessed hash reference containing additional options. (See &quot;split_widget_opts&quot; in Tickit::Widget).</p>
<p>This method returns the container widget instance itself making it suitable to use as a chaining mutator.</p> <h3>remove</h3>
<pre>   $widget-&gt;remove( $child_or_index );
</pre>
<p>Removes the given child widget if present, by reference or index</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
