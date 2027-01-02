---
title: "PDF::Create::Page(3)"
name: "pdf-create-page"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-create-page/"
description: "PDF::Create::Page – PDF pages tree for PDF::Create"
---

<p>PDF::Create::Page – PDF pages tree for PDF::Create</p> <h2>VERSION</h2>
<p>Version 1.46</p> <h2>DESCRIPTION</h2>
<p><b>FOR INTERNAL USE ONLY</b></p> <h2>METHODS</h2> <h3>add($id, $name)</h3>
<p>Adds a page to the PDF document.</p> <h3><b>count()</b></h3>
<p>Returns page count.</p> <h3><b>kids()</b></h3>
<p>Returns ref to a list of page ids.</p> <h3><b>list()</b></h3>
<p>Returns page list.</p> <h3><b>new_page()</b></h3>
<p>Return new page.</p> <h3>moveto($x, $y)</h3>
<p>Moves the current point to (x, y), omitting any connecting line segment.</p> <h3>lineto($x, $y)</h3>
<p>Appends a straight line segment from the current point to (x, y).</p> <h3>curveto($x1, $y1, $x2, $y2, $x3, $y3)</h3>
<p>Appends a Bezier curve to the path. The curve extends from the current point to (x3 ,y3) using (x1 ,y1) and (x2 ,y2) as the Bezier control points.The new current point is (x3 ,y3).</p> <h3>rectangle($x, $y, $w, $h)</h3>
<p>Adds a rectangle to the current path.</p> <h3><b>closepath()</b></h3>
<p>Closes the current subpath by appending a straight line segment from the current point to the starting point of the subpath.</p> <h3><b>newpath()</b></h3>
<p>Ends the path without filling or stroking it.</p> <h3><b>stroke()</b></h3>
<p>Strokes the path.</p> <h3><b>closestroke()</b></h3>
<p>Closes and strokes the path.</p> <h3><b>fill()</b></h3>
<p>Fills the path using the non-zero winding number rule.</p> <h3><b>fill2()</b></h3>
<p>Fills the path using the even-odd rule.</p> <h3>line($x1, $y1, $x2, $y2)</h3>
<p>Draw a line between ($x1, $y1) and ($x2, $y2). Combined moveto / lineto / stroke command.</p> <h3>set_width($w)</h3>
<p>Set the width of subsequent lines to &quot;w&quot; points.</p> <h3>setgray($value)</h3>
<p>Sets the color space to DeviceGray and sets the gray tint to use for filling paths.</p> <h3>setgraystroke($value)</h3>
<p>Sets the color space to DeviceGray and sets the gray tint to use for stroking paths.</p> <h3>setrgbcolor($r, $g, $b)</h3>
<p>Sets the fill colors used for normal text or filled objects.</p> <h3>setrgbcolorstroke($r, $g, $b)</h3>
<p>Set the color of the subsequent drawing operations. Valid r, g, and b values are each between 0.0 and 1.0, inclusive.</p>
<p>Each color ranges from 0.0 to 1.0, i.e., darkest red (0.0) to brightest red(1.0). The same holds for green and blue. These three colors mix additively to produce the colors between black (0.0, 0.0, 0.0) and white (1.0, 1.0, 1.0).</p>
<p>PDF distinguishes between the stroke and fill operations and provides separate color settings for each.</p> <h3>text(%params)</h3>
<p>Renders the text. Parameters are explained as below:</p>

