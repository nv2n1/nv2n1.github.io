---
title: "Template::Plugin::GD(3)"
name: "template-plugin-gd"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-plugin-gd/"
description: "Template::Plugin::GD – GD plugin(s) for the Template Toolkit"
---

<p>Template::Plugin::GD – GD plugin(s) for the Template Toolkit</p> <h2>SYNOPSIS</h2>
<pre><code>    [% USE GD;
     
       # create an image
       img = GD.image(width, height)
       # allocate some colors
       black = img.colorAllocate(0,   0,   0);
       red   = img.colorAllocate(255, 0,   0);
       blue  = img.colorAllocate(0,   0, 255);
       # draw a blue oval
       img.arc(50, 50, 95, 75, 0, 360, blue);
       # fill it with red
       img.fill(50, 50, red);
       # output binary image in PNG format
       img.png | redirect('example.png');
    %]</code></pre><h2>DESCRIPTION</h2>
<p>The Template-GD distribution provides a number of Template Toolkit plugin modules to interface with Lincoln Stein's GD modules. These in turn provide an interface to Thomas Boutell's GD graphics library.</p>
<p>These plugins were distributed as part of the Template Toolkit until version 2.15 released in February 2006. At this time they were extracted into this separate distribution.</p>
<p>For general information on the Template Toolkit see the documentation for the Template module or &lt;http://template-toolkit.org&gt;. For information on using plugins, see Template::Plugins and &quot;USE&quot; in Template::Manual::Directives.</p> <h2>METHODS</h2>
<p>The GD plugin module provides a number of methods to create various other GD objects. But first you need to load the GD plugin.</p>

<pre>    [% USE GD %]
</pre>
<p>Then you can call the following objects against it.</p> <h3>image(width, height)</h3>
<p>Creates a new GD::Image object.</p>

<pre>    [% image = GD.image(100, 200) %]
</pre> <h3><b>polygon()</b></h3>
<p>Creates a new GD::Polygon object.</p>

<pre>    [% poly = GD.polygon;
       poly.addPt(50,0);
       poly.addPt(99,99);
       poly.addPt(0,99);
       image.filledPolygon(poly, blue);
    %]
</pre> <h3><b>text()</b></h3>
<p>Creates a new GD::Text object.</p>

<pre>    [%  text = GD.text;
        text.set_text('Some text');
    %]
</pre> <h2>GD PLUGINS</h2>
<p>These are the GD plugins provided in this distribution.</p> <h3>Template::Plugin::GD</h3>
<p>Front-end module to the GD plugin collection.</p> <h3>Template::Plugin::GD::Image</h3>
<p>Plugin interface providing direct access to the GD::Image module.</p>

<pre>    [% USE image = GD.Image %]
</pre> <h3>Template::Plugin::GD::Polygon</h3>
<p>Plugin interface providing direct access to the GD::Polygon module.</p>

<pre>    [% USE poly = GD.Polygon;
       poly.addPt(50,0);
       poly.addPt(99,99);
       poly.addPt(0,99);
       image.filledPolygon(poly, blue);
    %]
</pre> <h3>Template::Plugin::GD::Text</h3>
<p>Plugin interface providing direct access to the GD::Text module.</p>

<pre>    [%  USE text = GD.Text;
        text.set_text('Some text');
    %]
</pre> <h3>Template::Plugin::GD::Text::Align</h3>
<p>Plugin interface to the GD::Text::Align module for creating aligned text.</p> <h3>Template::Plugin::GD::Text::Wrap</h3>
<p>Plugin interface to the GD::Text::Wrap module for creating wrapped text.</p> <h3>Template::Plugin::GD::Graph::area</h3>
<p>Plugin interface to the GD::Graph::area module for creating area graphics with axes and legends.</p> <h3>Template::Plugin::GD::Graph::bars3d</h3>
<p>Plugin interface to the GD::Graph::bars3d module for creating 3D bar graphs with axes and legends.</p> <h3>Template::Plugin::GD::Graph::bars</h3>
<p>Plugin interface to the GD::Graph::bars module for creating bar graphs with axes and legends.</p> <h3>Template::Plugin::GD::Graph::lines3d</h3>
<p>Plugin interface to the GD::Graph::lines3d module for creating 3D line graphs with axes and legends.</p> <h3>Template::Plugin::GD::Graph::lines</h3>
<p>Plugin interface to the GD::Graph::lines module for creating line graphs with axes and legends.</p> <h3>Template::Plugin::GD::Graph::linespoints</h3>
<p>Plugin interface to the GD::Graph::linespoints module for creating line/point graphs with axes and legends</p> <h3>Template::Plugin::GD::Graph::mixed</h3>
<p>Plugin interface to the GD::Graph::mixed module for creating mixed graphs with axes and legends.</p> <h3>Template::Plugin::GD::Graph::pie3d</h3>
<p>Plugin interface to the GD::Graph::pie3d module for creating 3D pie charts with legends.</p> <h3>Template::Plugin::GD::Graph::pie</h3>
<p>Plugin interface to the GD::Graph::pie module for creating pie charts with legends.</p> <h3>Template::Plugin::GD::Graph::points</h3>
<p>Plugin interface to the GD::Graph::points module for creating point graphs with axes and legends</p> <h3>Template::Plugin::GD::Constants</h3>
<p>Provides access to various GD constants.</p>

<pre>    [% USE gdc = GD.Constants;
       font = gdc.gdLargeFont
    %]
</pre> <h2>AUTHORS</h2>
<p>Thomas Boutell wrote the GD graphics library. Lincoln D. Stein wrote the Perl GD modules and Martien Verbruggen wrote the GD::Text and GD::Graph modules that interface with it. Craig Barratt wrote the GD plugins for the Template Toolkit. Andy Wardley wrote the Template Toolkit. Larry wrote Perl. Brian and Dennis wrote C. Dennis and Ken wrote Unix.</p> <h2>VERSION</h2>
<p>This is version 2.66 of the Template::Plugin::GD module set.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Craig Barratt, 2006 Andy Wardley.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Template, Template::Plugins, GD</p>
