---
title: "numinterval(1)"
name: "numinterval"
section: "1"
letter: "n"
url: "/docs/linux/man/1-numinterval/"
description: "numinterval – Show the numeric intervals between each line in a file."
---

<p>numinterval – Show the numeric intervals between each line in a file.</p> <h2>SYNOPSIS</h2>
<p>numinterval [-dhV] &lt;FILE&gt;</p><pre><code>| numinterval [-dhV] (Input on STDIN from pipeline.)
numinterval [-dhV] (Input on STDIN. Use Ctrl-D to stop.)</code></pre><h2>DESCRIPTION</h2>
<p><b>numinterval</b> will calculate and display the numeric interval between one number and the next on an input stream.</p>
<p>This can be quite useful for showing quantities of increase or decrease of data when the numbers themselves aren't providing you with what you want. For instance, I wrote this program after wanting to see the rate of change in box office ticket sales for movies on imdb.com. ;-)</p> <h2>OPTIONS</h2>
<pre>    -h  Help: You're looking at it.
    -V  Increase verbosity.
    -d  Debug mode.  For developers
    -q  Don't print any warnings.  Quiet mode.
</pre> <h2>SEE ALSO</h2>
<p><b>numaverage</b>(1), <b>numbound</b>(1), <b>numnormalize</b>(1), <b>numgrep</b>(1), <b>numprocess</b>(1), <b>numsum</b>(1), <b>numrandom</b>(1), <b>numrange</b>(1), <b>numround</b>(1)</p> <h2>COPYRIGHT</h2>
<p>numinterval is part of the num-utils package, which is copyrighted by Suso Banderas and released under the GPL license. Please read the COPYING and LICENSE files that came with the num-utils package</p>

<pre>  Developers can read the GOALS file and contact me about providing
submitions or help for the project.
</pre> <h2>MORE INFO</h2>
<p>More info on numinterval can be found at:</p>
<dl> 
<dt><b>http://suso.suso.org/xulu/Num-utils</b></dt> 

</dl>
