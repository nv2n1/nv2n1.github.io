---
title: "first(1)"
name: "first"
section: "1"
letter: "f"
url: "/docs/linux/man/1-first/"
description: "first – Yagi-Uda project quick antenna builder"
---

<p>first – Yagi-Uda project quick antenna builder</p> <h2>SYNOPSIS</h2>
<pre><code>first filename elements f_min f_design f_max f_step diameter</code></pre><h2>DESCRIPTION</h2>
<p>The program <b>first</b> is one of a number of executable programs that forms part of a set of programs, collectively known as the <i>Yagi-Uda project</i> , which were designed for analysis and optimisation of Yagi-Uda antennas. <i>first</i> is used to define an antenna quickly, if you are not interested in analysing a specific design (in which case use <i>input</i> ) but need to get a design that is half-way reasonable so that it may be optimised. It is much faster in use (since its not interactive) than <i>input</i> The design methodology that <i>first</i> is the DL6WU antenna designs, which are valid for 10 or more elements, although <i>first</i> will calculate for any number of elements. DL6WU reccomends a folded dipole, but the designs here are for a simple dipole, since I don't yet know how to calculate the self and mutual impedances of folded dipoles.</p> <h2>LIMITATIONS</h2>
<p>Filenames, including full path, can't exceed 90 characters.</p>
<p>Does not take into account the variation of impedance of a dipole with change in wavelength/diameter of elements.</p> <h2>FILES</h2>
<pre>filename          Yagi description, created by first.
filename.out      Binary data file, created by yagi.
filename.dat      Performance of antenna, created by output.
filename.gai      Gain of antenna, created by output.</pre>
<p>The DOS .EXE files as distributed require a 387 maths coprocessor to be present and will not run without it. A 486, Pentium, and I assume later processors of this series will run it without any extra hardware.</p>
 <h2>PLATFORMS</h2>
<p>Both DOS and and Unix versions have been built. The DOS version as distributed requires a 386 PC with a 387 maths coprocessor. The DOS version is no longer being developed, so the DOS executables included with the distribution are not upto date with the current source code.</p>
 <h2>AUTHORS</h2>
<p>Dr. David Kirkby G8WRB (david.kirkby@onetel.net). with help with the conversion to the DOS/PC environment from Dr. Joe Mack NA3T (mack@fcrfv2.ncifcrf.gov)</p> <h2>SEE ALSO</h2>
<p>input(1), output(1), yagi(1), optimise(1).</p> <h2>BUGS</h2>
<p>Bugs should be reported to: David Kirkby G8WRB (david.kirkby@onetel.net). Bugs tend actually to be fixed if they can be isolated, so it is in your interest to report them in such a way that they can be easily reproduced.</p>
<p>If the input file is edited manually and done incorrectly, there can be unpredictable results.</p>
<p>Options are not checked for sensible numbers. A negative length can be entered!</p>
