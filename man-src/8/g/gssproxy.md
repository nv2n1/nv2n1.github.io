---
title: "gssproxy(8)"
name: "gssproxy"
section: "8"
letter: "g"
url: "/docs/linux/man/8-gssproxy/"
description: "gssproxy – GssProxy Daemon"
---

<p>gssproxy – GssProxy Daemon</p> <h2>SYNOPSIS</h2>
<pre><code>gssproxy [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>gssproxy</b> provides a daemon to manage access to GSSAPI credentials.</p>
<p><b>gssproxy</b> consists of the <b>gssproxy</b> daemon (configured by the <b><a href="/docs/linux/man/5-gssproxy-conf/">gssproxy.conf</a></b>(5) file) and a GSSAPI interposer plugin (<b><a href="/docs/linux/man/8-gssproxy-mech/">gssproxy-mech</a></b>(8)).</p> <h2>OPTIONS</h2>
<p><b>-D</b>,<b>--daemon</b></p>
<p>Become a daemon after starting up.</p>
<p><b>-c</b>,<b>--config</b></p>
<p>Specify a config file to use as the main config file (read before the rest of the config directory). The default is to use the file /etc/gssproxy/gssproxy.conf. For reference on the config file syntax and options, consult the <b><a href="/docs/linux/man/5-gssproxy-conf/">gssproxy.conf</a></b>(5) manual page.</p>
<p><b>-C</b>,<b>--configdir</b></p>
<p>Specify a non-default config dir. Files named of the form &quot;##-foo.conf&quot; (that is, beginning with two digits and a dash, and ending in &quot;.conf&quot;) will be read in numeric order from this directory, in addition to the config file itself. The default is /etc/gssproxy. For reference on the config file syntax and options, consult the <b><a href="/docs/linux/man/5-gssproxy-conf/">gssproxy.conf</a></b>(5) manual page.</p>
<p><b>-d</b>,<b>--debug</b></p>
<p>Turn on debugging. This option is identical to --debug-level=1.</p>
<p><b>--debug-level=</b></p>
<p>Turn on debugging at the specified level. 0 corresponds to no logging, while 1 turns on basic debug logging. Level 2 increases verbosity, including more detailed credential verification.</p><p>At level 3 and above, KRB5_TRACE output is logged. If KRB5_TRACE was already set in the execution environment, trace output is sent to its value instead.</p> <p><b>-i</b>,<b>--interactive</b></p>
<p>Run in the foreground, don't become a daemon.</p>
<p><b>-u</b>,<b>--userproxy</b></p>
<p>Run gssproxy in userproxy mode. This mode ignores configuration files, and listens on a socket in $XDG_RUNTIME_DIR/gssproxy/default.sock instead. See the project documentation for more information on the behavior of this mode.</p>
<p><b>-s</b>,<b>--socket</b></p>
<p>Specify a custom default socket name. This socket will be used by all sections that do not define an explicit socket.</p>
<p><b>--syslog-status</b></p>
<p>Enable additional logging to syslog.</p>
<p><b>--version</b></p>
<p>Print version number and exit.</p> <h2>SIGNALS</h2>
<p>SIGTERM/SIGINT</p>
<p>Informs the GssProxy to gracefully terminate all of its child processes and then shut down.</p>
<p>SIGHUP</p>
<p>Request a reload of all configuration for gssproxy. If there is an error in the configuration files, the existing configuration will not be replaced; if there is a problem applying the new configuration, gssproxy will exit.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-gssproxy-conf/">gssproxy.conf</a></b>(5) and <b><a href="/docs/linux/man/8-gssproxy-mech/">gssproxy-mech</a></b>(8).</p> <h2>AUTHORS</h2>
<p><b>GSS-Proxy - http://fedorahosted.org/gss-proxy</b></p>
