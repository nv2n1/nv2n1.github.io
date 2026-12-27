---
title: "gnuplot-nox(1)"
name: "gnuplot-nox"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gnuplot-nox/"
description: "gnuplot – an interactive plotting program"
---

<p>gnuplot – an interactive plotting program</p> <h2>SYNOPSIS</h2>
<pre><code>gnuplot [X11 options] [options] [file ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>Gnuplot</b> is a command-driven interactive plotting program.</p>
<p>If file names are given on the command line, gnuplot loads and executes each file in the order specified, and exits after the last file is processed. If no files are given, <b>gnuplot</b> prompts for interactive commands.</p>
<p>Here are some of its features:</p>
<p>Plots any number of functions, built up of C operators, C math library functions, and some things C doesn't have like **, sgn(), etc.</p>
<p>User-defined constants and functions.</p>
<p>All computations performed in the complex domain. Just the real part is plotted by default, but functions like imag() and abs() and arg() are available to override this.</p>
<p>Many presentation styles for plotting user data from files, including surface-fitting, error bars, boxplots, histograms, heat maps, and simple manipulation of image data. There is an on-line demo collection at <br/> <i>http://gnuplot.info/demo</i></p>
<p>Nonlinear least-squares fitting.</p>
<p>2D and 3D plots with mouse-controlled zooming, rotation, and hypertext.</p>
<p>Shell escapes and command line substitution.</p>
<p>Load and save capability.</p>
<p>Support for a huge variety of output devices and file formats.</p> <h2>OPTIONS</h2>
<p><b>-p, --persist</b> lets plot windows survive after main gnuplot program exits.</p>
<p><b>-c scriptname ARG1 ARG2 ..., load script using gnuplot's &quot;call&quot; mechanism and pass it the remainder of the command line as arguments</b></p>
<p><b>-d, --default-settings</b> do not read from gnuplotrc, ~/.gnuplot, and $XDG_CONFIG_HOME/gnuplot/gnuplotrc on entry.</p>
<p><b>-e &quot;command list&quot;</b> executes the requested commands before loading the next input file.</p>
<p><b>-s, --slow</b> wait for slow font initialization rather than continuing with an error.</p>
<p><b>-h, --help</b> print summary of usage</p>
<p><b>-V, --version</b> show current version</p> <h2>X11 OPTIONS</h2>
<p>For terminal type x11, <i>gnuplot</i> accepts the standard X Toolkit options and resources such as geometry, font, and background. See the X(1) man page for a description of common options. For additional X options specific to gnuplot, type <i>help x11</i> on the gnuplot command line. These options have no effect on other terminal types.</p> <h2>ENVIRONMENT</h2>
<p>A number of shell environment variables are understood by gnuplot. None of these are required.</p>
<dl> 
<dt><b>GNUTERM</b></dt> 
<dd>The name of the terminal type to be used by default. This can be overridden by the gnuplotrc, .gnuplot, or $XDG_CONFIG_HOME/gnuplot/gnuplotrc start-up files and, of course, by later explicit &quot;set terminal&quot; commands.</dd> 
<dt><b>GNUHELP</b></dt> 
<dd>The pathname of the HELP file (gnuplot.gih).</dd> 
<dt><b>HOME</b></dt> 
<dd>The name of a directory to search for a .gnuplot file.</dd> 
<dt><b>PAGER</b></dt> 
<dd>An output filter for help messages.</dd> 
<dt><b>SHELL</b></dt> 
<dd>The program used for the &quot;shell&quot; command.</dd> 
<dt><b>FIT_SCRIPT</b></dt> 
<dd>Specifies a gnuplot command to be executed when a fit is interrupted---see &quot;help fit&quot;.</dd> 
<dt><b>FIT_LOG</b></dt> 
<dd>The name of the logfile maintained by fit.</dd> 
<dt><b>GNUPLOT_LIB</b></dt> 
<dd>Additional search directories for data and command files. The variable may contain a single directory name, or a list of directories separated by ':'. The contents of GNUPLOT_LIB are appended to the &quot;loadpath&quot; variable, but not saved with the &quot;save&quot; and &quot;save set&quot; commands.</dd> 
<dt><b>GDFONTPATH</b></dt> 
<dd>Several gnuplot terminal drivers access TrueType fonts via the gd library. This variable gives the font search path for these drivers.</dd> 
<dt><b>GNUPLOT_DEFAULT_GDFONT</b></dt> 
<dd>The default font for the terminal drivers that access TrueType fonts via the gd library.</dd> 
<dt><b>GNUPLOT_FONTPATH</b></dt> 
<dd>The font search path used by the postscript terminal. The format is the same as for GNUPLOT_LIB. The contents of GNUPLOT_FONTPATH are appended to the &quot;fontpath&quot; variable, but not saved with the &quot;save&quot; and &quot;save set&quot; commands.</dd> 
<dt><b>GNUPLOT_PS_DIR</b></dt> 
<dd>Used by the postscript driver to locate external prologue files. Depending on the build process, gnuplot contains either a builtin copy of those files or simply a default hardcoded path. Use this variable to test the postscript terminal with custom prologue files. See &quot;help postscript prologue&quot;.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>gnuplotrc</i></dt> 
<dd>When gnuplot is run, it first looks for a system-wide initialization file named gnuplotrc. The standard location of this file expected by the program is reported by the &quot;show loadpath&quot; command.</dd> 
<dt><i>.gnuplot</i></dt> 
<dd>After loading the system-wide initialization file, if any, Gnuplot looks for a private initialization file in the HOME directory. It may contain any legal gnuplot commands, but typically they are limited to setting the preferred terminal and line types and defining frequently-used functions or variables.</dd> 
<dt><i>$XDG_CONFIG_HOME/gnuplot/gnuplotrc</i></dt> 
<dd>After loading the other initialization files, Gnuplot will check if there is a file named gnuplotrc in the gnuplot subdirectory in $XDG_CONFIG_HOME (default ~/.config). The same restrictions as for .gnuplot apply.</dd> 
<dt><i>fit.log</i></dt> 
<dd>The default name of the logfile output by the &quot;fit&quot; command.</dd>
</dl> <h2>AUTHORS</h2>
<p>Original authors: Thomas Williams and Colin Kelley. Starting with gnuplot version 3.8, the project source is cooperatively maintained on SourceForge by a large number of contributors.</p> <h2>BUGS</h2>
<p>Please report bugs using the project bug tracker on SourceForge.</p> <h2>SEE ALSO</h2>
<p>See the printed manual or the on-line help for details on specific commands. Project web site at http://gnuplot.info</p>
