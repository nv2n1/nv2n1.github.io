---
title: "gfsd(8)"
name: "gfsd"
section: "8"
letter: "g"
url: "/docs/linux/man/8-gfsd/"
description: "gfsd – Gfarm filesystem daemon"
---

<p>gfsd – Gfarm filesystem daemon</p> <h2>SYNOPSIS</h2>
<pre><code>gfsd [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>gfsd</b> is a filesystem daemon for the Gfarm filesystem, which runs on every filesystem node, usually, with root privileges.</p>
<p><b>gfsd</b> provides remote file operations with access control in the Gfarm filesystem as well as user authentication, file replication, and node resource status monitoring.</p>
<p>It is possible for <b>gfsd</b> to be executed as a non-privileged user process, although only the user that executes the <b>gfsd</b> can be authenticated. Other users cannot use it. For details, see SETUP.private.en document.</p> <h2>OPTIONS</h2>
<p><b>-F</b> <i>log-file</i></p>
<p>Specifies a log file.</p>
<p><b>-L</b> <i>log-level</i></p>
<p>Specifies a log priority level. The log output, which priority is higher or equal to this level, will be sent to syslog or standard error. Please refer gfarm2.conf(5) for the priority levels which can be specified by this option.</p>
<p><b>-P</b> <i>pid-file</i></p>
<p>Specifies a file name which records the process ID of gfsd.</p>
<p><b>-c</b></p>
<p>When starting up, gfsd investigates all files stored in a spool directory. This option is useful when a hostname of a file system node is changed. Valid file copies will be registered to the metadata server.</p><p>When the <b>-c</b> option is specified twice (or the <b>-cc</b> option), invalid file copies that are not registered in the metadata server are deleted.</p>
<p>When the <b>-c</b> option is specified three times (or the <b>-ccc</b> option), invalid file copies that are not registered in the metadata server are moved to the lost+found directory in the Gfarm file system. Furthermore, invalid metadata pointing to a missing file copy of the file system node are deleted. This is the default behavior.</p> <p><b>-d</b></p>
<p>Specifies the debug mode. With the -d option, gfsd runs as a foreground process, not a daemon.</p><p>If this option is specified and <b>-L</b> is not specified, the log level is set to &quot;debug&quot;.</p> <p><b>-f</b> <i>config-file</i></p>
<p>Specifies a configuration file that is read instead of the default configuration file.</p>
<p><b>-h</b> <i>hostname</i></p>
<p>Specifies my own canonical host name.</p>
<p><b>-l</b> <i>IP-address</i></p>
<p>Specifies the IP address from which the gfsd accepts TCP and UDP requests. The default address is all IP addresses of the host. This option is useful to invoke multiple instances of gfsd to provide multiple spool directories on the host.</p>
<p><b>-r</b> <i>directory</i></p>
<p>Specifies a spool directory for a Gfarm filesystem on this filesystem node. This option can be specified multiple times to specify multiple spool directories up to five.</p>
<p><b>-s</b> <i>syslog-facility</i></p>
<p>Specifies a syslog facility to report errors by gfsd. By default, local0 is used.</p>
<p><b>-v</b></p>
<p>Makes gfsd output verbose log message on authentication. This is useful, when one has to resolve an issue about GSI authenticaion.</p>
<p><b>-?</b></p>
<p>Displays a list of command options.</p> <h2>FILES</h2>
<p>%%SYSCONFDIR%%/gfarm2.conf</p>
<p>configuration file</p> <h2>SEE ALSO</h2>
<p><b>gfarm2.conf</b>(5)</p>
