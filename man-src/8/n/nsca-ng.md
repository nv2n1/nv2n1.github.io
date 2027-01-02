---
title: "nsca-ng(8)"
name: "nsca-ng"
section: "8"
letter: "n"
url: "/docs/linux/man/8-nsca-ng/"
description: "nsca-ng – monitoring command acceptor"
---

<p><b>nsca-ng</b> - monitoring command acceptor</p> <h2>SYNOPSIS</h2>
<p>nsca-ng [-FSs] [-b listen] [-C file] [-c file] [-l level] [-P file]</p><p>nsca-ng -h | -V</p><h2>DESCRIPTION</h2>
<p>The <b>nsca-ng</b> server makes the Nagios command file accessible from remote systems. This allows for submitting passive check results, downtimes, and many other commands to Nagios (or compatible monitoring solutions). The communication with clients is <small>TLS</small> encrypted and authenticated using pre-shared keys (as per <small>RFC</small> 4279). The <b>nsca-ng</b> server supports per-client passwords and fine-grained authorization control.</p>
<p>The server process rereads its configuration file when it receives a hangup signal <small>(SIGHUP)</small> by executing itself with the name and arguments it was started with.</p>
<p>When compiled with <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1) support, the <b>nsca-ng</b> server auto-detects whether it was socket activated. If so, it behaves as if the <b>-F</b> option was specified, while it ignores the <b>-b</b> option and the <b>listen</b> setting in the <b>nsca-ng.cfg</b>(5) file. The <b>nsca-ng</b> server supports <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1)'s <b>notify</b> process startup type as well as the <b>WatchdogSec</b> feature (see the <b><a href="/docs/linux/man/5-systemd-service/">systemd.service</a>(5)</b> manual).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-b </b><i>listen</i></dt> 
<dd>Bind to the specified <i>listen</i> address or host name. The default setting is “*”, which tells <b>nsca-ng</b> to listen on all available interfaces. A colon (“:”) followed by a service name or port number may be appended in order to override the default port (5668) used by <b>nsca-ng</b>. If this option is specified, the <b>listen</b> setting in the <b>nsca-ng.cfg</b>(5) file is ignored.</dd> 
<dt><b>-C </b><i>file</i></dt> 
<dd>Submit monitoring commands into the specified <i>file</i>. This should be the named pipe <small>(FIFO)</small> that Nagios checks for external commands to process. By default, <b>nsca-ng</b> submits commands into <i>/var/nagios/rw/nagios.cmd</i>. This option takes precedence over the <b>command_file</b> setting in the <b>nsca-ng.cfg</b>(5) file.</dd> 
<dt><b>-c </b><i>file</i></dt> 
<dd>Read the configuration from the specified <i>file</i> instead of using the default configuration file <i>/etc/nsca-ng.cfg</i>. If a directory is specified instead of a <i>file</i>, the configuration will be read from all files with a <i>.cfg</i> or <i>.conf</i> extension in this directory and all subdirectories. Symbolic links are followed.</dd> 
<dt><b>-F</b></dt> 
<dd>Don't detach from the controlling terminal, and write all messages to the standard error output (unless the <b>-s</b> option is specified).</dd> 
<dt><b>-h</b></dt> 
<dd>Print usage information to the standard output and exit.</dd> 
<dt><b>-l </b><i>level</i></dt> 
<dd>Use the specified log <i>level</i>, which must be an integer value between 0 and 5 inclusive. A value of 0 tells <b>nsca-ng</b> to generate only fatal error messages, 1 adds non-fatal error messages, 2 adds warnings, 3 additionally spits out every submitted monitoring command (plus startup and shutdown notices), 4 also logs each message sent or received at the protocol level, and 5 generates additional debug output. The default log <i>level</i> is 3. If this option is specified, the <b>log_level</b> setting in the <b>nsca-ng.cfg</b>(5) file is ignored.</dd> 
<dt><b>-P </b><i>file</i></dt> 
<dd>During startup, try to create and lock the specified <i>file</i> and write the process <small>ID</small> of the <b>nsca-ng</b> daemon into it. Bail out if another process holds a lock on the <i>file</i>. By default, no such <small>PID</small> <i>file</i> is written. This option takes precedence over the <b>pid_file</b> setting in the <b>nsca-ng.cfg</b>(5) file.</dd> 
<dt><b>-S</b></dt> 
<dd>Write all messages to the standard error output and (with the exception of startup messages) to the system logger. This option may only be specified together with the <b>-F</b> option.</dd> 
<dt><b>-s</b></dt> 
<dd>Send all messages to the system logger, except for startup messages. This is the default behaviour (unless the <b>-F</b> option is specified).</dd> 
<dt><b>-V</b></dt> 
<dd>Print version information to the standard output and exit.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/etc/nsca-ng.cfg</i></dt> 
<dd>The <b>nsca-ng.cfg</b>(5) configuration file.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>nsca-ng.cfg</b>(5), <b>send_nsca</b>(8), <b>send_nsca.cfg</b>(5)</p>
<p><i>http://www.nagios.org/developerinfo/externalcommands/</i></p> <h2>AUTHOR</h2>
<p>Holger Weiss &lt;holger@weiss.in-berlin.de&gt;</p>
