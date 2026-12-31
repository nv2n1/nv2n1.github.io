---

title: "fontimage(1)"
name: "fontimage"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fontimage/"
description: "fontimage – produce a font thumbnail image"
---

<p><b>fontimage - produce a font thumbnail image</b></p> <h2>SYNOPSIS</h2>
<pre><code>fontimage [--help] [--width num] [--height num] [--pixelsize num] [--text string] [--o outputfile] [--usage] [--version] fontfile</code></pre><h2>DESCRIPTION</h2>
<p>The program <b>fontimage</b> loads a font, which may be in any format <i><a href="/docs/linux/man/1-fontforge/">fontforge</a></i>(1) can read, and then produces an image showing representative glyphs of the font.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Provide a description with a list of the available options.</dd> 
<dt><b>--width num</b></dt> 
<dd>Specifies the width of the output image. If this is omitted the image will be as wide as necessary to display the text.</dd> 
<dt><b>--height num</b></dt> 
<dd>Specifies the height of the output image. If this is omitted the image will be as high as necessary to display the text.</dd> 
<dt><b>--pixelsize num</b></dt> 
<dd>Specifies the pixelsize used to display the text. This argument may be specified multiple times and each refers to any --text lines that follow it.</dd> 
<dt><b>--text string</b></dt> 
<dd>Specifies a line of text to be displayed. The string must be in UTF-8. This argument may be specified multiple times to provide several lines of text. If no --text arguments are supplied <i>fontimage</i> will examine the font, looking for various scripts it knows about, and will try to display something appropriate for each.</dd> 
<dt><b>-o outfile</b></dt> 
<dd>Specifies the output filename for the image. The type of image will be determined by the file's extension. Currently only &quot;.bmp&quot; and &quot;.png&quot; are recognized. If omitted <i>fontimage</i> will choose an output name based on the font's fontname field.</dd> 
<dt><b>--usage</b></dt> 
<dd>Display the usage description.</dd> 
<dt><b>--version</b></dt> 
<dd>Display the current version</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-fontforge/">fontforge</a></b>(1)</p>
<p>The HTML version of the <i>fontforge</i> manual at: <br/> http://fontforge.sourceforge.net/</p> <h2>AUTHOR</h2>
<p>Copyright (C) 2006 by George Williams (gww@silcom.com).</p>
