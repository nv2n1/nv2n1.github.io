---
title: "numbound(1)"
name: "numbound"
section: "1"
letter: "n"
url: "/docs/linux/man/1-numbound/"
description: "numbound – Find boundary numbers in files or STDIN."
---

<p>numbound – Find boundary numbers in files or STDIN.</p> <h2>SYNOPSIS</h2>
<p>numbound [-dhlV] &lt;FILE&gt;</p><pre><code>| numbound [-dhlV] (Input on STDIN from pipeline.)
numbound [-dhlV] (Input on STDIN. Use Ctrl-D to stop.)</code></pre><h2>DESCRIPTION</h2>
<p><b>numbound</b> will find boundary numbers (minimum and maximum) in files or STDIN. By default it will find the upper bound in the set of numbers (the maximum number) in the files or on STDIN. You can use the -l option for finding the lower bound (minimum number).</p> <h2>OPTIONS</h2>
<pre>    -l  -- Return the lower bound number in the set  (the minimum number)
    -h  Help: You're looking at it.
    -V  Increase verbosity.
    -d  Debug mode.  For developers
</pre> <h2>BUGS</h2>
<p><b>numbound</b> currently will only gather the first number on each line instead of all the numbers on the lines.</p> <h2>SEE ALSO</h2>
<p><b>numaverage</b>(1), <b>numinterval</b>(1), <b>numnormalize</b>(1), <b>numgrep</b>(1), <b>numprocess</b>(1), <b>numsum</b>(1), <b>numrandom</b>(1), <b>numrange</b>(1), <b>numround</b>(1)</p> <h2>COPYRIGHT</h2>
<p>numbound is part of the num-utils package, which is copyrighted by Suso Banderas and released under the GPL license. Please read the COPYING and LICENSE files that came with the num-utils package</p>

<pre>  Developers can read the GOALS file and contact me about providing
submitions or help for the project.
</pre> <h2>MORE INFO</h2>
<p>More info on numbound can be found at:</p>
<dl> 
<dt><b>http://suso.suso.org/xulu/Num-utils</b></dt> 

</dl>
