---

title: "foomatic-configure(1)"
name: "foomatic-configure"
section: "1"
letter: "f"
url: "/docs/linux/man/1-foomatic-configure/"
description: "foomatic-configure – the main configuration program of the foomatic printing system."
---

<p> foomatic-configure &#8211; the main configuration program of the foomatic printing system.</p>
<h2>SYNOPSIS</h2>
<p> <code>foomatic-configure</code> [<i>OPTION</i>]&#8230; </p>
<p> <code>foomatic-configure -n</code><i>&nbsp;queuename</i><code>&nbsp;[&nbsp;-N</code><i>&nbsp;description</i><code>&nbsp;]</code><i>&nbsp;[&nbsp;-L</i><code>&nbsp;location</code><i>&nbsp;]</i><code>&nbsp;[&nbsp;-c</code><i>&nbsp;connect</i><code>&nbsp;]</code><i>&nbsp;[&nbsp;-d</i><code>&nbsp;driver</code><i>&nbsp;]</i><code>&nbsp;[&nbsp;-p</code><i>&nbsp;printer</i><code>&nbsp;]</code><i>&nbsp;[&nbsp;&#8211;ppd</i><code>&nbsp;ppdfile</code><i>&nbsp;]</i><code>&nbsp;[&nbsp;-s</code><i>&nbsp;spooler</i><code>&nbsp;]</code><i>&nbsp;</i><code>[&nbsp;-C&nbsp;[&nbsp;</code><i>sourcespooler</i><code>&nbsp;]&nbsp;</code><i>sourcequeue</i><i>&nbsp;</i><code>]&nbsp;[&nbsp;-o</code><i>&nbsp;option1</i><code>=</code><i>value1</i><code>&nbsp;-o</code><i>&nbsp;</i><code>&#8230;&nbsp;]&nbsp;[&nbsp;-q&nbsp;]</code> <code>foomatic-configure -D -n</code><i>&nbsp;queuename</i><code>&nbsp;[&nbsp;-s</code><i>&nbsp;spooler</i><code>&nbsp;]&nbsp;[&nbsp;-q&nbsp;]</code> </p>
<p> <code>foomatic-configure -R -n</code><i>&nbsp;queuename</i><code>&nbsp;[&nbsp;-s</code><i>&nbsp;spooler</i><code>&nbsp;]&nbsp;[&nbsp;-q&nbsp;]</code> </p>
<p> <code>foomatic-configure -Q&nbsp;&nbsp;[&nbsp;-s</code><i>&nbsp;spooler</i><code>&nbsp;]&nbsp;[&nbsp;-n</code><i>&nbsp;queuename</i><code>&nbsp;]&nbsp;[&nbsp;-r&nbsp;]</code> </p>
<p> <code>foomatic-configure -P&nbsp;&nbsp;[&nbsp;-s</code><i>&nbsp;spooler</i><code>&nbsp;]&nbsp;[&nbsp;-n</code><i>&nbsp;queuename</i><code>&nbsp;]</code><i>&nbsp;</i><code>[&nbsp;-d&nbsp;</code><i>driver&nbsp;</i><code>]&nbsp;[&nbsp;-p</code><i>&nbsp;printer</i><code>&nbsp;]</code><i>&nbsp;</i><code>[&nbsp;--ppd&nbsp;</code><i>ppdfile&nbsp;</i><code>]&nbsp;[&nbsp;</code><i>index&nbsp;</i><code>]</code> </p>
<p> <code>foomatic-configure -X -p</code><i>&nbsp;printer</i><code>&nbsp;| -d</code><i>&nbsp;driver</i><code>&nbsp;|</code> <code>-p</code><i>&nbsp;printer</i><code>&nbsp;-d</code><i>&nbsp;driver</i> </p>
<p> <code>foomatic-configure -O</code> </p>
<p> <code>foomatic-configure -h</code> </p>
<p> <code>foomatic-configure --help</code> </p>
<h2>DESCRIPTION</h2>
<p> <code>foomatic-configure </code> is a program to set up and configure print queues for every known spooler (CUPS, LPRng, LPD, GNUlpr, PPR, PDQ. CPS, no spooler) and every valid printer/driver combo in the Foomatic database or every PPD file coming with PostScript printers. As RIP filter (Raster Image Processor, translation from PostScript to the native language of the printer) always <code><a href="/docs/linux/man/1-foomatic-rip/">foomatic-rip</a>(1)</code> will be used, except for PPD files of PostScript printers under CUPS or PPR, they will be used without RIP filter. </p>
<p> It also comprises half of a programatic API for user tools: you can learn and control everything about the static properties of print queues here. With the sister program <code><a href="/docs/linux/man/1-foomatic-printjob/">foomatic-printjob</a>(1)</code>, you can do everything related to the print queue&#8217;s dynamic state: submit jobs, and query, cancel, reorder, and redirect them. </p>
<h3>Options</h3>
<dl>
<dt><code>-n</code><i>&nbsp;queuename</i></dt>
<dd> Configure this print queue</dd>
<dt><code>-N</code><i>&nbsp;Name/Description</i></dt>
<dd> Use this proper human-readable name/description</dd>
<dt><code>-L</code><i>&nbsp;Location</i></dt>
<dd> Short phrase describing this printer&#8217;s location</dd>
<dt><code>-c</code><i>&nbsp;connection</i></dt>
<dd> Printer is connected thusly (ex file:/dev/lp0)</dd>
<dt><code>-d</code><i>&nbsp;driver</i></dt>
<dd> Foomatic database name for desired printer driver</dd>
<dt><code>-p</code><i>&nbsp;printer</i></dt>
<dd> Foomatic id for printer</dd>
<dt><code>--ppd</code><i>&nbsp;ppdfile</i></dt>
<dd> PPD file, for example the one supplied by the manufacturer of a PostScript printer</dd>
<dt><code>-s</code><i>&nbsp;spooler</i></dt>
<dd> Explicit spooler type (cups, lpd, lprng, pdq, ppr, direct)</dd>
<dt><code>-o</code><i>&nbsp;option=value</i></dt>
<dd> Set the default of option to value</dd>
<dt><code>-o</code><i>&nbsp;option</i></dt>
<dd> Turn on option by default</dd>
<dt><code>-D</code></dt>
<dd> Set this queue as the default queue (just give <code>-n</code> <i>queuename</i>)</dd>
<dt><code>-R</code></dt>
<dd> Remove this whole queue entirely (just give <code>-n</code> <i>queuename</i>)</dd>
<dt><code>-C</code><i>&nbsp;[</i><code>&nbsp;sourcespooler</code><i>&nbsp;]</i><code>&nbsp;sourcequeue</code></dt>
<dd> Copy sourcequeue from sourcespooler (or the current one if sourcespooler is not given) into the queue given by <code>-n</code> <i>queuename</i> (of the current spooler).</dd>
<dt><code>-Q</code></dt>
<dd> Query existing configuration (gives XML summary)</dd>
<dt><code>-r</code></dt>
<dd> List also remotely defined queues (CUPS only)</dd>
<dt><code>-P</code><i>&nbsp;[</i><code>&nbsp;index</code><i>&nbsp;]</i></dt>
<dd> Get Perl dump of current configuration (as a Perl array named QUEUES, the first index is index, or zero if index is not given)</dd>
<dt><code>-O</code></dt>
<dd> Print XML Overview of all known printer/drivers (this shows also the Foomatic IDs of the printers)</dd>
<dt><code>-X</code></dt>
<dd> Print XML data for <code>-p</code> <i>printer</i> and/or <code>-d</code> <i>driver</i> object</dd>
<dt><code>-q</code></dt>
<dd> Run quietly </dd>
</dl>
<h3>Commands</h3>
<p> No commands, just options </p>
<h2>SEE ALSO</h2>
<p> <i><a href="/docs/linux/man/1-foomatic-printjob/">foomatic-printjob</a></i>(1),<i>&nbsp;<a href="/docs/linux/man/1-foomatic-rip/">foomatic-rip</a></i>(1) </p>
<h2>EXIT STATUS</h2>
<p> <code>foomatic-configure</code> returns 0 if no errors occurred. </p>
<h2>AUTHOR</h2>
<p> Manfred Wassmann &lt;<i>manolo [at] NCC-1701.B.Shuttle.de</i>&gt; for the foomatic project using comments from the source. </p>
<h2>BUGS</h2>
<p> <code>foomatic-configure</code> currently cannot handle printcap files in the <code>lprng</code> style. As <code>lprng</code> can use BSD style printcaps this is not much of a problem, as long as the GUI based print manager <code>lprngtool</code> is not used. The difference between those formats is, that BSD style requires continuation lines in printer definitions to be ended with a colon and the newline character to be escaped with a backslash. <code>Lprng</code> has no such restriction. </p>
<p> To use a printcap file generated or edited with <code>lprngtool</code> with <code>foomatic-configure</code> it is necessary to add <code>:\</code> to the end of all but the last line of every printer definition, just as shown below: </p>
<pre>
#comment
# primary printer name
lp
#alternate names
 |lp2|lp3
 |Example of a printer
 :sd=/usr/spool/LPD/lp
 :rw:lp=/dev/lp:mx#100
 :
</pre>
<p> must be converted to: </p>
<pre>
#comment
# primary printer name
lp\
 |lp2|lp3\
 |Example of a printer\
 :sd=/usr/spool/LPD/lp:\
 :rw:lp=/dev/lp:mx#100:
</pre>
<p> This manpage may be out of date. </p>
