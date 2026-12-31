---

title: "icns2png(1)"
name: "icns2png"
section: "1"
letter: "i"
url: "/docs/linux/man/1-icns2png/"
description: "icns2png – convert Mac OS icns files to png images"
---

<p>icns2png – convert Mac OS icns files to png images</p> <h2>SYNOPSIS</h2>
<pre><code>icns2png [-x|-l] [options] [file ... ]</code></pre><h2>DESCRIPTION</h2>
<p>icns2png extracts images from mac .icns files, and exports them to png format.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-l</b>, <b>--list</b></dt> 
<dd>List the contents of one or more icns images</dd>
</dl>
<p><b>-x</b>, <b>--extract</b> Extract one or more icons to png images</p>
<dl> 
<dt><b>-o</b>, <b>--output</b></dt> 
<dd>Where to place extracted files. If not specified, icons will be extracted to the same path as the source file.</dd> 
<dt><b>-d</b>, <b>--depth</b></dt> 
<dd>Sets the pixel depth of the icons to extract. (1,4,8,32)</dd> 
<dt><b>-s</b>, <b>--size</b></dt> 
<dd>Sets the width and height of the icons to extract. (16,48,etc) Sizes 16x12, 16x16, 32x32, 48x48, 128x128, etc. are also valid.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Displays this help message.</dd>
</dl>
<p><b>-v</b>, <b>--version</b> Displays the version information</p> <h2>EXAMPLES</h2>
<p>icns2png <b>-x</b> anicon.icns # Extract all icon found in anicon.icns <br/> icns2png <b>-x</b> <b>-s</b> 48 anicon.icns # Extract all 48x48 32-bit icons <br/> icns2png <b>-x</b> <b>-s</b> 32 <b>-d</b> 1 anicon.icns # Extract all 32x32 1-bit icons <br/> icns2png <b>-l</b> anicon.icns # Lists the icons contained in anicon.icns</p> <h2>AUTHOR</h2>
<p>Written by Mathew Eis</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2008 Mathew Eis <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
