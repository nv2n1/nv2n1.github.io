---
title: "plpprintd(8)"
name: "plpprintd"
section: "8"
letter: "p"
url: "/docs/linux/man/8-plpprintd/"
description: "plpprintd – Daemon for printing via PC from a Psion."
---

<p>plpprintd – Daemon for printing via PC from a Psion.</p> <h2>SYNOPSIS</h2>
<pre><code>plpprintd [-d] [-h] [-v] [-V] [-s spooldir] [-c print-cmd] [-p [host:]port] [long-options]</code></pre><h2>DESCRIPTION</h2>
<p>plpprintd provides a print server for a Psion, connected to the PC. Using plpprintd, you can use the Psion's &quot;Print via PC&quot; feature to access any printer, available on your PC. When receiving a print job, the data is converted to Postscript® and then send to a printer.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-d, --debug</b></dt> 
<dd>Enable additional debug messages and stay in foreground (do not fork).</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Display a short help text and exit.</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Increase verbosity</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Display the version and exit</dd> 
<dt><b>-s, --spooldir=</b><i>dir</i></dt> 
<dd>Specify a directory to use for temporary spool files. If this option is missing, a builtin default <i>/var/spool/plpprint</i> is used.</dd> 
<dt><b>-c, --printcmd=</b><i>cmd</i></dt> 
<dd>Specify a command for actually sending a print job to the printer. The specified command must receive the data from its standard input. If this option is missing, a builtin default <i>lpr -Ppsion</i> is used.</dd> 
<dt><b>-p, --port=[</b><i>host</i><b>:]</b><i>port</i></dt> 
<dd>Specify the host and port to connect to (e.g. The port where ncpd is listening on) - by default the host is 127.0.0.1 and the port is looked up in /etc/services. If it is not found there, a builtin value of 7501 is used.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/usr/share/plptools/prolog.ps</dt> 
<dd>contains the Postscript(®) dictionary, needed for printing the jobs.</dd> 
<dt>/usr/share/plptools/fontmap</dt> 
<dd>specifies the font mapping to be used. This file is used to convert the Psion's font names into valid Postscript(®) font names. Its format is described at the beginning of it. If a Psion font name is received which can not be found in this file, a builtin default Courier is used.  </dd>
</dl> <h2>BUGS</h2>
<p>Using patterns in diagrams gives ugly results.</p>
 <h2>SEE ALSO</h2>
<p>ncpd(8), plpfuse(8), plpftp(1), sisinstall(1)</p>
 <h2>AUTHOR</h2>
<p>Fritz Elfert</p>
