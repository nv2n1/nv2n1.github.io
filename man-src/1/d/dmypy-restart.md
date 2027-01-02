---
title: "dmypy-restart(1)"
name: "dmypy-restart"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dmypy-restart/"
description: "dmypy – mypy daemon mode client"
---

<p>dmypy – mypy daemon mode client</p> <h2>SYNOPSIS</h2>
<pre><code>dmypy [OPTIONS...] COMMAND] [COMMAND OPTIONS ...]</code></pre><h2>DESCRIPTION</h2>
<p>Mypy can run as a long-running daemon (server) process allowing to perform type checking much faster, since program state cached from previous runs is kept in memory and doesn’t have to be read from the file system on each run. The server also uses finer-grained dependency tracking to reduce the amount of work that needs to be done.</p>
<p>If you have a large codebase to check, running mypy using the mypy daemon can be 10 or more times faster than the regular command-line <b>mypy</b> tool, especially if your workflow involves running mypy repeatedly after small edits – which is often a good idea, as this way you’ll find errors sooner.</p>
<p>Dmypy is a command-line client to send type-checking requests to the server.</p> <h2>COMMANDS</h2> <h3>start [--log-file <i>FILE</i>] [--timeout <i>TIMEOUT</i>] <i>ARGS</i>...</h3>
<p>Start a mypy daemon.</p>
<p>Runs a new mypy daemon, passing regular mypy flags to it. If <i>--log-file</i> is used, directs daemon stdout/stderr to <i>FILE</i>. <i>--timeout</i> specifies the server shutdown timeout in seconds.</p> <h3>stop</h3>
<p>Stop a mypy daemon.</p>
<p>Politely asks the currently running mypy daemon to go away.</p> <h3>kill</h3>
<p>Kill a mypy daemon.</p>
<p>Kills the process of the currently running mypy daemon.</p> <h3>restart [--log-file <i>FILE</i>] [--timeout <i>TIMEOUT</i>] <i>ARGS</i>...</h3>
<p>Restart a mypy daemon.</p>
<p>Stops the existing and then runs a new mypy daemon, passing regular mypy flags to it. If <i>--log-file</i> is used, directs daemon stdout/stderr to <i>FILE</i>. <i>--timeout</i> specifies the server shutdown timeout in seconds.</p> <h3>status [-v]</h3>
<p>Show a mypy daemon status.</p>
<p>If <i>-v</i> or <i>--verbose</i> is used, prints detailed status.</p> <h3>daemon [--timeout <i>TIMEOUT</i>] <i>ARGS</i>...</h3>
<p>Run a mypy daemon in the foreground, passing regular mypy flags to it.</p>
<p><i>--timeout</i> specifies the server shutdown timeout in seconds.</p> <h3>check [-v] [--junit-xml <i>JUNIT_XML</i>] [--perf-stats-file <i>PERF_STATS_FILE</i>] <i>FILE</i> [<i>FILE</i> ...]</h3>
<p>Check some files.</p>
<p>Tell the currently running mypy daemon to check some files. This requires the daemon to already be running.</p> <dl> 
<dt><b>-v<i>,</i><b> --verbose</b></b></dt> 
<dd>Print detailed status</dd> 
<dt><b>--junit-xml</b><i> JUNIT_XML</i></dt> 
<dd>Write junit.xml to the given file</dd> 
<dt><b>--perf-stats-file</b><i> PERF_STATS_FILE</i></dt> 
<dd>Write telemetry information to the given file</dd>
</dl><h3>recheck [-v] [--junit-xml <i>JUNIT_XML</i>] [--perf-stats-file <i>PERF_STATS_FILE</i>] [--update <i>FILE</i> [<i>FILE</i> ...]] [--remove <i>FILE</i> [<i>FILE</i> ...]]</h3>
<p>Re-check the previous list of files, with optional modifications. This requires the daemon to already be running.</p> <dl> 
<dt><b>-v<i>,</i><b> --verbose</b></b></dt> 
<dd>Print detailed status</dd> 
<dt><b>--junit-xml</b><i> JUNIT_XML</i></dt> 
<dd>Write junit.xml to the given file</dd> 
<dt><b>--perf-stats-file</b><i> PERF_STATS_FILE</i></dt> 
<dd>Write telemetry information to the given file</dd>
</dl><h3>run [-v] [--junit-xml <i>JUNIT_XML</i>] [--perf-stats-file <i>PERF_STATS_FILE</i>] [--timeout <i>TIMEOUT</i>] [--log-file <i>FILE</i>] <i>ARGS</i>...</h3>
<p>Check some files, (re)starting the daemon if necessary.</p> <dl> 
<dt><b>-v<i>,</i><b> --verbose</b></b></dt> 
<dd>Print detailed status</dd> 
<dt><b>--junit-xml</b><i> JUNIT_XML</i></dt> 
<dd>Write junit.xml to the given file</dd> 
<dt><b>--perf-stats-file</b><i> PERF_STATS_FILE</i></dt> 
<dd>Write telemetry information to the given file</dd> 
<dt><b>--timeout</b><i> TIMEOUT</i></dt> 
<dd>Server shutdown timeout (in seconds)</dd> 
<dt><b>--log-file</b><i> FILE</i></dt> 
<dd>Direct daemon stdout/stderr to <i>FILE</i></dd>
</dl><h3>hang</h3>
<p>Hang for 100 seconds.</p> <h2>OPTIONS</h2> <dl> 
<dt><b><b>-h</b>, <b>--help</b></b></dt> 
<dd>Show a help message and exit.</dd> 
<dt><b><b>--status-file</b> <i>STATUS_FILE</i></b></dt> 
<dd>Status file to retrieve daemon details to.</dd> 
<dt><b><b>-V</b>, <b>--version</b></b></dt> 
<dd>Show program’s version number and exit.</dd>
</dl><h2>SEE ALSO</h2>
<p><b>mypy</b>(1)</p>
<p>Full documentation is available online at: &lt;https://mypy.readthedocs.io/en/latest/mypy_daemon.html&gt; or locally at: /usr/share/doc/mypy/html &lt;file:///usr/share/doc/mypy/html&gt; (requires <i>mypy-doc</i> package).</p> <h2>Author</h2>
<p>Jukka Lehtosalo and contributors</p>
