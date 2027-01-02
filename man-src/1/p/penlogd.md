---
title: "penlogd(1)"
name: "penlogd"
section: "1"
letter: "p"
url: "/docs/linux/man/1-penlogd/"
description: "penlogd – consolidate web server logs"
---

<p>penlogd – consolidate web server logs</p>
 <h2>SYNOPSIS</h2>
<pre><code>penlogd [-fd] [-j dir] [-l logfile] [-n N] [-p pidfile] [-u user] port</code></pre><h2>EXAMPLE</h2>
<p>penlogd -l /var/log/access_log -p /var/run/penlogd.pid 10000</p>
 <h2>DESCRIPTION</h2>
<p><i>Penlogd</i> receives log entries from Pen and from each of the web servers. It consolidates the entries by replacing the source addresses in each entry with the &quot;real&quot; client address and writes the result to stdout or to the file given on the command line. This completely removes the need for postprocessing with mergelogs, since the logs are already merged.</p>
<p>Pen must be instructed to send its log to penlogd. See HOWTO and pen man page for details.</p>
<p>Sending penlogd a HUP signal will make it close and reopen the logfile, unless it is logging to stdout. Rotate the log like this:</p>
<p>mv access_log access_log.1 kill -HUP `cat &lt;pidfile&gt;`</p>
<p>where &lt;pidfile&gt; is the file containing pen's process id.</p>
<p>Sending penlogd a TERM signal will make it close the log file and exit cleanly.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-d</dt> 
<dd>Turn on debugging. The output goes to stderr if we are running in the foreground (see -f) and to syslog (facility user, priority debug) otherwise.</dd> 
<dt>-f</dt> 
<dd>Stay in foreground.</dd> 
<dt>-j <i>dir</i></dt> 
<dd>Run in a chroot environment.</dd> 
<dt>-l <i>logfile</i></dt> 
<dd>Write output into logfile.</dd> 
<dt>-n <i>N</i></dt> 
<dd>Number of pen log entries to cache (default 1000).</dd> 
<dt>-p <i>pidfile</i></dt> 
<dd>Write process id into pidfile.</dd> 
<dt>-u <i>user</i></dt> 
<dd>Run as a different user.</dd> 
<dt>port</dt> 
<dd>The UDP port where penlogd receives log entries.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>pen(1), penlog(1), webresolve(1)</p>
 <h2>AUTHOR</h2>
<p>Copyright (C) 2002-2015 Ulric Eriksson, &lt;ulric@siag.nu&gt;.</p>
