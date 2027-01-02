---
title: "ifeffit(1)"
name: "ifeffit"
section: "1"
letter: "i"
url: "/docs/linux/man/1-ifeffit/"
description: "ifeffit – an interactive program for XAFS analysis"
---

<p>ifeffit – an interactive program for XAFS analysis</p> <h2>SYNOPSIS</h2>
<pre><code>ifeffit [options] files...</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>ifeffit</b> command. This manual page was written for the Debian distribution because the original program does not have a manual page. Instead, it has documentation in the GNU Info format; see below.</p>
<p><b>ifeffit</b> is an interactive program for XAFS analysis. It combines the high-quality analysis algorithms of AUTOBK and FEFFIT with graphical display of XAFS data and general data manipulation.</p>
<p><b>ifeffit</b> <br/> comes as a command-line program, but the underlying functionality is available as a programming library. The IFEFFIT library can be used from C, Fortran, Tcl, Perl, and Python. This allows a variety of user interfaces (both graphical and non-graphical) to be written around IFEFFIT. Currently, two graphical user interfaces: one called G.I.FEFFIT, and one called ATHENA are built on the underlying IFEFFIT library. IFEFFIT and both GUIs are under active development, but are fairly well tested and ready for use.</p>
 <h2>OPTIONS</h2>
<p>These programs follow the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options is included below. For a complete description, see the Info files.</p>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>-x</b></dt> 
<dd>Exit after running script files.</dd> 
<dt><b>-q</b></dt> 
<dd>Run quietly, with no screen output.</dd> 
<dt><b>-n</b></dt> 
<dd>Disable 'Ifeffit&gt;' prompt.</dd> 
<dt><b>-i</b></dt> 
<dd>Show installation directory and exit.</dd> 
<dt><b>-v, --version</b></dt> 
<dd>Show version of program.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>autobk</b>(1),<b>feffit</b>(1),<b>feff6</b>(1),<b>ifeffit</b>(3) <br/> The reference manual and a tutorial in PDF form can be found in:</p>
<p>/usr/share/doc/ifeffit/pdf/ifeffit_tutorial.pdf</p>
<p>/usr/share/doc/ifeffit/pdf/ifeffit_reference.pdf</p> <h2>AUTHOR</h2>
<p>This manual page was written by Carlo Segre &lt;segre@iit.edu&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
