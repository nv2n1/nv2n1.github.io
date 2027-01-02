---
title: "PDF::Builder::Resource::XObject::Image::SVG(3)"
name: "pdf-builder-resource-xobject-image-svg"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-builder-resource-xobject-image-svg/"
description: "PDF::Builder::Resource::XObject::Image::SVG – Support routines for SVG (Scalable Vector Graphics) image library"
---

<p>PDF::Builder::Resource::XObject::Image::SVG – Support routines for SVG (Scalable Vector Graphics) image library</p>
<p>Inherits from PDF::Builder::Resource::XObject::Image</p>
<p>Note that, unlike the output of other image formats, &quot;image_svg()&quot; returns an array of anonymous hashes, one for each &lt;svg&gt; tag within the SVG input. See &quot;What is returned&quot; below for details.</p> <h3>METHODS</h3> <h3>new</h3>
<pre>    $res = PDF::Builder::Resource::XObject::Image::SVG-&gt;new($pdf, $file, %opts)
</pre>
<p>$file gives the SVG input (see the SVGPDF library for details and limitations). It may be a filename, a string reference (with SVG content), or a filehandle.</p>

<p>Options:</p><dl> 
<dt>subimage =&gt; n</dt> 
<dd>If multiple &quot;svg&quot; entries are in an SVG file, and they are not combined by the SVGPDF &quot;combine&quot; option into one image, this permits selection of which image to display. Any <i>n</i> may be given, from 0 up to the number of &quot;svg&quot; images minus 1. The n-th element will be retained, and all others discarded. The default is to return the entire array, and not remove any elements, permitting display of mulitple images in any desired order. See the discussion on combining multiple images &quot;Dealing with multiple image objects, and combining them&quot;. The default behavior of the display routine (&quot;object&quot;) is to display only the first element (there must be at least one).</dd> 
<dt>MScore =&gt; flag</dt> 
<dd>If set to true (a non-zero value), a font callback for the 14 Microsoft Windows &quot;core&quot; extensions will be added to any other font callbacks given by the user. These include &quot;Georgia&quot; serif, &quot;Verdana&quot; sans-serif, and &quot;Trebuchet&quot; sans-serif fonts, and &quot;Wingdings&quot; and &quot;Webdings&quot; symbology fonts. Non-Windows systems usually don't include these &quot;core&quot; fonts, so it may be unsafe to use them. <p>This option is enabled for all operating systems, not just MS Windows, so you can create PDFs that make use of Windows &quot;core&quot; fonts (extension). This does not guarantee that such fonts <i>will</i> be available on the machine used to read the resulting PDF!</p> </dd> 
<dt>compress =&gt; flag</dt> 
<dd>If set to true (a non-zero value; default is 1), the resulting XObject stream will be compressed. This is what you would normally do. On the other hand, setting it to false (0) leaves the stream uncompressed. You may wish to do this if you want to examine the stream in the finished PDF, such as is done for the t-test.</dd>
</dl> <p>SVGPDF Options:</p>
<p>These are options which, if given, are passed on to the SVGPDF library. Some of them are fixed by &quot;image_svg&quot; and can not be changed, while others are defaulted by &quot;image_svg&quot; but <i>can</i> be overridden by the user.</p>
<p>You should consult the SVGPDF library documentation for more details on such options.</p>
<dl> 
<dt>pdf =&gt; PDF object</dt> 
<dd>This is automatically set by the SVG routine, and can <b>not</b> be overridden by the user. It is passed to &quot;SVGPDF-&gt;new()&quot;.</dd> 
<dt>fontsize =&gt; n</dt> 
<dd>This is the font size (in points) for SVGPDF to use to scale text and figure the <i>em</i> and <i>ex</i> sizes. The default is 12 points. It is passed on to both the &quot;SVGPDF-&gt;new()&quot; and &quot;$svg-&gt;process()&quot; SVGPDF methods.</dd> 
<dt>pagesize =&gt; [ width, height ]</dt> 
<dd>This is the maximum dimensions of the resulting object, in case there are no dimensions given, or they are too large to display. The default is 595 pt x 842 pt (A4 page size), internal to SVGPDF. It is passed to &quot;SVGPDF-&gt;new()&quot;.</dd> 
<dt>grid =&gt; n</dt> 
<dd>The default is 0. A value greater than 0 indicates the spacing (in points) of a grid for development/debugging purposes. It is passed to &quot;SVGPDF-&gt;new()&quot;.</dd> 
<dt>verbose =&gt; n</dt> 
<dd>It defaults to 0 (fatal messages only), but the user may set it to a higher value for outputting informational messages. It is passed to &quot;SVGPDF-&gt;new()&quot;.</dd> 
<dt>fc =&gt; \&amp;fonthandler_callback</dt> 
<dd>This is a list of one or more callbacks for the font handler. If the &quot;MScore&quot; flag is true (see above), another callback will be added to the list to handle MS Windows &quot;core&quot; font faces. It is passed to &quot;SVGPDF-&gt;new()&quot;. <p>Note that some supporting packages, such as GnuPlot, make use of Windows fonts such as <b>Arial</b>, which may or may not be installed on non-Windows platforms, and even for Windows, would need to be added to FontManager. You should check the resulting SVG files produced by Third-Party packages to see what fonts they are expecting. MathJax creates text characters as filled outlines in SVG, and does not appear to use any standard fonts.</p> </dd> 
<dt>combine =&gt; 'method'</dt> 
<dd>If there are multiple XObjects defined by an SVG (due to multiple &quot;svg&quot; entries), they may be combined into a single XObject. The default is <b>none</b>, which does <i>not</i> combine XObjects. Currently, the only other supported method is <b>stacked</b>, which vertically stacks images, with &quot;sep&quot; spacing between them. At this writing, the <b>bbox</b> combine method is <i>not</i> supported by SVGPDF, but may be in the future. It is passed to &quot;$svg-&gt;process()&quot;.</dd> 
<dt>sep =&gt; n</dt> 
<dd>Vertical space (in points) to add between individual images when &quot;combine&quot; is not 'none'. The default is 0 (no space between images). It is passed to &quot;$svg-&gt;process()&quot;.</dd>
</dl> 
<p><i>What is returned</i></p>
<p>Returns an image in the SVG. Unlike other image formats, it is <i>not</i> actually some form of image object, but an array (of at least one element) containing XObjects of the SVG converted into PDF graphics and text commands. If an SVG includes a pixel-based image, that image will be scaled up and down in the normal image way, while PDF graphics and text are always fully scalable, both when setting an image size <i>and</i> when zooming in and out in a PDF Reader.</p>
<p>A returned &quot;object&quot; is always an array of hashes (including the XObject as one of the elements), one per &quot;svg&quot; tag. Note that &quot;svg&quot;s must be peers (top-level), and may <b>not</b> be nested one within another! In most applications, an SVG file will have one &quot;svg&quot; tag and thus a single element in the array. However, some SVGs will produce multiple array elements from multiple &quot;svg&quot; tags.</p>
<p><i>Dealing with multiple image objects, and combining them</i></p>
<p>If you don't set &quot;subimage&quot;, the full array will be returned. If you set &quot;subimage =&gt; n&quot;, where <i>n</i> is a valid element number (0...), all elements <i>except</i> the n-th will be discarded, leaving a single element array. When it comes time for object() to display this XObject array, the first (0th) element will be displayed, and any other elements will be ignored. Thus, the default behavior is effectively &quot;subimage =&gt; 0&quot;. You may call either &quot;object&quot; or &quot;image&quot;, as &quot;image&quot; will simply pass everything on to &quot;object&quot;.</p>
<p>Remember that <i>not</i> setting &quot;subimage&quot; will cause the entire array to be returned. You are free to rearrange and/or subset this array, if you wish. If you want to display (in the PDF) multiple images, you can select one or more of the array elements to be processed (see the examples). If you want to stack all of them vertically, perhaps with some space between them, consider using the &quot;combine =&gt; 'stacked'&quot; option, but be aware that the total height of the single resulting image may be too large for your page! You may need to output them separately, as many as will fit on a page.</p>
<p>This leaves the possibility of <i>overlaying</i> multiple images to overlap in one large combined image. You have the various width and height (and bounding box coordinates), so it <i>is</i> possible to align images to have the same origin. SVGPDF <i>may</i> get &quot;combine =&gt; 'bbox'&quot; at some point in the future, to automate this, but for the time being you need to do it yourself. Keep an eye out for different &quot;svg&quot;s scaled at different sizes; they may need rescaling to overlay properly.</p>
