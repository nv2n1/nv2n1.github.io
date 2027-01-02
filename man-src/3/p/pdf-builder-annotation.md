---
title: "PDF::Builder::Annotation(3)"
name: "pdf-builder-annotation"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-builder-annotation/"
description: "PDF::Builder::Annotation – Add annotations to a PDF"
---

<p>PDF::Builder::Annotation – Add annotations to a PDF</p>
<p>Inherits from PDF::Builder::Basic::PDF::Dict</p> <h2>SYNOPSIS</h2>
<p>An "annotation" is an extra feature on a page that may change the appearance (e.g., highlighting), or perform some action when clicked on. Some actions may require a single click and others a double click; this depends on the PDF Reader used. Some may warn you and/or ask permission to perform a certain action, while others may refuse to do something (which may be configurable).</p><pre><code>    my $pdf = PDF::Builder-&gt;new();
    my $font = $pdf-&gt;font('Helvetica');
    my $page1 = $pdf-&gt;page();
    my $page2 = $pdf-&gt;page();
    my $content = $page1-&gt;text();
    my $message = 'Go to Page 2';
    my $size = 18;
    $content-&gt;distance(1 * 72, 9 * 72);
    $content-&gt;font($font, $size);
    $content-&gt;text($message);
    my $annotation = $page1-&gt;annotation();
    my $width = $content-&gt;text_width($message);
    $annotation-&gt;rect(1 * 72, 9 * 72, 1 * 72 + $width, 9 * 72 + $size);
    $annotation-&gt;link($page2);
    $pdf-&gt;save('sample.pdf');</code></pre><h2>METHODS</h2>
<p>Note that the handling of annotations can vary from Reader to Reader. The available icon set may be larger or smaller than given here, and some Readers activate an annotation on a single mouse click, while others require a double click. Not all features provided here may be available on all PDF Readers. In particular, Named Destinations seem to be handled in widely varying ways!</p> <h3>new</h3>
<pre>    $annotation = PDF::Builder::Annotation-&gt;new()
</pre>

<p>Returns an annotation object (called from $page-&gt;<b>annotation()</b>).</p><p>It is normally <i>not</i> necessary to explicitly call this method (see examples).</p> <h3>Common parameters</h3>
<p>For the annotation calls given below, all require a clickable rectangular area (button) on the page to activate the call. These all share common parameters to define this &quot;button&quot;. Note that <i>your</i> code is responsible for creating the visible content of the button (if any), while the 'rect' parameter tells the annotation what (invisible) area on the page activates it, and the 'border' and 'color' parameters describe the border drawn around the button.</p>
<p>Note that this is in contrast to &quot;NamedDestination&quot;, which ignores any of these entries, as it does not define a &quot;button&quot; to press.</p>

<pre>    'rect'   =&gt; [ LLx,LLy, URx,URy ]
</pre>
<p>This defines the rectangle of the &quot;button&quot;. Your code is responsible for any fill or text visible to the user, via normal text and graphics calls. As an alternative (mandatory if 'rect' is not given), you may specify the rectangle with the &quot;$ann-&gt;rect(LLx,LLy, URx,URy);&quot; call. <i>Note:</i> the other diagonals (UL to LR, LR to UL, UR to LL) are usually allowed.</p>
<p>Instead of this hash element being used, the</p>

<pre>    $ann-&gt;rect( LLx,LLy, URx,URy )
</pre>
<p>method may be used (<i>before</i> the annotation method itself is invoked).</p>

<pre>    'border' =&gt; [ Rx,Ry, w, [dash-pattern] ]
</pre>
<p>This defines the border around the button. If not given, the default is [ 0, 0, 1 ]. Rx and Ry are corner radii (0 for sharp corners), <i>w</i> is the stroke width (0 for no visible border), and an optional dash-pattern may be given to draw something other than a solid line (e.g., [5, 5] for a 5pt long dash and 5pt space pattern). Note that the square brackets [ ] are actually used, as the dash-pattern is an anonymous array.</p>
<p>Instead of this hash element being used, the</p>

