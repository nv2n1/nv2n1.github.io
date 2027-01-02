---
title: "numrandom(1)"
name: "numrandom"
section: "1"
letter: "n"
url: "/docs/linux/man/1-numrandom/"
description: "numrandom – Print out a random number."
---

<p>numrandom – Print out a random number.</p> <h2>SYNOPSIS</h2>
<pre><code>numrandom [-dhV] /[expression]/</code></pre><h2>DESCRIPTION</h2>
<p><b>numrandom</b> will print out a random number determined by the expression that you give. The syntax and program is nearly identical to the <b>numrange</b> program, except that <b>numrandom</b> picks a number at random from the range expression. If no expression is specified, <b>numrandom</b> will print out a random integer between 1 and 100. Ranges are inclusive.</p> <h2>OPTIONS</h2>
<pre>    -h  Help: You're looking at it.
    -V  Increase verbosity.
    -d  Debug mode.  For developers
</pre> <h2>EXAMPLES</h2>
<pre>   Random number from 1 to 10.
    $ numrandom /1..10/
    7
   From 1 to 10 or from 15 to 20.
    $ numrandom /1..10,15..20/
    16
   An even number from 0 to 10
    $ numrandom /0..10i2/
    4
   An odd number. Notice the starting number in the range.
    $ numrandom /1..10i2/
    9
   A factor of 3 between 99 and 120.
    $ numrandom /99..120i3/
    111
   A decimal number.
    $ numrandom /1.1..2.5i0.1/
    1.8
   A negative random number.
    $ numrandom /0.0..-2.0i0.3/
    -0.8
</pre> <h2>BUGS</h2>
<p><b>numrandom</b> is slow when dealing with large ranges to randomly find a number from. This is because it creates a list of all potential numbers before picking one. So it can be memory intensive for large ranges.</p> <h2>SEE ALSO</h2>
<p><b>numaverage</b>(1), <b>numbound</b>(1), <b>numinterval</b>(1), <b>numnormalize</b>(1), <b>numgrep</b>(1), <b>numprocess</b>(1), <b>numsum</b>(1), <b>numrange</b>(1), <b>numround</b>(1)</p> <h2>COPYRIGHT</h2>
<p>numrandom is part of the num-utils package, which is copyrighted by Suso Banderas and released under the GPL license. Please read the COPYING and LICENSE files that came with the num-utils package</p>

<pre>  Developers can read the GOALS file and contact me about providing
submitions or help for the project.
</pre> <h2>MORE INFO</h2>
<p>More info on numrandom can be found at:</p>
<dl> 
<dt><b>http://suso.suso.org/xulu/Num-utils</b></dt> 

</dl>
