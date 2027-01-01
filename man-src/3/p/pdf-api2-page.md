---
title: "PDF::API2::Page(3)"
name: "pdf-api2-page"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-api2-page/"
description: "PDF::API2::Page – Methods to interact with individual pages"
---

<p>PDF::API2::Page – Methods to interact with individual pages</p> <h2>SYNOPSIS</h2>
<pre><code>    my $pdf = PDF::API2-&gt;new();
    # Add a page to a new or existing PDF
    my $page = $pdf-&gt;page();
    # Set the page size
    $page-&gt;size('letter');
    # Set prepress page boundaries
    $page-&gt;boundaries(media =&gt; '12x18', trim =&gt; 0.5 * 72);
    # Add an image
    my $image = $pdf-&gt;image('/path/to/file.jpg');
    $page-&gt;object($image, $x, $y, $w, $h);
    # Add textual content
    my $text = $page-&gt;text();
    # Add graphical content (paths and shapes)
    my $canvas = $page-&gt;graphics();</code></pre><h2>METHODS</h2> <h3>size</h3>
<pre>    # Set the page size using a common name
    $page-&gt;size('letter');
    # Set the page size using coordinates in points (X1, Y1, X2, Y2)
    $page-&gt;size([0, 0, 612, 792]);
    # Get the page coordinates in points
    my @rectangle = $page-&gt;size();
</pre>
<p>Set the physical page size (a.k.a. media box) when called with an argument. See &quot;Page Sizes&quot; below for possible values. Returns the $page object.</p>
<p>Returns the coordinates of the rectangle enclosing the physical page size when called without arguments.</p>
<p>The size method is a convenient shortcut for setting the PDF's media box when print-related page boundaries aren't required. It's equivalent to the following:</p>

<pre>    # Set
    $page = $page-&gt;boundaries(media =&gt; $size);
    # Get
    @rectangle = $page-&gt;boundaries-&gt;{'media'}-&gt;@*;
</pre> <h3>boundaries</h3>
<pre>    # Set
    $page-&gt;boundaries(
        media =&gt; '13x19',
        bleed =&gt; [0.75 * 72, 0.75 * 72, 12.25 * 72, 18.25 * 72],
        trim  =&gt; 0.25 * 72,
    );
    # Get
    %boundaries = $page-&gt;boundaries();
    ($x1, $y1, $x2, $y2) = $page-&gt;boundaries('trim');
</pre>
<p>Set or replace all prepress page boundaries when called with a hash containing one or more page boundary definitions. Returns the $page object.</p>
<p>Returns the current page boundaries if called without arguments. Returns the coordinates for the specified page boundary if called with one argument.</p>
<p><i>Page Boundaries</i></p>
<p>PDF defines five page boundaries. When creating PDFs for print shops, you'll most commonly use just the media box and trim box. Traditional print shops may also use the bleed box when adding printer's marks and other information.</p>
<ul> <li>media <p>The media box defines the boundaries of the physical medium on which the page is to be printed. It may include any extended area surrounding the finished page for bleed, printing marks, or other such purposes. The default value is a US letter page (8.5&quot; x 11&quot;).</p> </li> <li>crop <p>The crop box defines the region to which the contents of the page shall be clipped (cropped) when displayed or printed. The default value is the page's media box.</p> <p>This is a historical page boundary. You'll likely want to set the bleed and/or trim boxes instead.</p> </li> <li>bleed <p>The bleed box defines the region to which the contents of the page shall be clipped when output in a production environment. This may include any extra bleed area needed to accommodate the physical limitations of cutting, folding, and trimming equipment. The actual printed page (media box) may include printing marks that fall outside the bleed box. The default value is the page's crop box.</p> </li> <li>trim <p>The trim box defines the intended dimensions of the finished page after trimming. It may be smaller than the media box to allow for production-related content, such as printing instructions, cut marks, or color bars. The default value is the page's crop box.</p> </li> <li>art <p>The art box defines the extent of the page's meaningful content (including potential white space) as intended by the page's creator. The default value is the page's crop box.</p> </li>
</ul>
<p><i>Page Sizes</i></p>
<p>PDF page sizes are stored as rectangle coordinates. For convenience, PDF::API2 also supports a number of aliases and shortcuts that are more human-friendly.</p>
<p>The following formats are available:</p>
<ul> <li>a standard paper size  <pre>    $page-&gt;boundaries(media =&gt; 'A4');
    </pre> <p>Aliases for the most common paper sizes are built in (case-insensitive).</p> <p>US: Letter, Legal, Ledger, Tabloid</p> <p>Metric: 4A0, 2A0, A0 - A6, 4B0, 2B0, and B0 - B6</p> </li> <li>a &quot;WxH&quot; string in inches  <pre>    $page-&gt;boundaries(media =&gt; '8.5x11');
    </pre> <p>Many US paper sizes are commonly identified by their size in inches rather than by a particular name. These can be passed as strings with the width and height separated by an &quot;x&quot;.</p> <p>Examples: &quot;4x6&quot;, &quot;12x18&quot;, &quot;8.5x11&quot;</p> </li> <li>a number (in points) representing a reduction from the next-larger box  <pre>    # Note: There are 72 points per inch
    $page-&gt;boundaries(media =&gt; '12x18', trim =&gt; 0.5 * 72);
    # Equivalent
    $page-&gt;boundaries(media =&gt; [0,        0,        12   * 72, 18   * 72],
                      trim  =&gt; [0.5 * 72, 0.5 * 72, 11.5 * 72, 17.5 * 72]);
    </pre> <p>This example shows a 12&quot; x 18&quot; physical sheet that will be reduced to a final size of 11&quot; x 17&quot; by trimming 0.5&quot; from each edge. The smaller boundary is assumed to be centered on the larger one.</p> <p>The &quot;next-larger box&quot; follows this order, stopping at the first defined value:</p>  <pre>    art -&gt; trim -&gt; bleed -&gt; media
    crop -&gt; media
    </pre> <p>This option isn't available for the media box since it is by definition the largest boundary.</p> </li> <li>[$width, $height] in points  <pre>    $page-&gt;boundaries(media =&gt; [8.5 * 72, 11 * 7.2]);
    </pre> <p>For other page or boundary sizes, the width and height (in points) can be given directly as an array.</p> </li> <li>[$x1, $y1, $x2, $y2] in points  <pre>    $page-&gt;boundaries(media =&gt; [0, 0, 8.5 * 72, 11 * 72]);
    </pre> <p>Finally, the raw coordinates of the bottom-left and top-right corners of a rectangle can be specified.</p> </li>
