---
title: "snmpping(1)"
name: "snmpping"
section: "1"
letter: "s"
url: "/docs/linux/man/1-snmpping/"
description: "snmpping – command an agent to ping a remote host"
---

<p>snmpping – command an agent to ping a remote host</p> <h2>SYNOPSIS</h2>
<pre><code>snmpget [COMMON OPTIONS] AGENT DESTINATION</code></pre><h2>DESCRIPTION</h2>
<p><b>snmping</b> is an SNMP application that uses the DISMAN-PING-MIB to perform remote pings from the specified <i>AGENT</i> to the remote <i>DESTINATION</i>.</p>
<p>The local host will send SNMPSET commands to the <i>AGENT</i> which, if accepted will then ping the <i>DESTINATION</i>.</p>
<p><b>snmpping</b> will then poll the <i>AGENT</i> to obtain the ping results.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-Cc</b><i>pings</i></dt> 
<dd>The <i>AGENT</i> will send <i>pings</i> pings to the <i>DESTINATION</i>.</dd> 
<dt><b>-Cs</b><i>size</i></dt> 
<dd>The <i>AGENT</i> will send pings that are <i>size</i> bytes.</dd>
</dl>
<p>In addition to these options, <b>snmpping</b> takes the common options described in the <i><a href="/docs/linux/man/1-snmpcmd/">snmpcmd</a>(1)</i> manual page. Note that <b>snmpping</b></p>
 <h2>EXAMPLES</h2>
<p>The command:</p>
<p> <br/> snmpping -c private zeus hera</p>
<p>will get host <b>zeus</b> to ping host <b>hera</b>. Host <b>zeus</b> would need to have <b>private</b> as a read-write community.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-snmpcmd/">snmpcmd</a></b>(1),<b><a href="/docs/linux/man/5-variables/">variables</a></b>(5).</p>
