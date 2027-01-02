---
title: "Graphics::Primitive::Container(3)"
name: "graphics-primitive-container"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graphics-primitive-container/"
description: "Graphics::Primitive::Container – Component that holds other Components"
---

<p>Graphics::Primitive::Container – Component that holds other Components</p> <h2>DESCRIPTION</h2>
<p>Containers are components that contain other components. They can also hold an instance of a Layout::Manager for automatic layout of their internal components. See the Component's Lifecycle Section for more information.</p> <h2>SYNOPSIS</h2>
<pre><code>  my $c = Graphics::Primitive::Container-&gt;new(
    width =&gt; 500, height =&gt; 350,
    layout_manager =&gt; Layout::Manager::Compass-&gt;new
  );
  $c-&gt;add_component($comp, { meta =&gt; 'data' });</code></pre><h2>METHODS</h2> <h3>Constructor</h3>
<dl> 
<dt><i>new</i></dt> 
<dd>Creates a new Container.</dd>
</dl> <h3>Instance Methods</h3>
<dl> 
<dt><i>add_component ($component, [ </i><i>$constraint</i><i> ])</i></dt> 
<dd>Add a component to the container. Returns a true value if the component was added successfully. A second argument may be required, please consult the POD for your specific layout manager implementation. <p>Before the component is added, it is passed to the validate_component method. If validate_component does not return a true value, then the component is not added.</p> </dd> 
<dt><i>clear_components</i></dt> 
<dd>Remove all components from the layout manager.</dd> 
<dt><i>component_count</i></dt> 
<dd>Returns the number of components in this container.</dd> 
<dt><i>component_list</i></dt> 
<dd>Returns this Container's ComponentList.</dd> 
<dt><i>find_component</i></dt> 
<dd>Returns the index of the first component with the supplied name. Returns undef if no component with that name is found.</dd> 
<dt><i>get_component</i></dt> 
<dd>Get the component at the specified index.</dd> 
<dt><i>get_constraint</i></dt> 
<dd>Get the constraint at the specified index.</dd> 
<dt><i>get_tree</i></dt> 
<dd>Returns a Forest::Tree object with this component at the root and all child components as children. Calling this from your root container will result in a tree representation of the entire scene.</dd> 
<dt><i>prepare</i></dt> 
<dd>Prepares this container. Does not mark as prepared, as that's done by the layout manager.</dd> 
<dt><i>remove_component</i></dt> 
<dd>Removes a component. <b>Components must have names to be removed.</b> Returns an arrayref of removed components.</dd> 
<dt><i>validate_component</i></dt> 
<dd>Optionally overridden by an implementation, allows it to deem a component as invalid. If this sub returns false, the component won't be added.</dd>
</dl> <h2>AUTHOR</h2>
<p>Cory Watson, &quot;&lt;gphat@cpan.org&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-geometry-primitive at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Geometry-Primitive&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2008-2009 by Cory G Watson.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
