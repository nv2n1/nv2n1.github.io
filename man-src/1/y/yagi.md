---
title: "yagi(1)"
name: "yagi"
section: "1"
letter: "y"
url: "/docs/linux/man/1-yagi/"
description: "yagi – Yagi-Uda project antenna current calculator"
---

<p>yagi – Yagi-Uda project antenna current calculator</p> <h2>SYNOPSIS</h2>
<pre><code>yagi [ - dhps ] filename</code></pre><h2>DESCRIPTION</h2>
<p>The program <i>yagi</i> is one of a number of executable programs that forms part of a set of programs, collectively known as the <i>Yagi-Uda project</i> , which were designed for analysis and optimisation of Yagi-Uda antennas. <i>yagi</i> calculates the currents at the centre of each element at one or more frequencies, as specified in the input file.</p>  <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b></dt> 
<dd>Display element currents. When this option is used, a bar graph with up to 70 stars (*) is used to display the absolute magnitude of the element currents. The element with the greatest element current has 70 *'s, all others have a corresponding smaller number, depending on the their relative current. The element current, normallised to the maximum, is also shown as a 4 digit floating point number.</dd> 
<dt><b>-h</b></dt> 
<dd>Print a help message.</dd> 
<dt><b>-p</b></dt> 
<dd>Print the Z matrix. The Z matrix is the impedance matrix, showing the self impedance of the elements on the diagonal and the mutual impedance off the diagonal.</dd> 
<dt><b>-s</b></dt> 
<dd>Suppress all diagnostic output. By default, the program print the percentage of the job completed.</dd> 
<dt><i> filename</i></dt> 
<dd>is the name of the file containing the antenna description. It is expected to be in a format created by either <i>input</i> or <i>first</i> - two other programs in the <i>Yagi-Uda project.</i> This is an ASCII text file. The antenna currents are written to a file <i>filename.out</i> which is a binary file. It is not intended to be read by humans.  </dd>
</dl> <h2>Limitations</h2>
<p>I'm not aware of any limitations, apart from that filenames, including full path, can't exceed 90 characters.</p> <h2>FILES</h2>
<p>filename.out Binary data file</p> <h2>SEE ALSO</h2>
<p>first(1), input(1), output(1), optimise(1), first(5), input(5), output(5) and optimise(5).</p>
 <h2>PLATFORMS</h2>
<p>Both DOS and Unix versions have been built. The DOS version as distributed requires a 386 PC with a 387 maths coprocessor.</p> <h2>BUGS</h2>
<p>Bugs should be reported to <b>david.kirkby@onetel.net</b>. Bugs tend actually to be fixed if they can be isolated, so it is in your interest to report them in such a way that they can be easily reproduced. If the input file is edited manually and done incorrectly, there can be unpredictable results.</p>
 <h2>AUTHORS</h2>
<p>Dr. David Kirkby G8WRB (david.kirkby@onetel.net), with help with converting to DOS from Dr. Joe Mack NA3T (mack@fcrfv2.ncifcrf.gov).</p>
