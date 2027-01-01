---
title: "Cairo(3)"
name: "cairo"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cairo/"
description: "Cairo – Perl interface to the cairo 2d vector graphics library"
---

<p>Cairo – Perl interface to the cairo 2d vector graphics library</p> <h2>SYNOPSIS</h2>
<pre><code>  use Cairo;
  my $surface = Cairo::ImageSurface-&gt;create ('argb32', 100, 100);
  my $cr = Cairo::Context-&gt;create ($surface);
  $cr-&gt;rectangle (10, 10, 40, 40);
  $cr-&gt;set_source_rgb (0, 0, 0);
  $cr-&gt;fill;
  $cr-&gt;rectangle (50, 50, 40, 40);
  $cr-&gt;set_source_rgb (1, 1, 1);
  $cr-&gt;fill;
  $cr-&gt;show_page;
  $surface-&gt;write_to_png ('output.png');</code></pre><h2>ABSTRACT</h2>
<p>Cairo provides Perl bindings for the vector graphics library cairo. It supports multiple output targets, including PNG, PDF and SVG. Cairo produces identical output on all those targets.</p> <h2>API DOCUMENTATION</h2>
<p>This is a listing of the API Cairo provides. For more verbose information, refer to the cairo manual at &lt;http://cairographics.org/manual/&gt;.</p> <h3>Drawing</h3>
<p><i>Cairo::Context -- The cairo drawing context</i></p>
<p><i>Cairo::Context</i> is the main object used when drawing with Cairo. To draw with Cairo, you create a <i>Cairo::Context</i>, set the target surface, and drawing options for the <i>Cairo::Context</i>, create shapes with methods like &quot;$cr-&gt;move_to&quot; and &quot;$cr-&gt;line_to&quot;, and then draw shapes with &quot;$cr-&gt;stroke&quot; or &quot;$cr-&gt;fill&quot;.</p>
<p><i>Cairo::Context</i>'s can be pushed to a stack via &quot;$cr-&gt;save&quot;. They may then safely be changed, without loosing the current state. Use &quot;$cr-&gt;restore&quot; to restore to the saved state.</p>
<dl> 
<dt>$cr = Cairo::Context-&gt;create ($surface)</dt> 

</dl> <dl> 
<dt>$surface: <i>Cairo::Surface</i></dt> 

</dl> 
<dl> 
<dt>$cr-&gt;save</dt> 
 
<dt>$cr-&gt;restore</dt> 
 
<dt>$status = $cr-&gt;status</dt> 
 
<dt>$surface = $cr-&gt;get_target</dt> 
 
<dt>$cr-&gt;push_group [1.2]</dt> 
 
<dt>$cr-&gt;push_group_with_content ($content) [1.2]</dt> 

</dl> <dl> 
<dt>$content: <i>Cairo::Content</i></dt> 

</dl> 
<dl> 
<dt>$pattern = $cr-&gt;pop_group [1.2]</dt> 
 
<dt>$cr-&gt;pop_group_to_source [1.2]</dt> 
 
<dt>$surface = $cr-&gt;get_group_target [1.2]</dt> 
 
<dt>$cr-&gt;set_source_rgb ($red, $green, $blue)</dt> 

</dl> <dl> 
<dt>$red: double</dt> 
 
<dt>$green: double</dt> 
 
<dt>$blue: double</dt> 

</dl> 
<dl> 
<dt>$cr-&gt;set_source_rgba ($red, $green, $blue, $alpha)</dt> 

</dl> <dl> 
<dt>$red: double</dt> 
 
<dt>$green: double</dt> 
 
<dt>$blue: double</dt> 
 
<dt>$alpha: double</dt> 

</dl> 
<dl> 
<dt>$cr-&gt;set_source ($source)</dt> 

</dl> <dl> 
<dt>$source: <i>Cairo::Pattern</i></dt> 

</dl> 
<dl> 
<dt>$cr-&gt;set_source_surface ($surface, $x, $y)</dt> 

</dl> <dl> 
<dt>$surface: <i>Cairo::Surface</i></dt> 
 
<dt>$x: double</dt> 
 
<dt>$y: double</dt> 

</dl> 
<dl> 
<dt>$source = $cr-&gt;get_source</dt> 
 
<dt>$cr-&gt;set_antialias ($antialias)</dt> 

</dl> <dl> 
<dt>$antialias: <i>Cairo::Antialias</i></dt> 

</dl> 
<dl> 
<dt>$antialias = $cr-&gt;get_antialias</dt> 
 
<dt>$cr-&gt;set_dash ($offset, ...)</dt> 

</dl> <dl> 
<dt>$offset: double</dt> 
 
<dt>...: list of doubles</dt> 

</dl> 
<dl> 
<dt>$cr-&gt;set_fill_rule ($fill_rule)</dt> 

</dl> <dl> 
<dt>$fill_rule: <i>Cairo::FillRule</i></dt> 

</dl> 
<dl> 
<dt>$fill_rule = $cr-&gt;get_fill_rule</dt> 
 
<dt>$cr-&gt;set_line_cap ($line_cap)</dt> 

</dl> <dl> 
<dt>$line_cap: <i>Cairo::LineCap</i></dt> 

</dl> 
<dl> 
<dt>$line_cap = $cr-&gt;get_line_cap</dt> 
 
<dt>$cr-&gt;set_line_join ($line_join)</dt> 

</dl> <dl> 
<dt>$line_join: <i>Cairo::LineJoin</i></dt> 

</dl> 
<dl> 
<dt>$line_join = $cr-&gt;get_line_join</dt> 
 
<dt>$cr-&gt;set_line_width ($width)</dt> 

</dl> <dl> 
<dt>$width: double</dt> 

</dl> 
<dl> 
<dt>$width = $cr-&gt;get_line_width</dt> 
 
<dt>$cr-&gt;set_miter_limit ($limit)</dt> 

</dl> <dl> 
<dt>$limit: double</dt> 

</dl> 
<dl> 
<dt>($offset, @dashes) = $cr-&gt;get_dash [1.4]</dt> 
 
<dt>$limit = $cr-&gt;get_miter_limit</dt> 
 
<dt>$cr-&gt;set_operator ($op)</dt> 

</dl> <dl> 
<dt>$op: <i>Cairo::Operator</i></dt> 

</dl> 
<dl> 
<dt>$op = $cr-&gt;get_operator</dt> 
 
