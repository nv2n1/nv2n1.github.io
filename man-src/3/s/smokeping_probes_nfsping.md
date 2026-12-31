---
title: "smokeping_probes_nfsping(3)"
name: "smokeping_probes_nfsping"
section: "3"
letter: "s"
url: "/docs/linux/man/3-smokeping_probes_nfsping/"
description: "Smokeping::probes::NFSping – NFSping Probe for SmokePing"
---

<p>Smokeping::probes::NFSping – NFSping Probe for SmokePing</p> <h2>SYNOPSIS</h2>
<pre><code> *** Probes ***
 +NFSping
 binary = /usr/local/bin/nfsping # mandatory
 blazemode = true
 hostinterval = 1.5
 mininterval = 0.001
 offset = 50%
 pings = 20
 step = 300
 tcp = true
 timeout = 1.5
 # The following variables can be overridden in each target section
 /^influx_.+/ = influx_location = In the basement
 # [...]
 *** Targets ***
 probe = NFSping # if this should be the default probe
 # [...]
 + mytarget
 # probe = NFSping # if the default probe is something else
 host = my.host
 /^influx_.+/ = influx_location = In the basement</code></pre><h2>DESCRIPTION</h2>
<p>Integrates NFSping as a probe into smokeping. The variable <b>binary</b> must point to your copy of the NFSping program.</p>
<p>NFSping can be downloaded from:</p>
<p>&lt;https://github.com/mprovost/NFSping&gt;</p>
<p>In <b>blazemode</b>, NFSping sends one more ping than requested, and discards the first RTT value returned as it's likely to be an outlier.</p> <h2>VARIABLES</h2>
<p>Supported probe-specific variables:</p>
<dl> 
<dt>binary</dt> 
<dd>The location of your nfsping binary. <p>Example value: /usr/local/bin/nfsping</p> <p>This setting is mandatory.</p> </dd> 
<dt>blazemode</dt> 
<dd>Send an extra ping and then discard the first answer since the first is bound to be an outlier. <p>Example value: true</p> </dd> 
<dt>hostinterval</dt> 
<dd>The nfsping &quot;-p&quot; parameter, but in (possibly fractional) seconds rather than milliseconds, for consistency with other Smokeping probes. This parameter sets the time that nfsping waits between successive packets to an individual target. <p>Example value: 1.5</p> </dd> 
<dt>mininterval</dt> 
<dd>The nfsping &quot;-i&quot; parameter, but in (probably fractional) seconds rather than milliseconds, for consistency with other Smokeping probes. This is the interval between pings to successive targets. <p>Example value: 0.001</p> <p>Default value: 0.01</p> </dd> 
<dt>offset</dt> 
<dd>If you run many probes concurrently you may want to prevent them from hitting your network all at the same time. Using the probe-specific offset parameter you can change the point in time when each probe will be run. Offset is specified in % of total interval, or alternatively as 'random', and the offset from the 'General' section is used if nothing is specified here. Note that this does NOT influence the rrds itself, it is just a matter of when data acquisition is initiated. (This variable is only applicable if the variable 'concurrentprobes' is set in the 'General' section.) <p>Example value: 50%</p> </dd> 
<dt>pings</dt> 
<dd>How many pings should be sent to each target, if different from the global value specified in the Database section. Note that the number of pings in the RRD files is fixed when they are originally generated, and if you change this parameter afterwards, you'll have to delete the old RRD files or somehow convert them. <p>Example value: 20</p> </dd> 
<dt>step</dt> 
<dd>Duration of the base interval that this probe should use, if different from the one specified in the 'Database' section. Note that the step in the RRD files is fixed when they are originally generated, and if you change the step parameter afterwards, you'll have to delete the old RRD files or somehow convert them. (This variable is only applicable if the variable 'concurrentprobes' is set in the 'General' section.) <p>Example value: 300</p> </dd> 
<dt>tcp</dt> 
<dd>Use TCP insteadof UDP. <p>Example value: true</p> </dd> 
<dt>timeout</dt> 
<dd>The nfsping &quot;-t&quot; parameter, but in (possibly fractional) seconds rather than milliseconds, for consistency with other Smokeping probes. <p>Example value: 1.5</p> </dd>
</dl> <h2>AUTHORS</h2>
<p>Tobias Oetiker &lt;tobi@oetiker.ch&gt; Matt Provost &lt;mprovost@termcap.net&gt;</p>
