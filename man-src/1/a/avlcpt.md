---

title: "avlcpt(1)"
name: "avlcpt"
section: "1"
letter: "a"
url: "/docs/linux/man/1-avlcpt/"
description: "avlcpt – convert ArcView Legend gradients to GMT colour palette tables"
---

<p> avlcpt &#8211; convert ArcView Legend gradients to GMT colour palette tables </p>
<h2>SYNOPSIS</h2>
<dl>
<dt> <code>avlcpt</code> [-b&nbsp;<i>rgb</i>] [-f&nbsp;<i>rgb</i>] [-h] [-l&nbsp;<i>adjust</i>] [-n&nbsp;<i>rgb</i>] [-o&nbsp;<i>file</i>] [-p&nbsp;<i>precision</i>] [-u&nbsp;<i>adjust</i>] [-v] [-V] [<i>file</i>]</dt></dl>
<h2>DESCRIPTION</h2>
<dd>The <code>avlcpt</code> utility will extract a gradient from an ArcView Legend (avl) file and write it to the GMT (Generic Mapping Tools) cpt format. Note that not every avl file will contain a gradient, some just have patterns. </dd>
<p> The program will read from stdin if a file is not specified as the final argument, and write to stdout if the <code>-o</code> option is not specified.</p>
<h2>OPTIONS</h2>
<p> In the following, all <i>rgb</i> specifications should be of the form <i>red</i>/<i>green</i>/<i>blue</i> where the colour components are integers in the range 0 to 255. </p>
<p> <code>-b</code>, <code>--background</code> <i>rgb</i></p>
<dl>
<dd> Set the background colour of the output.</dd></dl>
<p> <code>-f</code>, <code>--foreground</code> <i>rgb</i></p>
<dl>
<dd> Set the foreground colour of the output.</dd></dl>
<p> <code>-h</code>, <code>--help</code></p>
<dl>
<dd> Brief help.</dd></dl>
<p> <code>-l</code>, <code>--lower</code> <i>adjust</i></p>
<dl>
<dd> Decrease the lower limit on each segment by the specified amount.</dd></dl>
<p> <code>-n</code>, <code>--nan</code> <i>rgb</i></p>
<dl>
<dd> Set the NaN (no data) colour of the output.</dd></dl>
<p> <code>-o</code>, <code>--output</code> <i>file</i></p>
<dl>
<dd> Write the output to <i>file</i>, rather than stdout.</dd></dl>
<p> <code>-p</code>, <code>--precision</code> <i>precision</i></p>
<dl>
<dd> Specify rounding. ArcView legends have a rather interesting approach to height specification whereby colour ranges might be 0-49, 50-99, and so on. The cpt format requires that the end of one segment be at the same as the start of the next, so some rounding of the input will usually be required. The precision is specified directly rather than by number of digits, so that <code>-p10</code> will round to the nearest 10 and so on.</dd></dl>
<p> <code>-u</code>, <code>--upper</code> <i>adjust</i></p>
<dl>
<dd> Increase the upper limit on each segment by the specified amount.</dd></dl>
<p> <code>-v</code>, <code>--verbose</code></p>
<dl>
<dd> Verbose operation.</dd></dl>
<p> <code>-V</code>, <code>--version</code></p>
<dl>
<dd> Version information.</dd></dl>
<h2>AUTHOR</h2>
<p> J.J. Green</p>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/1-gmt/">GMT</a></code>(1). </p>
