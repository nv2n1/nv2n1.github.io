---
title: "smokeping_probes_anotherssh(3)"
name: "smokeping_probes_anotherssh"
section: "3"
letter: "s"
url: "/docs/linux/man/3-smokeping_probes_anotherssh/"
description: "Smokeping::probes::AnotherSSH – Another SSH probe"
---

<p>Smokeping::probes::AnotherSSH – Another SSH probe</p> <h2>SYNOPSIS</h2>
<pre><code> *** Probes ***
 +AnotherSSH
 forks = 5
 offset = 50%
 step = 300
 # The following variables can be overridden in each target section
 /^influx_.+/ = influx_location = In the basement
 greeting = SSH-Latency-Measurement-Sorry-for-this-logmessage
 interval = established
 mininterval = 0.5
 pings = 5
 port = 22
 timeout = 5
 # [...]
 *** Targets ***
 probe = AnotherSSH # if this should be the default probe
 # [...]
 + mytarget
 # probe = AnotherSSH # if the default probe is something else
 host = my.host
 /^influx_.+/ = influx_location = In the basement
 greeting = SSH-Latency-Measurement-Sorry-for-this-logmessage
 interval = established
 mininterval = 0.5
 pings = 5
 port = 22
 timeout = 5</code></pre><h2>DESCRIPTION</h2>
<p>Latency measurement using SSH. This generates Logfile messages on the other Host, so get permission from the owner first!</p> <h2>VARIABLES</h2>
<p>Supported probe-specific variables:</p>
<dl> 
<dt>forks</dt> 
<dd>Run this many concurrent processes at maximum <p>Example value: 5</p> <p>Default value: 5</p> </dd> 
<dt>offset</dt> 
<dd>If you run many probes concurrently you may want to prevent them from hitting your network all at the same time. Using the probe-specific offset parameter you can change the point in time when each probe will be run. Offset is specified in % of total interval, or alternatively as 'random', and the offset from the 'General' section is used if nothing is specified here. Note that this does NOT influence the rrds itself, it is just a matter of when data acquisition is initiated. (This variable is only applicable if the variable 'concurrentprobes' is set in the 'General' section.) <p>Example value: 50%</p> </dd> 
<dt>step</dt> 
<dd>Duration of the base interval that this probe should use, if different from the one specified in the 'Database' section. Note that the step in the RRD files is fixed when they are originally generated, and if you change the step parameter afterwards, you'll have to delete the old RRD files or somehow convert them. (This variable is only applicable if the variable 'concurrentprobes' is set in the 'General' section.) <p>Example value: 300</p> </dd>
</dl>
<p>Supported target-specific variables:</p>
<dl> 
<dt>/^influx_.+/</dt> 
<dd>This is a tag that will be sent to influxdb and has no impact on the probe measurement. The tag name will be sent without the &quot;influx_&quot; prefix, which will be replaced with &quot;tag_&quot; instead. Tags can be used for filtering. <p>Example value: influx_location = In the basement</p> </dd> 
<dt>greeting</dt> 
<dd>Greeting string to send to the SSH Server. This will appear in the Logfile. Use this to make clear, who you are and what you are doing to avoid confusion. <p>Also, don't use something that is a valid version string. This probe assumes that the connection gets terminated because of protocol mismatch.</p> <p>Default value: SSH-Latency-Measurement-Sorry-for-this-logmessage</p> </dd> 
<dt>interval</dt> 
<dd>The interval to be measured. One of:</dd>
</dl> <dl> 
<dt>connect</dt> 
<dd>Interval between <b>connect()</b> and the greeting string from the host.</dd> 
<dt>established</dt> 
<dd>Interval between our greeting message and the end of the connection because of Protocol mismatch. This is the default.</dd> 
<dt>complete</dt> 
<dd>From <b>connect()</b> to the end of the connection.</dd>
</dl> <p>Default value: established</p> <dl> 
<dt>mininterval</dt> 
<dd>Minimum interval between the start of two connection attempts in (possibly fractional) seconds. <p>Default value: 0.5</p> </dd> 
<dt>pings</dt> 
<dd>How many pings should be sent to each target, if different from the global value specified in the Database section. Note that the number of pings in the RRD files is fixed when they are originally generated, and if you change this parameter afterwards, you'll have to delete the old RRD files or somehow convert them. <p>Example value: 5</p> </dd> 
<dt>port</dt> 
<dd>Connect to this port. <p>Default value: 22</p> </dd> 
<dt>timeout</dt> 
<dd>Timeout for the connection. <p>Default value: 5</p> </dd>
</dl> <h2>AUTHORS</h2>
<p>Christoph Heine &lt;Christoph.Heine@HaDiKo.DE&gt;</p>
