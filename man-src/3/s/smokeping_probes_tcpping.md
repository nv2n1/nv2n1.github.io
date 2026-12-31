---
title: "smokeping_probes_tcpping(3)"
name: "smokeping_probes_tcpping"
section: "3"
letter: "s"
url: "/docs/linux/man/3-smokeping_probes_tcpping/"
description: "Smokeping::probes::TCPPing – TCPPing Probe for SmokePing"
---

<p>Smokeping::probes::TCPPing – TCPPing Probe for SmokePing</p> <h2>SYNOPSIS</h2>
<pre><code> *** Probes ***
 +TCPPing
 binary = /usr/bin/tcpping # mandatory
 forks = 5
 offset = 50%
 step = 300
 timeout = 15
 # The following variables can be overridden in each target section
 /^influx_.+/ = influx_location = In the basement
 pings = 5
 port = 80
 # [...]
 *** Targets ***
 probe = TCPPing # if this should be the default probe
 # [...]
 + mytarget
 # probe = TCPPing # if the default probe is something else
 host = my.host
 /^influx_.+/ = influx_location = In the basement
 pings = 5
 port = 80</code></pre><h2>DESCRIPTION</h2>
<p>Integrates TCPPing as a probe into smokeping. The variable <b>binary</b> must point to your copy of the TCPPing program. If it is not installed on your system yet, you can get it from https://github.com/deajan/tcpping.</p>
<p>The (optional) port option lets you configure the port for the pings sent. The TCPPing manpage has the following to say on this topic:</p>
<p>The problem is that with the widespread use of firewalls on the modern Internet, many of the packets that <b><a href="/docs/linux/man/8-traceroute/">traceroute</a></b>(8) sends out end up being filtered, making it impossible to completely trace the path to the destination. However, in many cases, these firewalls will permit inbound TCP packets to specific ports that hosts sitting behind the firewall are listening for connections on. By sending out TCP SYN packets instead of UDP or ICMP ECHO packets, tcptraceroute is able to bypass the most common firewall filters.</p>
<p>It is worth noting that tcptraceroute never completely establishes a TCP connection with the destination host. If the host is not listening for incoming connections, it will respond with an RST indicating that the port is closed. If the host instead responds with a SYN|ACK, the port is known to be open, and an RST is sent by the kernel tcptraceroute is running on to tear down the connection without completing three-way handshake. This is the same half-open scanning technique that <b><a href="/docs/linux/man/1-nmap/">nmap</a></b>(1) uses when passed the -sS flag.</p> <h2>VARIABLES</h2>
<p>Supported probe-specific variables:</p>
<dl> 
<dt>binary</dt> 
<dd>The location of your tcpping script. <p>Example value: /usr/bin/tcpping</p> <p>This setting is mandatory.</p> </dd> 
<dt>forks</dt> 
<dd>Run this many concurrent processes at maximum <p>Example value: 5</p> <p>Default value: 5</p> </dd> 
<dt>offset</dt> 
<dd>If you run many probes concurrently you may want to prevent them from hitting your network all at the same time. Using the probe-specific offset parameter you can change the point in time when each probe will be run. Offset is specified in % of total interval, or alternatively as 'random', and the offset from the 'General' section is used if nothing is specified here. Note that this does NOT influence the rrds itself, it is just a matter of when data acquisition is initiated. (This variable is only applicable if the variable 'concurrentprobes' is set in the 'General' section.) <p>Example value: 50%</p> </dd> 
<dt>step</dt> 
<dd>Duration of the base interval that this probe should use, if different from the one specified in the 'Database' section. Note that the step in the RRD files is fixed when they are originally generated, and if you change the step parameter afterwards, you'll have to delete the old RRD files or somehow convert them. (This variable is only applicable if the variable 'concurrentprobes' is set in the 'General' section.) <p>Example value: 300</p> </dd> 
<dt>timeout</dt> 
<dd>How long a single 'ping' takes at maximum <p>Example value: 15</p> <p>Default value: 5</p> </dd>
</dl>
<p>Supported target-specific variables:</p>
<dl> 
<dt>/^influx_.+/</dt> 
<dd>This is a tag that will be sent to influxdb and has no impact on the probe measurement. The tag name will be sent without the &quot;influx_&quot; prefix, which will be replaced with &quot;tag_&quot; instead. Tags can be used for filtering. <p>Example value: influx_location = In the basement</p> </dd> 
<dt>pings</dt> 
<dd>How many pings should be sent to each target, if different from the global value specified in the Database section. Note that the number of pings in the RRD files is fixed when they are originally generated, and if you change this parameter afterwards, you'll have to delete the old RRD files or somehow convert them. <p>Example value: 5</p> </dd> 
<dt>port</dt> 
<dd>The TCP port the probe should measure. <p>Example value: 80</p> </dd>
</dl> <h2>AUTHORS</h2>
<p>Norman Rasmussen &lt;norman@rasmussen.co.za&gt; Patched for Smokeping 2.x compatibility by Anton Chernev &lt;maznio@doom.bg&gt;</p>
