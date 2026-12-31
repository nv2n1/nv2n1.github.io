---
title: "smokeping_probes_qstat(3)"
name: "smokeping_probes_qstat"
section: "3"
letter: "s"
url: "/docs/linux/man/3-smokeping_probes_qstat/"
description: "Smokeping::probes::Qstat – Qstat Probe for SmokePing"
---

<p>Smokeping::probes::Qstat – Qstat Probe for SmokePing</p> <h2>SYNOPSIS</h2>
<pre><code> *** Probes ***
 +Qstat
 binary = /usr/bin/quakestatba # mandatory
 forks = 5
 game = nexuizs
 mininterval = 0.1
 offset = 50%
 port = 27970
 sourceaddress = 192.168.0.1
 sourceport = 9923-9943
 step = 300
 timeout = 15
 # The following variables can be overridden in each target section
 /^influx_.+/ = influx_location = In the basement
 pings = 5
 # [...]
 *** Targets ***
 probe = Qstat # if this should be the default probe
 # [...]
 + mytarget
 # probe = Qstat # if the default probe is something else
 host = my.host
 /^influx_.+/ = influx_location = In the basement
 pings = 5</code></pre><h2>DESCRIPTION</h2>
<p>Integrates Qstat as a probe into smokeping. The variable <b>binary</b> must point to your copy of the Qstat program.</p>
<p>Make sure to set your pings to 10, most Quake servers seem to throttle after 10 rapid pings.</p>
<p>Set the game parameter to one of the valid options to check a different type</p> <h2>VARIABLES</h2>
<p>Supported probe-specific variables:</p>
<dl> 
<dt>binary</dt> 
<dd>The location of your quakestat binary. <p>Example value: /usr/bin/quakestatba</p> <p>This setting is mandatory.</p> </dd> 
<dt>forks</dt> 
<dd>Run this many concurrent processes at maximum <p>Example value: 5</p> <p>Default value: 5</p> </dd> 
<dt>game</dt> 
<dd>What game type to check, from the -default flag of quakestat <p>Example value: nexuizs</p> <p>Default value: q3s</p> </dd> 
<dt>mininterval</dt> 
<dd>The minimum amount of time between sending a ping packet to the target. <p>Example value: 0.1</p> <p>Default value: 0.5</p> </dd> 
<dt>offset</dt> 
<dd>If you run many probes concurrently you may want to prevent them from hitting your network all at the same time. Using the probe-specific offset parameter you can change the point in time when each probe will be run. Offset is specified in % of total interval, or alternatively as 'random', and the offset from the 'General' section is used if nothing is specified here. Note that this does NOT influence the rrds itself, it is just a matter of when data acquisition is initiated. (This variable is only applicable if the variable 'concurrentprobes' is set in the 'General' section.) <p>Example value: 50%</p> </dd> 
<dt>port</dt> 
<dd>The game server port to check. It can also be overridden by adding :port to the host parameter in the Target config. <p>Example value: 27970</p> </dd> 
<dt>sourceaddress</dt> 
<dd>The quakestat &quot;-srcip&quot; parameter . From <b>quakestat</b>(1): <p>Send packets using this IP address</p> <p>Example value: 192.168.0.1</p> </dd> 
<dt>sourceport</dt> 
<dd>The quakestat &quot;-srcport&quot; parameter . From <b>quakestat</b>(1): <p>Send packets from these network ports</p> <p>Example value: 9923-9943</p> </dd> 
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
</dl> <h2>AUTHORS</h2>
<p>Walter Huf &lt;hufman@gmail.com&gt;</p>
