---
title: "PDL::Graphics::TriD::GL(3)"
name: "pdl-graphics-trid-gl"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdl-graphics-trid-gl/"
description: "PDL::Graphics::TriD::GL – PDL TriD OpenGL interface using POGL"
---

<p>PDL::Graphics::TriD::GL – PDL TriD OpenGL interface using POGL</p> <h2>DESCRIPTION</h2>
<p>This module provides the glue between the Perl OpenGL functions and the API defined by the internal PDL::Graphics::OpenGL one. It also supports any miscellaneous OpenGL or GUI related functionality to support PDL::Graphics::TriD refactoring.</p>
<p>It defines an interface that subclasses will conform to, implementing support for GLFW, GLUT, X11+GLX, etc, as the mechanism for creating windows and graphics contexts.</p> <h2>CONFIG</h2>
<p>Defaults to using OpenGL::GLFW - override by setting the environment variable &quot;POGL_WINDOW_TYPE&quot; to &quot;glut&quot;, &quot;x11&quot; , or the default is &quot;glfw&quot;. This is implemented by &quot;PDL::Graphics::TriD::Window::gdriver&quot;.</p> <h3>new</h3>
<p>Returns a new OpenGL object.</p>

<pre>  new($class,$options,[$window_type])
  Attributes are specified in the $options field; the 3d $window_type is optionsl. The attributes are:
</pre>
<dl> 
<dt>x,y - the position of the upper left corner of the window (0,0)</dt> 
 
<dt>width,height - the width and height of the window in pixels (500,500)</dt> 
 
<dt>parent - the parent under which the new window should be opened (root)</dt> 
 
<dt>mask - the user interface mask (StructureNotifyMask)</dt> 
 
<dt>attributes - attributes to pass to glXChooseVisual</dt> 

</dl>
<p>Allowed 3d window types, case insensitive, are:</p>
<dl> 
<dt>glfw - use Perl OpenGL bindings and GLFW windows (no Tk)</dt> 
 
<dt>glut - use Perl OpenGL bindings and GLUT windows (no Tk)</dt> 
 
<dt>x11 - use Perl OpenGL (POGL) bindings with X11</dt> 

</dl> <h3>default_options</h3>
<p>default options for object oriented methods</p> <h3>swap_buffers</h3>
<p>OO interface to swapping frame buffers</p> <h3>set_window</h3>
<p>OO interface to setting the display window (if appropriate)</p> <h2>AUTHOR</h2>
<p>Chris Marshall, &quot;&lt;devel dot chm dot 01 at gmail.com&gt;&quot;</p> <h2>BUGS</h2>
<p>Bugs and feature requests may be submitted through the PDL GitHub project page at &lt;https://github.com/PDLPorters/pdl/issues&gt; .</p> <h2>SUPPORT</h2>
<p>PDL uses a mailing list support model. The Perldl mailing list is the best for questions, problems, and feature discussions with other PDL users and PDL developers.</p>
<p>To subscribe see the page at &lt;http://pdl.perl.org/?page=mailing-lists&gt;</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>TBD including PDL TriD developers and POGL developers...thanks to all.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2009 Chris Marshall.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
