---
title: "numsum(1)"
name: "numsum"
section: "1"
letter: "n"
url: "/docs/linux/man/1-numsum/"
description: "numsum – numsum program file"
---

<p>numsum – numsum program file</p> <h2>SYNOPSIS</h2>
<p>numsum [-iIcdhrsvxy] &lt;FILE&gt;</p><pre><code>| numsum [-iIcdhrsvxy] (Input on STDIN from pipeline.)
numsum [-iIcdhrsvxy] (Input on STDIN. Use Ctrl-D to stop.)</code></pre><h2>DESCRIPTION</h2>
<p><b>numsum</b> will take all the numbers on stdin and return the sum of those numbers. Currently it only processes the first number on each line (unless when using the -x option). Besides positive numbers, it also handles negative numbers and numbers with decimals.</p> <h2>OPTIONS</h2>
<pre>    -i  Only return the integer portion of the final sum.
    -I  Only return the decimal portion of the final sum.
    -c  Print out the sum of each column.
    -r  Print out the sum of each row.
    -x &lt;n&gt;  Specify a comma separated list of columns to print.
    -y &lt;n&gt;  Specify a comma separated list of rows to print.
    -s &lt;string&gt; Specify a string to use as a separator for columns.
                This defaults to be consecutive whitespace (\s+).
    -h  Help: You're looking at it.
    -V  Increase verbosity.
    -d  Debug mode.  For developers
    -q  Quiet mode, don't print any warnings.
</pre> <h2>EXAMPLES</h2>
<p>Simply add up the numbers in a file. <br/> $ numsum numbers.txt <br/> 4315</p>
<p>Enter your own numbers on STDIN. The last number is the answer. <br/> $ numsum <br/> 4 <br/> 21 <br/> 98 <br/> 100 <br/> 223</p>
<p>Use it in a command pipeline. <br/> $ ls -1s | grep .mp3 | numsum -c -x 5 <br/> 72288</p>
<p>Add up the total byte count in a http log file. <br/> $ cat access_log | awk {'print $10'} numsum</p>

<pre>    or 
    numsum -c -x 10 access_log
</pre>
<p>Add up the columns of numbers of a file.</p>

<pre>    $ cat columns
    1 6 11 16 21
    2 7 12 17 22
    3 8 13 18 23
    4 9 14 19 24
    5 10 15 20 25
    $ numsum -c columns
    15 40 65 90 115
</pre>
<p>Add up the 1st, 2nd and 5th columns only.</p>

<pre>    $ numsum -c -x 1,2,5 columns
    15 40 115
</pre>
<p>Add up the rows of numbers of a file.</p>

<pre>     $ numsum -r columns
     55
     60
     65
     70
     75
</pre>
<p>Add up the 2nd and 4th rows.</p>

<pre>     $ numsum -r -y 2,4 columns
     60
     70
</pre> <h2>SEE ALSO</h2>
<p><b>numaverage</b>(1), <b>numbound</b>(1), <b>numinterval</b>(1), <b>numnormalize</b>(1), <b>numgrep</b>(1), <b>numprocess</b>(1), <b>numrandom</b>(1), <b>numrange</b>(1), <b>numround</b>(1)</p> <h2>COPYRIGHT</h2>
<p>numsum is part of the num-utils package, which is copyrighted by Suso Banderas and released under the GPL license. Please read the COPYING and LICENSE files that came with the num-utils package</p>

<pre>  Developers can read the GOALS file and contact me about providing
submitions or help for the project.
</pre> <h2>MORE INFO</h2>
<p>More info on numsum can be found at:</p>
<dl> 
<dt><b>http://suso.suso.org/xulu/Num-utils</b></dt> 

</dl>
