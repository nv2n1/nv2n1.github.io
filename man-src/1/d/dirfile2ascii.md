---
title: "dirfile2ascii(1)"
name: "dirfile2ascii"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dirfile2ascii/"
description: "dirfile2ascii – output dirfile database vectors as ASCII text"
---

<p>dirfile2ascii – output dirfile database vectors as ASCII text</p> <h2>SYNOPSIS</h2>
<pre><code>dirfile2ascii [ OPTION ]... DIRFILE [ [ -a | -A | -e | -E | -F | -g | -G | -o | -i | -u | -x | -X ] FIELD ]...</code></pre><h2>DESCRIPTION</h2>
<p>Fetches data from a <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5) database specified by <i>DIRFILE</i> and writes it as ASCII to standard output. Any number of vector <i>FIELD</i>s may be specified. Each specified field is printed in a separate column.</p>
<p>Mandatory arguments to long options are mandatory for short options too.</p>
<dl> 
<dt><b>-d</b>, <b>--delimeter</b>=<i>delim</i></dt> 
<dd>separate columns by <i>delim</i>. (Default: a single space.)</dd> 
<dt><b>-f</b>, <b>--first-frame</b>=<i>first_frame</i><b>-</b><i>last_frame</i></dt> 
<dd>read from frame <i>first_frame</i> to frame <i>last_frame</i> (inclusive).</dd> 
<dt><b>-f</b>, <b>--first-frame</b>=<i>first_frame</i><b>:</b><i>nframes</i></dt> 
<dd>equivalent to <b>--first-frame</b>=<i>first_frame</i> <b>--num-frames</b>=<i>nframes</i>.</dd> 
<dt><b>-f</b>, <b>--first-frame</b>=<i>first_frame</i></dt> 
<dd>If <i>first_frame</i> &gt;= 0, start reading at frame <i>first_frame</i>. If <i>first_frame</i> is -1 and <b>--num-frames</b>=<i>nframes</i> is specified, read the last <i>nframes</i> frames. If <b>--first-frame</b> is not specified, reading starts at frame zero.</dd> 
<dt><b>-n</b>, <b>--num-frames</b>=<i>nframes</i></dt> 
<dd>read at most <i>nframes</i> frames. If not specified, or if <b>nframes</b> = 0, all frames to the end-of-field are read.</dd> 
<dt><b>-p</b>, <b>--precision</b>=<i>format</i></dt> 
<dd>use <i>format</i> to format output. <i>format</i> may contain any of the flag characters, a field width, and/or a precision as specified in <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3). It may <i>not</i> contain a length modifier.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>don't write diagnostic messages on standard error. (This is the default behaviour).</dd> 
<dt><b>-s</b>, <b>--skip</b>=<i>frame_skip</i></dt> 
<dd>if <i>frame_skip</i> &gt; 0, output only one sample for every <i>frame_skip</i> frames.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>write diagnostic messages on standard error.</dd> 
<dt><b>-z</b>, <b>--fill</b>=<i>STRING</i></dt> 
<dd>Fill columns which go past the end of their corresponding field with the string <i>STRING</i>. The default behaviour is to fill columns with floating-point conversions with <b>NaN</b> and columns with integer conversion with <b>0</b>, which mirrors what occurs when an attempt is made to print data from before the start of a field. (Note: the default behaviour cannot be reproduced with this option, since <i>STRING</i> is applied to all columns, regardless of conversion type.)</dd>
</dl>
<p>In addition to the above, each <i>FIELD</i> argument may be preceded by a short option, one of: <b>-a</b>, <b>-A</b>, <b>-e</b>, <b>-E</b>, <b>-F</b>, <b>-g</b>, <b>-G</b>, <b>-i</b>, <b>-o</b>, <b>-u</b>, <b>-x</b>, <b>-X</b>, indicating the conversion to be used. See <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3) for the meaning of these conversion specifiers. The output flags, width, and precision may be specified by using <b>--precision</b>. If no conversion specifier is given, <b>%f</b> is used.</p>
<p>For conversion specifiers <b>%a</b>, <b>%A</b>, <b>%e</b>, <b>%E</b>, <b>%f</b>, <b>%F</b>, <b>%g</b>, <b>%G</b>, data is read from the dirfile as double precision floats. For conversion specifier <b>%i</b>, data is read as 64-bit signed integers. For conversion specifiers <b>%o</b>, <b>%u</b>, <b>%x</b>, <b>%X</b>, data is read as 64-bit unsigned integers.</p>
 <h2>LIMITATIONS</h2>
<p>No native support for printing complex data is provided. This may be worked around by using <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5) representation suffixes. For example, the command</p>
<dl> 
 
<dd><b>dirfile2ascii</b> <i>DIRFILE</i> <i>FIELD</i><b>.r</b> <i>FIELD</i><b>.i</b></dd>
</dl>
<p>will print the real and imaginary parts of the complex valued field <i>FIELD</i> in the first and second columns, respectively.</p>
 <h2>AUTHOR</h2>
<p>dirfile2ascii was written by Matthew Truch and D. V. Wiebe.</p>
 <h2>REPORTING BUGS</h2>
<p>Please send reports of bugs to getdata-devel@lists.sourceforge.net</p>
<p>The GetData home page: &lt;http://getdata.sourceforge.net/&gt;</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2010 Matthew Truch.</p>
<p>dirfile2ascii is licenced under the GNU LPGL version 2.1 or later.</p>
<p>This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
 <h2>SEE ALSO</h2>
<p><b>defile</b>(1), <b><a href="/docs/linux/man/5-dirfile/">dirfile</a></b>(5), <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3)</p>
