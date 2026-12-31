---

title: "foomatic-configure(1)"
name: "foomatic-configure"
section: "1"
letter: "f"
url: "/docs/linux/man/1-foomatic-configure/"
description: "foomatic-configure – the main configuration program of the foomatic printing system."
---

<p>foomatic-configure – the main configuration program of the foomatic printing system.</p> <h2>SYNOPSIS</h2>
<p>foomatic-configure [OPTION]...</p><p>foomatic-configure -n queuename [ -N description ] [ -L location ] [ -c connect ] [ -d driver ] [ -p printer ] [ --ppd ppdfile ] [ -s spooler ] [ -C [ sourcespooler ] sourcequeue ] [ -o option1=value1 -o option2 ... ] [ -q ] foomatic-configure -D -n queuename [ -s spooler ] [ -q ]</p><p>foomatic-configure -R -n queuename [ -s spooler ] [ -q ]</p><p>foomatic-configure -Q [ -s spooler ] [ -n queuename ] [ -r ]</p><p>foomatic-configure -P [ -s spooler ] [ -n queuename ] [ -d driver ] [ -p printer ] [ --ppd ppdfile ] [ index ]</p><p>foomatic-configure -X -p printer | -d driver | -p printer -d driver</p><p>foomatic-configure -O</p><p>foomatic-configure -h</p><p>foomatic-configure --help</p><h2>DESCRIPTION</h2>
<p><b>foomatic-configure</b> is a program to set up and configure print queues for every known spooler (CUPS, LPRng, LPD, GNUlpr, PPR, PDQ. CPS, no spooler) and every valid printer/driver combo in the Foomatic database or every PPD file coming with PostScript printers. As RIP filter (Raster Image Processor, translation from PostScript to the native language of the printer) always <b><a href="/docs/linux/man/1-foomatic-rip/">foomatic-rip</a>(1)</b> will be used, except for PPD files of PostScript printers under CUPS or PPR, they will be used without RIP filter.</p>
<p>It also comprises half of a programmatic API for user tools: you can learn and control everything about the static properties of print queues here. With the sister program <b><a href="/docs/linux/man/1-foomatic-printjob/">foomatic-printjob</a>(1)</b>, you can do everything related to the print queue's dynamic state: submit jobs, and query, cancel, reorder, and redirect them.</p>
 <h3>Options</h3>
<dl> 
<dt><b>-n</b><i> queuename</i></dt> 
<dd>Configure this print queue</dd> 
<dt><b>-N</b><i> Name/Description</i></dt> 
<dd>Use this proper human-readable name/description</dd> 
<dt><b>-L</b><i> Location</i></dt> 
<dd>Short phrase describing this printer's location</dd> 
<dt><b>-c</b><i> connection</i></dt> 
<dd>Printer is connected thusly (ex file:/dev/lp0)</dd> 
<dt><b>-d</b><i> driver</i></dt> 
<dd>Foomatic database name for desired printer driver</dd> 
<dt><b>-p</b><i> printer</i></dt> 
<dd>Foomatic id for printer</dd> 
<dt><b>--ppd</b><i> ppdfile</i></dt> 
<dd>PPD file, for example the one supplied by the manufacturer of a PostScript printer</dd> 
<dt><b>-s</b><i> spooler</i></dt> 
<dd>Explicit spooler type (cups, lpd, lprng, pdq, ppr, direct)</dd> 
<dt><b>-o</b><i> option=value</i></dt> 
<dd>Set the default of option to value</dd> 
<dt><b>-o</b><i> option</i></dt> 
<dd>Turn on option by default</dd> 
<dt><b>-D</b></dt> 
<dd>Set this queue as the default queue (just give <b>-n</b> <i>queuename</i>)</dd> 
<dt><b>-R</b></dt> 
<dd>Remove this whole queue entirely (just give <b>-n</b> <i>queuename</i>)</dd> 
<dt><b>-C</b><i> [</i><b> sourcespooler</b><i> ]</i><b> sourcequeue</b></dt> 
<dd>Copy sourcequeue from sourcespooler (or the current one if sourcespooler is not given) into the queue given by <b>-n</b> <i>queuename</i> (of the current spooler).</dd> 
<dt><b>-Q</b></dt> 
<dd>Query existing configuration (gives XML summary)</dd> 
<dt><b>-r</b></dt> 
<dd>List also remotely defined queues (CUPS only)</dd> 
<dt><b>-P</b><i> [</i><b> index</b><i> ]</i></dt> 
<dd>Get Perl dump of current configuration (as a Perl array named QUEUES, the first index is index, or zero if index is not given)</dd> 
<dt><b>-O</b></dt> 
<dd>Print XML Overview of all known printer/drivers (this shows also the Foomatic IDs of the printers)</dd> 
<dt><b>-X</b></dt> 
<dd>Print XML data for <b>-p</b> <i>printer</i> and/or <b>-d</b> <i>driver</i> object</dd> 
<dt><b>-q</b></dt> 
<dd>Run quietly   </dd>
</dl> <h3>Commands</h3>
<p>No commands, just options</p>

 <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-foomatic-printjob/">foomatic-printjob</a></i>(1),<i> foomatic-rip</i>(1)</p>
 <h2>EXIT STATUS</h2>
<p><b>foomatic-configure</b> returns 0 if no errors occurred.</p>
 <h2>AUTHOR</h2>
<p>Manfred Wassmann &lt;<i>manolo@NCC-1701.B.Shuttle.de</i>&gt; for the foomatic project using comments from the source.</p>
 <h2>BUGS</h2>
<p><b>foomatic-configure</b> currently cannot handle printcap files in the <b>lprng</b> style. As <b>lprng</b> can use BSD style printcaps this is not much of a problem, as long as the GUI based print manager <b>lprngtool</b> is not used. The difference between those formats is, that BSD style requires continuation lines in printer definitions to be ended with a colon and the newline character to be escaped with a backslash. <b>Lprng</b> has no such restriction.</p>
<p>To use a printcap file generated or edited with <b>lprngtool</b> with <b>foomatic-configure</b> it is necessary to add <b>:\</b> to the end of all but the last line of every printer definition, just as shown below:</p>
<pre>#comment
# primary printer name
lp
#alternate names
 |lp2|lp3
 |Example of a printer
 :sd=/usr/spool/LPD/lp
 :rw:lp=/dev/lp:mx#100
 :

</pre>
<p>must be converted to:</p>
<pre>#comment
# primary printer name
lp\
 |lp2|lp3\
 |Example of a printer\
 :sd=/usr/spool/LPD/lp:\
 :rw:lp=/dev/lp:mx#100:

</pre>
<p>This manpage may be out of date.</p>
