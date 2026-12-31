---
title: "smokeping_probes_fping6(3)"
name: "smokeping_probes_fping6"
section: "3"
letter: "s"
url: "/docs/linux/man/3-smokeping_probes_fping6/"
description: "Smokeping::probes::FPing6 – FPing6 Probe for SmokePing"
---

<p>Smokeping::probes::FPing6 – FPing6 Probe for SmokePing</p> <h2>SYNOPSIS</h2>
<pre><code> *** Probes ***
 +FPing6
 binary = /usr/bin/fping6 # mandatory
 blazemode = true
 hostinterval = 1.5
 interface = eth0
 mininterval = 0.001
 offset = 50%
 packetsize = 5000
 pings = 20
 protocol = 6
 sourceaddress = ::1
 step = 300
 timeout = 1.5
 tos = 0x20
 usestdout = true
 # The following variables can be overridden in each target section
 /^influx_.+/ = influx_location = In the basement
 # [...]
 *** Targets ***
 probe = FPing6 # if this should be the default probe
 # [...]
 + mytarget
 # probe = FPing6 # if the default probe is something else
 host = my.host
 /^influx_.+/ = influx_location = In the basement</code></pre><h2>DESCRIPTION</h2>
<p>Integrates FPing6 as a probe into smokeping. This probe is derived from FPing; the only difference is that the target host used for checking the fping command output is ::1 instead of localhost.</p> <h2>VARIABLES</h2>
<p>Supported probe-specific variables:</p>
<dl> 
<dt>binary</dt> 
<dd>The location of your fping binary. <p>Example value: /usr/bin/fping6</p> <p>This setting is mandatory.</p> </dd> 
<dt>blazemode</dt> 
<dd>Send an extra ping and then discard the first answer since the first is bound to be an outlier. <p>Example value: true</p> </dd> 
<dt>hostinterval</dt> 
<dd>The fping &quot;-p&quot; parameter, but in (possibly fractional) seconds rather than milliseconds, for consistency with other Smokeping probes. From <b>fping</b>(1): <p>This parameter sets the time that fping waits between successive packets to an individual target.</p> <p>Example value: 1.5</p> </dd> 
<dt>interface</dt> 
<dd>The name of the network interface to perform the ping on. <p>Example value: eth0</p> </dd> 
<dt>mininterval</dt> 
<dd>The fping &quot;-i&quot; parameter, but in (probably fractional) seconds rather than milliseconds, for consistency with other Smokeping probes. From <b>fping</b>(1): <p>The minimum amount of time between sending a ping packet to any target.</p> <p>Example value: 0.001</p> <p>Default value: 0.01</p> </dd> 
<dt>offset</dt> 
<dd>If you run many probes concurrently you may want to prevent them from hitting your network all at the same time. Using the probe-specific offset parameter you can change the point in time when each probe will be run. Offset is specified in % of total interval, or alternatively as 'random', and the offset from the 'General' section is used if nothing is specified here. Note that this does NOT influence the rrds itself, it is just a matter of when data acquisition is initiated. (This variable is only applicable if the variable 'concurrentprobes' is set in the 'General' section.) <p>Example value: 50%</p> </dd> 
<dt>packetsize</dt> 
<dd>The ping packet size (in the range of 12-64000 bytes). <p>Example value: 5000</p> </dd> 
<dt>pings</dt> 
<dd>How many pings should be sent to each target, if different from the global value specified in the Database section. Note that the number of pings in the RRD files is fixed when they are originally generated, and if you change this parameter afterwards, you'll have to delete the old RRD files or somehow convert them. <p>Example value: 20</p> </dd> 
<dt>protocol</dt> 
<dd>Choose if the ping should use IPv4 or IPv6. <p>Example value: 6</p> <p>Default value: 6</p> </dd> 
<dt>sourceaddress</dt> 
<dd>The fping &quot;-S&quot; parameter . From <b>fping</b>(1): <p>Set source address.</p> <p>Example value: ::1</p> </dd> 
<dt>step</dt> 
<dd>Duration of the base interval that this probe should use, if different from the one specified in the 'Database' section. Note that the step in the RRD files is fixed when they are originally generated, and if you change the step parameter afterwards, you'll have to delete the old RRD files or somehow convert them. (This variable is only applicable if the variable 'concurrentprobes' is set in the 'General' section.) <p>Example value: 300</p> </dd> 
<dt>timeout</dt> 
<dd>The fping &quot;-t&quot; parameter, but in (possibly fractional) seconds rather than milliseconds, for consistency with other Smokeping probes. Note that as Smokeping uses the fping 'counting' mode (-C), this apparently only affects the last ping. <p>Example value: 1.5</p> </dd> 
<dt>tos</dt> 
<dd>Set the type of service (TOS) of outgoing ICMP packets. You need at laeast fping-2.4b2_to3-ipv6 for this to work. Find a copy on www.smokeping.org/pub. <p>Example value: 0x20</p> </dd> 
<dt>usestdout</dt> 
<dd>Listen for FPing output on stdout instead of stderr ... (version 3.3+ sends its statistics on stdout). <p>Example value: true</p> </dd>
</dl> <h2>AUTHORS</h2>
<p>Tobias Oetiker &lt;tobi@oetiker.ch&gt;</p>
<p>Niko Tyni &lt;ntyni@iki.fi&gt;</p> <h2>SEE ALSO</h2>
<p>Smokeping::probes::FPing</p>