<dt>$cr-&gt;set_tolerance ($tolerance)</dt> 

</dl> <dl> 
<dt>$tolerance: double</dt> 

</dl> 
<dl> 
<dt>$tolerance = $cr-&gt;get_tolerance</dt> 
 
<dt>$cr-&gt;clip</dt> 
 
<dt>$cr-&gt;clip_preserve</dt> 
 
<dt>($x1, $y1, $x2, $y2) = $cr-&gt;clip_extents [1.4]</dt> 
 
<dt>$bool = $cr-&gt;in_clip ($x, $y) [1.10]</dt> 

</dl> <dl> 
<dt>$x: double</dt> 
 
<dt>$y: double</dt> 

</dl> 
<dl> 
<dt>@rectangles = $cr-&gt;copy_clip_rectangle_list [1.4]</dt> 
 
<dt>$cr-&gt;reset_clip</dt> 
 
<dt>$cr-&gt;fill</dt> 
 
<dt>$cr-&gt;fill_preserve</dt> 
 
<dt>($x1, $y1, $x2, $y2) = $cr-&gt;fill_extents</dt> 
 
<dt>$bool = $cr-&gt;in_fill ($x, $y)</dt> 

</dl> <dl> 
<dt>$x: double</dt> 
 
<dt>$y: double</dt> 

</dl> 
<dl> 
<dt>$cr-&gt;mask ($pattern)</dt> 

</dl> <dl> 
<dt>$pattern: <i>Cairo::Pattern</i></dt> 

</dl> 
<dl> 
<dt>$cr-&gt;mask_surface ($surface, $surface_x, $surface_y)</dt> 

</dl> <dl> 
<dt>$surface: <i>Cairo::Surface</i></dt> 
 
<dt>$surface_x: double</dt> 
 
<dt>$surface_y: double</dt> 

</dl> 
<dl> 
<dt>$cr-&gt;paint</dt> 
 
<dt>$cr-&gt;paint_with_alpha ($alpha)</dt> 

</dl> <dl> 
<dt>$alpha: double</dt> 

</dl> 
<dl> 
<dt>$cr-&gt;stroke</dt> 
 
<dt>$cr-&gt;stroke_preserve</dt> 
 
<dt>($x1, $y1, $x2, $y2) = $cr-&gt;stroke_extents</dt> 
 
<dt>$bool = $cr-&gt;in_stroke ($x, $y)</dt> 

</dl> <dl> 
<dt>$x: double</dt> 
 
<dt>$y: double</dt> 

</dl> 
<dl> 
<dt>$cr-&gt;tag_begin($name, $atts) [1.16]</dt> 

</dl> <dl> 
<dt>$name: string</dt> 
 
<dt>$atts: string</dt> 

</dl> 
<dl> 
<dt>$cr-&gt;tag_end($name) [1.16]</dt> 

</dl> <dl> 
<dt>$name: string</dt> 

</dl> 
<dl> 
<dt>Predefined names:</dt> 

</dl> <dl> 
<dt>Cairo::TAG_DEST [1.16]</dt> 
 
<dt>Cairo::TAG_LINK [1.16]</dt> 

</dl> 
<dl> 
<dt>$cr-&gt;copy_page</dt> 
 
<dt>$cr-&gt;show_page</dt> 

</dl>
<p><i>Paths -- Creating paths and manipulating path data</i></p>

<pre>  $path = [
    { type =&gt; &quot;move-to&quot;, points =&gt; [[1, 2]] },
    { type =&gt; &quot;line-to&quot;, points =&gt; [[3, 4]] },
    { type =&gt; &quot;curve-to&quot;, points =&gt; [[5, 6], [7, 8], [9, 10]] },
    ...
    { type =&gt; &quot;close-path&quot;, points =&gt; [] },
  ];
</pre>
<p><i>Cairo::Path</i> is a data structure for holding a path. This data structure serves as the return value for &quot;$cr-&gt;copy_path&quot; and &quot;$cr-&gt;copy_path_flat&quot; as well the input value for &quot;$cr-&gt;append_path&quot;.</p>
<p><i>Cairo::Path</i> is represented as an array reference that contains path elements, represented by hash references with two keys: <i>type</i> and <i>points</i>. The value for <i>type</i> can be either of the following:</p>
<dl> 
<dt>&quot;move-to&quot;</dt> 
 
<dt>&quot;line-to&quot;</dt> 
 
<dt>&quot;curve-to&quot;</dt> 
 
<dt>&quot;close-path&quot;</dt> 

</dl>
<p>The value for <i>points</i> is an array reference which contains zero or more points. Points are represented as array references that contain two doubles: <i>x</i> and <i>y</i>. The necessary number of points depends on the <i>type</i> of the path element:</p>
<dl> 
<dt>&quot;move-to&quot;: 1 point</dt> 
 
<dt>&quot;line_to&quot;: 1 point</dt> 
 
<dt>&quot;curve-to&quot;: 3 points</dt> 
 
<dt>&quot;close-path&quot;: 0 points</dt> 

</dl>
<p>The semantics and ordering of the coordinate values are consistent with &quot;$cr-&gt;move_to&quot;, &quot;$cr-&gt;line_to&quot;, &quot;$cr-&gt;curve_to&quot;, and &quot;$cr-&gt;close_path&quot;.</p>
<p>Note that the paths returned by Cairo are implemented as tied array references which do <b>not</b> support adding, removing or shuffling of path segments. For these operations, you need to make a shallow copy first:</p>

<pre>  my @path_clone = @{$path};
  # now you can alter @path_clone which ever way you want
</pre>
<p>The points of a single path element can be changed directly, however, without the need for a shallow copy:</p>

<pre>  $path-&gt;[$i]{points} = [[3, 4], [5, 6], [7, 8]];
</pre>
<dl> 
<dt>$path = $cr-&gt;copy_path</dt> 
 
<dt>$path = $cr-&gt;copy_path_flat</dt> 
 
<dt>$cr-&gt;append_path ($path)</dt> 

</dl> <dl> 
<dt>$path: <i>Cairo::Path</i></dt> 

</dl> 
<dl> 
<dt>$bool = $cr-&gt;has_current_point [1.6]</dt> 
 
<dt>($x, $y) = $cr-&gt;get_current_point</dt> 
 
<dt>$cr-&gt;new_path</dt> 
 
