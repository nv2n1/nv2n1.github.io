---
title: "csb-embd(1)"
name: "csb-embd"
section: "1"
letter: "c"
url: "/docs/linux/man/1-csb-embd/"
description: "csb-embd – Sharpening of EM maps by non-negative blind deconvolution"
---

<p>csb-embd – Sharpening of EM maps by non-negative blind deconvolution</p> <h2>DESCRIPTION</h2>
<p>usage: csb-embd [-h] [-s PSF_SIZE] [-o OUTPUT] [-i ITERATIONS]</p>
<dl> 
 
<dd>[-f OUTPUT_FREQUENCY] [-v] mapfile</dd>
</dl>
<p>Sharpening of EM maps by non-negative blind deconvolution. For details see: Hirsch M, Schoelkopf B and Habeck M (2010) A New Algorithm for Improving the Resolution of Cryo-EM Density Maps.</p> <h3>positional arguments:</h3>
<dl> 
<dt>mapfile</dt> 
<dd>Input Cryo EM file in CCP4 MRC format</dd>
</dl> <h3>optional arguments:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-s</b> PSF_SIZE, <b>--psf-size</b> PSF_SIZE</dt> 
<dd>size of the point spread function (default=15)</dd> 
<dt><b>-o</b> OUTPUT, <b>--output</b> OUTPUT</dt> 
<dd>output directory of the sharpened maps (default=.)</dd> 
<dt><b>-i</b> ITERATIONS, <b>--iterations</b> ITERATIONS</dt> 
<dd>number of iterations (default=1000)</dd> 
<dt><b>-f</b> OUTPUT_FREQUENCY, <b>--output-frequency</b> OUTPUT_FREQUENCY</dt> 
<dd>create a map file each f iterations (default=50)</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>verbose mode (default=False)</dd>
</dl> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
