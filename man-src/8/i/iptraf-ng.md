---
title: "iptraf-ng(8)"
name: "iptraf-ng"
section: "8"
letter: "i"
url: "/docs/linux/man/8-iptraf-ng/"
description: "iptraf – Interactive Colorful IP LAN Monitor"
---

<p>iptraf – Interactive Colorful IP LAN Monitor</p> <h2>SYNOPSIS</h2>
<pre><code>iptraf-ng { [ -f ] [ { -i iface |
    -g | -d iface | -s iface | -z
    iface | -l iface } [ -t timeout ] [
    -B [ -L logfile ] ] ] | [ -h ] }</code></pre><h2>DESCRIPTION</h2>
<p><b>iptraf-ng</b> is an ncurses-based IP LAN monitor that generates various network statistics including TCP info, UDP counts, ICMP and OSPF information, Ethernet load info, node stats, IP checksum errors, and others.</p>
<p>If the <b>iptraf-ng</b> command is issued without any command-line options, the program comes up in interactive mode, with the various facilities accessed through the main menu.</p>
 <h2>OPTIONS</h2>
<p>These options can also be supplied to the command:</p>
<dl> 
<dt><b>-i </b><i>iface</i></dt> 
<dd>immediately start the IP traffic monitor on the specified interface, or all interfaces if &quot;-i all&quot; is specified</dd> 
<dt><b>-g</b></dt> 
<dd>immediately start the general interface statistics</dd> 
<dt><b>-d </b><i>iface</i></dt> 
<dd>allows you to immediately start the detailed on the indicated interface (iface)</dd> 
<dt><b>-s </b><i>iface</i></dt> 
<dd>allows you to immediately monitor TCP and UDP traffic on the specified interface (iface)</dd> 
<dt><b>-z </b><i>iface</i></dt> 
<dd>shows packet counts by size on the specified interface</dd> 
<dt><b>-l </b><i>iface</i></dt> 
<dd>start the LAN station monitor on the specified interface, or all LAN interfaces if &quot;-l all&quot; is specified</dd> 
<dt><b>-t </b><i>timeout</i></dt> 
<dd>tells IPTraf-ng to run the specified facility for only <i>timeout</i> minutes. This option is used only with one of the above parameters.</dd> 
<dt><b>-B</b></dt> 
<dd>redirect standard output to /dev/null, closes standard input, and forks the program into the background. Can be used only with one of the facility invocation parameters above. Send the backgrounded process a USR2 signal to terminate.</dd> 
<dt><b>-L logfile</b></dt> 
<dd>allows you to specify an alternate log file name. The default log file name is based on either the interface selected (detailed interface statistics, TCP/UDP service statistics, packet size breakdown), or the instance of the facility (IP traffic monitor, LAN station monitor). If a path is not specified, the log file is placed in <b>/var/log/iptraf-ng</b></dd> 
<dt><b>-f</b></dt> 
<dd>clears all locks and counters, causing this instance of IPTraf-ng to think it's the first one running. This should only be used to recover from an abnormal termination or system crash.</dd> 
<dt><b>-h</b></dt> 
<dd>shows a command summary</dd>
</dl> <h2>SIGNALS</h2><p> SIGUSR1 - rotates log files while program is running <br/> SIGUSR2 - terminates an IPTraf-ng process running in the background.</p>
 <h2>FILES</h2><p> /var/log/iptraf-ng/*.log - log file <br/> /var/lib/iptraf-ng/* - important IPTraf-ng data files</p>
 <h2>SEE ALSO</h2><p> Documentation/* - complete documentation written by the author</p>
 <h2>AUTHOR</h2>
<p>Gerard Paul Java (riker@mozcom.com)</p>
 <h2>MANUAL AUTHOR</h2>
<p>Frederic Peters (fpeters@debian.org), using iptraf-ng -h General manual page modifications by Gerard Paul Java (riker@mozcom.com), Phil Cameron (pcameron@redhat.com)</p>
