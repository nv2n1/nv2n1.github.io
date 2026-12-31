---

title: "a5toa4(1)"
name: "a5toa4"
section: "1"
letter: "a"
url: "/docs/linux/man/1-a5toa4/"
description: "a5toa4 – arrange A5 pages in a PDF onto A4 landscape paper"
---

<p>a5toa4 – arrange A5 pages in a PDF onto A4 landscape paper</p>
 <h2>SYNOPSIS</h2>
<pre><code>a5toa4 [-b|-s] [-o] input.pdf...</code></pre><h2>DESCRIPTION</h2>
<p>Arrange A5 pages in a PDF onto A4 landscape paper, either side-by-side (default) or as a booklet.</p>
 <h2>OPTIONS</h2> <h3>Processing options</h3>
<dl> 
<dt><b>-b</b>, <b>--booklet</b></dt> 
<dd>Generate a booklet instead of only two pages side by side onto one page. The whole booklet will be one signature.  </dd> 
<dt><b>-s</b>, <b>--sidebyside</b></dt> 
<dd>Generate only two pages side by side onto one page instead of a booklet. This is the default.  </dd> 
<dt><b>-o</b>, <b>--overwrite</b></dt> 
<dd>Write the output to <i>input.pdf</i> instead of appending &quot;-sidebyside.pdf&quot; or &quot;-booklet.pdf&quot; to the basename of <i>input.pdf</i>.  </dd>
</dl> <h3>Getting help</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print a help message.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print the version information.  </dd>
</dl> <h2>AUTHORS</h2>
<p><b>a5toa4</b> was written by Markus Kohm.</p>
 <h2>COPYRIGHT</h2>
<p><b>a5toa4</b> is distributed under the conditions of the LaTeX Project Public License, either version 1.3c or (at your option) any later version..</p>
