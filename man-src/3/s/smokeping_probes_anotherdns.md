---
title: "smokeping_probes_anotherdns(3)"
name: "smokeping_probes_anotherdns"
section: "3"
letter: "s"
url: "/docs/linux/man/3-smokeping_probes_anotherdns/"
description: "Smokeping::probes::AnotherDNS – Alternate DNS Probe"
---

<p>Smokeping::probes::AnotherDNS – Alternate DNS Probe</p> <h2>SYNOPSIS</h2>
<pre><code> *** Probes ***
 +AnotherDNS
 forks = 5
 offset = 50%
 step = 300
 # The following variables can be overridden in each target section
 /^influx_.+/ = influx_location = In the basement
 authoritative = 0
 expect_text = 192.168.50.60
 ipversion = 4
 lookup = www.example.org
 mininterval = 0.5
 pings = 5
 port = 53
 protocol = udp
 recordtype = A
 require_answers = 0
 require_noerror = 0
 require_nxdomain = 0
 timeout = 5
 # [...]
 *** Targets ***
 probe = AnotherDNS # if this should be the default probe
 # [...]
 + mytarget
 # probe = AnotherDNS # if the default probe is something else
 host = my.host
 /^influx_.+/ = influx_location = In the basement
 authoritative = 0
 expect_text = 192.168.50.60
 ipversion = 4
 lookup = www.example.org
 mininterval = 0.5
 pings = 5
 port = 53
 protocol = udp
 recordtype = A
 require_answers = 0
 require_noerror = 0
 require_nxdomain = 0
 timeout = 5</code></pre><h2>DESCRIPTION</h2>
<p>Like DNS, but uses Net::DNS and Time::HiRes instead of dig. This probe does *not* retry the request three times before it is considered &quot;lost&quot;, like dig and other resolver do by default. If operating as caching Nameserver, BIND (and maybe others) expect clients to retry the request if the answer is not in the cache. So, ask the nameserver for something that he is authoritative for if you want measure the network packet loss correctly.</p>
<p>If you have a really fast network and nameserver, you will notice that this probe reports the query time in microsecond resolution. :-)</p> <h2>VARIABLES</h2>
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
<dt>authoritative</dt> 
<dd>Send non-recursive queries and require authoritative answers. <p>Default value: 0</p> </dd> 
<dt>expect_text</dt> 
<dd>A string that should be present in the DNS answer. This can be used to verify that an A record contains the expected IP address, a PTR record reflects the expected hostname, etc. If the query returns multiple records, any single match will pass the test. <p>Example value: 192.168.50.60</p> </dd> 
<dt>ipversion</dt> 
<dd>The IP protocol used. Possible values are &quot;4&quot; and &quot;6&quot;. Passed to <b><a href="/docs/linux/man/1-echoping/">echoping</a></b>(1) as the &quot;-4&quot; or &quot;-6&quot; options. <p>Example value: 4</p> <p>Default value: 4</p> </dd> 
<dt>lookup</dt> 
<dd>Name of the host to look up in the dns. <p>Example value: www.example.org</p> </dd> 
<dt>mininterval</dt> 
<dd>Minimum time between sending two lookup queries in (possibly fractional) seconds. <p>Default value: 0.5</p> </dd> 
<dt>pings</dt> 
<dd>How many pings should be sent to each target, if different from the global value specified in the Database section. Note that the number of pings in the RRD files is fixed when they are originally generated, and if you change this parameter afterwards, you'll have to delete the old RRD files or somehow convert them. <p>Example value: 5</p> </dd> 
<dt>port</dt> 
<dd>The UDP Port to use. <p>Default value: 53</p> </dd> 
<dt>protocol</dt> 
<dd>The Network Protocol to use. <p>Default value: udp</p> </dd> 
<dt>recordtype</dt> 
<dd>Record type to look up. <p>Default value: A</p> </dd> 
<dt>require_answers</dt> 
<dd>Only Count Answers with answer count &gt;= this value. <p>Default value: 0</p> </dd> 
<dt>require_noerror</dt> 
<dd>Only Count Answers with Response Status NOERROR. <p>Default value: 0</p> </dd> 
<dt>require_nxdomain</dt> 
<dd>Set to 1 if NXDOMAIN should be interpreted as success instead of failure. This reverses the normal behavior of the probe. Example uses include testing a DNS firewall, verifying that a mail server IP is not listed on a DNSBL, or other scenarios where NXDOMAIN is desired. <p>Example value: 0</p> <p>Default value: 0</p> </dd> 
<dt>timeout</dt> 
<dd>Timeout for a single request in seconds. <p>Default value: 5</p> </dd>
</dl> <h2>AUTHORS</h2>
<p>Christoph Heine &lt;Christoph.Heine@HaDiKo.DE&gt;</p>
