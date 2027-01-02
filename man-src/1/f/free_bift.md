---
title: "free_bift(1)"
name: "free_bift"
section: "1"
letter: "f"
url: "/docs/linux/man/1-free_bift/"
description: "free_bift – manual page for free_bift 2026.2"
---

<p>free_bift – manual page for free_bift 2026.2</p> <h2>DESCRIPTION</h2>
<p>usage: free_bift [OPTIONS] FILES</p>
<p>Calculate the density as function of distance p(r) curve from an I(q) scattering curve</p> <h3>positional arguments:</h3>
<dl> 
<dt>FILE</dt> 
<dd>I(q) files to convert into p(r)</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>switch to verbose mode</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>show program's version number and exit</dd> 
<dt><b>-o</b>, <b>--output</b> OUTPUT</dt> 
<dd>Output filename</dd> 
<dt><b>-u</b>, <b>--unit</b> {nm,??,A}</dt> 
<dd>Unit for q: inverse nm or ??ngstrom?</dd> 
<dt><b>-n</b>, <b>--npt</b> NPT</dt> 
<dd>number of points in p(r) curve</dd> 
<dt><b>-s</b>, <b>--scan</b> SCAN</dt> 
<dd>Initial alpha-scan size to guess the start parameter</dd> 
<dt><b>-m</b>, <b>--mc</b> MC</dt> 
<dd>Number of Monte-Carlo samples in post-refinement</dd> 
<dt><b>-t</b>, <b>--threshold</b> THRESHOLD</dt> 
<dd>Sample at average ?? threshold*sigma in MC</dd>
</dl>
<p>free_bift is a Python implementation of the Bayesian Inverse Fourier Transform This code is the implementation of Steen Hansen J. Appl. Cryst. (2000). 33, 1415-1421 Based on the BIFT from Jesse Hopkins, available at: https://sourceforge.net/p/bioxtasraw/git/ci/master/tree/bioxtasraw/BIFT.py It aims at being a drop in replacement for datgnom of the ATSAS suite.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>free_bift</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>free_bift</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info free_bift</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
