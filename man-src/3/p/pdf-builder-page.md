---
title: "PDF::Builder::Page(3)"
name: "pdf-builder-page"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-builder-page/"
description: "PDF::Builder::Page – Methods to interact with individual pages"
---

<p>PDF::Builder::Page – Methods to interact with individual pages</p>
<p>Inherits from PDF::Builder::Basic::PDF::Pages</p> <h2>SYNOPSIS</h2>
<pre><code>    my $pdf = PDF::Builder-&gt;new();
    # Add a page to a new or existing PDF
    my $page = $pdf-&gt;page();
    # Set the physical (media) page size
    # Set prepress page boundaries, a convenience function for those times when
    # it is not necessary to set other prepress (print-related) page boundaries
    $page-&gt;size('letter'); # by common size name
   #$page-&gt;size([0, 0, 612, 792]); # by points LLx,LLy, URx,URy
    # alternately, can set (or get) prepress page boundaries
    $page-&gt;boundaries('media' =&gt; '12x18', 'trim' =&gt; 0.5 * 72);
    # Add an image
    my $image = $pdf-&gt;image('/path/to/file.jpg');
    $page-&gt;object($image, $x,$y, $w,$h);
    # Create a content object for text
    my $text = $page-&gt;text();
    # Create a content object for drawing shapes
    my $canvas = $page-&gt;graphics();  # or gfx()
    # Now to draw graphics (using $canvas object) and text (using $text object).
    # NOTE that everything in the graphics (canvas) object will be laid down on
    #   the page BEFORE anything in the text object is laid down. That is,
    #   text will cover graphics, but not vice-versa. This is simply due to
    #   the order in which the objects were defined.</code></pre><h2>METHODS</h2> <h3>new</h3>
<pre>    $page = PDF::Builder::Page-&gt;new($pdf, $parent, $index)
</pre>

<p>Returns a page object (called from $pdf-&gt;<b>page()</b>).</p> <h3>Page Size Methods</h3>
<p><i>Page Sizes</i></p>
<p>PDF page sizes are stored as rectangular coordinates. For convenience, PDF::Builder also supports a number of aliases and shortcuts that are more human-friendly. The following formats are available:</p>
<dl> 
<dt>a standard paper size</dt> 
<dd> <pre>    $page-&gt;boundaries('media' =&gt; 'A4');
    </pre> <p>Aliases for the most common paper sizes are built in (case-insensitive). US: Letter, Legal, Ledger, Tabloid (and others) Metric: 4A0, 2A0, A0 - A6, 4B0, 2B0, and B0 - B6 (and others)</p> <p>See PDF::Builder::Resource::PaperSizes for the full list.</p> </dd> 
<dt>a &quot;WxH&quot; string in inches</dt> 
<dd> <pre>    $page-&gt;boundaries('media' =&gt; '8.5x11');
    </pre> <p>Many US paper sizes are commonly identified by their size in inches rather than by a particular name. These can be passed as strings with the width and height separated by an &quot;x&quot;. Examples: &quot;4x6&quot;, &quot;12x18&quot;, &quot;8.5x11&quot;</p> </dd> 
<dt>a number representing a reduction (in points) from the next-larger box</dt> 
<dd>For example, a 12&quot; x 18&quot; physical sheet to be trimmed down to an 11&quot; x 17&quot; sheet can be specified as follows:  <pre>    # Note: There are 72 points per inch
    $page-&gt;boundaries('media' =&gt; '12x18', 'trim' =&gt; 0.5 * 72);
    # Equivalent
    $page-&gt;boundaries('media' =&gt; [0,        0,        12   * 72, 18   * 72],
                      'trim'  =&gt; [0.5 * 72, 0.5 * 72, 11.5 * 72, 17.5 * 72]);
    </pre> <p>This example shows a 12&quot; x 18&quot; physical sheet that will be reduced to a final size of 11&quot; x 17&quot; by trimming 0.5&quot; from each edge. The smaller page boundary is assumed to be centered within the larger one.</p> <p>The &quot;next-larger box&quot; follows this order, stopping at the first defined value:</p>  <pre>    art -&gt; trim -&gt; bleed -&gt; media
    crop -&gt; media
    </pre> <p>This option isn't available for the media box, since it is by definition, the largest boundary.</p> </dd> 
