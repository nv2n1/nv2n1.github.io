---
title: "astcosmiccal(1)"
name: "astcosmiccal"
section: "1"
letter: "a"
url: "/docs/linux/man/1-astcosmiccal/"
description: "CosmicCalculator – estimate cosmological values"
---

<p>CosmicCalculator – estimate cosmological values</p> <h2>SYNOPSIS</h2>
<pre><code>astcosmiccal [OPTION...]</code></pre><h2>DESCRIPTION</h2>
<p>CosmicCalculator is part of GNU Astronomy Utilities 0.24. CosmicCalculator will do cosmological calculations. If no redshfit is specified, it will only print the main input parameters. If only a redshift is given, it will print a table of all calculations. If any of the single row calculations are requested, only their values will be printed with a single space between each.</p>
<p>For more information, please run any of the following commands. In particular the second contains a very comprehensive explanation of CosmicCalculator's invocation: expected input(s), output(s), and a full description of all the options.</p>
<dl> 
<dt>All options and their values:</dt> 
<dd>$ astcosmiccal <b>-P</b></dd> 
<dt>Inputs/Outputs and options:</dt> 
<dd>$ info astcosmiccal</dd> 
<dt>Full section in manual/book:</dt> 
<dd>$ info CosmicCalculator</dd> 
<dt>Full Gnuastro manual/book:</dt> 
<dd>$ info gnuastro</dd>
</dl>
<p>If you couldn't find your answer in the manual, you can get direct help from experienced Gnuastro users and developers. For more information, please run:</p>
<dl> 
 
<dd>$ info help-gnuastro</dd>
</dl>
<p>CosmicCalculator options:</p>
<dl> 
 
<dd>Input:</dd>
</dl>
<dl> 
<dt><b>-H</b>, <b>--H0</b>=<i>FLT</i></dt> 
<dd>Current expansion rate (Hubble constant).</dd> 
<dt><b>-l</b>, <b>--olambda</b>=<i>FLT</i></dt> 
<dd>Current cosmological cst. dens. per crit. dens.</dd> 
<dt><b>-m</b>, <b>--omatter</b>=<i>FLT</i></dt> 
<dd>Current matter density per critical density.</dd> 
<dt><b>-O</b>, <b>--obsline</b>=<i>STR</i>,FLT</dt> 
<dd>Redshift from line and observed wavelength.</dd> 
<dt><b>-r</b>, <b>--oradiation</b>=<i>FLT</i></dt> 
<dd>Current radiation density per critical density.</dd> 
<dt><b>-y</b>, <b>--velocity</b>=<i>FLT</i></dt> 
<dd>Velocity of interest in km/s.</dd> 
<dt><b>-z</b>, <b>--redshift</b>=<i>FLT</i></dt> 
<dd>Redshift of interest.</dd>
<dd>Basic cosmology calculations</dd></dl>
<dl> 
<dt><b>-a</b>, <b>--absmagconv</b></dt> 
<dd>Conversion to absolute magnitude (no unit).</dd> 
<dt><b>-A</b>, <b>--angulardiamdist</b></dt> 
<dd>Angular diameter distance (Mpc).</dd> 
<dt><b>-b</b>, <b>--lookbacktime</b></dt> 
<dd>Look back time to z (Ga: Giga Annum).</dd> 
<dt><b>-c</b>, <b>--criticaldensity</b></dt> 
<dd>Critical density at z (g/cm^3).</dd> 
<dt><b>-C</b>, <b>--criticaldensitynow</b></dt> 
<dd>Critical density now (g/cm^3).</dd> 
<dt><b>-d</b>, <b>--properdistance</b></dt> 
<dd>Proper distance to z (Mpc).</dd> 
<dt><b>-e</b>, <b>--usedredshift</b></dt> 
<dd>Used redshift in this run.</dd> 
<dt><b>-g</b>, <b>--age</b></dt> 
<dd>Age of universe at z (Ga: Giga Annum).</dd> 
<dt><b>-G</b>, <b>--agenow</b></dt> 
<dd>Age of universe now (Ga: Giga Annum).</dd> 
<dt><b>-L</b>, <b>--luminositydist</b></dt> 
<dd>Luminosity distance to z (Mpc).</dd> 
<dt><b>-s</b>, <b>--arcsectandist</b></dt> 
<dd>Tangential dist. for 1arcsec at z (physical kpc).</dd> 
<dt><b>-u</b>, <b>--distancemodulus</b></dt> 
<dd>Distance modulus at z (no units).</dd> 
<dt><b>-v</b>, <b>--volume</b></dt> 
<dd>Comoving volume (4pi str) to z (Mpc^3).</dd> 
<dt><b>-Y</b>, <b>--usedvelocity</b></dt> 
<dd>Used velocity (in km/s) for this run.</dd>
<dd>Spectral lines</dd></dl>
<dl> 
<dt><b>-i</b>, <b>--lineatz</b>=<i>STR</i>/FLT</dt> 
<dd>Wavelength of line (name or wavelength) at z.</dd> 
<dt><b>--lineunit</b>=<i>STR</i></dt> 
<dd>Unit ('angstrom', 'nm', 'microm' or 'm').</dd> 
<dt><b>--listlines</b></dt> 
<dd>List pre-defined lines at rest frame.</dd> 
<dt><b>--listlinesatz</b></dt> 
<dd>List pre-defined lines at the given redshift.</dd>
<dd>Operating modes:</dd></dl>
<dl> 
<dt>-?, <b>--help</b></dt> 
<dd>give this help list</dd> 
<dt><b>--checkconfig</b></dt> 
<dd>List all config files and variables read.</dd> 
<dt><b>--cite</b></dt> 
<dd>BibTeX citation for this program.</dd> 
<dt><b>--config</b>=<i>STR</i></dt> 
<dd>Read configuration file STR immediately.</dd> 
<dt><b>--config-prefix</b>=<i>STR</i></dt> 
<dd>Custom prefix of option names config files.</dd> 
<dt><b>--lastconfig</b></dt> 
<dd>Do not parse any more configuration files.</dd> 
<dt><b>--minmapsize</b>=<i>INT</i></dt> 
<dd>Min. bytes to avoid RAM automatically.</dd> 
<dt><b>--onlyversion</b>=<i>STR</i></dt> 
<dd>Only run if the program version is STR.</dd> 
<dt><b>-P</b>, <b>--printparams</b></dt> 
<dd>Print parameter values to be used and abort.</dd> 
<dt><b>--quietmmap</b></dt> 
<dd>Don't print mmap'd file's name and size.</dd> 
<dt><b>-S</b>, <b>--setdirconf</b></dt> 
<dd>Set default values for this directory and abort.</dd> 
<dt><b>--usage</b></dt> 
<dd>give a short usage message</dd> 
<dt><b>-U</b>, <b>--setusrconf</b></dt> 
<dd>Set default values for this user and abort.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>print program version</dd>
</dl>
<p>Mandatory or optional arguments to long options are also mandatory or optional for any corresponding short options.</p>
<p>GNU Astronomy Utilities home page: http://www.gnu.org/software/gnuastro/</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to bug-gnuastro@gnu.org.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2015-2025 Free Software Foundation, Inc. License GPLv3+: GNU General public license version 3 or later. <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
<p>Written/developed by Mohammad Akhlaghi</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>CosmicCalculator</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>CosmicCalculator</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info CosmicCalculator</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
