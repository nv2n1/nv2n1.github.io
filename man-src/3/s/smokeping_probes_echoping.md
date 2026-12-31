---
title: "smokeping_probes_echoping(3)"
name: "smokeping_probes_echoping"
section: "3"
letter: "s"
url: "/docs/linux/man/3-smokeping_probes_echoping/"
description: "Smokeping::probes::EchoPing – an echoping(1) probe for SmokePing"
---

<p>Smokeping::probes::EchoPing – an <a href="/docs/linux/man/1-echoping/">echoping</a>(1) probe for SmokePing</p> <h2>OVERVIEW</h2>
<p>Measures TCP or UDP echo (port 7) roundtrip times for SmokePing. Can also be used as a base class for other <b><a href="/docs/linux/man/1-echoping/">echoping</a></b>(1) probes.</p> <h2>SYNOPSIS</h2>
<pre><code> *** Probes ***
 +EchoPing
 binary = /usr/bin/echoping
 forks = 5
 offset = 50%
 step = 300
 # The following variables can be overridden in each target section
 /^influx_.+/ = influx_location = In the basement
 extraopts = -some-letter-the-author-did-not-think-of
 fill = A
 ipversion = 4
 pings = 5
 priority = 6
 size = 510
 timeout = 1
 tos = 0xa0
 udp = no
 waittime = 1
 # [...]
 *** Targets ***
 probe = EchoPing # if this should be the default probe
 # [...]
 + mytarget
 # probe = EchoPing # if the default probe is something else
 host = my.host
 /^influx_.+/ = influx_location = In the basement
 extraopts = -some-letter-the-author-did-not-think-of
 fill = A
 ipversion = 4
 pings = 5
 priority = 6
 size = 510
 timeout = 1
 tos = 0xa0
 udp = no
 waittime = 1</code></pre><h2>DESCRIPTION</h2>
<p>See <b><a href="/docs/linux/man/1-echoping/">echoping</a></b>(1) for details of the options below.</p> <h2>VARIABLES</h2>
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
<dt>extraopts</dt> 
<dd>Any extra options specified here will be passed unmodified to <b><a href="/docs/linux/man/1-echoping/">echoping</a></b>(1). <p>Example value: -some-letter-the-author-did-not-think-of</p> </dd> 
<dt>fill</dt> 
<dd>The &quot;-f&quot; <b><a href="/docs/linux/man/1-echoping/">echoping</a></b>(1) option. <p>Example value: A</p> </dd> 
<dt>ipversion</dt> 
<dd>The IP protocol used. Possible values are &quot;4&quot; and &quot;6&quot;. Passed to <b><a href="/docs/linux/man/1-echoping/">echoping</a></b>(1) as the &quot;-4&quot; or &quot;-6&quot; options. <p>Example value: 4</p> </dd> 
<dt>pings</dt> 
<dd>How many pings should be sent to each target, if different from the global value specified in the Database section. Note that the number of pings in the RRD files is fixed when they are originally generated, and if you change this parameter afterwards, you'll have to delete the old RRD files or somehow convert them. <p>Example value: 5</p> </dd> 
<dt>priority</dt> 
<dd>The &quot;-p&quot; <b><a href="/docs/linux/man/1-echoping/">echoping</a></b>(1) option. <p>Example value: 6</p> </dd> 
<dt>size</dt> 
<dd>The &quot;-s&quot; <b><a href="/docs/linux/man/1-echoping/">echoping</a></b>(1) option. <p>Example value: 510</p> </dd> 
<dt>timeout</dt> 
<dd>The &quot;-t&quot; <b><a href="/docs/linux/man/1-echoping/">echoping</a></b>(1) option. <p>Example value: 1</p> <p>Default value: 5</p> </dd> 
<dt>tos</dt> 
<dd>The &quot;-P&quot; <b><a href="/docs/linux/man/1-echoping/">echoping</a></b>(1) option. <p>Example value: 0xa0</p> </dd> 
<dt>udp</dt> 
<dd>The &quot;-u&quot; <b><a href="/docs/linux/man/1-echoping/">echoping</a></b>(1) option. Values other than '0' and 'no' enable UDP. <p>Example value: no</p> </dd> 
<dt>waittime</dt> 
<dd>The &quot;-w&quot; <b><a href="/docs/linux/man/1-echoping/">echoping</a></b>(1) option. <p>Example value: 1</p> </dd>
</dl> <h2>AUTHORS</h2>
<p>Niko Tyni &lt;ntyni@iki.fi&gt;</p> <h2>BUGS</h2>
<p>Should we test the availability of the service at startup? After that it's too late to complain.</p>
<p>The location of the echoping binary should probably be a global variable instead of a probe-specific one. As things are, every EchoPing -derived probe has to declare it if the default (/usr/bin/echoping) isn't correct.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-echoping/">echoping</a></b>(1), Smokeping::probes::EchoPingHttp etc., &lt;http://echoping.sourceforge.net/&gt;</p>
