---
title: "athena-jot(1)"
name: "athena-jot"
section: "1"
letter: "a"
url: "/docs/linux/man/1-athena-jot/"
description: "jot – print sequential or random data"
---

<p>jot – print sequential or random data</p> <h2>SYNOPSIS</h2>
<pre><code>jot [ options ] [ reps [ begin [ end [ s ] ] ] ]</code></pre><h2>DESCRIPTION</h2>
<p><i>Jot</i> is used to print out increasing, decreasing, random, or redundant data, usually numbers, one per line. The <i>options</i> are understood as follows.</p>
<dl> 
<dt><b>-r</b></dt> 
<dd>Generate random data instead of sequential data, the default.</dd> 
<dt><b>-b</b> word</dt> 
<dd>Just print <i>word</i> repetitively.</dd> 
<dt><b>-w</b> word</dt> 
<dd>Print <i>word</i> with the generated data appended to it. Octal, hexadecimal, exponential, ASCII, zero padded, and right-adjusted representations are possible by using the appropriate <i><a href="/docs/linux/man/3-printf/">printf</a></i>(3) conversion specification inside <i>word</i>, in which case the data are inserted rather than appended.</dd> 
<dt><b>-c</b></dt> 
<dd>This is an abbreviation for <b>-w %c</b>.</dd> 
<dt><b>-s</b> string</dt> 
<dd>Print data separated by <i>string</i>. Normally, newlines separate data.</dd> 
<dt><b>-n</b></dt> 
<dd>Do not print the final newline normally appended to the output.</dd> 
<dt><b>-p</b> precision</dt> 
<dd>Print only as many digits or characters of the data as indicated by the integer <i>precision</i>. In the absence of <b>-p</b>, the precision is the greater of the precisions of <i>begin</i> and <i>end</i>. The <b>-p</b> option is overridden by whatever appears in a <i><a href="/docs/linux/man/3-printf/">printf</a></i>(3) conversion following <b>-w</b>.</dd>
</dl>
<p>The last four arguments indicate, respectively, the number of data, the lower bound, the upper bound, and the step size or, for random data, the seed. While at least one of them must appear, any of the other three may be omitted, and will be considered as such if given as <b>-</b>. Any three of these arguments determines the fourth. If four are specified and the given and computed values of <i>reps</i> conflict, the lower value is used. If fewer than three are specified, defaults are assigned left to right, except for <i>s</i>, which assumes its default unless both <i>begin</i> and <i>end</i> are given.</p>
<p>Defaults for the four arguments are, respectively, 100, 1, 100, and 1, except that when random data are requested, <i>s</i> defaults to a seed depending upon the time of day. <i>Reps</i> is expected to be an unsigned integer, and if given as zero is taken to be infinite. <i>Begin</i> and <i>end</i> may be given as real numbers or as characters representing the corresponding value in ASCII. The last argument must be a real number.</p>
<p>Random numbers are obtained through <i><a href="/docs/linux/man/3-random/">random</a></i>(3). The name <i>jot</i> derives in part from <i>iota</i>, a function in APL.</p> <h2>EXAMPLES</h2>
<p>The command</p>
<dl> 
 
<dd><b>jot 21 -1 1.00</b></dd>
</dl>
<p>prints 21 evenly spaced numbers increasing from -1 to 1. The ASCII character set is generated with</p>
<dl> 
 
<dd><b>jot -c 128 0</b></dd>
</dl>
<p>and the strings xaa through xaz with</p>
<dl> 
 
<dd><b>jot -w xa%c 26 a</b></dd>
</dl>
<p>while 20 random 8-letter strings are produced with</p>
<dl> 
 
<dd><b>jot -r -c 160 a z | rs -g 0 8</b></dd>
</dl>
<p>Infinitely many <i>yes</i>'s may be obtained through</p>
<dl> 
 
<dd><b>jot -b yes 0</b></dd>
</dl>
<p>and thirty <i><a href="/docs/linux/man/1-ed/">ed</a></i>(1) substitution commands applying to lines 2, 7, 12, etc. is the result of</p>
<dl> 
 
<dd><b>jot -w %ds/old/new/ 30 2 - 5</b></dd>
</dl>
<p>The stuttering sequence 9, 9, 8, 8, 7, etc. can be produced by suitable choice of precision and step size, as in</p>
<dl> 
 
<dd><b>jot 0 9 - -.5</b></dd>
</dl>
<p>and a file containing exactly 1024 bytes is created with</p>
<dl> 
 
<dd><b>jot -b x 512 &gt; block</b></dd>
</dl>
<p>Finally, to set tabs four spaces apart starting from column 10 and ending in column 132, use</p>
<dl> 
 
<dd><b>expand -`jot -s, - 10 132 4`</b></dd>
</dl>
<p>and to print all lines 80 characters or longer,</p>
<dl> 
 
<dd><b>grep `jot -s &quot;&quot; -b . 80`</b></dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-ed/">ed</a>(1), <a href="/docs/linux/man/1-expand/">expand</a>(1), rs(1), <a href="/docs/linux/man/1-yes/">yes</a>(1), <a href="/docs/linux/man/3-printf/">printf</a>(3), <a href="/docs/linux/man/3-random/">random</a>(3), <a href="/docs/linux/man/1-expand/">expand</a>(1)</p>
