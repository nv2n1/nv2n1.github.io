---
title: "SVG::Graph::Frame(3)"
name: "svg-graph-frame"
section: "3"
letter: "s"
url: "/docs/linux/man/3-svg-graph-frame/"
description: "SVG::Graph::Frame – SVG::Graph::Frame object"
---

<p>SVG::Graph::Frame – SVG::Graph::Frame object</p> <h2>METHODS</h2> <h3>new</h3>
<pre> Title   : new
 Usage   : you should not be calling new, see add_frame
 Function:
 Example :
 Returns : 
 Args    :
</pre> <h3>init</h3>
<pre> Title   : init
 Usage   :
 Function:
 Example :
 Returns : 
 Args    :
</pre> <h3>add_glyph</h3>
<pre> Title   : add_glyph
 Usage   : $frame-&gt;add_glyph( 'glyph_name', glyph_args=&gt;arg)
 Function: adds a glyph to the Frame object
 Returns : a SVG::Graph::Glyph::glyph_name object
 Args    : glyph dependent
</pre> <h3>add_frame</h3>
<pre> Title   : add_frame
 Usage   : my $frame = $graph-&gt;add_frame
 Function: adds a Frame to the current Frame
 Returns : a SVG::Graph::Frame object
 Args    : (optional) frame_transform =&gt; 'top' default orientation
                                         'bottom' rotates graph 180 deg (about the center)
                                         'right' points top position towards right
                                         'left' points top position towards left
</pre> <h3>frames</h3>
<pre> Title   : frames
 Usage   :
 Function:
 Example :
 Returns : 
 Args    :
</pre> <h3>add_data</h3>
<pre> Title   : add_data
 Usage   : $frame-&gt;add_data($data)
 Function: adds a SVG::Graph::Data object to the current Frame
 Returns : none
 Args    : SVG::Graph::Data object
</pre> <h3>all_data</h3>
<pre> Title   : all_data
 Usage   :
 Function:
 Example :
 Returns : 
 Args    :
</pre> <h3>data</h3>
<pre> Title   : data
 Usage   :
 Function:
 Example :
 Returns : 
 Args    :
</pre> <h3>glyphs</h3>
<pre> Title   : glyphs
 Usage   :
 Function:
 Example :
 Returns : 
 Args    :
</pre> <h3>data_chunks</h3>
<pre> Title   : data_chunks
 Usage   :
 Function:
 Example :
 Returns : 
 Args    :
</pre> <h3>draw</h3>
<pre> Title   : draw
 Usage   : should not directly call this method, see SVG::Graph-&gt;draw
 Function: depends on child glyph implementations
 Example :
 Returns : 
 Args    :
</pre> <h3>_recalculate_stats</h3>
<pre> Title   : _recalculate_stats
 Usage   :
 Function:
 Example :
 Returns : 
 Args    :
</pre> <h3>_parent_svg</h3>
<pre> Title   : _parent_svg
 Usage   : $obj-&gt;_parent_svg($newval)
 Function: 
 Example : 
 Returns : value of _parent_svg (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre> <h3>_parent_frame</h3>
<pre> Title   : _parent_frame
 Usage   : $obj-&gt;_parent_frame($newval)
 Function: 
 Example : 
 Returns : value of _parent_frame (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre> <h3>svg</h3>
<pre> Title   : svg
 Usage   : $obj-&gt;svg($newval)
 Function: 
 Example : 
 Returns : value of svg (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre> <h3>xsize</h3>
<pre> Title   : xsize
 Usage   : $obj-&gt;xsize($newval)
 Function: 
 Example : 
 Returns : value of xsize (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre> <h3>ysize</h3>
<pre> Title   : ysize
 Usage   : $obj-&gt;ysize($newval)
 Function: 
 Example : 
 Returns : value of ysize (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre> <h3>xoffset</h3>
<pre> Title   : xoffset
 Usage   : $obj-&gt;xoffset($newval)
 Function: 
 Example : 
 Returns : value of xoffset (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre> <h3>yoffset</h3>
<pre> Title   : yoffset
 Usage   : $obj-&gt;yoffset($newval)
 Function: 
 Example : 
 Returns : value of yoffset (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre> <h3>xmin</h3>
<pre> Title   : xmin
 Usage   : $obj-&gt;xmin($newval)
 Function: 
 Example : 
 Returns : value of xmin (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre> <h3>xmax</h3>
<pre> Title   : xmax
 Usage   : $obj-&gt;xmax($newval)
 Function: 
 Example : 
 Returns : value of xmax (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre> <h3>ymin</h3>
<pre> Title   : ymin
 Usage   : $obj-&gt;ymin($newval)
 Function: 
 Example : 
 Returns : value of ymin (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre> <h3>ymax</h3>
<pre> Title   : ymax
 Usage   : $obj-&gt;ymax($newval)
 Function: 
 Example : 
 Returns : value of ymax (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre> <h3>xrange</h3>
<pre> Title   : xrange
 Usage   : $obj-&gt;xrange($newval)
 Function: 
 Example : 
 Returns : value of xrange (a scalar)
</pre> <h3>yrange</h3>
<pre> Title   : yrange
 Usage   : $obj-&gt;yrange($newval)
 Function: 
 Example : 
 Returns : value of yrange (a scalar)
</pre> <h3>stack</h3>
<pre> Title   : stack
 Usage   : $obj-&gt;stack($newval)
 Function: 
 Example : 
 Returns : value of stack (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre>
