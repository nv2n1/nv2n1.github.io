---
title: "Tickit::WidgetRole::SingleChildContainer(3)"
name: "tickit-widgetrole-singlechildcontainer"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit-widgetrole-singlechildcontainer/"
description: "\"Tickit::WidgetRole::SingleChildContainer\" – role for widgets that contain a single other widget"
---

<p>&quot;Tickit::WidgetRole::SingleChildContainer&quot; – role for widgets that contain a single other widget</p> <h2>SYNOPSIS</h2>
<pre><code>   class Some::Widget::Class
      :isa(Tickit::Widget)
      :does(Tickit::WidgetRole::SingleChildContainer);
   ...</code></pre><h2>DESCRIPTION</h2>
<p>Applying this role to a Tickit::Widget subclass adds behaviour for it to act as a container widget holding a single child widget.</p> <h2>METHODS</h2> <h3>child</h3>
<pre>   $child = $widget-&gt;child;
</pre>
<p>Returns the contained child widget.</p> <h3>set_child</h3>
<pre>   $widget-&gt;set_child( $child );
</pre>
<p>Sets the child widget, or &quot;undef&quot; to remove.</p>
<p>This method returns the container widget instance itself making it suitable to use as a chaining mutator; e.g.</p>

<pre>   my $container = Tickit::SingleChildWidget-&gt;new( ... )
      -&gt;set_child( Tickit::Widget::Static-&gt;new( ... ) );
</pre> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
