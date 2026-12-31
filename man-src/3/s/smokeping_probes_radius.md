---
title: "smokeping_probes_radius(3)"
name: "smokeping_probes_radius"
section: "3"
letter: "s"
url: "/docs/linux/man/3-smokeping_probes_radius/"
description: "Smokeping::probes::Radius – a RADIUS authentication probe for SmokePing"
---

<p>Smokeping::probes::Radius – a RADIUS authentication probe for SmokePing</p> <h2>OVERVIEW</h2>
<p>Measures RADIUS authentication latency for SmokePing</p> <h2>SYNOPSIS</h2>
<pre><code> *** Probes ***
 +Radius
 forks = 5
 offset = 50%
 passwordfile = /some/place/secret
 secretfile = /another/place/secret
 step = 300
 # The following variables can be overridden in each target section
 /^influx_.+/ = influx_location = In the basement
 allowreject = true
 mininterval = 1
 nas_ip_address = 10.1.2.3
 password = test-password
 pings = 5
 port = 1645
 secret = test-secret
 timeout = 5
 username = test-user # mandatory
 # [...]
 *** Targets ***
 probe = Radius # if this should be the default probe
 # [...]
 + mytarget
 # probe = Radius # if the default probe is something else
 host = my.host
 /^influx_.+/ = influx_location = In the basement
 allowreject = true
 mininterval = 1
 nas_ip_address = 10.1.2.3
 password = test-password
 pings = 5
 port = 1645
 secret = test-secret
 timeout = 5
 username = test-user # mandatory</code></pre><h2>DESCRIPTION</h2>
<p>This probe measures RADIUS (RFC 2865) authentication latency for SmokePing.</p>
<p>The username to be tested is specified in either the probe-specific or the target-specific variable `username', with the target-specific one overriding the probe-specific one.</p>
<p>The password can be specified either (in order of precedence, with the latter overriding the former) in the probe-specific variable `password', in an external file or in the target-specific variable `password'. The location of this file is given in the probe-specific variable `passwordfile'. See <b>Smokeping::probes::passwordchecker</b>(3pm) for the format of this file (summary: colon-separated triplets of the form `&lt;host&gt;:&lt;username&gt;:&lt;password&gt;')</p>
<p>The RADIUS protocol requires a shared secret between the server and the client. This secret can be specified either (in order of precedence, with the latter overriding the former) in the probe-specific variable `secret', in an external file or in the target-specific variable `secret'. This external file is located by the probe-specific variable `secretfile', and it should contain whitespace-separated pairs of the form `&lt;host&gt; &lt;secret&gt;'. Comments and blank lines are OK.</p>
<p>If the optional probe-specific variable `nas_ip_address' is specified, its value is inserted into the authentication requests as the `NAS-IP-Address' RADIUS attribute.</p>
<p>The probe tries to be nice to the server and does not send authentication requests more frequently than once every X seconds, where X is the value of the target-specific &quot;min_interval&quot; variable (1 by default).</p> <h2>VARIABLES</h2>
<p>Supported probe-specific variables:</p>
<dl> 
<dt>forks</dt> 
<dd>Run this many concurrent processes at maximum <p>Example value: 5</p> <p>Default value: 5</p> </dd> 
<dt>offset</dt> 
<dd>If you run many probes concurrently you may want to prevent them from hitting your network all at the same time. Using the probe-specific offset parameter you can change the point in time when each probe will be run. Offset is specified in % of total interval, or alternatively as 'random', and the offset from the 'General' section is used if nothing is specified here. Note that this does NOT influence the rrds itself, it is just a matter of when data acquisition is initiated. (This variable is only applicable if the variable 'concurrentprobes' is set in the 'General' section.) <p>Example value: 50%</p> </dd> 
<dt>passwordfile</dt> 
<dd>Location of the file containing usernames and passwords. <p>Example value: /some/place/secret</p> </dd> 
<dt>secretfile</dt> 
<dd>A file containing the RADIUS shared secrets for the targets. It should contain whitespace-separated pairs of the form `&lt;host&gt; &lt;secret&gt;'. Comments and blank lines are OK. <p>Example value: /another/place/secret</p> </dd> 
<dt>step</dt> 
<dd>Duration of the base interval that this probe should use, if different from the one specified in the 'Database' section. Note that the step in the RRD files is fixed when they are originally generated, and if you change the step parameter afterwards, you'll have to delete the old RRD files or somehow convert them. (This variable is only applicable if the variable 'concurrentprobes' is set in the 'General' section.) <p>Example value: 300</p> </dd>
</dl>
<p>Supported target-specific variables:</p>
<dl> 
<dt>/^influx_.+/</dt> 
<dd>This is a tag that will be sent to influxdb and has no impact on the probe measurement. The tag name will be sent without the &quot;influx_&quot; prefix, which will be replaced with &quot;tag_&quot; instead. Tags can be used for filtering. <p>Example value: influx_location = In the basement</p> </dd> 
<dt>allowreject</dt> 
<dd>Treat &quot;reject&quot; responses as OK <p>Example value: true</p> </dd> 
<dt>mininterval</dt> 
<dd>The minimum interval between each authentication request sent, in (possibly fractional) seconds. <p>Default value: 1</p> </dd> 
<dt>nas_ip_address</dt> 
<dd>The NAS-IP-Address RADIUS attribute for the authentication requests. Not needed everywhere. <p>Example value: 10.1.2.3</p> </dd> 
<dt>password</dt> 
<dd>The password for the user, if not present in the password file. <p>Example value: test-password</p> </dd> 
<dt>pings</dt> 
<dd>How many pings should be sent to each target, if different from the global value specified in the Database section. Note that the number of pings in the RRD files is fixed when they are originally generated, and if you change this parameter afterwards, you'll have to delete the old RRD files or somehow convert them. <p>Example value: 5</p> </dd> 
<dt>port</dt> 
<dd>The RADIUS port to be used <p>Example value: 1645</p> </dd> 
<dt>secret</dt> 
<dd>The RADIUS shared secret for the target, if not present in the secrets file. <p>Example value: test-secret</p> </dd> 
<dt>timeout</dt> 
<dd>Timeout in seconds for the RADIUS queries. <p>Default value: 5</p> </dd> 
<dt>username</dt> 
<dd>The username to be tested. <p>Example value: test-user</p> <p>This setting is mandatory.</p> </dd>
</dl> <h2>AUTHORS</h2>
<p>Niko Tyni &lt;ntyni@iki.fi&gt;</p> <h2>BUGS</h2>
<p>There should be a more general way of specifying RADIUS attributes.</p>
