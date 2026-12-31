---
title: "conmand(8)"
name: "conmand"
section: "8"
letter: "c"
url: "/docs/linux/man/8-conmand/"
description: "conmand – ConMan daemon"
---

<p>conmand – ConMan daemon</p>
 <h2>SYNOPSIS</h2>
<pre><code>conmand [OPTION]...</code></pre><h2>DESCRIPTION</h2>
<p><b>conmand</b> is the daemon responsible for managing consoles defined by its configuration file as well as listening for connections from clients.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-c <i>file</i></b></dt> 
<dd>Specify a configuration file, overriding the default location [/etc/conman.conf].</dd> 
<dt><b>-F</b></dt> 
<dd>Run the daemon in the foreground.</dd> 
<dt><b>-h</b></dt> 
<dd>Display a summary of the command-line options.</dd> 
<dt><b>-k</b></dt> 
<dd>Send a SIGTERM to the <b>conmand</b> process associated with the specified configuration, thereby killing the daemon. Returns 0 if the daemon was successfully signaled; otherwise, returns 1.</dd> 
<dt><b>-L</b></dt> 
<dd>Display license information.</dd> 
<dt><b>-p <i>port</i></b></dt> 
<dd>Specify the port on which <b>conmand</b> will listen for clients, overriding both the default port [7890] and the port specified in the configuration file.</dd> 
<dt><b>-P <i>file</i></b></dt> 
<dd>Specify the PID file for storing the daemon's PID, overriding the &quot;<b>server</b> <b>pidfile</b>&quot; directive in the configuration file.</dd> 
<dt><b>-q</b></dt> 
<dd>Displays the PID of the <b>conmand</b> process associated with the specified configuration if it appears active. Returns 0 if the configuration appears active; otherwise, returns 1.</dd> 
<dt><b>-r</b></dt> 
<dd>Send a SIGHUP to the <b>conmand</b> process associated with the specified configuration, thereby re-opening both that daemon's log file and individual console log files. Returns 0 if the daemon was successfully signaled; otherwise, returns 1.</dd> 
<dt><b>-v</b></dt> 
<dd>Enable verbose mode.</dd> 
<dt><b>-V</b></dt> 
<dd>Display version information.</dd> 
<dt><b>-z</b></dt> 
<dd>Truncate both the daemon's log file and individual console log files at start-up.  </dd>
</dl> <h2>SIGNALS</h2>
<dl> 
<dt><b>SIGHUP</b></dt> 
<dd>Close and re-open both the daemon's log file and the individual console log files. Conversion specifiers within filenames will be re-evaluated. This is useful for <b>logrotate</b> configurations.</dd> 
<dt><b>SIGTERM</b></dt> 
<dd>Terminate the daemon.  </dd>
</dl> <h2>SECURITY</h2>
<p>Connections to the server are not authenticated, and communications between client and server are not encrypted. Until this is addressed in a future release, the recommendation is to bind the server's listen socket to the loopback address (by specifying &quot;<b>server loopback=on</b>&quot; in conman.conf) and restrict access to the server host.</p>
 <h2>NOTES</h2>
<p>Log messages are sent to standard-error until after the configuration file has been read, at which time future messages are discarded unless either the <b>logfile</b> or <b>syslog</b> keyword has been specified (see <b><a href="/docs/linux/man/5-conman-conf/">conman.conf</a>(5)</b>).</p>
<p>If the configuration file is modified while the daemon is running and a <b>pidfile</b> was not originally specified, the '<b>-k</b>' and '<b>-r</b>' options may be unable to identify the daemon process; consequently, the appropriate signal may need to be sent to the daemon manually.</p>
<p>The number of consoles that can be simultaneously managed is limited by the maximum number of file descriptors a process can have open. The daemon sets its &quot;nofile&quot; soft limit to the maximum/hard limit. If you are encountering &quot;too many open files&quot; errors, you may need to increase the &quot;nofile&quot; hard limit.</p>
 <h2>AUTHOR</h2>
<p>Chris Dunlap &lt;cdunlap@llnl.gov&gt;</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2007-2022 Lawrence Livermore National Security, LLC. <br/> Copyright (C) 2001-2007 The Regents of the University of California.</p>
 <h2>LICENSE</h2>
<p>ConMan is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-conman/">conman</a></b>(1), <b><a href="/docs/linux/man/5-conman-conf/">conman.conf</a></b>(5).</p>
<p><b>https://dun.github.io/conman/</b></p>
