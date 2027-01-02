---
title: "thumbor-url(1)"
name: "thumbor-url"
section: "1"
letter: "t"
url: "/docs/linux/man/1-thumbor-url/"
description: "thumbor-url – Signed URL generator for Thumbor"
---

<p>thumbor-url – Signed URL generator for Thumbor</p> <h2>SYNOPSIS</h2>
<pre><code>thumbor-url [options] imageurl or type thumbor-url -h (--help) for help</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-l</b> KEY_FILE, <b>--key_file</b>=<i>KEY_FILE</i></dt> 
<dd>The file to read the security key from [default: none].</dd> 
<dt><b>-k</b> KEY, <b>--key</b>=<i>KEY</i></dt> 
<dd>The security key to encrypt the url with [default: none].</dd> 
<dt><b>-w</b> WIDTH, <b>--width</b>=<i>WIDTH</i></dt> 
<dd>The target width for the image [default: 0].</dd> 
<dt><b>-e</b> HEIGHT, <b>--height</b>=<i>HEIGHT</i></dt> 
<dd>The target height for the image [default: 0].</dd> 
<dt><b>-n</b>, <b>--fitin</b></dt> 
<dd>Indicates that fit-in resizing should be performed.</dd> 
<dt><b>-m</b>, <b>--meta</b></dt> 
<dd>Indicates that meta information should be retrieved.</dd> 
<dt><b>--adaptive</b></dt> 
<dd>Indicates that adaptive fit-in cropping should be used.</dd> 
<dt><b>--full</b></dt> 
<dd>Indicates that fit-full cropping should be used.</dd> 
<dt><b>-s</b>, <b>--smart</b></dt> 
<dd>Indicates that smart cropping should be used.</dd> 
<dt><b>-t</b>, <b>--trim</b></dt> 
<dd>Indicate that surrounding whitespace should be trimmed.</dd> 
<dt><b>-f</b>, <b>--horizontal-flip</b></dt> 
<dd>Indicates that the image should be horizontally flipped.</dd> 
<dt><b>-v</b>, <b>--vertical-flip</b></dt> 
<dd>Indicates that the image should be vertically flipped.</dd> 
<dt><b>-a</b> HALIGN, <b>--halign</b>=<i>HALIGN</i></dt> 
<dd>The horizontal alignment to use for cropping [default: center].</dd> 
<dt><b>-i</b> VALIGN, <b>--valign</b>=<i>VALIGN</i></dt> 
<dd>The vertical alignment to use for cropping [default: middle].</dd> 
<dt><b>--filters</b>=<i>FILTERS</i></dt> 
<dd>Filters to be applied to the image, e.g. brightness(10).</dd> 
<dt><b>-c</b> CROP, <b>--crop</b>=<i>CROP</i></dt> 
<dd>The coordinates of the points to manual cropping in the format leftxtop:rightxbottom (100x200:400x500) [default: none].</dd>
</dl> <h2>SEE ALSO</h2>
<p>The full documentation for <b>thumbor-url</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>thumbor-url</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info thumbor-url</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