<pre>    $ann-&gt;border(Rx,Ry, w, [dash-pattern])
</pre>
<p>method may be used (<i>before</i> the annotation method itself is invoked).</p>

<pre>    'color'  =&gt; [ Red, Green, Blue ]
</pre>
<p>This defines the stroke color of the button border, using the RGB triplet way of describing a color (RGB anonymous array, each value 0 to 1). If 0 width does not work on all Readers to suppress the border, selecting a color that matches any fill or background color in the button may work instead.</p>
<p>Instead of this hash element being used, the</p>

<pre>    $ann-&gt;Color(Red, Green, Blue)
</pre>
<p>method may be used (<i>before</i> the annotation method itself is invoked). Note that Color is capitalized, unlike the hash option method.</p>
<p>It's a matter of stylistic choice whether to give these settings as options to the annotation object in the call, or call their methods directly <i>before</i> the annotation action method itself is called.</p>
<p>Some calls have additional optional parameters, which will be described in their section.</p> <h3>Annotation types</h3>
<p><i>goto, link</i></p>

<pre>    $annotation-&gt;goto($page, $location, @args, %opts) # preferred
    $annotation-&gt;goto($page, %opts)  # location info as a hash element
</pre>

<p>Defines the annotation as a PDF launch-page with page object $page (within <i>this</i> document), 'fit', and opts %opts (common parameters and optionally <i>fit</i>: see descriptions below).</p><p><b>Note</b> that $page is <i>not</i> a simple page number, but is either a page <i>object</i> such as &quot;$pdf-&gt;openpage(page_number)&quot;, <i>or</i> a Named Destination defined elsewhere (a prefix of '#' or '/' is optional, except when the Named Destination is entirely numeric, and then it is required). 'foo', '#foo', and '/3659' are examples of Named Destinations. If a Named Destination is given, the page fit (location) is ignored, as the Named Destination handles that.</p>
<p>Note that the <i>options</i> %opts is a hash, permitting 'rect', 'border', and 'color' to be described in a more natural manner than flattening the hash into an array. The location and its arguments (fit data) may be either a list (in the PDF::API2 style) or another hash element.</p>
<p><b>Alternate name:</b> &quot;link&quot;</p>
<p>Originally this method was named &quot;link&quot;, but PDF::API2 changed it to &quot;goto&quot;, to correspond to the <b>GoTo</b> PDF command used. For compatibility, it has been changed to &quot;goto&quot;, with &quot;link&quot; still available as an alias.</p> <p><i>pdf, pdfile, pdf_file</i></p>

<pre>    $annotation-&gt;pdf($pdffile, $page_number, $location, @args, %opts) # preferred
    $annotation-&gt;pdf($pdffile, $page_number, %opts) # including location &amp; data
</pre>

<p>Defines the annotation as an <b>external</b> PDF-file with filepath $pdffile, on page $page_number, and options %opts (common parameters and <i>fit</i>: see descriptions below). This differs from the &quot;goto&quot; call in that the target is found in a <i>different</i> PDF file, not the current document. Your operating system may warn you that you are going to a different file.</p><p>$page_number is the physical page number, starting at 1: 1, 2,..., <i>or</i> a Named Destination defined in that document (a prefix of '#' or '/' is optional, except when the Named Destination is entirely numeric, and then it is required). 'foo', '/foo', and '#3659' are examples of Named Destinations. If a Named Destination is used, the page fit (location) is ignored, as the Named Destination handles that.</p>
<p>Note that the <i>options</i> %opts is a hash, while the location and fit @args may be described as a list (PDF::API2 style), or as another hash element. This permits 'rect', 'border', and 'color' to be described in a more natural manner than flattening the hash into an array.</p>
<p><b>Alternate names:</b> &quot;pdfile&quot; and &quot;pdf_file&quot;</p>
<p>Originally this method was named &quot;pdfile&quot;, and then &quot;pdf_file&quot; but PDF::API2 changed it to &quot;pdf&quot;. For compatibility, it has been changed to &quot;pdf&quot;, with &quot;pdfile&quot; and &quot;pdf_file&quot; still available as aliases.</p> <p><i>uri, url</i></p>

