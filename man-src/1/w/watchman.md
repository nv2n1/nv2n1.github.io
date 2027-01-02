---
title: "watchman(1)"
name: "watchman"
section: "1"
letter: "w"
url: "/docs/linux/man/1-watchman/"
description: "watchman – a file watching service"
---

<p>watchman – a file watching service</p>
 <h2>SYNOPSIS</h2>
<pre><code>watchman [--OPTION ...] COMMAND</code></pre><h2>DESCRIPTION</h2>
<p><b>watchman</b> can recursively watch one or more directory trees (also referred to as roots). Watchman does not follow symlinks; it knows they exist, but they show up the same as any other file in its reporting and it will wait for a root to settle down before it will start to trigger notifications or command execution. Watchman is conservative, preferring to err on the side of caution; it considers files to be freshly changed when you start to watch them or when it is unsure. You can query a root for file changes since you last checked, or the current state of the tree. Watchman allows you to subscribe to file changes that occur in a root.</p>
 <h2>USAGE</h2>
<p>The following example establishes a watch on a source directory and then sets up a trigger named buildme that will run a tool named minify-css whenever a CSS file is changed. The tool will be passed a list of the changed filenames.</p>

<dl> 
 
<dd>watchman watch ~/src</dd>
</dl>
<p>the single quotes around '*.css' are important:</p>
<dl> 
 
<dd>watchman -- trigger ~/src buildme '*.css' -- minify-css</dd>
</dl>
<p>The output for buildme will land in the Watchman log file unless you send it somewhere else. To use</p>
<p><b>OPTIONS</b></p>
<p><b>-h, --help</b></p>
<dl> 
 
<dd>Show this help</dd>
</dl>
<p><b>--inetd</b></p>
<dl> 
 
<dd>Spawning from an inetd style supervisor</dd>
</dl>
<p><b>-v, --version</b></p>
<dl> 
 
<dd>Show version number</dd>
</dl>
<p><b>-U, --sockname=PATH</b></p>
<dl> 
 
<dd>Specify alternate sockname</dd>
</dl>
<p><b>-o, --logfile=PATH</b></p>
<dl> 
 
<dd>Specify path to logfile</dd>
</dl>
<p><b>--log-level</b></p>
<dl> 
 
<dd>set the log level (0 = off, default is 1, verbose = 2)</dd>
</dl>
<p><b>--pidfile=PATH</b></p>
<dl> 
 
<dd>Specify path to pidfile</dd>
</dl>
<p><b>-p, --persistent</b></p>
<dl> 
 
<dd>Persist and wait for further responses</dd>
</dl>
<p><b>-n, --no-save-state</b></p>
<dl> 
 
<dd>Don't save state between invocations</dd>
</dl>
<p><b>--statefile=PATH</b></p>
<dl> 
 
<dd>Specify path to file to hold watch and trigger state</dd>
</dl>
<p><b>-j, --json-command</b></p>
<dl> 
 
<dd>Instead of parsing CLI arguments, take a single json object from stdin</dd>
</dl>
<p><b>--output-encoding=ARG</b></p>
<dl> 
 
<dd>CLI output encoding. json (default) or bser</dd>
</dl>
<p><b>--server-encoding=ARG</b></p>
<dl> 
 
<dd>CLI&lt;-&gt;server encoding. bser (default) or json</dd>
</dl>
<p><b>-f, --foreground</b></p>
<dl> 
 
<dd>Run the service in the foreground</dd>
</dl>
<p><b>--no-pretty</b></p>
<dl> 
 
<dd>Don't pretty print JSON</dd>
</dl>
<p><b>--no-spawn</b></p>
<dl> 
 
<dd>Don't try to start the service if it is not available</dd>
</dl>
<p><b>--no-local</b></p>
<dl> 
 
<dd>When no-spawn is enabled, don't try to handle request in client mode if service is unavailable</dd>
</dl>

<p><b>AVAILABLE COMMANDS</b></p>
<p> <br/> clock <br/> debug-ageout <br/> debug-contenthash <br/> debug-drop-privs <br/> debug-get-subscriptions <br/> debug-poison <br/> debug-recrawl <br/> debug-set-subscriptions-paused <br/> debug-show-cursors <br/> find <br/> flush-subscriptions <br/> get-config <br/> get-pid <br/> get-sockname <br/> list-capabilities <br/> log <br/> log-level <br/> query <br/> shutdown-server <br/> since <br/> state-enter <br/> state-leave <br/> subscribe <br/> trigger <br/> trigger-del <br/> trigger-list <br/> unsubscribe <br/> version <br/> watch <br/> watch-del <br/> watch-del-all <br/> watch-list <br/> watch-project</p>
 <h2>SEE ALSO</h2>
<p>watchman-wait(1), watchman-make(1)</p>
<p>For more information, please refer <a href="http://facebook.github.io/watchman/docs/cli-options.html">the online documentation</a></p>
