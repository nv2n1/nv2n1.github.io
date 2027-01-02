---
title: "Graphics::Primitive::Component(3)"
name: "graphics-primitive-component"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graphics-primitive-component/"
description: "Graphics::Primitive::Component – Base graphical unit"
---

<p>Graphics::Primitive::Component – Base graphical unit</p> <h2>DESCRIPTION</h2>
<p>A Component is an entity with a graphical representation.</p> <h2>SYNOPSIS</h2>
<pre><code>  my $c = Graphics::Primitive::Component-&gt;new({
    origin =&gt; Geometry::Primitive::Point-&gt;new({
        x =&gt; $x, y =&gt; $y
    }),
    width =&gt; 500, height =&gt; 350
  });</code></pre><h2>LIFECYCLE</h2>
<dl> 
<dt><b>prepare</b></dt> 
<dd>Most components do the majority of their setup in the <b>prepare</b>. The goal of prepare is to establish it's minimum height and width so that it can be properly positioned by a layout manager.  <pre>  $driver-&gt;prepare($comp);
    </pre> </dd> 
<dt><b>layout</b></dt> 
<dd>This is not a method of Component, but a phase introduced by the use of Layout::Manager. If the component is a container then each of it's child components (even the containers) will be positioned according to the minimum height and width determined during <b>prepare</b>. Different layout manager implementations have different rules, so consult the documentation for each for details. After this phase has completed the origin, height and width should be set for all components.  <pre>  $lm-&gt;do_layout($comp);
    </pre> </dd> 
<dt><b>finalize</b></dt> 
<dd>This final phase provides and opportunity for the component to do any final changes to it's internals before being passed to a driver for drawing. An example might be a component that draws a fleuron at it's extremities. Since the final height and width isn't known until this phase, it was impossible for it to position these internal components until now. It may even defer creation of this components until now. <p><b>It is not ok to defer all action to the finalize phase. If you do not</b> <b>establish a minimum hieght and width during prepare then the layout manager</b> <b>may not provide you with enough space to draw.</b></p>  <pre>    $driver-&gt;finalize($comp);
    </pre> </dd> 
<dt><b>draw</b></dt> 
<dd>Handled by Graphics::Primitive::Driver.  <pre>   $driver-&gt;draw($comp);
    </pre> </dd>
</dl> <h2>METHODS</h2> <h3>Constructor</h3>
<dl> 
<dt><i>new</i></dt> 
<dd>Creates a new Component.</dd>
</dl> <h3>Instance Methods</h3>
<dl> 
<dt><i>background_color</i></dt> 
<dd>Set this component's background color.</dd> 
<dt><i>border</i></dt> 
<dd>Set this component's border, which should be an instance of Border.</dd> 
<dt><i>callback</i></dt> 
<dd>Optional callback that is fired at the beginning of the &quot;finalize&quot; phase. This allows you to add some sort of custom code that can modify the component just before it is rendered. The only argument is the component itself. <p>Note that changing the position or the dimensions of the component will <b>not</b> re-layout the scene. You may have weird results of you manipulate the component's dimensions here.</p> </dd> 
<dt><i>class</i></dt> 
<dd>Set/Get this component's class, which is an abitrary string. Graphics::Primitive has no internal use for this attribute but provides it for outside use.</dd> 
<dt><i>color</i></dt> 
<dd>Set this component's foreground color.</dd> 
<dt><i>fire_callback</i></dt> 
<dd>Method to execute this component's &quot;callback&quot;.</dd> 
<dt><i>get_tree</i></dt> 
<dd>Get a tree for this component. Since components are -- by definiton -- leaf nodes, this tree will only have the one member at it's root.</dd> 
<dt><i>has_callback</i></dt> 
<dd>Predicate that tells if this component has a &quot;callback&quot;.</dd> 
<dt><i>height</i></dt> 
<dd>Set this component's height.</dd> 
<dt><i>inside_bounding_box</i></dt> 
<dd>Returns a Rectangle that defines the edges of the 'inside' box for this component. This box is relative to the origin of the component.</dd> 
<dt><i>inside_height</i></dt> 
<dd>Get the height available in this container after taking away space for padding, margin and borders.</dd> 
<dt><i>inside_width</i></dt> 
<dd>Get the width available in this container after taking away space for padding, margin and borders.</dd> 
<dt><i>margins</i></dt> 
<dd>Set this component's margins, which should be an instance of Insets. Margins are the space <i>outside</i> the component's bounding box, as in CSS. The margins should be outside the border.</dd> 
<dt><i>maximum_height</i></dt> 
<dd>Set/Get this component's maximum height. Used to inform a layout manager.</dd> 
<dt><i>maximum_width</i></dt> 
<dd>Set/Get this component's maximum width. Used to inform a layout manager.</dd> 
<dt><i>minimum_height</i></dt> 
<dd>Set/Get this component's minimum height. Used to inform a layout manager.</dd> 
<dt><i>minimum_inside_height</i></dt> 
<dd>Get the minimum height available in this container after taking away space for padding, margin and borders.</dd> 
<dt><i>minimum_inside_width</i></dt> 
<dd>Get the minimum width available in this container after taking away space for padding, margin and borders.</dd> 
<dt><i>minimum_width</i></dt> 
<dd>Set/Get this component's minimum width. Used to inform a layout manager.</dd> 
<dt><i>name</i></dt> 
<dd>Set this component's name. This is not required, but may inform consumers of a component. Pay attention to that library's documentation.</dd> 
<dt><i>origin</i></dt> 
<dd>Set/Get the origin point for this component.</dd> 
<dt><i>outside_height</i></dt> 
<dd>Get the height consumed by padding, margin and borders.</dd> 
<dt><i>outside_width</i></dt> 
<dd>Get the width consumed by padding, margin and borders.</dd> 
<dt><i>finalize</i></dt> 
<dd>Method provided to give component one last opportunity to put it's contents into the provided space. Called after prepare.</dd> 
<dt><i>padding</i></dt> 
<dd>Set this component's padding, which should be an instance of Insets. Padding is the space <i>inside</i> the component's bounding box, as in CSS. This padding should be between the border and the component's content.</dd> 
<dt><i>page</i></dt> 
<dd>If true then this component represents stand-alone page. This informs the driver that this component (and any children) are to be renderered on a single surface. This only really makes sense in formats that have pages such as PDF of PostScript.</dd> 
<dt><i>prepare</i></dt> 
<dd>Method to prepare this component for drawing. This is an empty sub and is meant to be overridden by a specific implementation.</dd> 
<dt><i>preferred_height</i></dt> 
<dd>Set/Get this component's preferred height. Used to inform a layout manager.</dd> 
<dt><i>preferred_width</i></dt> 
<dd>Set/Get this component's preferred width. Used to inform a layout manager.</dd> 
<dt><i>to_string</i></dt> 
<dd>Get a string representation of this component in the form of:  <pre>  $name $x,$y ($widthx$height)
    </pre> </dd> 
<dt><i>visible</i></dt> 
<dd>Set/Get this component's visible flag.</dd> 
<dt><i>width</i></dt> 
<dd>Set/Get this component's width.</dd>
</dl> <h2>AUTHOR</h2>
<p>Cory Watson, &quot;&lt;gphat@cpan.org&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-geometry-primitive at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Geometry-Primitive&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2008-2009 by Cory G Watson.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
