---
title: "calc-histogram(1)"
name: "calc-histogram"
section: "1"
letter: "c"
url: "/docs/linux/man/1-calc-histogram/"
description: "calc-stats – a series of wrappers for performing basic statistic calculations on files or standard input containing numbers, using awk"
---

<p><b>calc-stats</b> - a series of wrappers for performing basic statistic calculations on files or standard input containing numbers, using awk</p>
 <h2>SYNOPSIS</h2>
<p>calc-min [FILE]</p><p>calc-max [FILE]</p><p>calc-mean [FILE]</p><p>calc-avg [FILE]</p><p>calc-median [FILE]</p><p>calc-mode [FILE]</p><p>calc-stdev [FILE]</p><p>calc-histogram [FILE]</p><p>calc-sum [FILE]</p><h2>OPTIONS</h2>
<p>While none of these have options, the input may be specified either as a FILE argument, or as standard input.</p>
 <h2>DESCRIPTION</h2>
<p>This suite of simple tools will perform efficient statistics calculations on either a file or standard input containing numbers (integers or floats), one per line.</p>
<p> <br/> * calc-min will print the largest numeric value from input</p>
<p> <br/> * calc-max will print the smallest numeric value from input</p>
<p> <br/> * calc-mean (and avg) will print the arithmetic mean (average) value from input</p>
<p> <br/> * calc-mode will print the most frequently occurring value from input</p>
<p> <br/> * calc-median will print the middle value of the sorted input</p>
<p> <br/> * calc-stdev will print the standard deviation of all values in the input</p>
<p> <br/> * calc-histogram will print a reverse sorted, weighted distribution of input values</p>
<p> <br/> * calc-sum will calculate the sum of all input values</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-awk/">awk</a></b>(1), <b><a href="/docs/linux/man/1-sort/">sort</a></b>(1), <b><a href="/docs/linux/man/1-uniq/">uniq</a></b>(1)</p>
 <h2>AUTHOR</h2>
<p>This manpage and the utility were written by Dustin Kirkland &lt;dustin.kirkland@gmail.com&gt; for Ubuntu systems (but may be used by others). Permission is granted to copy, distribute and/or modify this document and the utility under the terms of the Apache2 License.</p>
<p>The complete text of the Apache2 License can be found in <i>/usr/share/common-licenses/Apache-2.0</i> on Debian/Ubuntu systems.</p>
