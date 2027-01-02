---
title: "Graphics::Primitive::Driver(3)"
name: "graphics-primitive-driver"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graphics-primitive-driver/"
description: "Graphics::Primitive::Driver – Role for driver implementations"
---

<p>Graphics::Primitive::Driver – Role for driver implementations</p> <h2>DESCRIPTION</h2>
<p>What good is a library agnostic intermediary representation of graphical components if you can't feed them to a library specific implementation that turns them into drawings? Psht, none!</p>
<p>To write a driver for Graphics::Primitive implement this role.</p> <h2>SYNOPSIS</h2>
<pre><code>  my $c = Graphics::Primitive::Component-&gt;new({
    origin =&gt; Geometry::Primitive::Point-&gt;new({
        x =&gt; $x, y =&gt; $y
    }),
    width =&gt; 500, height =&gt; 350
  });</code></pre><h2>CANVASES</h2>
<p>When a path is added to the internal list via <i>do</i>, it is stored in the <i>paths</i> attribute as a hashref. The hashref has two keys: <b>path</b> and <b>op</b>. The path is, well, the path. The op is the operation provided to <i>do</i>. As canvases are just lists of paths you should consult the next section as well.</p> <h2>PATHS AND HINTING</h2>
<p>Paths are lists of primitives. Primitives are all descendants of Geometry::Shape and therefore have <i>point_start</i> and <i>point_end</i>. These two attributes allow the chaining of primitives. To draw a path you should iterate over the primitives, drawing each.</p>
<p>When you pull each path from the arrayref you should pull it's accompanying hints via <i>get_hint</i> (the indexes match). The hint may provide you with additional information:</p> <h3>PRIMITIVE HINTS</h3>
<dl> 
<dt><i>contiguous</i></dt> 
<dd>True if this primitive is contiguous with the previous one. Example: Used to determine if a new sub-path is needed for the Cairo driver.</dd>
</dl> <h3>OPERATION HINTS</h3>
<dl> 
<dt><i>preserve</i></dt> 

</dl> <h2>WARNING</h2>
<p>Only this class or the driver itself should call methods starting with an underscore, as this interface may change.</p> <h2>METHODS</h2>
<dl> 
<dt><i>_do_stroke ($strokeop)</i></dt> 
<dd>Perform a stroke.</dd> 
<dt><i>_do_fill ($fillop)</i></dt> 
<dd>Perform a fill.</dd> 
<dt><i>_draw_arc ($arc)</i></dt> 
<dd>Draw an arc.</dd> 
<dt><i>_draw_canvas ($canvas)</i></dt> 
<dd>Draw a canvas.</dd> 
<dt><i>_draw_component ($comp)</i></dt> 
<dd>Draw a component.</dd> 
<dt><i>_draw_line ($line)</i></dt> 
<dd>Draw a line.</dd> 
<dt><i>_draw_rectangle ($rect)</i></dt> 
<dd>Draw a rectangle.</dd> 
<dt><i>_draw_textbox</i></dt> 
<dd>Draw a textbox.</dd> 
<dt><i>_resize ($width, </i><i>$height</i><i>)</i></dt> 
<dd>Resize the current working surface to the size specified.</dd> 
<dt><i>_finish_page</i></dt> 
<dd>Finish the current 'page' and start a new one. Some drivers that are not paginated may need to emulate this behaviour.</dd> 
<dt><i>data</i></dt> 
<dd>Retrieve the results of this driver's operations.</dd> 
<dt><i>draw</i></dt> 
<dd>Draws the given Graphics::Primitive::Component. If the component is a container then all components therein are drawn, recursively.</dd> 
<dt><i>get_text_bounding_box</i></dt> 
<dd>Given a Font and a string, returns a bounding box of the rendered text.</dd> 
<dt><i>finalize</i></dt> 
<dd>Finalize the supplied component and any child components, recursively.</dd> 
<dt><i>prepare</i></dt> 
<dd>Prepare the supplied component and any child components, recursively.</dd> 
<dt><i>write</i></dt> 
<dd>Write out the results of this driver's operations to the specified file.</dd>
</dl> <h2>AUTHOR</h2>
<p>Cory Watson, &quot;&lt;gphat@cpan.org&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2008-2010 by Cory G Watson.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
