---
title: "smokeping_probes_base(3)"
name: "smokeping_probes_base"
section: "3"
letter: "s"
url: "/docs/linux/man/3-smokeping_probes_base/"
description: "Smokeping::probes::base – Base Class for implementing SmokePing Probes"
---

<p>Smokeping::probes::base – Base Class for implementing SmokePing Probes</p> <h2>OVERVIEW</h2>
<p>For the time being, please use the Smokeping::probes::FPing for inspiration when implementing your own probes.</p> <h2>SYNOPSIS</h2>
<pre><code> *** Probes ***
 +base
 offset = 50%
 pings = 20
 step = 300
 # The following variables can be overridden in each target section
 /^influx_.+/ = influx_location = In the basement
 # [...]
 *** Targets ***
 probe = base # if this should be the default probe
 # [...]
 + mytarget
 # probe = base # if the default probe is something else
 host = my.host
 /^influx_.+/ = influx_location = In the basement</code></pre><h2>VARIABLES</h2>
<p>Supported probe-specific variables:</p>
<dl> 
<dt>offset</dt> 
<dd>If you run many probes concurrently you may want to prevent them from hitting your network all at the same time. Using the probe-specific offset parameter you can change the point in time when each probe will be run. Offset is specified in % of total interval, or alternatively as 'random', and the offset from the 'General' section is used if nothing is specified here. Note that this does NOT influence the rrds itself, it is just a matter of when data acquisition is initiated. (This variable is only applicable if the variable 'concurrentprobes' is set in the 'General' section.) <p>Example value: 50%</p> </dd> 
<dt>pings</dt> 
<dd>How many pings should be sent to each target, if different from the global value specified in the Database section. Note that the number of pings in the RRD files is fixed when they are originally generated, and if you change this parameter afterwards, you'll have to delete the old RRD files or somehow convert them. <p>Example value: 20</p> </dd> 
<dt>step</dt> 
<dd>Duration of the base interval that this probe should use, if different from the one specified in the 'Database' section. Note that the step in the RRD files is fixed when they are originally generated, and if you change the step parameter afterwards, you'll have to delete the old RRD files or somehow convert them. (This variable is only applicable if the variable 'concurrentprobes' is set in the 'General' section.) <p>Example value: 300</p> </dd>
</dl> <h2>AUTHORS</h2>
<p>Tobias Oetiker &lt;tobi@oetiker.ch&gt;</p>