<pre>    $annotation-&gt;uri($url, %opts)
</pre>

<p>Defines the annotation as a launch-url with url $url and options %opts (common parameters). This page is usually brought up in a browser, and may be remote. This depends on your operating system configuration.</p><p><b>Alternate name:</b> &quot;url&quot;</p>
<p>Originally this method was named &quot;url&quot;, but PDF::API2 changed it to &quot;uri&quot; to correspond to the <b>URI</b> PDF command used. For compatibility, it has been changed to &quot;uri&quot;, with &quot;url&quot; still available as an alias.</p> <p><i>launch, file</i></p>

<pre>    $annotation-&gt;launch($file, %opts)
</pre>

<p>Defines the annotation as a launch-file with filepath $file (a local file, often an executable or script/batch file) and options %opts (common parameters). <i>How</i> the file is &quot;launched&quot; or displayed depends on the operating system, type of file, and local configuration or mapping. Common applications are to bring up a text editor to display a file, or start a photo viewer.</p><p><b>Alternate name:</b> &quot;file&quot;</p>
<p>Originally this method was named &quot;file&quot;, but PDF::API2 changed it to &quot;launch&quot; to correspond to the <b>Launch</b> PDF command used. For compatibility, it has been changed to &quot;launch&quot;, with &quot;file&quot; still available as an alias.</p> <p><i>text</i></p>

<pre>    $annotation-&gt;text($text, %opts)
</pre>

<p>Defines the annotation as a text note with content string $text and options %opts (common parameters, text, open: see descriptions below). The $text may include newlines \n for multiple lines. Note that the option 'border' is ignored, since an <i>icon</i> is used.</p><p>The option &quot;text&quot; is the popup's label string, not to be confused with the main $text.</p>
<p>The icon appears in the upper left corner of the &quot;rect&quot; selection rectangle, and its active clickable area is fixed by the icon (it is <i>not</i> equal to the rectangle). The icon size is fixed, and its fill color set by &quot;color&quot;.</p>
<p>Additional options:</p> <dl> 
<dt>icon =&gt; name_string</dt> 
 
<dt>icon =&gt; reference</dt> 
<dd>Specify the <b>icon</b> to be used. The default is Reader-specific (usually &quot;Note&quot;), and others may be defined by the Reader. &quot;Comment&quot;, &quot;Key&quot;, &quot;Help&quot;, &quot;NewParagraph&quot;, &quot;Paragraph&quot;, and &quot;Insert&quot; are also supposed to be available on all PDF Readers. Note that the name <i>case</i> must exactly match. The icon is of fixed size. Any <i>AP</i> dictionary entry will override the icon setting. <p>A <i>reference</i> to an icon may be passed instead of a name.</p> </dd> 
<dt>opacity =&gt; <i>value</i></dt> 
<dd>Define the opacity (non-transparency, opaqueness) of the icon. This value ranges from 0.0 (transparent) to 1.0 (fully opaque), and applies to both the outline and the fill color. The default is 1.0.</dd>
</dl>
<p><i>markup</i></p>

<pre>    $annotation-&gt;markup($text, $PointList, $highlight, %opts)
</pre>

