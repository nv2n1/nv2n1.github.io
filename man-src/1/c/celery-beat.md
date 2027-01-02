---
title: "celery-beat(1)"
name: "celery-beat"
section: "1"
letter: "c"
url: "/docs/linux/man/1-celery-beat/"
description: "celery-beat – Start the beat periodic task scheduler."
---

<p>celery-beat – Start the beat periodic task scheduler.</p> <h2>SYNOPSIS</h2>
<pre><code>celery beat [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>Start the beat periodic task scheduler.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--detach</b></dt> 
<dd>Detach and run in the background as a daemon.</dd> 
<dt><b>-s,</b> --schedule TEXT</dt> 
<dd>Path to the schedule database. Defaults to `celerybeat-schedule`.The extension '.db' may be appended to the filename.</dd> 
<dt><b>-S,</b> --scheduler TEXT</dt> 
<dd>Scheduler class to use.</dd> 
<dt><b>--max-interval</b> INTEGER</dt> 
<dd>Max seconds to sleep between schedule iterations.</dd> 
<dt><b>-l,</b> --loglevel [DEBUG|INFO|WARNING|ERROR|CRITICAL|FATAL]</dt> 
<dd>Logging level.</dd> 
<dt><b>-f,</b> --logfile TEXT</dt> 
<dd>Log destination; defaults to stderr</dd> 
<dt><b>--pidfile</b> TEXT</dt> 
<dd>PID file path; defaults to no PID file</dd> 
<dt><b>--uid</b> TEXT</dt> 
<dd>Drops privileges to this user ID</dd> 
<dt><b>--gid</b> TEXT</dt> 
<dd>Drops privileges to this group ID</dd> 
<dt><b>--umask</b> TEXT</dt> 
<dd>Create files and directories with this umask</dd> 
<dt><b>--executable</b> TEXT</dt> 
<dd>Override path to the Python executable</dd>
</dl>