<pre>    +--------+------------------------------------------------------------------+
    | Key    | Description                                                      |
    +--------+------------------------------------------------------------------+
    | start  | The start marker, add directive BT                               |
    | end    | The end marker, add directive ET                                 |
    | text   | Text to add to the pdf                                           |
    | F      | Font index to be used, add directive /F&lt;font_index&gt;              |
    | Tf     | Font size for the text, add directive &lt;font_size&gt; Tf             |
    | Ts     | Text rise (super/subscript), add directive &lt;mode&gt; Ts             |
    | Tr     | Text rendering mode, add directive &lt;mode&gt; Tr                     |
    | TL     | Text leading, add directive &lt;number&gt; TL                          |
    | Tc     | Character spacing, add directive &lt;number&gt; Tc                     |
    | Tw     | Word spacing, add directive &lt;number&gt; Tw                          |
    | Tz     | Horizontal scaling, add directive &lt;number&gt; Tz                    |
    | Td     | Move to, add directive &lt;x&gt; &lt;y&gt; Td                                |
    | TD     | Move to and set TL, add directive &lt;x&gt; &lt;y&gt; TD                     |
    | rot    | Move to and rotate (&lt;r&gt; &lt;x&gt; &lt;y&gt;), add directive                  |
    |        | &lt;cos(r)&gt;, &lt;sin(r)&gt;, &lt;sin(r)&gt;, &lt;cos(r)&gt;, &lt;x&gt;, &lt;y&gt; Tm              |
    | T*     | Add new line.                                                    |
    +--------+------------------------------------------------------------------+
</pre> <h3>string($font, $size, $x, $y, $text $alignment)</h3>
<p>Add text to the current page using the font object at the given size and position. The point (x, y) is the bottom left corner of the rectangle containing the text.</p>
<p>The optional alignment can be 'r' for right-alignment and 'c' for centered.</p>
<p>Example :</p>

<pre>    my $f1 = $pdf-&gt;font(
       'Subtype'  =&gt; 'Type1',
       'Encoding' =&gt; 'WinAnsiEncoding',
       'BaseFont' =&gt; 'Helvetica'
    );
    $page-&gt;string($f1, 20, 306, 396, &quot;some text&quot;);
</pre> <h3>string_underline($font, $size, $x, $y, $text, $alignment)</h3>
<p>Draw a line for underlining.The parameters are the same as for the string function but only the line is drawn. To draw an underlined string you must call both,string and string_underline. To change the color of your text use the setrgbcolor(). It returns the length of the string. So its return value can be used directly for the bounding box of an annotation.</p>
<p>Example :</p>

<pre>    $page-&gt;string($f1, 20, 306, 396, &quot;some underlined text&quot;);
    $page-&gt;string_underline($f1, 20, 306, 396, &quot;some underlined text&quot;);
</pre> <h3>stringl($font, $size, $x, $y $text)</h3>
<p>Same as string().</p> <h3>stringr($font, $size, $x, $y, $text)</h3>
<p>Same as string() but right aligned (alignment 'r').</p> <h3>stringc($font, $size, $x, $y, $text)</h3>
<p>Same as string() but centered (alignment 'c').</p> <h3>string_width($font, $text)</h3>
<p>Return the size of the text using the given font in default user space units.This does not contain the size of the font yet, to get the length you must multiply by the font size.</p> <h3>printnl($text, $font, $size, $x, $y)</h3>
<p>Similar to string() but parses the string for newline and prints each part on a separate line. Lines spacing is the same as the font-size.Returns the number of lines.</p>
<p>Note the different parameter sequence.The first call should specify all parameters, font is the absolute minimum, a warning will be given for the missing y position and 800 will be assumed. All subsequent invocations can omit all but the string parameters.</p>
<p>ATTENTION:There is no provision for changing pages.If you run out of space on the current page this will draw the string(s) outside the page and it will be invisible.</p> <h3>block_text(\%params)</h3>
<p>Add block of text to the page. Parameters are explained as below:</p>

