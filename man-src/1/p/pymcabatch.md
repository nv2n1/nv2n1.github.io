---
title: "pymcabatch(1)"
name: "pymcabatch"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pymcabatch/"
description: "pymcabatch – Batch fitting of X-ray Fluorescence Spectra"
---

<p>pymcabatch – Batch fitting of X-ray Fluorescence Spectra</p>
 <h2>SYNOPSIS</h2>
<pre><code>pymcabatch [OPTIONS] [FILES]</code></pre><h2>DESCRIPTION</h2>
<p>Loops over a series of input files to which the same fitting parameters can be applied. The setup of the fit configuration is usually made via the main PyMca application.</p>
<p>The program stores the fitted parameters inside the IMAGES directory created in the user specfified output directory. The pymcapostbatch tool can perform further analysis via correlation tools.</p>
<p>The user can also request an HTML report. This is much slower but can be convenient to browse the results with a Web browser.</p>
<p>This tool is also accessible via the Tools menu of the main PyMca window application.</p>
 <h2>EXAMPLES</h2>
<p><b>pymcabatch</b> <br/> Open a dialog to select input files, fit configuration, output <br/> directory and output parameters.</p>
<p><b>pymcabatch --cfg=fitconfig.cfg --outdir=/tmp/ *.mca</b> <br/> Fit all the .mca files in current directory using the specified <br/> confifuration file fitconfig.cfg and stores the output in /tmp</p>
<p><b>pymcabatch --cfg=fitconfig.cfg --outdir=/tmp/ --listfile=inputfiles</b> <br/> Same as above but taken the files from the inputfiles file. This file <br/> is just a text file with one file path in each line.</p>
<p><b>pymcabatch --cfg=fitconfig.cfg --outdir=/tmp/ --concentrations=1 --listfile=inputfiles</b> <br/> Same as above but calculating the concentrations.</p>
 <h2>CAVEATS</h2>
<p>This tool, when used in command line mode, could run fully Qt independent because in that case it uses Qt just for showing the progress bar.</p>
 <h2>SEE ALSO</h2>
<p>pymca, pymcapostbatch</p>
