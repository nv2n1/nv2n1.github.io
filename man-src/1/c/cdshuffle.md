---
title: "cdshuffle(1)"
name: "cdshuffle"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cdshuffle/"
description: "cdtool – play and catalog audio CDROMs on CDROM drive(s)"
---

<p>cdtool – play and catalog audio CDROMs on CDROM drive(s)</p> <h2>SYNOPSIS</h2>
<pre><code>cdeject   [-[0..9]|-d device]  [-V|-?|-h]
cdclose   [-[0..9]|-d device]  [-V|-?|-h]
cdir -n   [-[0..9]|-d device]  [-r|-s|-t|-V|-?|-h]
cdinfo    [-[0..9]|-d device]  [-a|-r|-s|-t|-v|-V|-?|-h]
cdpause   [-[0..9]|-d device]  [-V|-?|-h]
cdplay    [-[0..9]|-d device]  [start [stop]
cdplay    [-[0..9]|-d device]  [+|- number]
cdplay    [-[0..9]|-d device]  [start|stop|resume|eject|close|info|dir]
cdplay    [-[0..9]|-d device]  [-V|-?|-h]
cdstop    [-[0..9]|-d device]  [-V|-?|-h]
cdvolume  [-[0..9]|-d device]  [-V|-?|-h|level]
cdshuffle [-[0..9]|-d device]  [-V|-?|-h]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>cdeject</i> command ejects the current compact disc.</p>
<p>The <i>cdclose</i> command closes the CDROM tray.</p>
<p>The <i>cdir</i> command lists information about the currently loaded audio compact disc. In particular, it lists the lengths of all tracks. It also references the database files specified in the <b>CDTOOLPATHDB</b> environment variable and the <b>~/.cdtooldb</b> file, which use a simplified version of the format used by <i>workman</i>(1). If one of these files contains an entry for the current compact disc, <i>cdir</i> will print title, artist, and track name information.</p> <dl> 
<dt><b>-n</b></dt> 
<dd>Do not lookup any information in the database files.</dd> 
<dt><b>-s</b></dt> 
<dd>Print information in a short format: only author, title, and current track, all on one line.</dd> 
<dt><b>-t</b></dt> 
<dd>Print a template for the current cd, including title, artist, and track name information if available. If blank lines are filled in, this can be appended to the <b>~/.cdtooldb</b> file.</dd>
</dl> <p>The <i>cdinfo</i> command, with no option used, will print out the audiostatus (playing, etc.).</p> <dl> 
<dt><b>-a</b></dt> 
<dd>Print out the absolute disc time.</dd> 
<dt><b>-r</b></dt> 
<dd>Print out the relative track time.</dd> 
<dt><b>-s</b></dt> 
<dd>Print out the audiostatus.</dd> 
<dt><b>-t</b></dt> 
<dd>Print out the current track.</dd> 
<dt><b>-v</b></dt> 
<dd>All info: <b>status track absolute relative</b>.</dd>
</dl> <p>The <i>cdpause</i> command pauses the currently playing compact disc. Resume by using <i>cdplay</i> with no arguments.</p>
<p>The <i>cdplay</i> command plays the compact disc. If called with one argument, this is the starting track number. If called with two arguments, these are the starting and stopping track numbers. If the first argument is a <b>+</b> or <b>-</b> then skip the number of tracks given by the second argument forward or backward. If no second argument is given, skip one. A <b>0</b> as first argument or no argument replays current track.</p>
<p>The <i>cdstop</i> command stops the compact disc, if it is playing.</p>
<p>The <i>cdvolume</i> command sets the output volume level of the CD player. The level is an integer from 0 to 255.</p>
<p>The <i>cdshuffle</i> command plays the audio tracks on the disc in random order.</p>
<p>The default device opened is <b>/dev/cdrom</b>. This default and others may be changed in <i>config.h</i>. Options supported by all programs are:</p> <dl> 
<dt><b>-[0..7]</b></dt> 
<dd>Multiple cdrom support to open <b>/dev/scd0../dev/scd7</b> [by default].</dd> 
<dt><b>-d device</b></dt> 
<dd>Multiple cdrom support to open <b>device</b> by name.</dd> 
<dt><b>[-h|-?]</b></dt> 
<dd>Print out help for the command.</dd> 
<dt><b>-V</b></dt> 
<dd>Print out version information and build information.</dd> 
<dt><b>-D</b></dt> 
<dd>Enable runtime debugging.</dd>
</dl> <h2>FILES</h2>
<p><b>~/.cdtooldb</b> – default database file.</p> <h2>ENVIRONMENT</h2>
<p><b>CDTOOLDBPATH</b> – colon delimited path of database files to search. It is not necessary to specify <b>~/.cdtooldb</b>, as this is automatically added to the end of the search path.</p>
<p><b>CDTOOLDEV</b> – device file for cd-rom, overrides compile-time defaults.</p> <h2>SEE ALSO</h2>
<p>cdctrl(1), cdadd(1), cdown(1)</p> <h2>AUTHORS</h2>
<pre>Main code:</pre> <pre>Thomas Insel		&lt;tinsel@tinsel.org&gt;</pre> <pre>Enhancements:</pre> <pre>Byron Ellacott		&lt;rodent@homer.humbug.org.au&gt;
Wade Hampton		&lt;whampton@staffnet.com&gt;
Lin Zhe Min		&lt;ljm@ljm.wownet.net&gt;
Sven Oliver Moll  	&lt;smol0075@rz.uni-hildesheim.de&gt;
Daniel R. Risacher	&lt;risacher@worldnet.att.net&gt;
Max Vozeler		&lt;max@hinterhof.net&gt;</pre>
