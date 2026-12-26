---

title: "gifdiff(1)"
name: "gifdiff"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gifdiff/"
description: "gifdiff – compares GIF images"
---

<p>gifdiff – compares GIF images</p> <h2>SYNOPSIS</h2>
<pre><code>gifdiff [options] GIF-file-1 GIF-file-2</code></pre><h2>DESCRIPTION</h2>
<p><b>gifdiff</b> compares two GIF files and determines if they appear identical. Differences that don't affect appearance (like colormap ordering or how much an animation is optimized) are not reported.</p>
<p><b>gifdiff</b> prints details of any differences it finds. If the GIFs are the same, it prints nothing. It exits with status 0 if there were no differences, 1 if there were some differences, and 2 if there was trouble.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--brief</b>, <b>-q</b><b></b></dt> 
<dd>Report only whether the GIFs differ, not the details of the differences.  </dd> 
<dt><b>--ignore-redundancy</b>, <b>-w</b><b></b></dt> 
<dd>Do not report differences in the numbers of redundant frames (frames which do not change the displayed image).  </dd> 
<dt><b>--ignore-background</b>, <b>-B</b><b></b></dt> 
<dd>Do not report differences in background colors.  </dd> 
<dt><b>--help</b><b></b><b></b></dt> 
<dd>Print usage information and exit.  </dd> 
<dt><b>--version</b><b></b><b></b></dt> 
<dd>Print the version number and some quickie warranty information and exit.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gifsicle/">gifsicle</a></b>(1)</p> <h2>BUGS</h2>
<p>Please email suggestions, additions, patches and bugs to ekohler@gmail.com.</p> <h2>AUTHORS</h2>
<p>Eddie Kohler, ekohler@gmail.com <br/> http://www.read.seas.harvard.edu/~kohler/</p>
<p>http://www.lcdf.org/gifsicle/ <br/> The <b>gifsicle</b> home page.</p>