<dt>$cr-&gt;new_sub_path [1.2]</dt> 
 
<dt>$cr-&gt;close_path</dt> 
 
<dt>($x1, $y1, $x2, $y2) = $cr-&gt;path_extents [1.6]</dt> 
 
<dt>$cr-&gt;arc ($xc, $yc, $radius, $angle1, $angle2)</dt> 

</dl> <dl> 
<dt>$xc: double</dt> 
 
<dt>$yc: double</dt> 
 
<dt>$radius: double</dt> 
 
<dt>$angle1: double</dt> 
 
<dt>$angle2: double</dt> 

</dl> 
<dl> 
<dt>$cr-&gt;arc_negative ($xc, $yc, $radius, $angle1, $angle2)</dt> 

</dl> <dl> 
<dt>$xc: double</dt> 
 
<dt>$yc: double</dt> 
 
<dt>$radius: double</dt> 
 
<dt>$angle1: double</dt> 
 
<dt>$angle2: double</dt> 

</dl> 
<dl> 
<dt>$cr-&gt;curve_to ($x1, $y1, $x2, $y2, $x3, $y3)</dt> 

</dl> <dl> 
<dt>$x1: double</dt> 
 
<dt>$y1: double</dt> 
 
<dt>$x2: double</dt> 
 
<dt>$y2: double</dt> 
 
<dt>$x3: double</dt> 
 
<dt>$y3: double</dt> 

</dl> 
<dl> 
<dt>$cr-&gt;line_to ($x, $y)</dt> 

</dl> <dl> 
<dt>$x: double</dt> 
 
<dt>$y: double</dt> 

</dl> 
<dl> 
<dt>$cr-&gt;move_to ($x, $y)</dt> 

</dl> <dl> 
<dt>$x: double</dt> 
 
<dt>$y: double</dt> 

</dl> 
<dl> 
<dt>$cr-&gt;rectangle ($x, $y, $width, $height)</dt> 

</dl> <dl> 
<dt>$x: double</dt> 
 
<dt>$y: double</dt> 
 
<dt>$width: double</dt> 
 
<dt>$height: double</dt> 

</dl> 
<dl> 
<dt>$cr-&gt;glyph_path (...)</dt> 

</dl> <dl> 
<dt>...: list of <i>Cairo::Glyph</i>'s</dt> 

</dl> 
<dl> 
<dt>$cr-&gt;text_path ($utf8)</dt> 

</dl> <dl> 
<dt>$utf8: string in utf8 encoding</dt> 

</dl> 
<dl> 
<dt>$cr-&gt;rel_curve_to ($dx1, $dy1, $dx2, $dy2, $dx3, $dy3)</dt> 

</dl> <dl> 
<dt>$dx1: double</dt> 
 
<dt>$dy1: double</dt> 
 
<dt>$dx2: double</dt> 
 
<dt>$dy2: double</dt> 
 
<dt>$dx3: double</dt> 
 
<dt>$dy3: double</dt> 

</dl> 
<dl> 
<dt>$cr-&gt;rel_line_to ($dx, $dy)</dt> 

</dl> <dl> 
<dt>$dx: double</dt> 
 
<dt>$dy: double</dt> 

</dl> 
<dl> 
<dt>$cr-&gt;rel_move_to ($dx, $dy)</dt> 

</dl> <dl> 
<dt>$dx: double</dt> 
 
<dt>$dy: double</dt> 

</dl> 
<p><i>Patterns -- Gradients and filtered sources</i></p>
<dl> 
<dt>$status = $pattern-&gt;status</dt> 
 
<dt>$type = $pattern-&gt;get_type [1.2]</dt> 
 
<dt>$pattern-&gt;set_extend ($extend)</dt> 

</dl> <dl> 
<dt>$extend: <i>Cairo::Extend</i></dt> 

</dl> 
<dl> 
<dt>$extend = $pattern-&gt;get_extend</dt> 
 
<dt>$pattern-&gt;set_filter ($filter)</dt> 

</dl> <dl> 
<dt>$filter: <i>Cairo::Filter</i></dt> 

</dl> 
<dl> 
<dt>$filter = $pattern-&gt;get_filter</dt> 
 
<dt>$pattern-&gt;set_matrix ($matrix)</dt> 

</dl> <dl> 
<dt>$matrix: <i>Cairo::Matrix</i></dt> 

</dl> 
<dl> 
<dt>$matrix = $pattern-&gt;get_matrix</dt> 
 
<dt>$pattern = Cairo::SolidPattern-&gt;create_rgb ($red, $green, $blue)</dt> 

</dl> <dl> 
<dt>$red: double</dt> 
 
<dt>$green: double</dt> 
 
<dt>$blue: double</dt> 

</dl> 
<dl> 
<dt>$pattern = Cairo::SolidPattern-&gt;create_rgba ($red, $green, $blue, $alpha)</dt> 

</dl> <dl> 
<dt>$red: double</dt> 
 
<dt>$green: double</dt> 
 
<dt>$blue: double</dt> 
 
<dt>$alpha: double</dt> 

</dl> 
<dl> 
<dt>($r, $g, $b, $a) = $pattern-&gt;get_rgba [1.4]</dt> 
 
<dt>$pattern = Cairo::SurfacePattern-&gt;create ($surface)</dt> 

</dl> <dl> 
<dt>$surface: <i>Cairo::Surface</i></dt> 

</dl> 
<dl> 
<dt>$surface = $pattern-&gt;get_surface [1.4]</dt> 
 
<dt>$pattern = Cairo::LinearGradient-&gt;create ($x0, $y0, $x1, $y1)</dt> 

</dl> <dl> 
<dt>$x0: double</dt> 
 
<dt>$y0: double</dt> 
 
<dt>$x1: double</dt> 
 
<dt>$y1: double</dt> 

</dl> 
<dl> 
<dt>($x0, $y0, $x1, $y1) = $pattern-&gt;get_points [1.4]</dt> 
 
<dt>$pattern = Cairo::RadialGradient-&gt;create ($cx0, $cy0, $radius0, $cx1, $cy1, $radius1)</dt> 

</dl> <dl> 
<dt>$cx0: double</dt> 
 
<dt>$cy0: double</dt> 
 
<dt>$radius0: double</dt> 
 
<dt>$cx1: double</dt> 
 
<dt>$cy1: double</dt> 
 
