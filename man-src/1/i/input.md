---
title: "input(1)"
name: "input"
section: "1"
letter: "i"
url: "/docs/linux/man/1-input/"
description: "input – Yagi-Uda project antenna defining program"
---

<p>input – Yagi-Uda project antenna defining program</p> <h2>SYNOPSIS</h2>
<pre><code>input [ - h ]</code></pre><h2>DESCRIPTION</h2>
<p>The program <i>input</i> is one of a number of executable programs that forms part of a set of programs, collectively known as the <i>Yagi-Uda project</i> , which were designed for analysis and optimisation of Yagi-Uda antennas. <i>input</i> is an interactive program, that asks the user for information about a Yagi design, such as position of elements, spacing between elements, frequency span of interest and a filename to save the data to. <i>input</i> then writes this information into an ASCII file, which can be read by <i>yagi</i> or <i>optimise</i> The file is ASCII and it's format is easily understood by inspection (there are comments printed in it), so it can if necessary be edited manually.</p>
<p>After running <i>input</i> and specifying a filename (for example 144e10) you should then type <i>yagi 144e10</i> and then <i>output 144e10</i> and optionally <i>optimise 144e10</i></p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Print a help message.</dd>
</dl> <h2>FILES</h2>
<pre>filename         ASCII data file in which design is put.</pre> <h2>PLATFORMS</h2>
<p>Both DOS and Unix versions have been built. The DOS version as distributed requires a 386 PC with a 387 maths coprocessor.</p>
 <h2>AUTHORS</h2>
<p>Dr. David Kirkby G8WRB (david.kirkby@onetel.net). with help with in converting to DOS/PC from Dr. Joe Mack NA3T (mack@fcrfv2.ncifcrf.gov)</p> <h2>SEE ALSO</h2>
<p>first(1), yagi(), output(1), optimise(1), input (5), first(5), yagi(5), output(5) and optimise(5).</p>

<pre>Bugs should be reported to
<b>david.kirkby@onetel.net.</b></pre><p>Bugs tend actually to be fixed if they can be isolated, so it is in your interest to report them in such a way that they can be easily reproduced.</p><p>If a mistake is made during inputting of data (such as entering an incorrect length), it is not possible to go back and correct this. You should make a note of the error, and edit the ASCII text file with a text editor (vi, DOS edit etc).</p>