</ul> <h3>rotation</h3>
<pre>    $page = $page-&gt;rotation($degrees);
</pre>
<p>Rotates the page clockwise when displayed or printed. $degrees must be a multiple of 90 and may be negative for counter-clockwise rotation.</p>
<p>The coordinate system follows the page rotation. In other words, after rotating the page 180 degrees, [0, 0] will be in the top right corner of the page rather than the bottom left, X will increase to the right, and Y will increase downward.</p>
<p>To create a landscape page without moving the origin, use &quot;size&quot;.</p> <h3>graphics</h3>
<pre>    my $canvas = $page-&gt;graphics(%options);
</pre>
<p>Returns a PDF::API2::Content object for drawing paths and shapes.</p>
<p>The following options are available:</p>
<ul> <li>prepend (boolean) <p>If true, place the drawing at the beginning of the page's content stream instead of the end.</p> </li> <li>compress (boolean) <p>Manually specify whether the drawing instructions should be compressed. If unspecified, the PDF's compression setting will be used, which is on by default.</p> </li>
</ul> <h3>text</h3>
<pre>    my $text = $page-&gt;text(%options);
</pre>
<p>Returns a PDF::API2::Content object for including textual content.</p>
<p>The options are the same as the &quot;graphics&quot; method.</p> <h3>object</h3>
<pre>    $page = $page-&gt;object($object, $x, $y, $scale_x, $scale_y);
</pre>
<p>Places an image or other external object (a.k.a. XObject) on the page in the specified location.</p>
<p>If $x and $y are omitted, the object will be placed at &quot;[0, 0]&quot;.</p>
<p>For images, $scale_x and $scale_y represent the width and height of the image on the page in points. If $scale_x is omitted, it will default to 72 pixels per inch. If $scale_y is omitted, the image will be scaled proportionally based on the image dimensions.</p>
<p>For other external objects, the scale is a multiplier, where 1 (the default) represents 100% (i.e. no change).</p>
<p>If the object to be placed depends on a coordinate transformation (e.g. rotation or skew), first create a content object using &quot;graphics&quot;, then call &quot;object&quot; in PDF::API2::Content after making the appropriate transformations.</p> <h3>annotation</h3>
<pre>    my $annotation = $page-&gt;annotation();
</pre>
<p>Returns a new PDF::API2::Annotation object.</p> <h2>MIGRATION</h2>
<p>See &quot;MIGRATION&quot; in PDF::API2 for an overview.</p>
<dl> 
<dt>gfx</dt> 
<dd>Replace with &quot;graphics&quot;.</dd> 
<dt>rotate</dt> 
<dd>Replace with &quot;rotation&quot;.</dd> 
<dt>mediabox</dt> 
 
<dt>get_mediabox</dt> 
<dd>Replace with &quot;size&quot; if not in a print shop environment or &quot;boundaries&quot; if more complex page boundaries are needed. <p>If using page size aliases (e.g. &quot;letter&quot; or &quot;A4&quot;), check the Page Sizes section to ensure that the alias you're using is still supported (you'll get an error if it isn't).</p> </dd> 
<dt>cropbox</dt> 
 
<dt>bleedbox</dt> 
 
<dt>trimbox</dt> 
 
<dt>artbox</dt> 
 
<dt>get_cropbox</dt> 
 
<dt>get_bleedbox</dt> 
 
<dt>get_trimbox</dt> 
 
<dt>get_artbox</dt> 
<dd>Replace with &quot;boundaries&quot;.</dd>
</dl>
