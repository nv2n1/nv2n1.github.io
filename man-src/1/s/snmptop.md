---
title: "snmptop(1)"
name: "snmptop"
section: "1"
letter: "s"
url: "/docs/linux/man/1-snmptop/"
description: "snmpps – display process table on a network entity via SNMP"
---

<p>snmpps – display process table on a network entity via SNMP</p> <h2>SYNOPSIS</h2>
<p>snmpps [COMMON OPTIONS] [-Cp] [-Ca] [-C n | m | t ] AGENT</p><p>snmptop [COMMON OPTIONS] [-Cp] [-Ca] [-C n | m | t ] AGENT</p><h2>DESCRIPTION</h2>
<p><b>snmpps</b> is a networked version of a simple <i>ps</i> command. It checks the processes on the remote machine by examining the HOST-RESOURCES-MIB's <i>hrSWRunTable</i> and the <i>hrSWRunPerfTable</i>.</p>
<p>AGENT identifies a target SNMP agent, which is instrumented to monitor the given objects. At its simplest, the AGENT specification will consist of a hostname or an IPv4 address. In this situation, the command will attempt communication with the agent, using UDP/IPv4 to port 161 of the given target host. See the <i><a href="/docs/linux/man/1-snmpcmd/">snmpcmd</a>(1)</i> manual page for a full list of the possible formats for AGENT.</p>
<p><b>snmptop</b> emulates the <i>top</i> command using SNMP. While running, the keyboard inputs of 'c', 'n', 'm', 't' switches sorting between cpu, pid, memory, or total runtime. Typing 'i' toggles hiding idle processes, while 'o' toggles hiding Os processes. Typing 'a' toggles display of hrSWRunParameters, 'p' toggles display of hrSWRunPath.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>COMMON OPTIONS</b></dt> 
<dd>Please see <i><a href="/docs/linux/man/1-snmpcmd/">snmpcmd</a>(1)</i> for a list of possible values for COMMON OPTIONS as well as their descriptions.</dd> 
<dt><b>-Cp</b></dt> 
<dd>Show hrSWRunPath in addition to hrSWRunName</dd> 
<dt><b>-Ca</b></dt> 
<dd>Show hrSWRunParameters in addition to hrSWRunName</dd> 
<dt><b>-Ct</b></dt> 
<dd>Sort display by total CPU usage</dd> 
<dt><b>-Cm</b></dt> 
<dd>Sort display by memory usage</dd> 
<dt><b>-Cn</b></dt> 
<dd>Sort display numeric by PID</dd>
</dl> <h2>EXAMPLES</h2>
<p>% snmpps -v 2c -c public localhost</p>

<pre>Index Type Status     Memory         CPU Command
    1 Appl   Wait     1.00MB        1.29 init 
  554 Appl   Wait   364.00kB        0.03 udevd 
 1813 Appl    Run     6.73MB        0.41 snmpd 
 1833 Appl   Wait     1.27MB        3.49 rsyslogd 
 1871 Appl   Wait   496.00kB       47.92 irqbalance 
 1890 Appl   Wait   648.00kB        0.62 rpcbind 
 2121 Appl   Wait     1.89MB        0.00 bash 
 2150 Appl   Wait     3.49MB        0.16 vim 
 2185 Appl   Wait   556.00kB        0.00 sleep </pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-snmpcmd/">snmpcmd</a>(1), <a href="/docs/linux/man/5-snmp-conf/">snmp.conf</a>(5)</p>
