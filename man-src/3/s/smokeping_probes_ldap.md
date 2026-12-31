---
title: "smokeping_probes_ldap(3)"
name: "smokeping_probes_ldap"
section: "3"
letter: "s"
url: "/docs/linux/man/3-smokeping_probes_ldap/"
description: "Smokeping::probes::LDAP – a LDAP probe for SmokePing"
---

<p>Smokeping::probes::LDAP – a LDAP probe for SmokePing</p> <h2>OVERVIEW</h2>
<p>Measures LDAP search latency for SmokePing</p> <h2>SYNOPSIS</h2>
<pre><code> *** Probes ***
 +LDAP
 forks = 5
 offset = 50%
 passwordfile = /some/place/secret
 step = 300
 # The following variables can be overridden in each target section
 /^influx_.+/ = influx_location = In the basement
 attrs = uid,someotherattr
 base = dc=foo,dc=bar
 binddn = uid=testuser,dc=foo,dc=bar
 filter = uid=testuser # mandatory
 mininterval = 1
 password = mypass
 pings = 5
 port = 389
 scheme = ldap
 scope = one
 start_tls = 1
 timeout = 10
 verify = optional
 version = 3
 # [...]
 *** Targets ***
 probe = LDAP # if this should be the default probe
 # [...]
 + mytarget
 # probe = LDAP # if the default probe is something else
 host = my.host
 /^influx_.+/ = influx_location = In the basement
 attrs = uid,someotherattr
 base = dc=foo,dc=bar
 binddn = uid=testuser,dc=foo,dc=bar
 filter = uid=testuser # mandatory
 mininterval = 1
 password = mypass
 pings = 5
 port = 389
 scheme = ldap
 scope = one
 start_tls = 1
 timeout = 10
 verify = optional
 version = 3</code></pre><h2>DESCRIPTION</h2>
<p>This probe measures LDAP query latency for SmokePing. The query is specified by the target-specific variable `filter' and, optionally, by the target-specific variable `base'. The attributes queried can be specified in the comma-separated list `attrs'.</p>
<p>The TCP port of the LDAP server and the LDAP version to be used can be specified by the variables `port' and `version'.</p>
<p>The probe can issue the starttls command to convert the connection into encrypted mode, if so instructed by the `start_tls' variable. This requires the 'IO::Socket::SSL' perl module to be installed.</p>
<p>The probe can also optionally do an authenticated LDAP bind, if the `binddn' variable is present. The password to be used can be specified by the target-specific variable `password' or in an external file. The location of this file is given in the probe-specific variable `passwordfile'. See <b>Smokeping::probes::passwordchecker</b>(3pm) for the format of this file (summary: colon-separated triplets of the form `&lt;host&gt;:&lt;bind-dn&gt;:&lt;password&gt;')</p>
<p>The probe tries to be nice to the server and does not send authentication requests more frequently than once every X seconds, where X is the value of the target-specific &quot;min_interval&quot; variable (1 by default).</p> <h2>VARIABLES</h2>
<p>Supported probe-specific variables:</p>
<dl> 
<dt>forks</dt> 
<dd>Run this many concurrent processes at maximum <p>Example value: 5</p> <p>Default value: 5</p> </dd> 
<dt>offset</dt> 
<dd>If you run many probes concurrently you may want to prevent them from hitting your network all at the same time. Using the probe-specific offset parameter you can change the point in time when each probe will be run. Offset is specified in % of total interval, or alternatively as 'random', and the offset from the 'General' section is used if nothing is specified here. Note that this does NOT influence the rrds itself, it is just a matter of when data acquisition is initiated. (This variable is only applicable if the variable 'concurrentprobes' is set in the 'General' section.) <p>Example value: 50%</p> </dd> 
<dt>passwordfile</dt> 
<dd>Location of the file containing usernames and passwords. <p>Example value: /some/place/secret</p> </dd> 
<dt>step</dt> 
<dd>Duration of the base interval that this probe should use, if different from the one specified in the 'Database' section. Note that the step in the RRD files is fixed when they are originally generated, and if you change the step parameter afterwards, you'll have to delete the old RRD files or somehow convert them. (This variable is only applicable if the variable 'concurrentprobes' is set in the 'General' section.) <p>Example value: 300</p> </dd>
</dl>
<p>Supported target-specific variables:</p>
<dl> 
<dt>/^influx_.+/</dt> 
<dd>This is a tag that will be sent to influxdb and has no impact on the probe measurement. The tag name will be sent without the &quot;influx_&quot; prefix, which will be replaced with &quot;tag_&quot; instead. Tags can be used for filtering. <p>Example value: influx_location = In the basement</p> </dd> 
<dt>attrs</dt> 
<dd>The attributes queried. <p>Example value: uid,someotherattr</p> </dd> 
<dt>base</dt> 
<dd>The base to be used in the LDAP query <p>Example value: dc=foo,dc=bar</p> </dd> 
<dt>binddn</dt> 
<dd>If present, authenticate the LDAP bind with this DN. <p>Example value: uid=testuser,dc=foo,dc=bar</p> </dd> 
<dt>filter</dt> 
<dd>The actual search to be made <p>Example value: uid=testuser</p> <p>This setting is mandatory.</p> </dd> 
<dt>mininterval</dt> 
<dd>The minimum interval between each query sent, in (possibly fractional) second s. <p>Default value: 1</p> </dd> 
<dt>password</dt> 
<dd>The password to be used, if not present in &lt;passwordfile&gt;. <p>Example value: mypass</p> </dd> 
<dt>pings</dt> 
<dd>How many pings should be sent to each target, if different from the global value specified in the Database section. Note that the number of pings in the RRD files is fixed when they are originally generated, and if you change this parameter afterwards, you'll have to delete the old RRD files or somehow convert them. <p>Example value: 5</p> </dd> 
<dt>port</dt> 
<dd>TCP port of the LDAP server <p>Example value: 389</p> </dd> 
<dt>scheme</dt> 
<dd>LDAP scheme to use: ldap, ldaps or ldapi <p>Example value: ldap</p> <p>Default value: ldap</p> </dd> 
<dt>scope</dt> 
<dd>The scope of the query. Can be either 'base', 'one' or 'sub'. See the Net::LDAP documentation for details. <p>Example value: one</p> <p>Default value: sub</p> </dd> 
<dt>start_tls</dt> 
<dd>If true, encrypt the connection with the starttls command. Disabled by default. <p>Example value: 1</p> </dd> 
<dt>timeout</dt> 
<dd>LDAP query timeout in seconds. <p>Example value: 10</p> <p>Default value: 5</p> </dd> 
<dt>verify</dt> 
<dd>The TLS verification level. Can be either 'none', 'optional', 'require'. See the Net::LDAPS documentation for details. <p>Example value: optional</p> <p>Default value: require</p> </dd> 
<dt>version</dt> 
<dd>The LDAP version to be used. <p>Example value: 3</p> </dd>
</dl> <h2>AUTHORS</h2>
<p>Niko Tyni &lt;ntyni@iki.fi&gt;</p> <h2>BUGS</h2>
<p>There should be a way of specifying TLS options, such as the certificates involved etc.</p>
<p>The probe has an ugly way of working around the fact that the IO::Socket::SSL class complains if <b>start_tls()</b> is done more than once in the same program. But It Works For Me (tm).</p>
