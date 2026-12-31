---
title: "smokeping_probes_sipsak(3)"
name: "smokeping_probes_sipsak"
section: "3"
letter: "s"
url: "/docs/linux/man/3-smokeping_probes_sipsak/"
description: "Smokeping::probes::SipSak – tests sip server"
---

<p>Smokeping::probes::SipSak – tests sip server</p> <h2>OVERVIEW</h2>
<p>This probe sends OPTIONS messages to a sip server testing the latency.</p> <h2>SYNOPSIS</h2>
<pre><code> *** Probes ***
 +SipSak
 binary = /usr/bin/sipsak
 forks = 5
 offset = 50%
 step = 300
 timeout = 15
 # The following variables can be overridden in each target section
 /^influx_.+/ = influx_location = In the basement
 keep_second = yes
 params = --numeric --password=mysecret
 pings = 5
 port = 5061
 sipsak_timeout = 2
 user = nobody
 # [...]
 *** Targets ***
 probe = SipSak # if this should be the default probe
 # [...]
 + mytarget
 # probe = SipSak # if the default probe is something else
 host = my.host
 /^influx_.+/ = influx_location = In the basement
 keep_second = yes
 params = --numeric --password=mysecret
 pings = 5
 port = 5061
 sipsak_timeout = 2
 user = nobody</code></pre><h2>DESCRIPTION</h2>
<p>The probe uses the sipsak &lt;http://sipsak.org/&gt; tool to measure sip server latency by sending an OPTIONS message.</p>
<p>The sipsak command supports a large number of additional parameters to fine-tune its operation. Use the params variable to configure them.</p> <h2>VARIABLES</h2>
<p>Supported probe-specific variables:</p>
<dl> 
<dt>binary</dt> 
<dd>The location of your echoping binary. <p>Default value: /usr/bin/sipsak</p> </dd> 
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
<dt>keep_second</dt> 
<dd>If OPTIONS is actually implemented by the server, SipSak will receive two responses. If this option is set, the timing from the second, final response will be counter <p>Example value: yes</p> </dd> 
<dt>params</dt> 
<dd>additional sipsak options. The options will get split on space. <p>Example value: --numeric --password=mysecret</p> </dd> 
<dt>pings</dt> 
<dd>How many pings should be sent to each target, if different from the global value specified in the Database section. Note that the number of pings in the RRD files is fixed when they are originally generated, and if you change this parameter afterwards, you'll have to delete the old RRD files or somehow convert them. <p>Example value: 5</p> </dd> 
<dt>port</dt> 
<dd>usa non-default port for the sip connection. <p>Example value: 5061</p> </dd> 
<dt>sipsak_timeout</dt> 
<dd>Timeout for sipsak in seconds (fractional) <p>Default value: 2</p> </dd> 
<dt>user</dt> 
<dd>User to use for sip connection. <p>Example value: nobody</p> </dd>
</dl> <h2>AUTHORS</h2>
<p>Tobias Oetiker &lt;tobi@oetiker.ch&gt; sponsored by ANI Networks</p>
