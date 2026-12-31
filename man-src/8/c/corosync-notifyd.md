---
title: "corosync-notifyd(8)"
name: "corosync-notifyd"
section: "8"
letter: "c"
url: "/docs/linux/man/8-corosync-notifyd/"
description: "corosync-notifyd – Listen for important corosync events and send dbus and/or snmp traps."
---

<p>corosync-notifyd – Listen for important corosync events and send dbus and/or snmp traps.</p> <h2>SYNOPSIS</h2>
<pre><code>corosync-notifyd [-f] [-l] [-o] [-s] [-m manager] [-d] [-h]</code></pre><h2>DESCRIPTION</h2>
<p><b>corosync-notifyd</b> uses corosync API to listen for important cluster events and can log them, generate dbus signals or generate snmp traps.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b></dt> 
<dd>Start application in foreground.</dd> 
<dt><b>-l</b></dt> 
<dd>Log all events.</dd> 
<dt><b>-o</b></dt> 
<dd>Print events to stdout (turns on -l).</dd> 
<dt><b>-s</b></dt> 
<dd>Send SNMP traps on all events.</dd> 
<dt><b>-m</b></dt> 
<dd>Set the SNMP Manager IP address (defaults to localhost).</dd> 
<dt><b>-n</b></dt> 
<dd>No reverse DNS lookup on cmap member change events.</dd> 
<dt><b>-d</b></dt> 
<dd>Send DBUS signals on all events.</dd> 
<dt><b>-h</b></dt> 
<dd>Print this help.</dd>
</dl> <h2>EXAMPLES</h2>
<p>$ corosync-notifyd -o <br/> corosync-notifyd[18505]: troll[23374016] corosync-notify:18505:12 is now connected to corosync <br/> corosync-notifyd[18505]: troll[23374016] corosync-notify:18505:13 is now disconnected from corosync <br/> corosync-notifyd[18505]: troll[23374016] is now quorate <br/> corosync-notifyd[18505]: r2[1550100672] ip:192.168.100.92 joined <br/> corosync-notifyd[18505]: r2[1550100672] ip:192.168.100.92 left</p>
<p>$ corosync-notifyd -d</p>
<p>Note this output below is from &quot;dbus-monitor --system&quot;</p>
<p>signal sender=:1.216 -&gt; dest=(null destination) serial=2 path=/com/redhat/cluster/corosync; <br/> interface=com.redhat.cluster.corosync; member=ConnectionStateChange <br/> string &quot;troll&quot; <br/> uint32 23374016 <br/> string &quot;corosync-notify:18900:12&quot; <br/> string &quot;connected&quot; <br/> signal sender=:1.216 -&gt; dest=(null destination) serial=3 path=/com/redhat/cluster/corosync; <br/> interface=com.redhat.cluster.corosync; member=ConnectionStateChange <br/> string &quot;troll&quot; <br/> uint32 23374016 <br/> string &quot;corosync-notify:18900:13&quot; <br/> string &quot;disconnected&quot; <br/> signal sender=:1.216 -&gt; dest=(null destination) serial=4 path=/com/redhat/cluster/corosync; <br/> interface=com.redhat.cluster.corosync; member=QorumStateChange <br/> string &quot;troll&quot; <br/> uint32 23374016 <br/> string &quot;quorate&quot; <br/> signal sender=:1.216 -&gt; dest=(null destination) serial=5 path=/com/redhat/cluster/corosync; <br/> interface=com.redhat.cluster.corosync; member=NodeStateChange <br/> string &quot;r2&quot; <br/> uint32 1550100672 <br/> string &quot;192.168.100.92&quot; <br/> string &quot;joined&quot; <br/> signal sender=:1.216 -&gt; dest=(null destination) serial=6 path=/com/redhat/cluster/corosync; <br/> interface=com.redhat.cluster.corosync; member=NodeStateChange <br/> string &quot;r2&quot; <br/> uint32 1550100672 <br/> string &quot;192.168.100.92&quot; <br/> string &quot;left&quot;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-corosync/">corosync</a></b>(8), <b><a href="/docs/linux/man/8-corosync-cmapctl/">corosync-cmapctl</a></b>(8), <b><a href="/docs/linux/man/1-dbus-monitor/">dbus-monitor</a></b>(1),</p> <h2>AUTHOR</h2>
<p>Angus Salkeld</p>