<dt>[$width, $height] in points</dt> 
<dd> <pre>    $page-&gt;boundaries('media' =&gt; [8.5 * 72, 11 * 7.2]);
    </pre> <p>For other page or boundary sizes, the width and height (in points) can be given directly as an array.</p> </dd> 
<dt>[$x1, $y1, $x2, $y2] in points</dt> 
<dd> <pre>    $page-&gt;boundaries('media' =&gt; [0, 0, 8.5 * 72, 11 * 72]);
    </pre> <p>Finally, the absolute (raw) coordinates of the bottom-left and top-right corners of a rectangle can be specified.</p> </dd>
</dl>
<p><i>Page Boundaries</i></p>
<p>PDF defines five page boundaries. When creating PDFs for print shops, you'll most commonly use just the media box and trim box. Traditional print shops may also use the bleed box when adding printer's marks and other information.</p>
<dl> 
<dt>media</dt> 
<dd>The media box defines the boundaries of the physical medium on which the page is to be printed. It may include any extended area surrounding the finished page for bleed, printing marks, or other such purposes. The default value is as defined for PDF, a US letter page (8.5&quot; x 11&quot;). <b>CAUTION:</b> Most printers can <i>not</i> print all the way to the edge of the physical medium (paper, etc.). Some space around the edges will be reserved for pinch rollers, etc. to move the paper without smearing around toner or ink.</dd> 
<dt>crop</dt> 
<dd>The crop box defines the region to which the contents of the page shall be clipped (cropped) when displayed or printed. The default value is the page's media box. This is a historical page boundary. You'll likely want to set the bleed and/or trim boxes instead.</dd> 
<dt>bleed</dt> 
<dd>The bleed box defines the region to which the contents of the page shall be clipped when output in a production environment. This may include any extra bleed area needed to accommodate the physical limitations of cutting, folding, and trimming equipment. The actual printed page (media box) may include printing marks that fall outside the bleed box. The default value is the page's crop box.</dd> 
<dt>trim</dt> 
<dd>The trim box defines the intended dimensions of the finished page after trimming. It may be smaller than the media box to allow for production-related content, such as printing instructions, cut marks, or color bars. The default value is the page's crop box.</dd> 
<dt>art</dt> 
<dd>The art box defines the extent of the page's meaningful content (including potential white space) as intended by the page's creator. The default value is the page's crop box.</dd>
</dl>
<p><i>userunit</i></p>

<pre>    $page-&gt;userunit($value)
</pre>

<p>Sets the User Unit for this one page. See &quot;User Units&quot; in PDF::Builder::Docs for more information.</p>
<p><i>mediabox</i></p>

<pre>    $page-&gt;mediabox($alias)
    $page-&gt;mediabox($alias, 'orient' =&gt; 'orientation')
    $page-&gt;mediabox($w,$h)
    $page-&gt;mediabox($llx,$lly, $urx,$ury)
    ($llx,$lly, $urx,$ury) = $page-&gt;mediabox()
</pre>

<p>Sets or gets the Media Box for this one page. See &quot;Media Box&quot; in PDF::Builder::Docs for more information. The method always returns the current bounds (after any set operation).</p>
<p><i>cropbox</i></p>

<pre>    $page-&gt;cropbox($alias)
    $page-&gt;cropbox($alias, 'orient' =&gt; 'orientation')
    $page-&gt;cropbox($w,$h)
    $page-&gt;cropbox($llx,$lly, $urx,$ury)
    ($llx,$lly, $urx,$ury) = $page-&gt;cropbox()
</pre>

<p>Sets or gets the Crop Box for this one page. See &quot;Crop Box&quot; in PDF::Builder::Docs for more information. The method always returns the current bounds (after any set operation).</p>
<p><i>bleedbox</i></p>

<pre>    $page-&gt;bleedbox($alias)
    $page-&gt;bleedbox($alias, 'orient' =&gt; 'orientation')
    $page-&gt;bleedbox($w,$h)
    $page-&gt;bleedbox($llx,$lly, $urx,$ury)
    ($llx,$lly, $urx,$ury) = $page-&gt;bleedbox()
