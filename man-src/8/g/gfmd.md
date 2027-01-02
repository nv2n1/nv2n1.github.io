---
title: "gfmd(8)"
name: "gfmd"
section: "8"
letter: "g"
url: "/docs/linux/man/8-gfmd/"
description: "gfmd – Gfarm metadata server"
---

<p>gfmd – Gfarm metadata server</p> <h2>SYNOPSIS</h2>
<pre><code>gfmd [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>gfmd</b> is a Gfarm filesystem metadata server for accessing the filesystem metadata of the Gfarm filesystem. <b>gfmd</b> must be running on a metadata server node in advance.</p>
<p>It is possible for <b>gfmd</b> to be executed as a non-privileged user process, although only the user that executes the <b>gfmd</b> can be authenticated. Other users cannot use it. For details, see SETUP.private.en document</p>
<p>To access gfmd, the hostname and the port number should be specified by the metadb_server_host and metadb_server_port statements, respectively, in ~/.gfarm2rc or in %%SYSCONFDIR%%/gfarm2.conf on a client node.</p> <h2>OPTIONS</h2>
<p><b>-F</b> <i>log-file</i></p>
<p>Specifies a log file.</p>
<p><b>-L</b> <i>log-level</i></p>
<p>Specifies a log priority level. The log output, which priority is higher or equal to this level, will be sent to syslog or standard error. Please refer gfarm2.conf(5) for the priority levels which can be specified by this option.</p>
<p><b>-P</b> <i>pid-file</i></p>
<p>Specifies a file name to be used to record the process ID of gfmd.</p>
<p><b>-S</b></p>
<p>Runs as slave forcedly, even if the gfmd is set to default master.</p>
<p><b>-d</b></p>
<p>Specifies the debug mode. With the -d option, gfmd runs as a foreground process, not a daemon.</p><p>If this option is specified and <b>-L</b> is not specified, the log level is set to &quot;debug&quot;.</p> <p><b>-f</b> <i>config-file</i></p>
<p>Specifies a configuration file that is read instead of the default configuration file.</p>
<p><b>-p</b> <i>port</i></p>
<p>Specifies a port number to be used by gfmd.</p>
<p><b>-s</b> <i>syslog-facility</i></p>
<p>Specifies a syslog facility to report errors encountered by gfmd. By default, local0 is used.</p>
<p><b>-t</b></p>
<p>Enables an audit log feature for file creation, modification and removal.</p>
<p><b>-v</b></p>
<p>Makes gfmd output verbose log message on authentication. This is useful, when one has to resolve an issue about GSI authenticaion.</p>
<p><b>-?</b></p>
<p>Displays a list of command options.</p> <h2>FILES</h2>
<p>%%SYSCONFDIR%%/gfmd.conf</p>
<p>configuration file</p> <h2>SEE ALSO</h2>
<p><b>gfarm2.conf</b>(5)</p>