<dt>$radius1: double</dt> 

</dl> 
<dl> 
<dt>($x0, $y0, $r0, $x1, $y1, $r1) = $pattern-&gt;get_circles [1.4]</dt> 
 
<dt>$pattern-&gt;add_color_stop_rgb ($offset, $red, $green, $blue)</dt> 

</dl> <dl> 
<dt>$offset: double</dt> 
 
<dt>$red: double</dt> 
 
<dt>$green: double</dt> 
 
<dt>$blue: double</dt> 

</dl> 
<dl> 
<dt>$pattern-&gt;add_color_stop_rgba ($offset, $red, $green, $blue, $alpha)</dt> 

</dl> <dl> 
<dt>$offset: double</dt> 
 
<dt>$red: double</dt> 
 
<dt>$green: double</dt> 
 
<dt>$blue: double</dt> 
 
<dt>$alpha: double</dt> 

</dl> 
<dl> 
<dt>@stops = $pattern-&gt;get_color_stops [1.4]</dt> 
<dd>A color stop is represented as an array reference with five elements: offset, red, green, blue, and alpha.</dd>
</dl>
<p><i>Regions -- Representing a pixel-aligned area</i></p>
<dl> 
<dt>$region = Cairo::Region-&gt;create (...) [1.10]</dt> 

</dl> <dl> 
<dt>...: zero or more <i>Cairo::RectangleInt</i></dt> 

</dl> 
<dl> 
<dt>$status = $region-&gt;status [1.10]</dt> 
 
<dt>$num = $region-&gt;num_rectangles [1.10]</dt> 
 
<dt>$rect = $region-&gt;get_rectangle ($i) [1.10]</dt> 

</dl> <dl> 
<dt>$i: integer</dt> 

</dl> 
<dl> 
<dt>$bool = $region-&gt;is_empty [1.10]</dt> 
 
<dt>$bool = $region-&gt;contains_point ($x, $y) [1.10]</dt> 

</dl> <dl> 
<dt>$x: integer</dt> 
 
<dt>$y: integer</dt> 

</dl> 
<dl> 
<dt>$bool = $region_one-&gt;equal ($region_two) [1.10]</dt> 

</dl> <dl> 
<dt>$region_two: <i>Cairo::Region</i></dt> 

</dl> 
<dl> 
<dt>$region-&gt;translate ($dx, $dy) [1.10]</dt> 

</dl> <dl> 
<dt>$dx: integer</dt> 
 
<dt>$dy: integer</dt> 

</dl> 
<dl> 
<dt>$status = $dst-&gt;intersect ($other) [1.10]</dt> 
 
<dt>$status = $dst-&gt;intersect_rectangle ($rect) [1.10]</dt> 
 
<dt>$status = $dst-&gt;subtract ($other) [1.10]</dt> 
 
<dt>$status = $dst-&gt;subtract_rectangle ($rect) [1.10]</dt> 
 
<dt>$status = $dst-&gt;union ($other) [1.10]</dt> 
 
<dt>$status = $dst-&gt;union_rectangle ($rect) [1.10]</dt> 
 
<dt>$status = $dst-&gt;xor ($other) [1.10]</dt> 
 
<dt>$status = $dst-&gt;xor_rectangle ($rect) [1.10]</dt> 

</dl> <dl> 
<dt>$other: <i>Cairo::Region</i></dt> 
 
<dt>$rect: <i>Cairo::RectangleInt</i></dt> 

</dl> 
<p><i>Transformations -- Manipulating the current transformation matrix</i></p>
<dl> 
<dt>$cr-&gt;translate ($tx, $ty)</dt> 

</dl> <dl> 
<dt>$tx: double</dt> 
 
<dt>$ty: double</dt> 

</dl> 
<dl> 
<dt>$cr-&gt;scale ($sx, $sy)</dt> 

</dl> <dl> 
<dt>$sx: double</dt> 
 
<dt>$sy: double</dt> 

</dl> 
<dl> 
<dt>$cr-&gt;rotate ($angle)</dt> 

</dl> <dl> 
<dt>$angle: double</dt> 

</dl> 
<dl> 
<dt>$cr-&gt;transform ($matrix)</dt> 

</dl> <dl> 
<dt>$matrix: <i>Cairo::Matrix</i></dt> 

</dl> 
<dl> 
<dt>$cr-&gt;set_matrix ($matrix)</dt> 

</dl> <dl> 
<dt>$matrix: <i>Cairo::Matrix</i></dt> 

</dl> 
<dl> 
<dt>$matrix = $cr-&gt;get_matrix</dt> 
 
<dt>$cr-&gt;identity_matrix</dt> 
 
<dt>($x, $y) = $cr-&gt;user_to_device ($x, $y)</dt> 

</dl> <dl> 
<dt>$x: double</dt> 
 
<dt>$y: double</dt> 

</dl> 
<dl> 
<dt>($dx, $dy) = $cr-&gt;user_to_device_distance ($dx, $dy)</dt> 

</dl> <dl> 
<dt>$dx: double</dt> 
 
<dt>$dy: double</dt> 

</dl> 
<dl> 
<dt>($x, $y) = $cr-&gt;device_to_user ($x, $y)</dt> 

</dl> <dl> 
<dt>$x: double</dt> 
 
<dt>$y: double</dt> 

</dl> 
<dl> 
<dt>($dx, $dy) = $cr-&gt;device_to_user_distance ($dx, $dy)</dt> 

</dl> <dl> 
<dt>$dx: double</dt> 
 
<dt>$dy: double</dt> 

</dl> 
<p><i>Text -- Rendering text and sets of glyphs</i></p>
<p>Glyphs are represented as anonymous hash references with three keys: <i>index</i>, <i>x</i> and <i>y</i>. Example:</p>

<pre>  my @glyphs = ({ index =&gt; 1, x =&gt; 2, y =&gt; 3 },
                { index =&gt; 2, x =&gt; 3, y =&gt; 4 },
                { index =&gt; 3, x =&gt; 4, y =&gt; 5 });
</pre>
<dl> 
<dt>$cr-&gt;select_font_face ($family, $slant, $weight)</dt> 

</dl> <dl> 
<dt>$family: string</dt> 
 
<dt>$slant: <i>Cairo::FontSlant</i></dt> 
 
<dt>$weight: <i>Cairo::FontWeight</i></dt> 

