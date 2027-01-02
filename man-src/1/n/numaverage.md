---
title: "numaverage(1)"
name: "numaverage"
section: "1"
letter: "n"
url: "/docs/linux/man/1-numaverage/"
description: "numaverage – Find the average of a set of numbers."
---

<p>numaverage – Find the average of a set of numbers.</p> <h2>SYNOPSIS</h2>
<p>numaverage [-dhiIlmMV] &lt;FILE&gt;</p><pre><code>| numaverage [-dhiIlmMV] (Input on STDIN from pipeline.)
numaverage [-dhiIlmMV] (Input on STDIN. Use Ctrl-D to stop.)</code></pre><h2>DESCRIPTION</h2>
<p>By default <b>numaverage</b> will determine the average from all numbers on input. Other options allow you to find the mode and median.</p> <h2>OPTIONS</h2>
<pre>    -i  Only return the integer portion of the final sum.
    -I  Only return the decimal portion of the final sum
    -m  Find the mode (most occurring) of the list of numbers,
        or when there's more than one mode, the first completed mode.
    -M  Find the median (middle number) of the list of numbers.
    -l  When finding the median and the count of numbers in the set is even,
        use the lower middle number instead of the upper middle number.
    -h  Help: You're looking at it.
    -V  Increase verbosity.
    -d  Debug mode.  For developers
</pre> <h2>SEE ALSO</h2>
<p><b>numbound</b>(1), <b>numinterval</b>(1), <b>numnormalize</b>(1), <b>numgrep</b>(1), <b>numprocess</b>(1), <b>numsum</b>(1), <b>numrandom</b>(1), <b>numrange</b>(1), <b>numround</b>(1)</p> <h2>COPYRIGHT</h2>
<p>numaverage is part of the num-utils package, which is copyrighted by Suso Banderas and released under the GPL license. Please read the COPYING and LICENSE files that came with the num-utils package</p>

<pre>  Developers can read the GOALS file and contact me about providing
submitions or help for the project.
</pre> <h2>MORE INFO</h2>
<p>More info on numaverage can be found at:</p>
<dl> 
<dt><b>http://suso.suso.org/xulu/Num-utils</b></dt> 

</dl>