</pre>

<p>Sets or gets or gets the Bleed Box for this one page. See &quot;Bleed Box&quot; in PDF::Builder::Docs for more information. The method always returns the current bounds (after any set operation).</p>
<p><i>trimbox</i></p>

<pre>    $page-&gt;trimbox($alias)
    $page-&gt;trimbox($alias, 'orient' =&gt; 'orientation')
    $page-&gt;trimbox($w,$h)
    $page-&gt;trimbox($llx,$lly, $urx,$ury)
    ($llx,$lly, $urx,$ury) = $page-&gt;trimbox()
</pre>

<p>Sets or gets the Trim Box for this one page. See &quot;Trim Box&quot; in PDF::Builder::Docs for more information. The method always returns the current bounds (after any set operation).</p>
<p><i>artbox</i></p>

<pre>    $page-&gt;artbox($alias)
    $page-&gt;artbox($alias, 'orient' =&gt; 'orientation')
    $page-&gt;artbox($w,$h)
    $page-&gt;artbox($llx,$lly, $urx,$ury)
    ($llx,$lly, $urx,$ury) = $page-&gt;artbox()
</pre>

<p>Sets or gets the Art Box for this one page. See &quot;Art Box&quot; in PDF::Builder::Docs for more information. The method always returns the current bounds (after any set operation).</p>
<p><i>size</i></p>

<pre>    $page-&gt;size($size)  # Set
    @rectangle = $page-&gt;size()  # Get
</pre>

<p>Set the physical page size or return the coordinates of the rectangle enclosing the physical page size. This is an alternate method provided for compatibility with PDF::API2.</p>
<pre>    # Set the physical page (media) size using a common size name
    $page-&gt;size('letter');
    # Set the page size using coordinates in points (X1, Y1, X2, Y2)
    $page-&gt;size([0, 0, 612, 792]);
    # Get the page coordinates in points
    my @rectangle = $page-&gt;size();
</pre>
<p>See Page Sizes above for possible values. The size method is a convenient shortcut for setting the PDF's media box when other prepress (print-related) page boundaries aren't required. It's equivalent to the following:</p>

<pre>    # Set
    $page = $page-&gt;boundaries('media' =&gt; $size);
    # Get
    @rectangle = $page-&gt;boundaries()-&gt;{'media'}-&gt;@*;
</pre> <p><i>boundaries</i></p>

<pre>    $page = $page-&gt;boundaries(%boundaries)
    %boundaries = $page-&gt;boundaries()
</pre>

<p>Set prepress page boundaries to facilitate printing. Returns the current page boundaries if called without arguments. This is an alternate method provided for compatibility with PDF::API2.</p>
<pre>    # Set
    %boundaries = $page-&gt;boundaries(
        # 13x19 inch physical sheet size
        'media' =&gt; '13x19',
        # sheet content is 11x17 with 0.25&quot; bleed
        'bleed' =&gt; [0.75 * 72, 0.75 * 72, 12.25 * 72, 18.25 * 72],
        # 11x17 final trimmed size
        'trim'  =&gt; 0.25 * 72,
    );
</pre>
<p>The %boundaries hash contains one or more page boundary keys (see Page Boundaries) to set or replace, each with a corresponding size (see Page Sizes). The resulting boundaries hash will be returned.</p>

<pre>    # Get
    %boundaries = $page-&gt;boundaries();
    ($x1,$y1, $x2,$y2) = $page-&gt;boundaries('trim');
</pre>
<p>If called without arguments, the returned hashref will contain (Get) all five boundaries. If called with one string argument, it returns the coordinates for the specified page (media, crop, bleed, trim, or art) boundary. If more than one boundary type is given, only the first is processed, and a warning is given that the remainder are ignored.</p> <h3>Page Operation Methods</h3>
<p><i>gfx, graphics</i></p>

<pre>    $gfx = $page-&gt;gfx(%opts)
    $gfx = $page-&gt;gfx($prepend)
    $gfx = $page-&gt;gfx()
</pre>

