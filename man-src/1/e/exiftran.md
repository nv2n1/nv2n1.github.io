---

title: "exiftran(1)"
name: "exiftran"
section: "1"
letter: "e"
url: "/docs/linux/man/1-exiftran/"
description: "exiftran – transform digital camera jpeg images"
---

<p>exiftran – transform digital camera jpeg images</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>exiftran</b> [<i>options</i>] <i>file1 file2 ... fileN</i></dt> 
 
<dt><b>exiftran</b> -i [<i>transform options</i>] [<i>others options</i>] <i>file1 file2 ... fileN</i></dt> 
 
<dt><b>exiftran</b> -o <i>outputfile</i> [<i>transform options</i>] [<i>other options</i>] <i>inputfile</i></dt> 
 
<dt><b>exiftran</b> -d <i>file1 file2 ... fileN</i> &gt; <i>exifinfo</i></dt> 

</dl><h2>DESCRIPTION</h2>
<p><b>Exiftran</b> is a command line utility to transform digital camera <i>jpeg</i> images. It can do lossless rotations like <b><a href="/docs/linux/man/1-jpegtran/">jpegtran</a></b>(1), but unlike <b><a href="/docs/linux/man/1-jpegtran/">jpegtran</a></b>(1) it cares about the <i>EXIF</i> data: It can rotate images automatically by checking the exif orientation tag; it updates the exif information if needed (image dimension, orientation); it also rotates the exif thumbnail. It can process multiple images at once.</p> <h2>TRANSFORM OPTIONS</h2>
<dl> 
<dt><b>-a</b></dt> 
<dd>Automatic (using exif orientation tag).</dd> 
<dt><b>-9</b></dt> 
<dd>Rotate by 90 degrees clockwise.</dd> 
<dt><b>-1</b></dt> 
<dd>Rotate by 180 degrees clockwise.</dd> 
<dt><b>-2</b></dt> 
<dd>Rotate by 270 degrees clockwise.</dd> 
<dt><b>-f</b></dt> 
<dd>Mirror image vertically (top / bottom).</dd> 
<dt><b>-F</b></dt> 
<dd>Mirror image horizontally (left to right).</dd> 
<dt><b>-t</b></dt> 
<dd>Transpose (across UL-to-LR corner).</dd> 
<dt><b>-T</b></dt> 
<dd>Transverse (across UR-to-LL corner).</dd> 
<dt><b>-nt</b></dt> 
<dd>Don't transform exif thumbnail.</dd> 
<dt><b>-ni</b></dt> 
<dd>Don't transform jpeg image. You might need this or the <b>-nt</b> option to fixup things in case you transformed the image with some utility which ignores the exif thumbnail. Just generating a new thumbnail with <b>-g</b> is another way to fix it.</dd> 
<dt><b>-no</b></dt> 
<dd>Don't update the orientation tag. By default <b>exiftran</b> sets the orientation to &quot;1&quot; (no transformation needed) to avoid other exif-aware applications try to rotate the already-rotated image again.</dd> 
<dt><b>-np</b></dt> 
<dd>Don't pare lost edges. By default <b>exiftran</b> don't preserve image size of the images that do not meet a multiple of 8 pixels. He prefers to cut a strip of a few pixels rather than offering a damaged image. Use this option if you want them all the same.</dd>
</dl> <h2>OTHER OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Print a short help text.</dd> 
<dt><b>-d</b></dt> 
<dd>Dump exif data for the file(s).</dd> 
<dt><b>-c</b><i> text</i></dt> 
<dd>Set jpeg comment tag to <i>text</i>.</dd> 
<dt><b>-g</b></dt> 
<dd>(re)generate exif thumbnail.</dd> 
<dt><b>-o</b><i> file</i></dt> 
<dd>Specify output <i>file</i>. Only one input file is allowed in this mode.</dd> 
<dt><b>-i</b></dt> 
<dd>Enable in-place editing of the images. <b>Exiftran</b> allows multiple input files then. You must specify either this option or a output file with <b>-o</b> for all operations which modify the image (i.e. everything but <b>-d</b> right now).</dd> 
<dt><b>-b</b></dt> 
<dd>Create a backup file when doing in-place editing (imply <b>-i</b>).</dd> 
<dt><b>-p</b></dt> 
<dd>Preserve timestamps (atime + mtime) when doing in-place editing (imply <b>-i</b>).</dd>
</dl> <h2>EXAMPLES</h2>
<p>Autorotate all jpeg files in the current directory:</p>
<p> <br/> <br/> <i>exiftran -ai *.jpeg</i> <br/>
</p> <h2>SEE ALSO</h2>
<p><b>exif</b>(1), <b>exiftags</b>(1), <b><a href="/docs/linux/man/1-jpegtran/">jpegtran</a></b>(1)</p> <h2>AUTHOR</h2>
<p>Gerd Hoffmann <b>&lt;gerd@kraxel.org&gt;</b></p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2002-2012 Gerd Hoffmann &lt;gerd@kraxel.org&gt;</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 675 Mass Ave, Cambridge, MA 02139, USA.</p>