</dl> 
<dl> 
<dt>$cr-&gt;set_font_size ($size)</dt> 

</dl> <dl> 
<dt>$size: double</dt> 

</dl> 
<dl> 
<dt>$cr-&gt;set_font_matrix ($matrix)</dt> 

</dl> <dl> 
<dt>$matrix: <i>Cairo::Matrix</i></dt> 

</dl> 
<dl> 
<dt>$matrix = $cr-&gt;get_font_matrix</dt> 
 
<dt>$cr-&gt;set_font_options ($options)</dt> 

</dl> <dl> 
<dt>$options: <i>Cairo::FontOptions</i></dt> 

</dl> 
<dl> 
<dt>$options = $cr-&gt;get_font_options</dt> 
 
<dt>$cr-&gt;set_scaled_font ($scaled_font) [1.2]</dt> 

</dl> <dl> 
<dt>$scaled_font: <i>Cairo::ScaledFont</i></dt> 

</dl> 
<dl> 
<dt>$scaled_font = $cr-&gt;get_scaled_font [1.4]</dt> 
 
<dt>$cr-&gt;show_text ($utf8)</dt> 

</dl> <dl> 
<dt>$utf8: string</dt> 

</dl> 
<dl> 
<dt>$cr-&gt;show_glyphs (...)</dt> 

</dl> <dl> 
<dt>...: list of glyphs</dt> 

</dl> 
<dl> 
<dt>$cr-&gt;show_text_glyphs ($utf8, $glyphs, $clusters, $cluster_flags) [1.8]</dt> 

</dl> <dl> 
<dt>$utf8: string</dt> 
 
<dt>$glyphs: array ref of glyphs</dt> 
 
<dt>$clusters: array ref of clusters</dt> 
 
<dt>$cluster_flags: <i>Cairo::TextClusterFlags</i></dt> 

</dl> 
<dl> 
<dt>$face = $cr-&gt;get_font_face</dt> 
 
<dt>$extents = $cr-&gt;font_extents</dt> 
 
<dt>$cr-&gt;set_font_face ($font_face)</dt> 

</dl> <dl> 
<dt>$font_face: <i>Cairo::FontFace</i></dt> 

</dl> 
<dl> 
<dt>$cr-&gt;set_scaled_font ($scaled_font)</dt> 

</dl> <dl> 
<dt>$scaled_font: <i>Cairo::ScaledFont</i></dt> 

</dl> 
<dl> 
<dt>$extents = $cr-&gt;text_extents ($utf8)</dt> 

</dl> <dl> 
<dt>$utf8: string</dt> 

</dl> 
<dl> 
<dt>$extents = $cr-&gt;glyph_extents (...)</dt> 

</dl> <dl> 
<dt>...: list of glyphs</dt> 

</dl> 
<dl> 
<dt>$face = Cairo::ToyFontFace-&gt;create ($family, $slant, $weight) [1.8]</dt> 

</dl> <dl> 
<dt>$family: string</dt> 
 
<dt>$slant: <i>Cairo::FontSlant</i></dt> 
 
<dt>$weight: <i>Cairo::FontWeight</i></dt> 

</dl> 
<dl> 
<dt>$family = $face-&gt;get_family [1.8]</dt> 
 
<dt>$slang = $face-&gt;get_slant [1.8]</dt> 
 
<dt>$weight = $face-&gt;get_weight [1.8]</dt> 

</dl> <h3>Fonts</h3>
<p><i>Cairo::FontFace -- Base class for fonts</i></p>
<dl> 
<dt>$status = $font_face-&gt;status</dt> 
 
<dt>$type = $font_face-&gt;get_type [1.2]</dt> 

</dl>
<p><i>Scaled Fonts -- Caching metrics for a particular font size</i></p>
<dl> 
<dt>$scaled_font = Cairo::ScaledFont-&gt;create ($font_face, $font_matrix, $ctm, $options)</dt> 

</dl> <dl> 
<dt>$font_face: <i>Cairo::FontFace</i></dt> 
 
<dt>$font_matrix: <i>Cairo::Matrix</i></dt> 
 
<dt>$ctm: <i>Cairo::Matrix</i></dt> 
 
<dt>$options: <i>Cairo::FontOptions</i></dt> 

</dl> 
<dl> 
<dt>$status = $scaled_font-&gt;status</dt> 
 
<dt>$extents = $scaled_font-&gt;extents</dt> 
 
<dt>$extents = $scaled_font-&gt;text_extents ($utf8) [1.2]</dt> 

</dl> <dl> 
<dt>$utf8: string</dt> 

</dl> 
<dl> 
<dt>$extents = $scaled_font-&gt;glyph_extents (...)</dt> 

</dl> <dl> 
<dt>...: list of glyphs</dt> 

</dl> 
<dl> 
<dt>($status, $glyphs, $clusters, $cluster_flags) = $scaled_font-&gt;text_to_glyphs ($x, $y, $utf8) [1.8]</dt> 

</dl> <dl> 
<dt>$x: double</dt> 
 
<dt>$y: double</dt> 
 
<dt>$utf8: string</dt> 

</dl> 
<dl> 
<dt>$font_face = $scaled_font-&gt;get_font_face [1.2]</dt> 
 
<dt>$options = $scaled_font-&gt;get_font_options [1.2]</dt> 
 
<dt>$font_matrix = $scaled_font-&gt;get_font_matrix [1.2]</dt> 
 
<dt>$ctm = $scaled_font-&gt;get_ctm [1.2]</dt> 
 
<dt>$scale_matrix = $scaled_font-&gt;get_scale_matrix [1.8]</dt> 
 
<dt>$type = $scaled_font-&gt;get_type [1.2]</dt> 

</dl>
<p><i>Font Options -- How a font should be rendered</i></p>
<dl> 
<dt>$font_options = Cairo::FontOptions-&gt;create</dt> 
 
<dt>$status = $font_options-&gt;status</dt> 
 
<dt>$font_options-&gt;merge ($other)</dt> 

</dl> <dl> 
<dt>$other: <i>Cairo::FontOptions</i></dt> 

</dl> 
<dl> 
<dt>$hash = $font_options-&gt;hash</dt> 
 
<dt>$bools = $font_options-&gt;equal ($other)</dt> 

</dl> <dl> 
<dt>$other: <i>Cairo::FontOptions</i></dt> 

