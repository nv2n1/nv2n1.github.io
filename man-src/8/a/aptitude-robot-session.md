---
title: "aptitude-robot-session(8)"
name: "aptitude-robot-session"
section: "8"
letter: "a"
url: "/docs/linux/man/8-aptitude-robot-session/"
description: "aptitude-robot-session – call aptitude-robot non-interactively"
---

<p>aptitude-robot-session – call aptitude-robot non-interactively</p> <h2>SYNOPSIS</h2>
<pre><code>aptitude-robot-session</code></pre><h2>DESCRIPTION</h2>
<p>aptitude-robot-session is a helper script meant to be run from cron or init scripts. It will call aptitude-robot with some options suitable for non-interactive use. It will also redirect all output (STDERR and STDOUT) to LOGFILE defined in &quot;/etc/default/aptitude-robot&quot;.</p> <h2>CONFIGURATION</h2>
<p>There are a few configuration options that can be defined in &quot;/etc/default/aptitude-robot&quot;.</p>
<dl> 
<dt>LOGFILE</dt> 
<dd>the name of the file where all the output of aptitude-robot is collected. Defaults to &quot;/var/log/aptitude-robot.log&quot;</dd> 
<dt>LOG_SESSION</dt> 
<dd>the name of the file where the session log is accumulated. aptitude-robot-session will append its PID to this file in order not to overwrite a log file left over from a crashed earlier invocation. If aptitude-robot-session finishes properly it will append the session log to LOGFILE and delete the session log.</dd> 
<dt>SESSION_REPORT_COMMAND</dt> 
<dd>optional command invoked with the session log as the only argument at the end of an aptitude-robot-session run. This can be used to file reports to monitoring systems or support mail addresses.</dd> 
<dt>MAX_LOGFILES_SIZE_BLOCKS</dt> 
<dd>file size limit in blocks for the session log. This prevents endless loops if a package installation continues to ask the same question for which no terminal is available to provide an answer. <p>But be aware that this limit also affects _all_ daemons started or restarted during the aptitude-robot-session run, including e.g. the OpenSSH daemon which again will propagate the limit to its remote login sessions. Use with care.</p> </dd> 
<dt>POST_SESSION_HOOK</dt> 
<dd>a command that is run at the end of a successful aptitude-robot-session. E.g., use it for apt-get clean.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>aptitude-robot-session exits with 0 on success, 1 if dpkg is locked, 2 if apt failed to fetch some APT repositories.</p> <h2>BUGS</h2>
<p>The non-interactive nature of aptitude-robot-session may trigger the condition reported in https://bugs.launchpad.net/ubuntu/+source/aptitude/+bug/257279</p> <h2>SEE ALSO</h2>
<p><b>aptitude-robot</b>(8), <b>aptitude</b>(8)</p> <h2>AUTHORS</h2>
<p>Elmar S. Heeb &lt;elmar@heebs.ch&gt; and Axel Beckert &lt;abe@debian.org&gt;</p>