<p>Defines the annotation as a text note with content string $text and options %opts (color, text, open, opacity: see descriptions below). The $text may include newlines \n for multiple lines.</p><p>&quot;text&quot; is the popup's label string, not to be confused with the main $text.</p>
<p>There is no icon. Instead, the annotated text marked by $PointList is highlighted in one of four ways specified by $highlight.</p> <dl> 
<dt>$PointList =&gt; [ 8n numbers ]</dt> 
<dd>One or more sets of numeric coordinates are given, defining the quadrilateral (usually a rectangle) around the text to be highlighted and selectable (clickable, to bring up the annotation text). These are four sets of &quot;x,y&quot; coordinates, given (for Left-to-Right text) as the upper bound Upper Left to Upper Right and then the lower bound Lower Left to Lower Right. <b>Note that this is different from what is (erroneously)</b> <b>documented in some PDF specifications!</b> It is important that the coordinates be given in this order. <p>Multiple sets of quadrilateral corners may be given, such as for highlighted text that wraps around to new line(s). The minimum is one set (8 numbers). Any <i>AP</i> dictionary entry will override the $PointList setting. Finally, the &quot;Rect&quot; selection rectangle is created <i>just outside</i> the convex bounding box defined by $PointList.</p> </dd> 
<dt>$highlight =&gt; 'string'</dt> 
<dd>The following highlighting effects are permitted. The &quot;string&quot; must be spelled and capitalized <i>exactly</i> as given:</dd>
</dl> <dl> 
<dt>Highlight</dt> 
<dd>The effect of a translucent &quot;highlighter&quot; marker.</dd> 
<dt>Squiggly</dt> 
<dd>The effect is an underline written in a &quot;squiggly&quot; manner.</dd> 
<dt>StrikeOut</dt> 
<dd>The text is struck-through with a straight line.</dd> 
<dt>Underline</dt> 
<dd>The text is marked by a straight underline.</dd>
</dl> 
<dl> 
<dt>color =&gt; <i>array of values</i></dt> 
<dd>If &quot;color&quot; is not given (an array of numbers in the range 0.0-1.0), a medium gray should be used by default. Named colors are not supported at this time.</dd> 
<dt>opacity =&gt; <i>value</i></dt> 
<dd>Define the opacity (non-transparency, opaqueness) of the icon. This value ranges from 0.0 (transparent) to 1.0 (fully opaque), and applies to both the outline and the fill color. The default is 1.0.</dd>
</dl>
<p><i>movie</i></p>

<pre>    $annotation-&gt;movie($file, $contentType, %opts)
</pre>

<p>Defines the annotation as a movie from $file with content (MIME) type $contentType and options %opts (common parameters, text: see descriptions below).</p><p>The &quot;rect&quot; rectangle <b>also serves as the area where the movie is played</b>, so it should be of usable size and aspect ratio. It does not use a separate popup player. It is known to play .avi and .wav files -- others have not been tested. Using Adobe Reader, it will not play .mpg files (unsupported type). More work is probably needed on this annotation method.</p> <p><i>file_attachment</i></p>

<pre>    $annotation-&gt;file_attachment($file, %opts)
</pre>

<p>Defines the annotation as a file attachment with file $file and options %opts (common parameters: see descriptions below). Note that &quot;color&quot; applies to the icon fill color, not to a selectable area outline. The icon is resized (including aspect ratio changes) based on the selectable rectangle given by &quot;rect&quot;, so watch your rectangle dimensions!</p><p>The file, along with its name, is <i>embedded</i> in the PDF document and may be extracted for viewing with the appropriate viewer.</p>
<p>This differs from the &quot;file&quot; method in that &quot;file&quot; looks for and launches a file <i>already</i> on the Reader's machine, while &quot;file_attachment&quot; embeds the file in the PDF, and makes it available on the Reader's machine for actions of the user's choosing.</p>
<p><b>Note 1:</b> some Readers may only permit an &quot;open&quot; action, and may also restrict file types (extensions) that will be handled. This may be configurable with your Reader's security settings.</p>
<p><b>Note 2:</b> the displayed file name (pop-up during mouse rollover of the target rectangle) is given with the <i>path</i> trimmed off (file name only). If you want the displayed name to exactly match the path that was passed to the call, including the path, give the &quot;notrimpath&quot; option.</p>
<p>Options:</p> <dl> 
<dt>icon =&gt; name_string</dt> 
 