</dl> 
<dl> 
<dt>$font_options-&gt;set_antialias ($antialias)</dt> 

</dl> <dl> 
<dt>$antialias: <i>Cairo::AntiAlias</i></dt> 

</dl> 
<dl> 
<dt>$antialias = $font_options-&gt;get_antialias</dt> 
 
<dt>$font_options-&gt;set_subpixel_order ($subpixel_order)</dt> 

</dl> <dl> 
<dt>$subpixel_order: <i>Cairo::SubpixelOrder</i></dt> 

</dl> 
<dl> 
<dt>$subpixel_order = $font_options-&gt;get_subpixel_order</dt> 
 
<dt>$font_options-&gt;set_hint_style ($hint_style)</dt> 

</dl> <dl> 
<dt>$hint_style: <i>Cairo::HintStyle</i></dt> 

</dl> 
<dl> 
<dt>$hint_style = $font_options-&gt;get_hint_style</dt> 
 
<dt>$font_options-&gt;set_hint_metrics ($hint_metrics)</dt> 

</dl> <dl> 
<dt>$hint_metrics: <i>Cairo::HintMetrics</i></dt> 

</dl> 
<dl> 
<dt>$hint_metrics = $font_options-&gt;get_hint_metrics</dt> 

</dl>
<p><i>FreeType Fonts -- Font support for FreeType</i></p>
<p>If your cairo library supports it, the FreeType integration allows you to load font faces from font files. You can query for this capability with &quot;Cairo::HAS_FT_FONT&quot;. To actually use this, you'll need the Font::FreeType module.</p>
<dl> 
<dt>my $face = Cairo::FtFontFace-&gt;create ($ft_face, $load_flags=0)</dt> 

</dl> <dl> 
<dt>$ft_face: <i>Font::FreeType::Face</i></dt> 
 
<dt>$load_flags: integer</dt> 

</dl> <p>This method allows you to create a <i>Cairo::FontFace</i> from a <i>Font::FreeType::Face</i>. To obtain the latter, you can for example load it from a file:</p>

<pre>  my $file = '/usr/share/fonts/truetype/ttf-bitstream-vera/Vera.ttf';
  my $ft_face = Font::FreeType-&gt;new-&gt;face ($file);
  my $face = Cairo::FtFontFace-&gt;create ($ft_face);
</pre> <h3>Surfaces</h3>
<p><i>Cairo::Surface -- Base class for surfaces</i></p>
<dl> 
<dt>$similar = Cairo::Surface-&gt;create_similar ($other, $content, $width, $height)</dt> 

</dl> <dl> 
<dt>$other: <i>Cairo::Surface</i></dt> 
 
<dt>$content: <i>Cairo::Content</i></dt> 
 
<dt>$width: integer</dt> 
 
<dt>$height: integer</dt> 

</dl> <p>For hysterical reasons, you can also use the following syntax:</p>

<pre>  $similar = $other-&gt;create_similar ($content, $width, $height)
</pre> <dl> 
<dt>$new = Cairo::Surface-&gt;create_for_rectangle ($target, $x, $y, $width, $height) [1.10]</dt> 

</dl> <dl> 
<dt>$target: <i>Cairo::Surface</i></dt> 
 
<dt>$x: double</dt> 
 
<dt>$y: double</dt> 
 
<dt>$width: double</dt> 
 
<dt>$height: double</dt> 

</dl> 
<dl> 
<dt>$status = $surface-&gt;status</dt> 
 
<dt>$surface-&gt;finish</dt> 
 
<dt>$surface-&gt;flush</dt> 
 
<dt>$font_options = $surface-&gt;get_font_options</dt> 
 
<dt>$content = $surface-&gt;get_content [1.2]</dt> 
 
<dt>$surface-&gt;mark_dirty</dt> 
 
<dt>$surface-&gt;mark_dirty_rectangle ($x, $y, $width, $height)</dt> 

</dl> <dl> 
<dt>$x: integer</dt> 
 
<dt>$y: integer</dt> 
 
<dt>$width: integer</dt> 
 
<dt>$height: integer</dt> 

</dl> 
<dl> 
<dt>$surface-&gt;set_device_offset ($x_offset, $y_offset)</dt> 

</dl> <dl> 
<dt>$x_offset: integer</dt> 
 
<dt>$y_offset: integer</dt> 

</dl> 
<dl> 
<dt>($x_offset, $y_offset) = $surface-&gt;get_device_offset [1.2]</dt> 
 
<dt>$surface-&gt;set_fallback_resolution ($x_pixels_per_inch, $y_pixels_per_inch) [1.2]</dt> 

</dl> <dl> 
<dt>$x_pixels_per_inch: double</dt> 
 
<dt>$y_pixels_per_inch: double</dt> 

</dl> 
<dl> 
<dt>($x_pixels_per_inch, $y_pixels_per_inch) = $surface-&gt;get_fallback_resolution [1.8]</dt> 
 
<dt>$type = $surface-&gt;get_type [1.2]</dt> 
 
<dt>$surface-&gt;set_mime_data ($mime_type, $mime_data) [1.10]</dt> 
 
<dt>$mime_data = $surface-&gt;get_mime_data ($mime_type) [1.10]</dt> 
 
<dt>$bool = $surface-&gt;supports_mime_type ($mime_type) [1.12]</dt> 

</dl> <dl> 
<dt>$mime_type: string</dt> 

</dl> <dl> 
<dt>Predefined MIME types:</dt> 

</dl> <dl> 
<dt>Cairo::Surface::MIME_TYPE_JP2 [1.10]</dt> 
 
<dt>Cairo::Surface::MIME_TYPE_JPEG [1.10]</dt> 
 
<dt>Cairo::Surface::MIME_TYPE_PNG [1.10]</dt> 
 
<dt>Cairo::Surface::MIME_TYPE_URI [1.10]</dt> 
 
<dt>Cairo::Surface::MIME_TYPE_UNIQUE_ID [1.12]</dt> 
 
<dt>Cairo::Surface::MIME_TYPE_JBIG2 [1.14]</dt> 
 
<dt>Cairo::Surface::MIME_TYPE_JBIG2_GLOBAL [1.14]</dt> 
 
<dt>Cairo::Surface::MIME_TYPE_JBIG2_GLOBAL_PARAMS [1.14]</dt> 
 
