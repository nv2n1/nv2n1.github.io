---
title: "jtag(1)"
name: "jtag"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jtag/"
description: "jtag – UrJTAG command shell"
---

<p>jtag – UrJTAG command shell</p> <h2>SYNOPSIS</h2>
<pre><code>jtag [-hinqv] file ...</code></pre><h2>DESCRIPTION</h2>
<p>UrJTAG is a software package which enables working with JTAG-aware (IEEE 1149.1) hardware devices (parts) and boards through JTAG adapter.</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>-h, --help</i></dt> 
<dd>Display a short help text and exit.</dd> 
<dt><i>-i, --interactive</i></dt> 
<dd>Enter interactive mode after executing commands from files (this is the default if no files are named on the command line).</dd> 
<dt><i>-n, --norc</i></dt> 
<dd>Disable reading ~/.jtag/rc on startup.</dd> 
<dt><i>-q, --quiet</i></dt> 
<dd>Do not print help on startup.</dd> 
<dt><i>-v, --version</i></dt> 
<dd>Display version information and exit.</dd>
</dl> <h2>ARGUMENTS</h2>
<p>If arguments remain after option processing, they are taken as names of files containing JTAG commands, one per line. Unless the <i>--interactive</i> option was specified, the program will exit after processing the commands from the file[s].</p> <h2>FILES</h2>
<p><i>~/.jtag/rc</i></p>
<dl> 
 
<dd>A per-user text file containing JTAG commands to execute at startup.</dd>
</dl>
<p><i>/usr/share/urjtag</i></p>
<dl> 
 
<dd>Data files about various CPUs, flash chips etc.</dd>
</dl> <h2>BUGS</h2>
<p>Bugs are tracked at the project homepage, http://www.urjtag.org.</p> <h2>SEE ALSO</h2>
<p><b>bsdl2jtag</b>(1)</p> <h2>AUTHORS</h2>
<p>Authors and contributors are listed in the AUTHORS and THANKS files in the source documentation.</p> <h2>HISTORY</h2>
<p>JTAG Tools originally have been developed as part of the openwince project by Marcel Telka. They became an independent project named UrJTAG in late 2007.</p>
