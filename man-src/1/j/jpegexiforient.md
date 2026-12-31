---

title: "jpegexiforient(1)"
name: "jpegexiforient"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jpegexiforient/"
description: "jpegexiforient – reads or writes the Exif Orientation Tag"
---

<p>jpegexiforient – reads or writes the Exif Orientation Tag</p> <h2>SYNOPSIS</h2>
<pre><code>jpegexiforient [switches] jpegfile</code></pre><h2>DESCRIPTION</h2>
<p>This is a utility program to get and set the Exif Orientation Tag. It can be used together with jpegtran in scripts for automatic orientation correction of digital camera pictures.</p>
<p>The Exif orientation value gives the orientation of the camera relative to the scene when the image was captured. The relation of the '0th row' and '0th column' to visual position is shown as below.</p>
<dl> 
 
<dd> <pre>Value | 0th Row     | 0th Column
------+-------------+-----------
  1   | top         | left side
  2   | top         | right side
  3   | bottom      | right side
  4   | bottom      | left side
  5   | left side   | top
  6   | right side  | top
  7   | right side  | bottom
  8   | left side   | bottom</pre> </dd>
</dl>
<p>For convenience, here is what the letter F would look like if it were tagged correctly and displayed by a program that ignores the orientation tag:</p>
<dl> 
 
<dd> <pre><b>  1        2       3      4</b>
<b>888888  888888      88  88</b>
<b>88          88      88  88</b>
<b>8888      8888    8888  8888</b>
<b>88          88      88  88</b>
<b>88          88  888888  888888</b>
<b>    5            6           7          8</b>
<b>8888888888  88                  88  8888888888</b>
<b>88  88      88  88          88  88      88  88</b>
<b>88          8888888888  8888888888          88</b></pre> </dd>
</dl>
<p>jpegexiforient output the Exif Orientation Tag in a JPEG Exif file. With the options -1 .. -8, it can also be used to set the tag.</p> <h3>OPTIONS</h3>
<dl> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit</dd> 
<dt><b>-n</b></dt> 
<dd>Do not output the trailing newline</dd> 
<dt><b>-1</b> .. <b>-8</b></dt> 
<dd>Set orientation value 1 .. 8</dd>
</dl> <h2>AUTHOR</h2><p> Guido Vollbeding &lt;guido@jpegclub.org&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-jpegtran/">jpegtran</a>(1),</b> <b><a href="/docs/linux/man/1-exifautotran/">exifautotran</a>(1)</b></p>
