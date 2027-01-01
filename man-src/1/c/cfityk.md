---
title: "cfityk(1)"
name: "cfityk"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cfityk/"
description: "fityk – non-linear curve fitting and data analysis"
---

<p>fityk – non-linear curve fitting and data analysis</p> <h2>SYNOPSIS</h2>
<pre><code>fityk [OPTION]... [FILE]...
cfityk [OPTION]... [FILE]...</code></pre><h2>DESCRIPTION</h2>
<p>This manpage documents briefly the <b>fityk</b> and <b>cfityk</b> programs for nonlinear fitting of analytical functions (especially peak-shaped) to data (usually experimental data). In other words, for nonlinear peak separation and analysis. <br/> It was developed for analyzing diffraction patterns, but can be also used in other fields, since concepts and operations specific for crystallography are separated from the rest of the program. <br/> Fityk offers various nonlinear fitting methods, subtracting background, calibrating data, easy placement of peaks and changing peak parameters, automation of common tasks with scripts, and much more. The main advantage of the program is a flexibility - parameters of peaks can be arbitrarily binded with each other, eg. width of peak can be an independent variable, can be the same as width of other peak or can be given by complicated - common for all peaks - formula. <br/> The program comes in two versions: <b>fityk</b> , the GUI version and <b>cfityk</b> , the command line version. <br/> A user manual for <b>fityk</b> and <b>cfityk</b> can be found in /usr/share/doc/fityk/html/fityk-manual.html.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-h, --help</dt> 
<dd>Print the usage and exit.</dd> 
<dt>-V, --version</dt> 
<dd>Print the version number and exit.</dd>
</dl>
<p>Use --help to see the full list of options.</p> <h2>AUTHOR</h2>
<p>This manual page was written by Carlo Segre &lt;segre@iit.edu&gt; and updated by Marcin Wojdyr.</p>