<pre>    +------------+--------------------------------------------------------------+
    | Key        | Description                                                  |
    +------------+--------------------------------------------------------------+
    | page       | Object of type PDF::Create::Page                             |
    | font       | Font index to be used.                                       |
    | text       | Text block to be used.                                       |
    | font_size  | Font size for the text.                                      |
    | text_color | Text color as arrayref i.e. [r, g, b]                        |
    | line_width | Line width (in points)                                       |
    | start_y    | First row number (in points) when adding new page.           |
    | end_y      | Last row number (in points) when to add new page.            |
    | x          | x co-ordinate to start the text.                             |
    | y          | y co-ordinate to start the text.                             |
    +------------+--------------------------------------------------------------+
    use strict; use warnings;
    use PDF::Create;
    my $pdf  = PDF::Create-&gt;new('filename'=&gt;&quot;$0.pdf&quot;, 'Author'=&gt;'MANWAR', 'Title'=&gt;'Create::PDF');
    my $root = $pdf-&gt;new_page('MediaBox' =&gt; $pdf-&gt;get_page_size('A4'));
    my $page = $root-&gt;new_page;
    my $font = $pdf-&gt;font('BaseFont' =&gt; 'Helvetica');
    $page-&gt;rectangle(30, 780, 535, 40);
    $page-&gt;setrgbcolor(0,1,0);
    $page-&gt;fill;
    $page-&gt;setrgbcolorstroke(1,0,0);
    $page-&gt;line(30, 778, 565, 778);
    $page-&gt;setrgbcolor(0,0,1);
    $page-&gt;string($font, 15, 102, 792, 'MANWAR - PDF::Create');
    my $text = qq{
Lorem Ipsum is simply dummy text of the printing and typesetting industry. Lorem Ipsum has been the industry's standard dummy text ever since the 1500s, when an unknown printer took a galley of type and scrambled it to make a type specimen book. It has survived not only five centuries, but also the leap into ele-It has survived not only five centuries, but also the leap into electronic typesetting, remaining essentially unchanged. It was popularised in the 1960s with the release of Letraset sheets containing Lorem Ipsum passages, and more recently with desktop publishing software like Aldus PageMaker including versions
    };
    $page-&gt;block_text({
        page       =&gt; $page,
        font       =&gt; $font,
        text       =&gt; $text,
        font_size  =&gt; 6,
        text_color =&gt; [0,0,1],
        line_width =&gt; 535,
        start_y    =&gt; 780,
        end_y      =&gt; 60,
        'x'        =&gt; 30,
        'y'        =&gt; 770,
    });
    $pdf-&gt;close;
</pre> <h3>image(%params)</h3>
<p>Inserts an image. Parameters can be:</p>

<pre>    +----------------+----------------------------------------------------------+
    | Key            | Description                                              |
    +----------------+----------------------------------------------------------+
    |                |                                                          |
    | image          | Image id returned by PDF::image (required).              |
    |                |                                                          |
    | xpos, ypos     | Position of image (required).                            |
    |                |                                                          |
    | xalign, yalign | Alignment of image.0 is left/bottom, 1 is centered and 2 |
    |                | is right, top.                                           |
    |                |                                                          |
    | xscale, yscale | Scaling of image. 1.0 is original size.                  |
    |                |                                                          |
    | rotate         | Rotation of image.0 is no rotation,2*pi is 360° rotation.|
    |                |                                                          |
    | xskew, yskew   | Skew of image.                                           |
    |                |                                                          |
    +----------------+----------------------------------------------------------+
</pre>
<p>Example jpeg image:</p>

<pre>    # include a jpeg image with scaling to 20% size
    my $jpg = $pdf-&gt;image(&quot;image.jpg&quot;);
    $page-&gt;image(
        'image'  =&gt; $jpg,
        'xscale' =&gt; 0.2,
        'yscale' =&gt; 0.2,
        'xpos'   =&gt; 350,
        'ypos'   =&gt; 400
    );
</pre> <h2>AUTHORS</h2>
<p>Fabien Tassin</p>
<p>GIF and JPEG-support: Michael Gross (info@mdgrosse.net)</p>
<p>Maintenance since 2007: Markus Baertschi (markus@markus.org)</p>
<p>Currently maintained by Mohammad S Anwar (MANWAR) &quot;&lt;mohammad.anwar at yahoo.com&gt;&quot;</p> <h2>REPOSITORY</h2>
<p>&lt;https://github.com/manwar/pdf-create&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 1999-2001,Fabien Tassin.All rights reserved.It may be used and modified freely, but I do request that this copyright notice remain attached to the file. You may modify this module as you wish,but if you redistribute a modified version, please attach a note listing the modifications you have made.</p>
<p>Copyright 2007 Markus Baertschi</p>
<p>Copyright 2010 Gary Lieberman</p> <h2>LICENSE</h2>
<p>This is free software; you can redistribute it and / or modify it under the same terms as Perl 5.6.0.</p>