<dt>Cairo::Surface::MIME_TYPE_CCITT_FAX [1.16]</dt> 
 
<dt>Cairo::Surface::MIME_TYPE_CCITT_FAX_PARAMS [1.16]</dt> 
 
<dt>Cairo::Surface::MIME_TYPE_EPS [1.16]</dt> 
 
<dt>Cairo::Surface::MIME_TYPE_EPS_PARAMS [1.16]</dt> 

</dl>  
<dl> 
<dt>$mime_data: binary data string</dt> 

</dl> 
<dl> 
<dt>$status = $surface-&gt;copy_page [1.6]</dt> 

</dl> <dl> 
<dt>$status: <i>Cairo::Status</i></dt> 

</dl> 
<dl> 
<dt>$status = $surface-&gt;show_page [1.6]</dt> 

</dl> <dl> 
<dt>$status: <i>Cairo::Status</i></dt> 

</dl> 
<dl> 
<dt>$boolean = $surface-&gt;has_show_text_glyphs [1.8]</dt> 

</dl>
<p><i>Image Surfaces -- Rendering to memory buffers</i></p>
<dl> 
<dt>$surface = Cairo::ImageSurface-&gt;create ($format, $width, $height)</dt> 

</dl> <dl> 
<dt>$format: <i>Cairo::Format</i></dt> 
 
<dt>$width: integer</dt> 
 
<dt>$height: integer</dt> 

</dl> 
<dl> 
<dt>$surface = Cairo::ImageSurface-&gt;create_for_data ($data, $format, $width, $height, $stride)</dt> 

</dl> <dl> 
<dt>$data: image data</dt> 
 
<dt>$format: <i>Cairo::Format</i></dt> 
 
<dt>$width: integer</dt> 
 
<dt>$height: integer</dt> 
 
<dt>$stride: integer</dt> 

</dl> 
<dl> 
<dt>$data = $surface-&gt;get_data [1.2]</dt> 
 
<dt>$format = $surface-&gt;get_format [1.2]</dt> 
 
<dt>$width = $surface-&gt;get_width</dt> 
 
<dt>$height = $surface-&gt;get_height</dt> 
 
<dt>$stride = $surface-&gt;get_stride [1.2]</dt> 
 
<dt>$stride = Cairo::Format::stride_for_width ($format, $width) [1.6]</dt> 

</dl> <dl> 
<dt>$format: <i>Cairo::Format</i></dt> 
 
<dt>$width: integer</dt> 

</dl> 
<p><i>PDF Surfaces -- Rendering PDF documents</i></p>
<dl> 
<dt>$surface = Cairo::PdfSurface-&gt;create ($filename, $width_in_points, $height_in_points) [1.2]</dt> 

</dl> <dl> 
<dt>$filename: string</dt> 
 
<dt>$width_in_points: double</dt> 
 
<dt>$height_in_points: double</dt> 

</dl> 
<dl> 
<dt>$surface = Cairo::PdfSurface-&gt;create_for_stream ($callback, $callback_data, $width_in_points, $height_in_points) [1.2]</dt> 

</dl> <dl> 
<dt>$callback: <i>Cairo::WriteFunc</i></dt> 
 
<dt>$callback_data: scalar</dt> 
 
<dt>$width_in_points: double</dt> 
 
<dt>$height_in_points: double</dt> 

</dl> 
<dl> 
<dt>$surface-&gt;set_size ($width_in_points, $height_in_points) [1.2]</dt> 

</dl> <dl> 
<dt>$width_in_points: double</dt> 
 
<dt>$height_in_points: double</dt> 

</dl> 
<dl> 
<dt>$surface-&gt;restrict_to_version ($version) [1.10]</dt> 

</dl> <dl> 
<dt>$version: <i>Cairo::PdfVersion</i></dt> 

</dl> 
<dl> 
<dt>@versions = Cairo::PdfSurface::get_versions [1.10]</dt> 
 
<dt>$string = Cairo::PdfSurface::version_to_string ($version) [1.10]</dt> 

</dl> <dl> 
<dt>$version: <i>Cairo::PdfVersion</i></dt> 

</dl> 
<dl> 
<dt>$item_id = $surface-&gt;add_outline($parent_id, $name, $attributes, $flags) [1.16]</dt> 

</dl> <dl> 
<dt>$item_id: int, item ID</dt> 
 
<dt>$parent_id: parent item id or Cairo::PdfSurface::OUTLINE_ROOT</dt> 
 
<dt>$name: string, item display</dt> 
 
<dt>$attributes: string, item attributes</dt> 
 
<dt>$flags: list reference, item flags</dt> 

</dl> 
<dl> 
<dt>$surface-&gt;set_metadata($name, $value) [1.16]</dt> 

</dl> <dl> 
<dt>$name: string</dt> 
 
<dt>$value: string</dt> 

</dl> 
<dl> 
<dt>$surface-&gt;set_page_label($label) [1.16]</dt> 

</dl> <dl> 
<dt>$label: string, page label</dt> 

</dl> 
<dl> 
<dt>$surface-&gt;set_thumbnail_size($width, $height) [1.16]</dt> 

</dl> <dl> 
<dt>$width: int, thumbnail width</dt> 
 
<dt>$height: int, thumbnail height</dt> 

</dl> 
<p><i>PNG Support -- Reading and writing PNG images</i></p>
<dl> 
<dt>$surface = Cairo::ImageSurface-&gt;create_from_png ($filename)</dt> 

</dl> <dl> 
<dt>$filename: string</dt> 

</dl> 
<dl> 
<dt>Cairo::ReadFunc: $data = sub { my ($callback_data, $length) = @_; }</dt> 

</dl> <dl> 
<dt>$data: binary image data, of length $length</dt> 
 
<dt>$callback_data: scalar, user data</dt> 
 
<dt>$length: integer, bytes to read</dt> 

</dl> 
<dl> 
<dt>$surface = Cairo::ImageSurface-&gt;create_from_png_stream ($callback, $callback_data)</dt> 

</dl> <dl> 
<dt>$callback: <i>Cairo::ReadFunc</i></dt> 
 
<dt>$callback_data: scalar</dt> 

</dl> 
<dl> 
<dt>$status = $surface-&gt;write_to_png ($filename)</dt> 

</dl> <dl> 
<dt>$filename: string</dt> 

</dl> 
<dl> 
<dt>Cairo::WriteFunc: sub { my ($callback_data, $data) = @_; }</dt> 

