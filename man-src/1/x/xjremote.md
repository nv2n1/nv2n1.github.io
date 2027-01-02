---
title: "xjremote(1)"
name: "xjremote"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xjremote/"
description: "xjremote – X Jack Video Monitor Remote Control"
---

<p>xjremote – X Jack Video Monitor Remote Control</p> <h2>SYNOPSIS</h2>
<pre><code>xjremote[ OPTIONS ]</code></pre><h2>DESCRIPTION</h2>
<p>xjremote - jack video monitor remote control utility</p>
<p>Xjremote opens a connection to a running instance of xjadeo or launches a new instance ready for remote-control.</p>
<p>Interaction with xjremote takes place via standard input/output mechanism, while xjremote itself communicate with xjadeo out-of-band using platform specific operations (e.g. POSIX message queues, IPC or OSC).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>print version information and exit</dd> 
<dt><b>-f</b>, <b>--nofork</b></dt> 
<dd>connect only to already running instances and do NOT launch a new xjadeo if none found.</dd> 
<dt><b>-P</b>, <b>--noping</b></dt> 
<dd>do not check if xjadeo is alive. just connect.</dd> 
<dt><b>-q</b>, <b>--quiet</b>, <b>--silent</b></dt> 
<dd>inhibit usual output</dd> 
<dt><b>-I</b>, <b>--id</b> &lt;queue-id&gt;</dt> 
<dd>specify queue id.</dd> 
<dt><b>-J</b>, <b>--no-initial-sync</b></dt> 
<dd>passed on to xjadeo as option.</dd> 
<dt><b>-u</b>, <b>--unlink</b></dt> 
<dd>remove existing queues</dd> 
<dt><b>-U</b>, <b>--unlinkonly</b></dt> 
<dd>remove queues and exit active connections will not be affected by an unlink event.</dd>
</dl>
<p>xjemote also accepts <b>-R</b>, <b>-Q</b>, and <b>-W</b> options to be compatible with xjadeo as a drop-in-replacement. Those options are ignored by xjremote.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to Robin Gareus &lt;robin@gareus.org&gt; <br/> Website: &lt;https://github.com/x42/xjadeo&gt;</p>
<dl> 
<dt>built from:</dt> 
<dd>scm-v0.8.15</dd> 
<dt>configuration:</dt> 
<dd>[ POSIX-MQueue ]</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright © GPL 2006-2021 Robin Gareus &lt;robin@gareus.org&gt; <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