<dt>icon =&gt; reference</dt> 
<dd>Specify the <b>icon</b> to be used. The default is Reader-specific (usually &quot;PushPin&quot;), and others may be defined by the Reader. &quot;Paperclip&quot;, &quot;Graph&quot;, and &quot;Tag&quot; are also supposed to be available on all PDF Readers. Note that the name <i>case</i> must exactly match. &quot;None&quot; is a custom invisible icon defined by PDF::Builder. The icon is stretched/squashed to fill the defined target rectangle, so take care when defining &quot;rect&quot; dimensions. Any <i>AP</i> dictionary entry will override the icon setting. <p>A <i>reference</i> to an icon may be passed instead of a name.</p> </dd> 
<dt>opacity =&gt; <i>value</i></dt> 
<dd>Define the opacity (non-transparency, opaqueness) of the icon. This value ranges from 0.0 (transparent) to 1.0 (fully opaque), and applies to both the outline and the fill color. The default is 1.0.</dd> 
<dt>notrimpath =&gt; 1</dt> 
<dd>If given, show the entire path and file name on mouse rollover, rather than just the file name.</dd> 
<dt>text =&gt; string</dt> 
<dd>A text label for the popup (on mouseover) that contains the file name.</dd>
</dl>
<p>Note that while PDF permits different specifications (paths) to DOS/Windows, Mac, and Unix (including Linux) versions of a file, and different format copies to be embedded, at this time PDF::Builder only permits a single file (format of your choice) to be embedded. If there is user demand for multiple file formats to be referenced and/or embedded, we could look into providing this, <i>although</i> <i>separate OS version paths </i><b><i>may</i></b><i> be considered obsolescent!</i>.</p> <h3>Internal routines and common options</h3>
<p>The common options may be called separately (applied against $annotation before calling the action routine), or passed as options to the call.</p>
<p><i>rect</i></p>

<pre>    $annotation-&gt;rect($llx,$lly, $urx,$ury)
</pre>

<p>Sets the rectangle (active click area) of the annotation, given by 'rect' option. This is any pair of diagonally opposite corners of the rectangle.</p><p>The default clickable area is the icon itself.</p>
<p>Defining option. <i>Note that this &quot;option&quot; is actually </i><b><i>required</i></b><i>.</i></p>
<p><i>This call may be replaced by a hash element 'rect'=&gt; in many calls</i> <i>(see Common parameters).</i></p> <dl> 
<dt>rect =&gt; [LLx, LLy, URx, URy]</dt> 
<dd>Set annotation rectangle <i>as an option</i> at &quot;[LLx,LLy]&quot; to &quot;[URx,URy]&quot; (lower left and upper right coordinates). LL to UR is customary, but any diagonal is allowed.</dd>
</dl>
<p><i>border</i></p>

<pre>    $annotation-&gt;border(@b)
</pre>

<p>Sets the border-style of the annotation, if applicable, as given by the border option. There are three entries in the array: horizontal and vertical corner radii, and border width. An optional fourth entry (described below) may be used for a dashed or dotted line.</p><p>A border is used in annotations where text or some other material is put down, and a clickable rectangle is defined over it (rect). A border is not shown when an <b>icon</b> is being used to mark the clickable area.</p>
<p>A <i>PDF Reader</i> normally defaults to [0 0 1] (solid line of width 1, with sharp corners) if no border (&quot;/Border&quot;) is specified. Keeping compatibility with PDF::API2's longstanding practice, PDF::Builder defaults to no visible border &quot;[0 0 0]&quot; (solid line of width 0, and thus invisible).</p>
<p>Defining option:</p> <dl> 
<dt>border =&gt; [CRh, CRv, W]</dt> 
 
