---

title: "simplevisor(1)"
name: "simplevisor"
section: "1"
letter: "s"
url: "/docs/linux/man/1-simplevisor/"
description: "simplevisor 1.2 – simple daemons supervisor"
---

<p> simplevisor 1.2 &#8211; simple daemons supervisor </p>
<h2>SYNOPSIS</h2>
<p> <code>simplevisor</code> [&#8211;conf CONF][&#8211;conftype CONFTYPE][&#8211;daemon][&#8211;interval INTERVAL][-h][&#8211;log LOG][&#8211;logfile LOGFILE][&#8211;loglevel LOGLEVEL][&#8211;logname LOGNAME][-p PIDFILE][&#8211;store STORE][&#8211;version] command [path]</p>
<h2>DESCRIPTION</h2>
<p> Simplevisor is a simple daemons supervisor, it is inspired by Erlang OTP and it can supervise hierarchies of services. </p>
<p> COMMANDS </p>
<p> If a path is given or only one service entry is given: </p>
<p> for a given X command<br/>
&nbsp;run the service X command where service is the only entry provided<br/>
&nbsp;or the entry identified by its path </p>
<p> If a path is given and the root entry is a supervisor: </p>
<p> restart_child<br/>
&nbsp;tell a running simplevisor process to restart the child identified<br/>
&nbsp;by the given path;&nbsp;it is different from the restart command as<br/>
&nbsp;described above because, this way, we are sure that the running<br/>
&nbsp;simplevisor will not attempt to check/start/stop the child while<br/>
&nbsp;we restart it </p>
<p> If a path is not given and the root entry is a supervisor: </p>
<p> start<br/>
&nbsp;start the simplevisor process which start the supervision.<br/>
&nbsp;It can be used with &#8211;daemon if you want it as daemon </p>
<p> stop<br/>
&nbsp;stop the simplevisor process and all its children, if running </p>
<p> status<br/>
&nbsp;return the status of the simplevisor process </p>
<p> check<br/>
&nbsp;return the comparison between the expected state and the actual state.<br/>
&nbsp;0 -&gt;&nbsp;everything is fine<br/>
&nbsp;1 -&gt;&nbsp;warning, not expected </p>
<p> single<br/>
&nbsp;execute one cycle of supervision and exit.<br/>
&nbsp;Useful to be run in a cron script </p>
<p> wake_up<br/>
&nbsp;tell a running simplevisor process to wake up and supervise </p>
<p> stop_supervisor<br/>
&nbsp;only stop the simplevisor process but not the children </p>
<p> stop_children<br/>
&nbsp;only stop the children but not the simplevisor process </p>
<p> check_configuration<br/>
&nbsp;only check the configuration file </p>
<p> pod<br/>
&nbsp;generate pod format help to be used by pod2man to generate man page </p>
<p> rst<br/>
&nbsp;generate rst format help to be used in the web doc </p>
<p> help<br/>
&nbsp;same as -h/&#8211;help, print help page</p>
<h2>OPTIONS</h2>
<p> <code>positional arguments:</code> </p>
<dl>
<dd> <code>command</code> check, check_configuration, help, pod, restart, restart_child, rst, single, start, status, stop, stop_children, stop_supervisor, wake_up </dd>
<p> <code>path</code> path to a service, subset of commands available: start, stop, status, check, restart</dl>
<p> <code>optional arguments:</code> </p>
<dl>
<dd> <code>--conf </code><code>CONF</code> configuration file </dd>
<p> <code>--conftype </code><code>CONFTYPE</code> configuration file type (default: apache) </p>
<p> <code>--daemon</code> daemonize, ONLY with start </p>
<p> <code>--interval </code><code>INTERVAL</code> interval to wait between supervision cycles (default: 60) </p>
<p> <code>-h, --help</code> print the help page </p>
<p> <code>--log </code><code>LOG</code> available: null, file, syslog, stdout (default: stdout) </p>
<p> <code>--logfile </code><code>LOGFILE</code> log file, ONLY for file </p>
<p> <code>--loglevel </code><code>LOGLEVEL</code> log level (default: warning) </p>
<p> <code>--logname </code><code>LOGNAME</code> log name (default: simplevisor) </p>
<p> <code>-p, --pidfile </code><code>PIDFILE</code> the pidfile </p>
<p> <code>--store </code><code>STORE</code> file where to store the state, it is not mandatory, however recommended to store the simplevisor nodes status between restarts </p>
<p> <code>--version</code> print the program version</dl>
<h2>EXAMPLES</h2>
<p> Create and edit the main configuration file: </p>
<pre>
    ## look for simplevisor.conf.example in the examples.
</pre>
<p> Run it: </p>
<pre>
    simplevisor --conf /path/to/simplevisor.conf start
</pre>
<p> to run it in daemon mode: </p>
<pre>
    simplevisor --conf /path/to/simplevisor.conf --daemon start
</pre>
<p> For other commands: </p>
<pre>
    simplevisor --help
</pre>
<p> Given the example configuration, to start the httpd service: </p>
<pre>
    simplevisor --conf /path/to/simplevisor.conf start svisor1/httpd
</pre>
<h2>AUTHOR</h2>
<p> Massimo Paladin &lt;massimo.paladin [at] gmail.com&gt; </p>
<p> Copyright (C) CERN 2013-2016 </p>
