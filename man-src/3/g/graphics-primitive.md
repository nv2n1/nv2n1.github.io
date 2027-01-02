---
title: "Graphics::Primitive(3)"
name: "graphics-primitive"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graphics-primitive/"
description: "Graphics::Primitive – Device and library agnostic graphic primitives"
---

<p>Graphics::Primitive – Device and library agnostic graphic primitives</p> <h2>SYNOPSIS</h2>
<p>Graphics::Primitive is a device and library agnostic system for creating and manipulating various graphical elements such as Borders, Fonts, Paths and the like.</p><pre><code>    my $c = Graphics::Primitive::Component-&gt;new(
      background_color =&gt; Graphics::Color::RGB-&gt;new(
          red =&gt; 1, green =&gt; 0, blue =&gt; 0
      ),
      width =&gt; 500, height =&gt; 350,
      border =&gt; new Graphics::Primitive::Border-&gt;new( width =&gt; 5 )
    );
    my $driver = Graphics::Primitive::Driver::Cairo-&gt;new(format =&gt; 'SVG');
    $driver-&gt;prepare($c);
    $driver-&gt;finalize($c);
    $driver-&gt;draw($c);
    $driver-&gt;write($filename)</code></pre><h2>DESCRIPTION</h2>
<p>Graphics::Primitive is library agnostic system for drawing things.</p>
<p>The idea is to allow you to create and manipulate graphical components and then pass them off to a Driver for actual drawing.</p> <h2>CONCEPTS</h2>
<p>The root object for Graphics::Primitive is the Component. Components contain all the common elements that you'd expect: margins, padding, background color etc.</p>
<p>The next most important is the Container. Containers are Components that can hold other Components. Containers have all the attributes and methods of a Component with the addition of the <i>layout_manager</i> attribute for us with Layout::Manager.</p>
<p>Another important Component is the Canvas. The Canvas differs from other components by being a container for various Geometry::Primitive objects. This allows drawing of arbitrary shapes that do not fit existing components.</p> <h2>DRAWING LIFECYCLE</h2>
<p>After creating all your components, there is a lifecycle that allows them to do their internal housekeeping to prepare for eventual drawing. The lifecycle is: <b>prepare</b>, <b>layout</b> and <b>pack</b>. Detailed explanation of these methods can be found in Component.</p> <h2>PREPARATION</h2>
<p>Graphics::Primitive::Component has a &quot;prepared&quot; flag. This flag is set as part of the &quot;prepare&quot; method (shocking, I know). If this flag is set, then subsequent calls to &quot;prepare&quot; are ignored. Containers also have a prepare flag, but this flag is <b>not</b> set when calling &quot;prepare&quot;. A Container's flag should be set by the layout manager. More information may be found with Layout::Manager.</p> <h2>INSPIRATION</h2>
<p>Most of the concepts that you'll find in Graphics::Primitive are inspired by Cairo &lt;http://cairographics.org&gt;'s API and CSS &lt;http://www.w3.org/Style/CSS/&gt;'s box model.</p> <h2>AUTHOR</h2>
<p>Cory Watson, &quot;&lt;gphat@cpan.org&gt;&quot;</p> <h2>CONTRIBUTORS</h2>
<p>Florian Ragwitz</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Many of the ideas here come from my experience using the Cairo library.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2008-2010 by Cory G Watson.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
