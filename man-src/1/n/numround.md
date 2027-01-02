---
title: "numround(1)"
name: "numround"
section: "1"
letter: "n"
url: "/docs/linux/man/1-numround/"
description: "numround – A program that rounds off numbers it encounters."
---

<p>numround – A program that rounds off numbers it encounters.</p> <h2>SYNOPSIS</h2>
<p>numround [-cdfhV] &lt;FILE&gt;</p><pre><code>| numround [-cdfhV] (Input on STDIN from pipeline.)
numround [-cdfhV] (Input on STDIN. Use Ctrl-D to stop.)</code></pre><h2>DESCRIPTION</h2>
<p><b>numround</b> will simply round decimal numbers to the nearest integer or to a factor of any number using the -n option. You can also force it to round up (ceiling) or round down(floor) using the -c and -f options.</p> <h2>OPTIONS</h2>
<pre>    -c      Force the number to be rounded up. Ceiling.
    -f      Force the number to be rounded down. Floor.
    -n &lt;n&gt;  Round numbers to the nearest factor of &lt;n&gt;.
    -h      Print out some helpful information about numround.
    -V      Increase verbosity.  This will print out numbers as it finds them.
    -d      Debug mode.  For developers only.
</pre> <h2>BUGS</h2>
<p><b>numround</b> currently only rounds the first number on each line. Eventually this will be changed as all the numeric utilities are developed.</p>
<p><b>numround</b> will drop off the decimal places in decimal numbers. This may cause some calculations to be in error, depending on how you are using the data.</p> <h2>SEE ALSO</h2>
<p><b>numaverage</b>(1), <b>numbound</b>(1), <b>numinterval</b>(1), <b>numnormalize</b>(1), <b>numgrep</b>(1), <b>numprocess</b>(1), <b>numsum</b>(1), <b>numrandom</b>(1), <b>numrange</b>(1)</p> <h2>COPYRIGHT</h2>
<p>numround is part of the num-utils package, which is copyrighted by Suso Banderas and released under the GPL license. Please read the COPYING and LICENSE files that came with the num-utils package</p>

<pre>  Developers can read the GOALS file and contact me about providing
submitions or help for the project.
</pre> <h2>MORE INFO</h2>
<p>More info on numround can be found at:</p>
<dl> 
<dt><b>http://suso.suso.org/xulu/Num-utils</b></dt> 

</dl>