<p>Returns a graphics content object, for drawing paths and shapes.</p><p>You may specify the &quot;prepend&quot; flag in the old or new way. The old way is to give a single boolean value (0 false, non-zero true). The new way is to give a hash element named 'prepend', with the same values.</p>
<dl> 
<dt>gfx(boolean_value $prepend)</dt> 
 
<dt>gfx('prepend' =&gt; boolean_value)</dt> 

</dl> <p>If $prepend is <i>true</i>, or the option 'prepend' is given with a <i>true</i> value, the content will be prepended to the page description (at the beginning of the page's content stream). Otherwise, it will be appended. The default is <i>false</i>.</p>
<dl> 
<dt>gfx('compress' =&gt; boolean_value)</dt> 

</dl> <p>You may specify a compression flag saying whether the drawing instructions are to be compressed. If not given, the default is for the overall PDF compression setting to be used (<i>on</i> by default).</p>
<p>You may have more than one <i>gfx</i> object. They and <i>text</i> objects will be output as objects and streams <i>in the order </i><b><i>that the objects are</i></b><i></i> <i>defined</i>, with all actions pertaining to this <i>gfx</i> object appearing in one stream. However, note that graphics and text objects are not fully independent of each other: the exit state (linewidth, strokecolor, etc.) of one object is the entry state of the next object in line to be output, and so on.</p>
<p>If you intermix multiple <i>gfx</i> and <i>text</i> objects on a page, the results may be confusing. Say you have $gfx1, $text1, $gfx2, and $text2 on your page (<i>created in that order</i>). PDF::Builder will output all the $gfx1-&gt;<i>action</i> calls in one stream, then all the $text1-&gt;<i>action</i> calls in the next stream, and likewise for $gfx2 usage and finally $text2.</p>
<p>Then it's PDF's turn to confuse you. PDF will process the entire $gfx1 object stream, accumulating the graphics state to the end of the stream, and using that as the entry state into $text1. In a similar manner, $gfx2 and $text2 are read, processed, and rendered. Thus, a change in, say, the dash pattern in the middle of $gfx1, <i>after</i> you have output some $gfx2, $text1, and $text2 material, may suddenly show up at the beginning of $text1 (and continue through $gfx2 and $text2)!</p>
<p>It is possible to use multiple graphics objects, to avoid having to change settings constantly, but you may want to consider resetting all your settings at the first call to each object, so that you are starting from a known base. This may most easily be done by using $<i>type</i>-&gt;<b>restore()</b> and -&gt;<b>save()</b> just after creating $<i>type</i>:</p>

<pre>    $text1 = $page-&gt;text(); 
      $text1-&gt;save();
    $grfx1 = $page-&gt;gfx();
      $grfx1-&gt;restore();
      $grfx1-&gt;save();
    $text2 = $page-&gt;text();
      $text2-&gt;restore();
      $text2-&gt;save();
    $grfx2 = $page-&gt;gfx();
      $grfx1-&gt;restore();
</pre>
<p><i>Generally,</i> you will want to define the graphics object first, and then the text object after that. This defines the order in which the streams will be rendered (graphics first), which is usually desirable if you're setting a background color, or have other graphics with which you want to overlay text over. Sometimes, though, you may wish to overlay text with graphics, in which case you might either define the objects text and then graphics, or define a second graphics stream to lay over the text. Most of the time it really doesn't matter which comes first (as text and graphics don't interact or overlay), but in any case, be aware of states carried over from the end of one stream into the next.</p>
<p><b>Alternate name:</b> &quot;graphics&quot;</p>
<p>This has been added for PDF::API2 compatibility.</p> <p><i>text</i></p>

<pre>    $text = $page-&gt;text(%opts)
    $text = $page-&gt;text($prepend)
    $text = $page-&gt;text()
</pre>

<p>Returns a text content object, for writing text. See PDF::Builder::Content for details.</p><p>You may specify the &quot;prepend&quot; flag in the old or new way. The old way is to give a single boolean value (0 false, non-zero true). The new way is to give a hash element named 'prepend', with the same values.</p>
<dl> 
<dt>text(boolean_value $prepend)</dt> 
 
<dt>text('prepend' =&gt; boolean_value)</dt> 

</dl> <p>If $prepend is <i>true</i>, or the option 'prepend' is given with a <i>true</i> value, the content will be prepended to the page description (at the beginning of the page's content stream). Otherwise, it will be appended. The default is <i>false</i>.</p>
<dl> 
<dt>text('compress' =&gt; boolean_value)</dt> 

</dl> <p>You may specify a compression flag saying whether the text content is to be compressed. If not given, the default is for the overall PDF compression setting to be used (<i>on</i> by default).</p>
<p>Please see the discussion above in gfx() regarding multiple graphics and text objects on one page, how they are grouped into PDF objects and streams, and the rendering consequences of running through one entire object (stream) at a time, before moving on to the next. Even if you have only one graphics and one text stream, the order in which they are defined has consequences for how text overlays graphics or vice-versa.</p>
<p>The <i>text</i> object has many settings and attributes of its own, but shares many with graphics (<i>gfx</i>), such as strokecolor, fillcolor, linewidth, linedash, and the like. Thus there is some overlap in attributes, and graphics and text calls can affect each other.</p> <p><i>rotate, rotation</i></p>

<pre>    $page-&gt;rotate($deg)
</pre>

<p>Rotates the page by the given degrees, which must be a multiple of 90. An angle that is not a multiple of 90 will be rounded to the nearest 90 degrees, with a message.</p><p>Note that the rotation angle is <i>clockwise</i> for a positive amount! E.g., a rotation of +90 (or -270) will have the bottom edge of the paper at the left of the screen. After rotating the page 180 degrees, &quot;[0, 0]&quot; (originally lower left corner) will be be in the top right corner of the page, rather than the bottom left. X will increase to the right, and Y will increase downward.</p>
<p>(This allows you to auto-rotate to landscape without changing the mediabox! There are other ways to accomplish this end, such as using the size() method, which will not change the coordinate system (move the origin).)</p>
<p><b>Note</b> that some users have reported problems with using &quot;rotate&quot;, that the dimensions were limited to the smaller of the original height or width. If you experience this, be sure to check whether you are doing some sort of <i>crop</i> <i>box</i> or other clipping, that might not rotate as expected with the rest of the page. In other words, you might need to manually adjust the crop box dimensions.</p>
<p>Do not confuse this rotate() call with the <i>graphics context</i> rotation (Content.pm) rotate(), which permits any angle, is of opposite direction, and does not shift the origin!</p>
<p><b>Alternate name:</b> &quot;rotation&quot;</p>
<p>This has been added for PDF::API2 compatibility.</p> <p><i>object</i></p>

<pre>    $page = $page-&gt;object($object, $x,$y, $scale_x,$scale_y)
</pre>

<p>Places an image or other external object (a.k.a. XObject) on the page in the specified location.</p><p>If $x and $y are omitted, the object will be placed at &quot;[0, 0]&quot;.</p>
<p>For images, $scale_x and $scale_y represent the width and height of the image on the page in points. If $scale_x is omitted, it will default to 72 pixels per inch. If $scale_y is omitted, the image will be scaled proportionally based on the image dimensions.</p>
<p>For other external objects, the scale is a multiplier, where 1 (the default) represents 100% (i.e. no change).</p>
<p>If the object to be placed depends on a coordinate transformation (e.g. rotation or skew), first create a content object using &quot;graphics&quot;, then call &quot;object&quot; in PDF::Builder::Content after making the appropriate transformations.</p> <p><i>annotation</i></p>

<pre>    $ant = $page-&gt;annotation()
</pre>

<p>Returns a new annotation object.</p>
<p><i>resource</i></p>

<pre>    $page-&gt;resource($type, $key, $obj)
</pre>

<p>Adds a resource to the page-inheritance tree.</p><p><b>Example:</b></p>

<pre>    $co-&gt;resource('Font', $fontkey, $fontobj);
    $co-&gt;resource('XObject', $imagekey, $imageobj);
    $co-&gt;resource('Shading', $shadekey, $shadeobj);
    $co-&gt;resource('ColorSpace', $spacekey, $speceobj);
</pre>
<p><b>Note:</b> You only have to add the required resources if they are NOT handled by the *font*, *image*, *shade* or *space* methods.</p>
