---
title: "smokeping_probes_sendemail(3)"
name: "smokeping_probes_sendemail"
section: "3"
letter: "s"
url: "/docs/linux/man/3-smokeping_probes_sendemail/"
description: "Smokeping::probes::SendEmail – a Smokeping probe that measure time needed to send an mail"
---

<p>Smokeping::probes::SendEmail – a Smokeping probe that measure time needed to send an mail</p> <h2>SYNOPSIS</h2>
<pre><code> *** Probes ***
 +SendEmail
 bodysize = 1024
 forks = 5
 from = test@test.com # mandatory
 offset = 50%
 step = 300
 subject = Test Smokeping
 timeout = 15
 to = test@test.com # mandatory
 # The following variables can be overridden in each target section
 /^influx_.+/ = influx_location = In the basement
 pings = 5
 port = 25
 # [...]
 *** Targets ***
 probe = SendEmail # if this should be the default probe
 # [...]
 + mytarget
 # probe = SendEmail # if the default probe is something else
 host = my.host
 /^influx_.+/ = influx_location = In the basement
 pings = 5
 port = 25</code></pre><h2>DESCRIPTION</h2>
<p>This probe actually send a mail to a MX server and measure time it took. You can choose the sender and recipient address as well as the size of the mail.</p> <h2>VARIABLES</h2>
<p>Supported probe-specific variables:</p>
<dl> 
<dt>bodysize</dt> 
<dd>Size of the mail to send in bytes. If set to 0, a default mail content will be set. Note that mail always contain From, To and Subject headers. <p>Example value: 1024</p> <p>Default value: 0</p> </dd> 
<dt>forks</dt> 
<dd>Run this many concurrent processes at maximum <p>Example value: 5</p> <p>Default value: 5</p> </dd> 
<dt>from</dt> 
<dd>Mail from address <p>Example value: test@test.com</p> <p>This setting is mandatory.</p> </dd> 
<dt>offset</dt> 
<dd>If you run many probes concurrently you may want to prevent them from hitting your network all at the same time. Using the probe-specific offset parameter you can change the point in time when each probe will be run. Offset is specified in % of total interval, or alternatively as 'random', and the offset from the 'General' section is used if nothing is specified here. Note that this does NOT influence the rrds itself, it is just a matter of when data acquisition is initiated. (This variable is only applicable if the variable 'concurrentprobes' is set in the 'General' section.) <p>Example value: 50%</p> </dd> 
<dt>step</dt> 
<dd>Duration of the base interval that this probe should use, if different from the one specified in the 'Database' section. Note that the step in the RRD files is fixed when they are originally generated, and if you change the step parameter afterwards, you'll have to delete the old RRD files or somehow convert them. (This variable is only applicable if the variable 'concurrentprobes' is set in the 'General' section.) <p>Example value: 300</p> </dd> 
<dt>subject</dt> 
<dd>Subject of the mail <p>Example value: Test Smokeping</p> <p>Default value: Test</p> </dd> 
<dt>timeout</dt> 
<dd>How long a single 'ping' takes at maximum <p>Example value: 15</p> <p>Default value: 5</p> </dd> 
<dt>to</dt> 
<dd>Rcpt to address <p>Example value: test@test.com</p> <p>This setting is mandatory.</p> </dd>
</dl>
<p>Supported target-specific variables:</p>
<dl> 
<dt>/^influx_.+/</dt> 
<dd>This is a tag that will be sent to influxdb and has no impact on the probe measurement. The tag name will be sent without the &quot;influx_&quot; prefix, which will be replaced with &quot;tag_&quot; instead. Tags can be used for filtering. <p>Example value: influx_location = In the basement</p> </dd> 
<dt>pings</dt> 
<dd>How many pings should be sent to each target, if different from the global value specified in the Database section. Note that the number of pings in the RRD files is fixed when they are originally generated, and if you change this parameter afterwards, you'll have to delete the old RRD files or somehow convert them. <p>Example value: 5</p> </dd> 
<dt>port</dt> 
<dd>Port of the SMTP server to reach <p>Example value: 25</p> <p>Default value: 25</p> </dd>
</dl> <h2>AUTHORS</h2>
<pre> Florian Coulmier &lt;florian@coulmier.fr&gt;,
</pre> <h2>SEE ALSO</h2>
<p>smokeping_extend</p>
