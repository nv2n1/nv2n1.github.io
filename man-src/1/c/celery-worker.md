---
title: "celery-worker(1)"
name: "celery-worker"
section: "1"
letter: "c"
url: "/docs/linux/man/1-celery-worker/"
description: "celery-worker – Start worker instance."
---

<p>celery-worker – Start worker instance.</p> <h2>SYNOPSIS</h2>
<pre><code>celery worker [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>Start worker instance.</p>
<p>? Examples --------</p>
<p>? $ celery --app=proj worker -l INFO $ celery -A proj worker -l INFO -Q hipri,lopri $ celery -A proj worker --concurrency=4 $ celery -A proj worker --concurrency=1000 -P eventlet $ celery worker --autoscale=10,0</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-n,</b> --hostname HOSTNAME</dt> 
<dd>Set custom hostname (e.g., 'w1@%%h'). Expands: %%h (hostname), %%n (name) and %%d, (domain).</dd> 
<dt><b>-D,</b> --detach</dt> 
<dd>Start worker as a background process.</dd> 
<dt><b>-S,</b> --statedb PATH</dt> 
<dd>Path to the state database. The extension '.db' may be appended to the filename.</dd> 
<dt><b>-l,</b> --loglevel [DEBUG|INFO|WARNING|ERROR|CRITICAL|FATAL]</dt> 
<dd>Logging level.</dd> 
<dt><b>-O,</b> --optimization [default|fair]</dt> 
<dd>Apply optimization profile.</dd> 
<dt><b>--prefetch-multiplier</b> &lt;prefetch multiplier&gt;</dt> 
<dd>Set custom prefetch multiplier value for this worker instance.</dd> 
<dt><b>--disable-prefetch</b></dt> 
<dd>Disable broker prefetching. The worker will only fetch a task when a process slot is available. Only supported with Redis brokers.</dd> 
<dt><b>-c,</b> --concurrency &lt;concurrency&gt;</dt> 
<dd>Number of child processes processing the queue. The default is the number of CPUs available on your system.</dd> 
<dt><b>-P,</b> --pool [prefork|eventlet|gevent|solo|processes|threads|custom]</dt> 
<dd>Pool implementation.</dd> 
<dt><b>-E,</b> --task-events, --events</dt> 
<dd>Send task-related events that can be captured by monitors like celery events, celerymon, and others.</dd> 
<dt><b>--time-limit</b> FLOAT</dt> 
<dd>Enables a hard time limit (in seconds int/float) for tasks.</dd> 
<dt><b>--soft-time-limit</b> FLOAT</dt> 
<dd>Enables a soft time limit (in seconds int/float) for tasks.</dd> 
<dt><b>--max-tasks-per-child</b> INTEGER</dt> 
<dd>Maximum number of tasks a pool worker can execute before it's terminated and replaced by a new worker.</dd> 
<dt><b>--max-memory-per-child</b> INTEGER</dt> 
<dd>Maximum amount of resident memory, in KiB, that may be consumed by a child process before it will be replaced by a new one. If a single task causes a child process to exceed this limit, the task will be completed and the child process will be replaced afterwards. Default: no limit.</dd> 
<dt><b>--purge,</b> --discard</dt> 
 
<dt><b>-Q,</b> --queues COMMA SEPARATED LIST</dt> 
 
<dt><b>-X,</b> --exclude-queues COMMA SEPARATED LIST</dt> 
 
<dt><b>-I,</b> --include COMMA SEPARATED LIST</dt> 
 
<dt><b>--without-gossip</b></dt> 
 
<dt><b>--without-mingle</b></dt> 
 
<dt><b>--without-heartbeat</b></dt> 
 
<dt><b>--heartbeat-interval</b> INTEGER</dt> 
 
<dt><b>--autoscale</b> &lt;MIN WORKERS&gt;, &lt;MAX WORKERS&gt;</dt> 
 
<dt><b>-B,</b> --beat</dt> 
 
<dt><b>-s,</b> --schedule-filename, --schedule TEXT</dt> 
 
<dt><b>--scheduler</b> TEXT</dt> 
 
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
