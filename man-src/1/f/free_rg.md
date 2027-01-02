---
title: "free_rg(1)"
name: "free_rg"
section: "1"
letter: "f"
url: "/docs/linux/man/1-free_rg/"
description: "free_rg – manual page for free_rg 2026.2"
---

<p>free_rg – manual page for free_rg 2026.2</p> <h2>DESCRIPTION</h2>
<p>usage: free_rg [OPTIONS] FILES</p>
<p>Calculate the radius of gyration using Guinier law for a set of scattering curves</p> <h3>positional arguments:</h3>
<dl> 
<dt>FILE</dt> 
<dd>dat files of the scattering curves</dd>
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
<dt><b>-f</b>, <b>--format</b> FORMAT</dt> 
<dd>Output format: native, csv, ssf</dd> 
<dt><b>-u</b>, <b>--unit</b> {nm,??,A}</dt> 
<dd>Unit for q: inverse nm or ??ngstrom?</dd>
</dl>
<p>free_rg is an open-source implementation of the autorg algorithm originately part of the ATSAS suite. As this is reverse engineered, some constants and results may differ</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>free_rg</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>free_rg</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info free_rg</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
