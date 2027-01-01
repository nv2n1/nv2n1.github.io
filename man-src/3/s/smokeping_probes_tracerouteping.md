---
title: "Smokeping_probes_TraceroutePing(3)"
name: "smokeping_probes_tracerouteping"
section: "3"
letter: "s"
url: "/docs/linux/man/3-smokeping_probes_tracerouteping/"
description: "Smokeping::probes::TraceroutePing – use traceroute to obtain RTT for a router"
---

<p>Smokeping::probes::TraceroutePing – use traceroute to obtain RTT for a router</p> <h2>SYNOPSIS</h2>
<pre><code> *** Probes ***
 +TraceroutePing
 binary = /usr/bin/traceroute # mandatory
 binaryv6 = /usr/bin/traceroute6
 forks = 5
 offset = 50%
 step = 300
 timeout = 15
 # The following variables can be overridden in each target section
 /^influx_.+/ = influx_location = In the basement
 desthost = www.example.com # mandatory
 host = www-net-router.example.com # mandatory
 maxttl = 15
 minttl = 11
 pings = 5
 wait = 3
 # [...]
 *** Targets ***
 probe = TraceroutePing # if this should be the default probe
 # [...]
 + mytarget
 # probe = TraceroutePing # if the default probe is something else
 host = my.host
 /^influx_.+/ = influx_location = In the basement
 desthost = www.example.com # mandatory
 host = www-net-router.example.com # mandatory
 maxttl = 15
 minttl = 11
 pings = 5
 wait = 3</code></pre><h2>DESCRIPTION</h2>
<p>Integrates standard traceroute as a probe into smokeping. The use case for this probe is gateways that do not respond to TCP/UDP/ICMP packets addressed to them, but do return ICMP TTL_EXCEEDED packets for traceroute packets to a host they route to. It is best used in situations where routing for the path is static or nearly so; attempting to use this on networks with changing routing will yield poor results. The best place to use this probe is on first- and last-mile links, which are more likely to have static routing and also more likely to have firewalls that ignore ICMP ECHO_REQUEST.</p>
<p>The mandatory probe variable <b>binary</b> must have an executable path for traceroute.</p>
<p>The optional probe variable <b>binaryv6</b> sets an executable path for your IPv6 traceroute. If this is set to the same value as <b>binary</b>, TraceroutePing will use the -6 flag when running traceroute for IPv6 addresses. If this variable is not set, TraceroutePing will try to find an functioning IPv6 traceroute. It will first try appending &quot;6&quot; to the path in <b>binary</b>, then try including the &quot;-6&quot; flag in a test command. Note that Linux appears to have a wide variety of IPv6 traceroute implementations. My Ubuntu 14.04 machine has /usr/sbin/traceroute6 from iputils, but /usr/bin/traceroute (from Dmitry Butskoy) accepts the -6 flag and is actually a better implementation. You may need to let TraceroutePing autodetect this, or experiment to find the best traceroute.</p>
<p>The mandatory target variable <b>desthost</b> must name a destination host for the probe. The destination host itself is not of interest and no data is gathered on it, its only purpose is to route traffic past your actual target. Selection of a destination just past your target, with static or strongly preferred routing through your target, will get better data.</p>
<p>The mandatory target variable <b>host</b> must name the target host for the probe. This is the router that you want to collect RTT data for. This variable must either be the valid reverse-lookup name of the router, or its IP address. Using the IP address is preferable since it allows us to tell traceroute to avoid DNS lookups.</p>
<p>The target variables <b>minttl</b> and <b>maxttl</b> can be used to describe the range of expected hop counts to <b>host</b>. On longer paths or paths through unresponsive gateways or ending in unresponsive hosts, this reduces the amount of time this probe takes to execute. These default to 1 and 30.</p>
<p>The target variables <b>wait</b> sets the traceroute probe timeout in seconds. This defaults to 1, instead of the traditionally higher value used by LBL traceroute. Traceroute programs often enforce a lower bound on this value.</p> <h2>VARIABLES</h2>
<p>Supported probe-specific variables:</p>
<dl> 
<dt>binary</dt> 
<dd>The location of your traceroute binary. <p>Example value: /usr/bin/traceroute</p> <p>This setting is mandatory.</p> </dd> 
<dt>binaryv6</dt> 
<dd>The location of your IPv6 traceroute binary. <p>Example value: /usr/bin/traceroute6</p> </dd> 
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
<dt>desthost</dt> 
<dd>Final destination host for traceroute packets. Does not have to be reachable unless it is also your host. <p>Example value: www.example.com</p> <p>This setting is mandatory.</p> </dd> 
<dt>host</dt> 
<dd>Host of interest to monitor. Must be either the host's reverse-lookup name, or an IP address. <p>Example value: www-net-router.example.com</p> <p>This setting is mandatory.</p> </dd> 
<dt>maxttl</dt> 
<dd>Maximum TTL. Set to the maximum expected number of hops to host. <p>Example value: 15</p> </dd> 
<dt>minttl</dt> 
<dd>Minimum TTL. Set to the minimum expected number of hops to host. <p>Example value: 11</p> </dd> 
<dt>pings</dt> 
<dd>How many pings should be sent to each target, if different from the global value specified in the Database section. Note that the number of pings in the RRD files is fixed when they are originally generated, and if you change this parameter afterwards, you'll have to delete the old RRD files or somehow convert them. <p>Example value: 5</p> </dd> 
<dt>wait</dt> 
<dd>Waittime. The timeout value for traceroute's probes, in seconds. <p>Example value: 3</p> </dd>
</dl> <h2>AUTHORS</h2>
<p>John Hood &lt;cgull@glup.org&gt;,</p> <h2>SEE ALSO</h2>
<p>smokeping_extend</p>
