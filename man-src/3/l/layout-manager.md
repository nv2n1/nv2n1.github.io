---
title: "Layout::Manager(3)"
name: "layout-manager"
section: "3"
letter: "l"
url: "/docs/linux/man/3-layout-manager/"
description: "Layout::Manager – 2D Layout Management"
---

<p>Layout::Manager – 2D Layout Management</p> <h2>SYNOPSIS</h2>
<p>Layout::Manager provides a simple interface for creating layout managers, or classes that size and position components within a container.</p><p>A few managers are provided for reference, but this module is primarily meant to serve as a base for outside implementations.</p><pre><code>    use Layout::Manager;
    my $foo = Layout::Manager-&gt;new;
    $foo-&gt;do_layout($component);</code></pre><h2>USING A LAYOUT MANAGER</h2>
<p>Layout::Manager relies on Graphics::Primitive::Container as a source for it's components.</p>
<p>Various implementations of Layout::Manager will require you do add components with slightly different second arguments, but the general case will be:</p>

<pre>  $lm-&gt;add_component($comp, $constraints);
</pre>
<p>The contents of <b></b><b>$constraints</b><b></b> must be discerned by reading the documentation for the layout manager you are using.</p>
<p>The <b></b><b>$comp</b><b></b> argument must be a Graphics::Primitive::Component.</p>
<p>Layout manager works hand-in-hand with Graphics::Primitive, so you'll want to check out the lifecyle documented in Graphics::Primitive::Component. It will look something like this:</p>

<pre>  $cont-&gt;add_component($foo, { some =&gt; metadata });
  $driver-&gt;prepare($cont);
  my $lm = new Layout::Manager::SomeImplementation;
  $lm-&gt;do_layout($cont);
  $driver-&gt;pack($cont);
  $driver-&gt;draw($cont);
</pre>
<p>When you are ready to lay out your container, you'll need to call the do_layout method with a single argument: the component in which you are laying things out. When <i>do_layout</i> returns all of the components should be resized and repositioned according to the rules of the Layout::Manager implementation.</p> <h3>PREPARATION</h3>
<p>Subsequent calls to do_layout will be ignored if the Container is prepared. The Container's &quot;prepared&quot; flag and the flags of all it's children are checked, so any modifications to <b>any</b> child component will cause the entire container (and any container children) to be laid out again.</p> <h2>WRITING A LAYOUT MANAGER</h2>
<p>Layout::Manager provides all the methods necessary for your implementation, save the <i>do_layout</i> method. This method will be called when it is time to layout the components.</p>
<p>The <i>add_component</i> method takes two arguments: the component and a second, abritrary piece of data. If your layout manager is simple, like Compass, you may only require a simple variable like &quot;NORTH&quot;. If you create something more complex the second argument may be a hashref or an object.</p>
<p>The value of the <i>components</i> method is an arrayref of hashrefs. The hashrefs have two keys:</p>
<dl> 
<dt><b>component</b></dt> 
<dd>The component to be laid out.</dd> 
<dt><b>args</b></dt> 
<dd>The argument provided to <i>add_component</i>.</dd>
</dl> <h2>TIPS</h2>
<p>Layout manager implementations should honor the <i>visible</i> attribute of a component, as those components need to be ignored.</p> <h2>METHODS</h2> <h3>do_layout</h3>
<p>Lays out this manager's components in the specified container.</p> <h2>AUTHOR</h2>
<p>Cory Watson, &quot;&lt;gphat@cpan.org&gt;&quot;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), Graphics::Primitive</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2008 - 2010 Cory G Watson</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
