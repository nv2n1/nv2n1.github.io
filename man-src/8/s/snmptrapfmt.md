---
title: "snmptrapfmt(8)"
name: "snmptrapfmt"
section: "8"
letter: "s"
url: "/docs/linux/man/8-snmptrapfmt/"
description: "snmptrapfmt – Receive and log SNMP trap messages from a trap handler."
---

<p>snmptrapfmt – Receive and log SNMP trap messages from a trap handler.</p> <h2>SYNOPSIS</h2>
<pre><code>snmptrapfmt [-d num] [-D] [-f cfgfile]</code></pre><h2>DESCRIPTION</h2>
<p>Snmptrapfmt receives SNMP trap data through a local pipe. The trap data is written to this pipe by a SNMP trap handler which is called by <b>snmptrapd</b> (configuration is done in /etc/snmp/snmptrapd.conf) during the installation if this package. Snmptrapfmt formats the received trap data according to the specifications in the configuration file /etc/snmp/snmptrapfmt.conf (see this file for the syntax). The output of the snmptrapfmt application may be written to a log file or forwarded to the syslog daemon.</p>
<p>The option <b>-d 1</b> should be specified to enable tracing. Trace information is then written to the file /var/tmp/snmptrapfmt.trc.</p>
<p>If the option <b>-f cfgfile</b> is given, the output of the daemon is configured via the mentioned configuration file. If this option is not specified, a default output format is used.</p>
<p>If the option <b>-D</b> is given, the the program will daemonize into the background.</p>
<p>The syntax of the configuration file is explained in <b>/etc/snmp/snmptrapfmt.conf</b> !</p> <h2>FILES</h2>
<p><b>/etc/init.d/snmptrapfmt</b> is the start/stop script.</p>
<p><b>/etc/snmp/snmptrapfmt.conf</b> is the configuration file.</p>
<p><b>/var/run/snmptrapfmt.pid</b> is the PID file.</p>
<p><b>/etc/snmp/snmptrapd.conf</b> is the configuration file of the snmptrapd daemon, which calls the trap handler snmptrapfmthdlr.</p>
<p><b>/usr/sbin/snmptrapfmt</b> is the executable of the application.</p>
<p><b>/usr/sbin/snmptrapfmthdlr</b> is the executable of the trap handler.</p>
<p><b>/var/run/snmptrapfmt.p</b> is the communication pipe between the trap handler snmptrapfmthdlr and the formatter snmptrapfmt.</p>
<p><b>/var/tmp/snmptrapfmt.trc</b> is the trace file if the option -d is specified.</p>
<p><b>/var/log/snmptrapfmt.log</b> is the log file as specified in the configuration file.</p> <h2>SEE ALSO</h2>
<p>snmptrapfmthdlr(8), syslog(8), <a href="/docs/linux/man/5-variables/">variables</a>(5), RFC 1155, RFC 1156, RFC 1157, SNMP Security Internet Drafts</p>
