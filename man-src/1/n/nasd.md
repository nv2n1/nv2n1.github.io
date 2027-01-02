---
title: "nasd(1)"
name: "nasd"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nasd/"
description: "nasd – Network Audio System server"
---

<p>nasd – Network Audio System server</p> <h2>SYNOPSIS</h2>
<pre><code>nasd [:listen port offset] [-option ...]</code></pre><h2>DESCRIPTION</h2>
<p><i>nasd</i> is the generic name for the Network Audio System server. It is frequently a link or a copy of the appropriate server binary for driving the most frequently used server on a given machine.</p> <h2>STARTING THE SERVER</h2>
<p>The server is usually started from /etc/rc or a user's startup script.</p>
<p>When the Network Audio System server starts up, it takes over /dev/audio. Note, that if ReleaseDevice is set to TRUE [default] in the nasd.conf file, nasd will relinquish control of the audio device whenever it has finished playing a sound. This means you can use other non-NAS applications when nasd is running, as long as nasd isn't currently playing a song. If ReleaseDevice is set to FALSE in the nasd.conf file, applications that attempt to access /dev/audio themselves will fail while nasd is running.</p> <h2>NETWORK CONNECTIONS</h2>
<p>The Network Audio System server supports connections made using the following reliable byte-streams:</p>
<dl> 
<dt><i>TCPIP</i></dt> 
<dd>The server listens on port 8000+<i>n</i>, where <i>n</i> is the listen port offset.</dd> 
<dt><i>Unix Domain</i></dt> 
<dd>The X server uses <i>/tmp/.sockets/audio</i><b>n</b> as the filename for the socket, where <i>n</i> is the display number.</dd>
</dl> <h2>OPTIONS</h2>
<p>All of the Network Audio System servers accept the following generic command line options. Options specific to a particular server may also be available, and are not listed here. Try 'nasd -?' for a list of those options, if available.</p>
<dl> 
<dt><b>-aa</b></dt> 
<dd>Allows any client to connect. By default, access is allowed only to authenticated clients.</dd> 
<dt><b>-local</b></dt> 
<dd>Allows only clients on the local host to connect. By default, access is allowed to local and remote hosts.</dd> 
<dt><b>-v</b></dt> 
<dd>Enable verbose messages. This option overrides the nasd.conf file setting.</dd> 
<dt><b>-V</b></dt> 
<dd>Print version information and exit (ignoring other options).</dd> 
<dt><b>-b</b></dt> 
<dd>Fork a child to run in the background and exit (daemon mode). Messages are sent to syslog instead of stderr.</dd> 
<dt><b>-d <i>n</i></b></dt> 
<dd>Enable debugging output at level <i>n</i>, where <i>n</i> is a positive integer. The higher the level, the more output you will get. A value of 0 [default] disables debugging output. This option overrides the nasd.conf file setting.</dd> 
<dt><b>-pn</b></dt> 
 
<dt><b>-nopn [default]</b></dt> 
<dd>Enables or disables Partial Networking. Enabling Partial Networking allows the server to start, even if the server cannot establish all of its well-known sockets (connection points for clients), but establishes at least one.</dd> 
<dt><b>-config <i>file</i></b></dt> 
<dd>Use the config file <i>file</i>, instead of the default (/etc/nasd/nasd.conf).</dd>
</dl> <h2>SIGNALS</h2>
<p>The Network Audio System server attaches special meaning to the following signals:</p>
<dl> 
<dt><i>SIGHUP</i></dt> 
<dd>This signal causes the server to close all existing connections, free all resources, and restore all defaults.</dd> 
<dt><i>SIGTERM</i></dt> 
<dd>This signal causes the server to exit cleanly.</dd> 
<dt><i>SIGUSR1</i></dt> 
<dd>This signal is used quite differently from either of the above. When the server starts, it checks to see if it has inherited SIGUSR1 as SIG_IGN instead of the usual SIG_DFL. In this case, the server sends a SIGUSR1 to its parent process after it has set up the various connection schemes.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>Too numerous to list them all.</p> <h2>FILES</h2>
<dl> 
<dt>/tmp/.sockets/audio*</dt> 
<dd>Unix domain socket</dd> 
<dt>/usr/adm/audio*msgs</dt> 
 
<dt>/dev/audio</dt> 
<dd>Audio device</dd>
</dl> <h2>SEE ALSO</h2>
<p>nas(1), auinfo(1), auplay(1), auctl(1), nasd.conf(1)</p> <h2>BUGS</h2>
<p>If <i>au</i> dies before its clients, new clients won't be able to connect until all existing connections have their TCP TIME_WAIT timers expire.</p>
<p>The current access control support is weak at best.</p> <h2>COPYRIGHT</h2>
<p>Copyright 1993, Network Computing Devices, Inc.</p> <h2>AUTHORS</h2>
<p>The Network Audio System server was originally written by Greg Renda and Dave Lemke, with large amounts of code borrowed from the sample X server.</p>
<p>The sample X server was originally written by Susan Angebranndt, Raymond Drewry, Philip Karlton, and Todd Newman, from Digital Equipment Corporation, with support from a large cast. It has since been extensively rewritten by Keith Packard and Bob Scheifler, from MIT.</p>
