---
title: "numnormalize(1)"
name: "numnormalize"
section: "1"
letter: "n"
url: "/docs/linux/man/1-numnormalize/"
description: "numnormalize – Normalize a set of numbers. By default between 0 and 1."
---

<p>numnormalize – Normalize a set of numbers. By default between 0 and 1.</p> <h2>SYNOPSIS</h2>
<p>numnormalize [-dhRV] &lt;FILE&gt;</p><pre><code>| numnormalize [-dhRV] (Input on STDIN from pipeline.)
numnormalize [-dhRV] (Input on STDIN. Use Ctrl-D to stop.)</code></pre><h2>DESCRIPTION</h2>
<p><b>numnormalize</b> will take a set of numbers on input and return that set as a normalized set of numbers between 0 and 1 by default. Or you can use the -R option to specify a different normalized range.</p> <h2>OPTIONS</h2>
<pre>    -h  Help: You're looking at it.
    -V  Increase verbosity.
    -d  Debug mode.  For developers
    -R &lt;range&gt;   This allows you to specify a different normalized range instead of from 0 to 1.
               For example -R 0..5
</pre> <h2>SEE ALSO</h2>
<p><b>numaverage</b>(1), <b>numbound</b>(1), <b>numinterval</b>(1), <b>numgrep</b>(1), <b>numprocess</b>(1), <b>numsum</b>(1), <b>numrandom</b>(1), <b>numrange</b>(1), <b>numround</b>(1)</p> <h2>COPYRIGHT</h2>
<p>numnormalize is part of the num-utils package, which is copyrighted by Suso Banderas and released under the GPL license. Please read the COPYING and LICENSE files that came with the num-utils package</p>

<pre>  Developers can read the GOALS file and contact me about providing
submitions or help for the project.
</pre> <h2>MORE INFO</h2>
<p>More info on numnormalize can be found at:</p>
<dl> 
<dt><b>http://suso.suso.org/xulu/Num-utils</b></dt> 

</dl>
