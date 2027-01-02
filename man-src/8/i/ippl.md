---
title: "ippl(8)"
name: "ippl"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ippl/"
description: "ippl – IP Protocols Logger"
---

<p>ippl – IP Protocols Logger</p>
 <h2>SYNOPSIS</h2>
<pre><code>ippl [-hn] [-c file-name] [--help] [--nodaemon] [--config file-name]</code></pre><h2>DESCRIPTION</h2>
<p><i>ippl</i> is an IP protocols logger. It logs incoming TCP connections, UDP datagrams and ICMP packets sent to a host.</p>
<p><i>ippl</i> is based on the well-known iplogger written by Mike Edulla. The main drawback of iplogger is that it is not (easily) configurable. <i>ippl</i> has been written keeping in mind that it should be extremely configurable and it should be easy to extend its logging capabilities.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-c file-name, --config file-name</b></dt> 
<dd>file-name specifies an alternate configuration file to use. By default, CONFIGURATION_FILE is used.  </dd> 
<dt><b>-h, --help</b></dt> 
<dd>Print a usage message on standard output and exits successfully.  </dd> 
<dt><b>-n, --nodaemon</b></dt> 
<dd>This option cause <i>ippl</i> not to place itself in the background. The log messages will be logged to standard output instead of using syslog.  </dd>
</dl> <h2>SIGNALS</h2>
<p><i>ippl</i> reacts to certain signal. An easy way to send it signals is to use the following command:</p>
<p> <br/> kill -SIGNAL `cat PID_FILE`</p>

<dl> 
<dt><b>SIGHUP</b></dt> 
<dd>This causes <i>ippl</i> to close all the open sockets and log files, reread the configuration file and restart. Note that this signal should be sent to ippl if the log files are renamed or deleted.  </dd> 
<dt><b>SIGTERM</b></dt> 
<dd><i>ippl</i> will cleanly die.  </dd> 
<dt><b>SIGINT</b></dt> 
<dd>If <i>ippl</i> has been started with th -n option, it will cleanly die.  </dd>
</dl> <h2>FILES</h2><p> /etc/ippl.conf - configuration file <br/> /usr/share/doc/ippl/* - files worth reading if you still have a question <br/> /run/ippl/ippl.pid - file containing the PID of the running ippl</p>
 <h2>SEE ALSO</h2>
<p>ippl.conf(5), RFC768, RFC791, RFC792, RFC793, RFC1413</p>
 <h2>AUTHORS</h2>
<p>Hugo Haas (hugo@larve.net) Etienne Bernard (eb@via.ecp.fr)</p>
 <h2>MAILING LISTS</h2>
<p>Two mailing lists have been setup. Send an email to listar@via.ecp.fr to subscribe to the announcement list (ippl-announce) or to the development list (ippl).</p>
 <h2>BUGS</h2>
<p>If <i>ippl</i> spends too much time resolving host names, some packets may not be logged.</p>
<p>The logclosing option logs TCP connection terminations. However, it logs terminations initiated by both ends, which is not the expected behavior.</p>
<p>Please reports any bug to ippl@via.ecp.fr</p>
