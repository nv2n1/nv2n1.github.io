---
title: "smokeping_probes_echopinghttps(3)"
name: "smokeping_probes_echopinghttps"
section: "3"
letter: "s"
url: "/docs/linux/man/3-smokeping_probes_echopinghttps/"
description: "Smokeping::probes::EchoPingHttps – an echoping(1) probe for SmokePing"
---

<p>Smokeping::probes::EchoPingHttps – an <a href="/docs/linux/man/1-echoping/">echoping</a>(1) probe for SmokePing</p> <h2>OVERVIEW</h2>
<p>Measures HTTPS (HTTP over SSL) roundtrip times (web servers and caches) for SmokePing.</p> <h2>SYNOPSIS</h2>
<pre><code> *** Probes ***
 +EchoPingHttps
 binary = /usr/bin/echoping
 forks = 5
 offset = 50%
 step = 300
 # The following variables can be overridden in each target section
 /^influx_.+/ = influx_location = In the basement
 accept_redirects = yes
 extraopts = -some-letter-the-author-did-not-think-of
 ignore_cache = yes
 ipversion = 4
 pings = 5
 port = 80
 priority = 6
 prot = 3443
 revalidate_data = no
 timeout = 20
 tos = 0xa0
 url = /
 waittime = 1
 # [...]
 *** Targets ***
 probe = EchoPingHttps # if this should be the default probe
 # [...]
 + mytarget
 # probe = EchoPingHttps # if the default probe is something else
 host = my.host
 /^influx_.+/ = influx_location = In the basement
 accept_redirects = yes
 extraopts = -some-letter-the-author-did-not-think-of
 ignore_cache = yes
 ipversion = 4
 pings = 5
 port = 80
 priority = 6
 prot = 3443
 revalidate_data = no
 timeout = 20
 tos = 0xa0
 url = /
 waittime = 1</code></pre><h2>DESCRIPTION</h2>
<p>As <b>EchoPingHttp</b>(3pm), but SSL-enabled.</p> <h2>VARIABLES</h2>
<p>Supported probe-specific variables:</p>
<dl> 
<dt>binary</dt> 
<dd>The location of your echoping binary. <p>Default value: /usr/bin/echoping</p> </dd> 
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
<dt>accept_redirects</dt> 
<dd>The <b><a href="/docs/linux/man/1-echoping/">echoping</a></b>(1) &quot;-R&quot; option: Accept HTTP status codes 3xx (redirections) as normal responses instead of treating them as errors. Note that this option is only available starting with Echoping 6. <p>Enabled if the value is anything other than 'no' or '0'.</p> <p>Example value: yes</p> </dd> 
<dt>extraopts</dt> 
<dd>Any extra options specified here will be passed unmodified to <b><a href="/docs/linux/man/1-echoping/">echoping</a></b>(1). <p>Example value: -some-letter-the-author-did-not-think-of</p> </dd> 
<dt>ignore_cache</dt> 
<dd>The <b><a href="/docs/linux/man/1-echoping/">echoping</a></b>(1) &quot;-A&quot; option: force the proxy to ignore the cache. Enabled if the value is anything other than 'no' or '0'. <p>Example value: yes</p> </dd> 
<dt>ipversion</dt> 
<dd>The IP protocol used. Possible values are &quot;4&quot; and &quot;6&quot;. Passed to <b><a href="/docs/linux/man/1-echoping/">echoping</a></b>(1) as the &quot;-4&quot; or &quot;-6&quot; options. <p>Example value: 4</p> </dd> 
<dt>pings</dt> 
<dd>How many pings should be sent to each target, if different from the global value specified in the Database section. Note that the number of pings in the RRD files is fixed when they are originally generated, and if you change this parameter afterwards, you'll have to delete the old RRD files or somehow convert them. <p>Example value: 5</p> </dd> 
<dt>port</dt> 
<dd>The TCP port to use. <p>Example value: 80</p> </dd> 
<dt>priority</dt> 
<dd>The &quot;-p&quot; <b><a href="/docs/linux/man/1-echoping/">echoping</a></b>(1) option. <p>Example value: 6</p> </dd> 
<dt>prot</dt> 
<dd>Example value: 3443 <p>Default value: 443</p> </dd> 
<dt>revalidate_data</dt> 
<dd>The <b><a href="/docs/linux/man/1-echoping/">echoping</a></b>(1) &quot;-a&quot; option: force the proxy to revalidate data with original server. Enabled if the value is anything other than 'no' or '0'. <p>Example value: no</p> </dd> 
<dt>timeout</dt> 
<dd>The &quot;-t&quot; <b><a href="/docs/linux/man/1-echoping/">echoping</a></b>(1) option. <p>Example value: 20</p> <p>Default value: 10</p> </dd> 
<dt>tos</dt> 
<dd>The &quot;-P&quot; <b><a href="/docs/linux/man/1-echoping/">echoping</a></b>(1) option. <p>Example value: 0xa0</p> </dd> 
<dt>url</dt> 
<dd>The URL to be requested from the web server or cache. Can be either relative (/...) for web servers or absolute (http://...) for caches. <p>Default value: /</p> </dd> 
<dt>waittime</dt> 
<dd>The &quot;-w&quot; <b><a href="/docs/linux/man/1-echoping/">echoping</a></b>(1) option. <p>Example value: 1</p> </dd>
</dl> <h2>AUTHORS</h2>
<p>Niko Tyni &lt;ntyni@iki.fi&gt;</p> <h2>NOTES</h2>
<p>You should consider setting a lower value for the &quot;pings&quot; variable than the default 20, as repetitive URL fetching may be quite heavy on the server.</p> <h2>SEE ALSO</h2>
<p>Smokeping::probes::EchoPingHttp</p>
