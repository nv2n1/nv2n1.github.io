---
title: "numprocess(1)"
name: "numprocess"
section: "1"
letter: "n"
url: "/docs/linux/man/1-numprocess/"
description: "numprocess – This program mutates numbers as it encounters them."
---

<p>numprocess – This program mutates numbers as it encounters them.</p> <h2>SYNOPSIS</h2>
<p>numprocess [-dhV] /&lt;expression&gt;/ [FILE or STDIN]</p><pre><code>| numprocess [-dhV] /&lt;expression&gt;/ (Input on STDIN from pipeline.)
numprocess [-dhV] /&lt;expression&gt;/ (Input on STDIN. Use Ctrl-D to stop.)</code></pre><h2>DESCRIPTION</h2>
<p><b>numprocess</b> will take as one argument, a list of operations to be performed on numbers that it encounters. It will perform those operations on each number and return the result in place of the original number.</p> <h2>USAGE EXAMPLES</h2>
<pre>  Add 1 to all numbers.
   $ numprocess /+1/ file1
  Convert all numbers from miles to kilometers.  Multiply by 8 and divide by 5.
   $ cat file1 | numprocess /*8,%5/
  Convert from celcius to fahreheit degrees.  Multiply by 9, divide by 5 and add 32.
   $ numprocess /*9,%5,+32/ temperatures
  Find the area of each circle from the given radius.
   $ numprocess /^2,*pi/ radii
</pre> <h2>KEYWORDS AND OPERATORS</h2>
<pre>   For operators, the modifying number goes directly after the operator, with
   the exception of functions like sqrt, sin, cos, etc.
   +     Addition
   -     Subtraction
   *     Multiplication
   %     Division
   ^     Power function
   sqrt  Square Root  (*)
   sin   Sine function
   cos   Cosine function
   Constants and keywords that can be used
    pi    3.141592654
    e     2.718281828
  (*) When using the sqrt operation on negative numbers, it will take the
     absolute value of the number, sqrt it and then tack an i on the end
     of the result to signify that the resulting number is imaginary.
</pre> <h2>OPTIONS</h2>
<pre>    -h  Help: You're looking at it.
    -V  Increase verbosity.
    -d  Debug mode.  For developers
</pre> <h2>SEE ALSO</h2>
<p><b>numaverage</b>(1), <b>numbound</b>(1), <b>numinterval</b>(1), <b>numnormalize</b>(1), <b>numgrep</b>(1), <b>numsum</b>(1), <b>numrandom</b>(1), <b>numrange</b>(1), <b>numround</b>(1)</p> <h2>BUGS</h2>
<p>There is currently no way to take the number found in the text stream and use it as the numerator instead of the denominator of a division operation. Workaround: https://bugs.debian.org/553913</p> <h2>COPYRIGHT</h2>
<p>numprocess is part of the num-utils package, which is copyrighted by Suso Banderas and released under the GPL license. Please read the COPYING and LICENSE files that came with the num-utils package</p>

<pre>  Developers can read the GOALS file and contact me about providing
submitions or help for the project.
</pre> <h2>MORE INFO</h2>
<p>More info on numprocess can be found at:</p>
<dl> 
<dt><b>http://suso.suso.org/xulu/Num-utils</b></dt> 

</dl>