</dl> <dl> 
<dt>$callback_data: scalar, user data</dt> 
 
<dt>$data: binary image data, to be written</dt> 

</dl> 
<dl> 
<dt>$status = $surface-&gt;write_to_png_stream ($callback, $callback_data)</dt> 

</dl> <dl> 
<dt>$callback: <i>Cairo::WriteFunc</i></dt> 
 
<dt>$callback_data: scalar</dt> 

</dl> 
<p><i>PostScript Surfaces -- Rendering PostScript documents</i></p>
<dl> 
<dt>$surface = Cairo::PsSurface-&gt;create ($filename, $width_in_points, $height_in_points) [1.2]</dt> 

</dl> <dl> 
<dt>$filename: string</dt> 
 
<dt>$width_in_points: double</dt> 
 
<dt>$height_in_points: double</dt> 

</dl> 
<dl> 
<dt>$surface = Cairo::PsSurface-&gt;create_for_stream ($callback, $callback_data, $width_in_points, $height_in_points) [1.2]</dt> 

</dl> <dl> 
<dt>$callback: <i>Cairo::WriteFunc</i></dt> 
 
<dt>$callback_data: scalar</dt> 
 
<dt>$width_in_points: double</dt> 
 
<dt>$height_in_points: double</dt> 

</dl> 
<dl> 
<dt>$surface-&gt;set_size ($width_in_points, $height_in_points) [1.2]</dt> 

</dl> <dl> 
<dt>$width_in_points: double</dt> 
 
<dt>$height_in_points: double</dt> 

</dl> 
<dl> 
<dt>$surface-&gt;dsc_begin_setup [1.2]</dt> 
 
<dt>$surface-&gt;dsc_begin_page_setup [1.2]</dt> 
 
<dt>$surface-&gt;dsc_comment ($comment) [1.2]</dt> 

</dl> <dl> 
<dt>$comment: string</dt> 

</dl> 
<dl> 
<dt>$surface-&gt;restrict_to_level ($level) [1.6]</dt> 

</dl> <dl> 
<dt>$level: <i>Cairo::PsLevel</i></dt> 

</dl> 
<dl> 
<dt>@levels = Cairo::PsSurface::get_levels [1.6]</dt> 
 
<dt>$string = Cairo::PsSurface::level_to_string ($level) [1.6]</dt> 

</dl> <dl> 
<dt>$level: <i>Cairo::PsLevel</i></dt> 

</dl> 
<dl> 
<dt>$surface-&gt;set_eps ($eps) [1.6]</dt> 

</dl> <dl> 
<dt>$eps: boolean</dt> 

</dl> 
<dl> 
<dt>$eps = $surface-&gt;get_eps [1.6]</dt> 

</dl>
<p><i>Recording Surfaces -- Records all drawing operations</i></p>
<dl> 
<dt>$surface = Cairo::RecordingSurface-&gt;create ($content, $extents) [1.10]</dt> 

</dl> <dl> 
<dt>$content: <i>Cairo::Content</i></dt> 
 
<dt>$extents: <i>Cairo::Rectangle</i></dt> 

</dl> 
<dl> 
<dt>($x0, $y0, $width, $height) = $surface-&gt;ink_extents [1.10]</dt> 
 
<dt>$extents_ref = $surface-&gt;get_extents [1.12]</dt> 

</dl> <dl> 
<dt>$extents_ref: <i>Cairo::Rectangle</i> reference</dt> 

</dl> 
<p><i>SVG Surfaces -- Rendering SVG documents</i></p>
<dl> 
<dt>$surface = Cairo::SvgSurface-&gt;create ($filename, $width_in_points, $height_in_points) [1.2]</dt> 

</dl> <dl> 
<dt>$filename: string</dt> 
 
<dt>$width_in_points: double</dt> 
 
<dt>$height_in_points: double</dt> 

</dl> 
<dl> 
<dt>$surface = Cairo::SvgSurface-&gt;create_for_stream ($callback, $callback_data, $width_in_points, $height_in_points) [1.2]</dt> 

</dl> <dl> 
<dt>$callback: <i>Cairo::WriteFunc</i></dt> 
 
<dt>$callback_data: scalar</dt> 
 
<dt>$width_in_points: double</dt> 
 
<dt>$height_in_points: double</dt> 

</dl> 
<dl> 
<dt>$surface-&gt;restrict_to_version ($version) [1.2]</dt> 

</dl> <dl> 
<dt>$version: <i>Cairo::SvgVersion</i></dt> 

</dl> 
<dl> 
<dt>@versions = Cairo::SvgSurface::get_versions [1.2]</dt> 
 
<dt>$string = Cairo::SvgSurface::version_to_string ($version) [1.2]</dt> 

</dl> <dl> 
<dt>$version: <i>Cairo::SvgVersion</i></dt> 

</dl>  <h3>Utilities</h3>
<p><i>Version Information -- Run-time and compile-time version checks.</i></p>
<dl> 
<dt>$version_code = Cairo-&gt;lib_version</dt> 
 
<dt>$version_string = Cairo-&gt;lib_version_string</dt> 
<dd>These two functions return the version of libcairo that the program is currently running against.</dd> 
<dt>$version_code = Cairo-&gt;LIB_VERSION</dt> 
<dd>Returns the version of libcairo that Cairo was compiled against.</dd> 
<dt>$version_code = Cairo-&gt;LIB_VERSION_ENCODE ($major, $minor, $micro)</dt> 

</dl> <dl> 
<dt>$major: integer</dt> 
 
<dt>$minor: integer</dt> 
 
<dt>$micro: integer</dt> 

</dl> <p>Encodes the version &quot;$major.$minor.$micro&quot; as an integer suitable for comparison against &quot;Cairo-&gt;lib_version&quot; and &quot;Cairo-&gt;LIB_VERSION&quot;.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>&lt;http://cairographics.org/documentation&gt;</dt> 
<dd>Lists many available resources including tutorials and examples</dd> 
<dt>&lt;http://cairographics.org/manual/&gt;</dt> 
<dd>Contains the reference manual</dd>
</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Ross McFarland &lt;rwmcfa1 at neces dot com&gt;</dt> 
 
<dt>Torsten Schoenfeld &lt;kaffeetisch at gmx dot de&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2004-2013 by the cairo perl team</p>
