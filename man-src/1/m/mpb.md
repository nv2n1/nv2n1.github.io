---
title: "mpb(1)"
name: "mpb"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mpb/"
description: "mpb – compute eigenmodes of periodic dielectric structures"
---

<p>mpb – compute eigenmodes of periodic dielectric structures</p> <h2>SYNOPSIS</h2>
<pre><code>mpb [OPTION]... [DEFINITION]... [CTLFILE]...</code></pre><h2>DESCRIPTION</h2>
<p>MIT Photonic Bands (MPB) is a free program to compute the band structures (dispersion relations) and electromagnetic modes of periodic dielectric structures, and is applicable both to photonic crystals (photonic band-gap materials) and a wide range of other optical problems. Its features include: fully-vectorial, 3D computations; a flexible user-interface based upon the GNU Guile scripting language; output in HDF format; and iterative, targeted eigensolver methods to address very large problems by solving for only a few states near a specified frequency.</p>
<p>More information on MPB, including a detailed manual, can be found online at the MPB home page: <i>http://ab-initio.mit.edu/mpb/</i></p>
<p>A typical invocation of MPB looks like:</p>
<p> mpb foo.ctl &gt;&amp; foo.out</p>
<p>This causes MPB to process the control file foo.ctl and redirect its output to foo.out. (One typically redirects output to a file, as the output is verbose and contains a number of comma-delimited datasets that one can extract by grepping.)</p>
<p>You can also use MPB in an interactive mode, in which you can type in MPB commands (in Scheme/Guile) and immediately see their results. Interactive mode is entered when you invoke <i>mpb</i> with no control files, or if your control files don't contain any <i>run</i> statements (which disable interactive mode), or if the last control file ends by setting <i>(set! interactive? true)</i> in which case interactive mode is entered after the control files execute.</p>
<p>Another useful feature is that you can alter parameters in your control files from the command line, by including definitions of the form <i>variable</i>=<i>value</i> as arguments to <i>mpb</i> (before the control files). This overrides the values of variables defined with <i>define-param</i> in the control file (including all of the predefined MPB input variables).</p>
<p>Multiple control files and definitions are executed in sequence, in the order they are specified on the command line.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display help on the command-line options and usage.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print the version number and copyright info for mpb.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Verbose output.</dd>
</dl> <h2>BUGS</h2>
<p>Send bug reports to S. G. Johnson, stevenj@alum.mit.edu.</p> <h2>AUTHORS</h2>
<p>Written by Steven G. Johnson. Copyright (c) 1999-2012 by the Massachusetts Institute of Technology.</p> <h2>SEE ALSO</h2>
<p>mpb-split(1), mpb-data(1)</p>
