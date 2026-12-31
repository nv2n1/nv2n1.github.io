---
title: "teamd(8)"
name: "teamd"
section: "8"
letter: "t"
url: "/docs/linux/man/8-teamd/"
description: "teamd – team network device control daemon"
---

<p>teamd – team network device control daemon</p> <h2>SYNOPSIS</h2>
<pre><code>teamd -k [-p pid_file] [-g]
teamd -e [-p pid_file] [-g]
teamd -c config_text [-p pid_file] [-gdrD] [-Z address]
teamd -f config_file [-p pid_file] [-gdrD] [-Z address]
teamd -h|-V</code></pre><h2>DESCRIPTION</h2>
<p>teamd is a daemon to control a given team network device, during runtime, as a puppeteer controls a puppet. It uses libteam to communicate with the kernel team device instance via Netlink sockets. The behaviour depends on the selected runner and its configuration. This daemon is part of the libteam project.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Print help text to console and exit.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Print version information to console and exit.</dd> 
<dt><b>-d, --daemonize</b></dt> 
<dd>Daemonize after startup.</dd> 
<dt><b>-k, --kill</b></dt> 
<dd>Kill running daemon instance.</dd> 
<dt><b>-e, --check</b></dt> 
<dd>Return 0 if a daemon is already running.</dd> 
<dt><b>-f </b><i>filename</i><b>, --config-file </b><i>filename</i></dt> 
<dd>Load the specified configuration file.</dd> 
<dt><b>-c </b><i>text</i><b>, --config </b><i>text</i></dt> 
<dd>Use given JSON format configuration string. If this option is present then -f option will be ignored.</dd> 
<dt><b>-p </b><i>filename</i><b>, --pid-file </b><i>filename</i></dt> 
<dd>Use the specified PID file.</dd> 
<dt><b>-g, --debug</b></dt> 
<dd>Turns on debugging messages. Repeating the option increases verbosity.</dd> 
<dt><b>-l, --log-output</b></dt> 
<dd>Force teamd log output to stdout, stderr or syslog.</dd> 
<dt><b>-r, --force-recreate</b></dt> 
<dd>Force team device recreation in case it already exists.</dd> 
<dt><b>-o, --take-over</b></dt> 
<dd>Take over the device if it already exists.</dd> 
<dt><b>-N, --no-quit-destroy</b></dt> 
<dd>This option also ensures that the team device is not removed after teamd finishes.</dd> 
<dt><b>-t </b><i>devicename</i><b>, --team-dev </b><i>devicename</i></dt> 
<dd>Use the specified team device name (overrides &quot;device&quot; key in the configuration).</dd> 
<dt><b>-n, --no-ports</b></dt> 
<dd>Start without ports, even if they are listed in the configuration.</dd> 
<dt><b>-D, --dbus-enable</b></dt> 
<dd>Enable D-Bus interface.</dd> 
<dt><b>-Z </b><i>address</i><b>, --zmq-enable </b><i>address</i></dt> 
<dd>Enable ZMQ interface. Possible address formats are &quot;tcp://ip:port&quot;, &quot;ipc://path&quot; and others. Detailed description of ZMQ library is in page http://zguide.zeromq.org/page:all.</dd> 
<dt><b>-U, --usock-enable</b></dt> 
<dd>Enable UNIX domain socket interface. This is enabled by default.</dd> 
<dt><b>-u, --usock-disable</b></dt> 
<dd>Disable UNIX domain socket interface.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-teamdctl/">teamdctl</a></b>(8), <b><a href="/docs/linux/man/5-teamd-conf/">teamd.conf</a></b>(5), <b><a href="/docs/linux/man/8-teamnl/">teamnl</a></b>(8), <b><a href="/docs/linux/man/1-bond2team/">bond2team</a></b>(1)</p> <h2>AUTHOR</h2>
<p>Jiri Pirko is the original author and current maintainer of libteam.</p>
