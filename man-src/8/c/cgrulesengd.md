---
title: "cgrulesengd(8)"
name: "cgrulesengd"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cgrulesengd/"
description: "cgrulesengd – control group rules daemon"
---

<p>cgrulesengd – control group rules daemon</p>
 <h2>SYNOPSIS</h2>
<pre><code>cgrulesengd [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>cgrulesengd</b> is a daemon, which distributes processes to control groups. When any process changes its effective UID or GID, <b>cgrulesengd</b> inspects the list of rules loaded from the <i>cgrules.conf</i> file and files in <i>cgrules.d</i> (see <b>cgrules.d</b> (5) for potential conflicts) directory and moves the process to the appropriate control group.</p>
<p>The list of rules is read during the daemon startup and cached in the daemon's memory. The daemon reloads the list of rules when it receives SIGUSR2 signal. The daemon reloads the list of templates when it receives SIGUSR1 signal.</p>
<p>The daemon opens a standard unix socket to receive 'sticky' requests from <b>cgexec</b>.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h|--help</b></dt> 
<dd>Display help.</dd> 
<dt><b>-f &lt;path&gt;|--logfile=&lt;path&gt;</b></dt> 
<dd>Write log messages to the given log file. When '-' is used as &lt;path&gt;, log messages are written to the standard output. If '<b>-f</b>' and '<b>-s</b>' are used together, the logs are sent to both destinations.  </dd> 
<dt><b>-s[facility]|--syslog=[facility]</b></dt> 
<dd>Write log messages to syslog. The default facility is DAEMON. If '<b>-f</b>' and '<b>-s</b>' are used together, the logs are sent to both destinations.</dd> 
<dt><b>-n|--nodaemon</b></dt> 
<dd>Don't fork the daemon, stay in the foreground.</dd> 
<dt><b>-v|--verbose</b></dt> 
<dd>Display more log messages. This option can be used three times to enable more verbose log messages.</dd> 
<dt><b>-q|--quiet</b></dt> 
<dd>Display less log messages.</dd> 
<dt><b>-Q|--nolog</b></dt> 
<dd>Disable logging.</dd> 
<dt><b>-d|--debug</b></dt> 
<dd>Equivalent to '-nvvvf -', i.e. don't fork the daemon, display all log messages and write them to the standard output.</dd> 
<dt><b>-u &lt;user&gt;|--socket-user=&lt;user&gt;</b></dt> 
<dd><b>-g &lt;group&gt;|--socket-group=&lt;group&gt;</b> Set the owner of cgrulesengd socket. Assumes that <b>cgexec</b> runs with proper suid permissions so it can write to the socket when <b>cgexec</b> --sticky is used.  </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>CGROUP_LOGLEVEL</b></dt> 
<dd>controls verbosity of the tool. Allowed values are <b>DEBUG</b>, <b>INFO</b>, <b>WARNING</b> or <b>ERROR</b>.  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>/etc/cgrules.conf</b></dt> 
<dd>default libcgroup configuration file  </dd> 
<dt><b>/etc/cgrules.d</b></dt> 
<dd>default libcgroup configuration files directory  </dd> 
<dt><b>/etc/cgconfig.conf</b></dt> 
<dd>default templates file  </dd> 
<dt><b>/etc/cgconfig.d</b></dt> 
<dd>default templates directory  </dd>
</dl> <h2>SEE ALSO</h2>
<p>cgrules.conf (5), cgrules.d (5)</p>