<dt>border =&gt; [CRh, CRv, W, [on, off...]]</dt> 
<dd>Note that the square brackets [ and ] are literally <i>there</i>, indicating a vector or array of values. They do <b>not</b> indicate optional values! <p>Set annotation <b>border style</b> of horizontal and vertical corner radii &quot;CRh&quot; and &quot;CRv&quot; (value 0 for squared corners) and width &quot;W&quot; (value 0 for no border). The PDF::Builder default is no border (while a <i>PDF Reader</i> typically defaults to no border ([0 0 0]), if no /Border entry is given). Optionally, a dash pattern array may be given (&quot;on&quot; length, &quot;off&quot; length, as one or more <i>pairs</i>). The default is a solid line.</p> <p>The border vector seems to ignore the first two settings (corner radii), but the line thickness works, on basic Readers. The corner radii <i>may</i> work on some other Readers.</p> </dd>
</dl>
<p><i>This call may be replaced by a hash element 'border'=&gt; in many calls</i> <i>(see Common parameters).</i></p>
<p><i>Color</i></p>

<pre>    $annotation-&gt;Color(@color)
</pre>

<p>Set the icon's fill color <i>or</i> the click area's border color. The color is an array of 1, 3, or 4 numbers, each in the range 0.0 to 1.0. If 1 number is given, it is the grayscale value (0 = black to 1 = white). If 3 numbers are given, it is an RGB color value. If 4 numbers are given, it is a CMYK color value. Currently, named colors (strings) are not handled.</p><p>For link and url annotations, this is the color of the rectangle border (border given with a width of at least 1).</p>
<p>If an invalid array length or numeric value is given, a medium gray ( [0.5] ) value is used, without any message. If no color is given, the usual fill color is black.</p>
<p>Defining option:</p>
<p>Named colors (e.g., 'black') are not supported at this time.</p> <dl> 
<dt>color =&gt; [ ] or not 1, 3, or 4 numbers 0.0-1.0</dt> 
<dd>A medium gray (0.5 value) will be used if an invalid color is given.</dd> 
<dt>color =&gt; [ g ]</dt> 
<dd>If <i>g</i> is between 0.0 (black) and 1.0 (white), the fill color will be gray.</dd> 
<dt>color =&gt; [ r, g, b ]</dt> 
<dd>If <i>r</i> (red), <i>g</i> (green), and <i>b</i> (blue) are all between 0.0 and 1.0, the fill color will be the defined RGB hue. [ 0, 0, 0 ] is black, [ 1, 1, 0 ] is yellow, and [ 1, 1, 1 ] is white.</dd> 
<dt>color =&gt; [ c, m, y, k ]</dt> 
<dd>If <i>c</i> (red), <i>m</i> (magenta), <i>y</i> (yellow), and <i>k</i> (black) are all between 0.0 and 1.0, the fill color will be the defined CMYK hue. [ 0, 0, 0, 0 ] is white, [ 1, 0, 1, 0 ] is green, and [ 1, 1, 1, 1 ] is black.</dd>
</dl>
<p><i>This call may be replaced by a hash element 'color'=&gt; in many calls</i> <i>(see Common parameters).</i></p>
<p><i>content</i></p>

<pre>    $annotation-&gt;content(@lines)
</pre>

<p>Sets the text-content of the text() annotation. This is a text string or array of strings.</p>
<p><i>open</i></p>

<pre>    $annotation-&gt;open($bool)
</pre>

<p>Display the text() annotation either open or closed, if applicable.</p><p>Both are editable; the &quot;open&quot; form brings up the page with the entry area already open for editing, while &quot;closed&quot; has to be clicked on to edit it.</p>
<p>Defining option:</p> <dl> 
<dt>open =&gt; boolean</dt> 
<dd>If true (1), the annotation will be marked as initially &quot;open&quot;. If false (0), or the option is not given, the annotation is initially &quot;closed&quot;.</dd>
</dl>
<p><i>text string</i></p>

<pre>    'text' =&gt; string
</pre>

<p>Specify an optional <b>text label</b> for annotation. This text or comment only shows up <i>as a title</i> in the pop-up containing the file or text.</p>
