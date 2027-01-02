---
title: "thin(1)"
name: "thin"
section: "1"
letter: "t"
url: "/docs/linux/man/1-thin/"
description: "thin – fast and very simple Ruby web server"
---

<p>thin – fast and very simple Ruby web server</p> <h2>SYNOPSIS</h2>
<pre><code>thin [options] start|stop|restart|config|install</code></pre><h2>DESCRIPTION</h2> <h3>Server options:</h3>
<dl> 
<dt><b>-a</b>, <b>--address</b> HOST</dt> 
<dd>bind to HOST address (default: 0.0.0.0)</dd> 
<dt><b>-p</b>, <b>--port</b> PORT</dt> 
<dd>use PORT (default: 3000)</dd> 
<dt><b>-S</b>, <b>--socket</b> FILE</dt> 
<dd>bind to unix domain socket</dd> 
<dt><b>-y</b>, <b>--swiftiply</b> [KEY]</dt> 
<dd>Run using swiftiply</dd> 
<dt><b>-A</b>, <b>--adapter</b> NAME</dt> 
<dd>Rack adapter to use (default: autodetect) (rack, rails, ramaze, merb, file)</dd> 
<dt><b>-R</b>, <b>--rackup</b> FILE</dt> 
<dd>Load a Rack config file instead of Rack adapter</dd> 
<dt><b>-c</b>, <b>--chdir</b> DIR</dt> 
<dd>Change to dir before starting</dd> 
<dt><b>--stats</b> PATH</dt> 
<dd>Mount the Stats adapter under PATH</dd>
</dl> <h3>SSL options:</h3>
<dl> 
<dt><b>--ssl</b></dt> 
<dd>Enables SSL</dd> 
<dt><b>--ssl-key-file</b> PATH</dt> 
<dd>Path to private key</dd> 
<dt><b>--ssl-cert-file</b> PATH</dt> 
<dd>Path to certificate</dd> 
<dt><b>--ssl-disable-verify</b></dt> 
<dd>Disables (optional) client cert requests</dd> 
<dt><b>--ssl-version</b> VERSION</dt> 
<dd>TLSv1, TLSv1_1, TLSv1_2</dd> 
<dt><b>--ssl-cipher-list</b> STRING</dt> 
<dd>Example: HIGH:!ADH:!RC4:-MEDIUM:-LOW:-EXP:-CAMELLIA</dd>
</dl> <h3>Adapter options:</h3>
<dl> 
<dt><b>-e</b>, <b>--environment</b> ENV</dt> 
<dd>Framework environment (default: development)</dd> 
<dt><b>--prefix</b> PATH</dt> 
<dd>Mount the app under PATH (start with /)</dd>
</dl> <h3>Daemon options:</h3>
<dl> 
<dt><b>-d</b>, <b>--daemonize</b></dt> 
<dd>Run daemonized in the background</dd> 
<dt><b>-l</b>, <b>--log</b> FILE</dt> 
<dd>File to redirect output (default: <i>/build/thin-CuVEDH/thin-1.8</i>.2+git20250216.de6b618/log/thin.log)</dd> 
<dt><b>-P</b>, <b>--pid</b> FILE</dt> 
<dd>File to store PID (default: tmp/pids/thin.pid)</dd> 
<dt><b>-u</b>, <b>--user</b> NAME</dt> 
<dd>User to run daemon as (use with <b>-g</b>)</dd> 
<dt><b>-g</b>, <b>--group</b> NAME</dt> 
<dd>Group to run daemon as (use with <b>-u</b>)</dd> 
<dt><b>--tag</b> NAME</dt> 
<dd>Additional text to display in process listing</dd>
</dl> <h3>Cluster options:</h3>
<dl> 
<dt><b>-s</b>, <b>--servers</b> NUM</dt> 
<dd>Number of servers to start</dd> 
<dt><b>-o</b>, <b>--only</b> NUM</dt> 
<dd>Send command to only one server of the cluster</dd> 
<dt><b>-C</b>, <b>--config</b> FILE</dt> 
<dd>Load options from config file</dd> 
<dt><b>--all</b> [DIR]</dt> 
<dd>Send command to each config files in DIR</dd> 
<dt><b>-O</b>, <b>--onebyone</b></dt> 
<dd>Restart the cluster one by one (only works with restart command)</dd> 
<dt><b>-w</b>, <b>--wait</b> NUM</dt> 
<dd>Maximum wait time for server to be started in seconds (use with <b>-O</b>)</dd>
</dl> <h3>Tuning options:</h3>
<dl> 
<dt><b>-b</b>, <b>--backend</b> CLASS</dt> 
<dd>Backend to use, full classname</dd> 
<dt><b>-t</b>, <b>--timeout</b> SEC</dt> 
<dd>Request or command timeout in sec (default: 30)</dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>Force the execution of the command</dd> 
<dt><b>--max-conns</b> NUM</dt> 
<dd>Maximum number of open file descriptors (default: 1024) Might require sudo to set higher than 1024</dd> 
<dt><b>--max-persistent-conns</b> NUM</dt> 
<dd>Maximum number of persistent connections (default: 100)</dd> 
<dt><b>--threaded</b></dt> 
<dd>Call the Rack application in threads [experimental]</dd> 
<dt><b>--threadpool-size</b> NUM</dt> 
<dd>Sets the size of the EventMachine threadpool. (default: 20)</dd> 
<dt><b>--no-epoll</b></dt> 
<dd>Disable the use of epoll</dd>
</dl> <h3>Common options:</h3>
<dl> 
<dt><b>-r</b>, <b>--require</b> FILE</dt> 
<dd>require the library</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Silence all logging</dd> 
<dt><b>-D</b>, <b>--debug</b></dt> 
<dd>Enable debug logging</dd> 
<dt><b>-V</b>, <b>--trace</b></dt> 
<dd>Set tracing on (log raw request/response)</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show this message</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Show version</dd>
</dl> <h2>SEE ALSO</h2>
<p>The full documentation for <b>thin</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>thin</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info thin</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
