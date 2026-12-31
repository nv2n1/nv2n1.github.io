---
title: "smokeping_probes_webproxyfilter(3)"
name: "smokeping_probes_webproxyfilter"
section: "3"
letter: "s"
url: "/docs/linux/man/3-smokeping_probes_webproxyfilter/"
description: "Smokeping::probes::WebProxyFilter – tests webproxy filter performance and function."
---

<p>Smokeping::probes::WebProxyFilter – tests webproxy filter performance and function.</p> <h2>OVERVIEW</h2>
<p>This probe tests if your filtering webproxy is working properly. Drawing from a list of forbidden websites, it tries to establish a connection to each one of them and registers a 'loss' when it succeeds.</p>
<p>If you want to test availability of a website, use the EchoPingHttp probe.</p> <h2>SYNOPSIS</h2>
<pre><code> *** Probes ***
 +WebProxyFilter
 forks = 5
 maxsize = 2000
 min_interval = 0.1
 offset = 50%
 step = 300
 timeout = 15
 useragent = SmokePing/2.x (WebProxyFilter Probe)
 # The following variables can be overridden in each target section
 /^influx_.+/ = influx_location = In the basement
 deny_re = Access Prohibited
 more_hosts = www.playboy.com, www.our-competition.com
 pings = 5
 timeout = 2
 # [...]
 *** Targets ***
 probe = WebProxyFilter # if this should be the default probe
 # [...]
 + mytarget
 # probe = WebProxyFilter # if the default probe is something else
 host = my.host
 /^influx_.+/ = influx_location = In the basement
 deny_re = Access Prohibited
 more_hosts = www.playboy.com, www.our-competition.com
 pings = 5
 timeout = 2</code></pre><h2>DESCRIPTION</h2>
<p>The probe uses the LWP::UserAgent module to retrieve a series of webpages. It expects to get the firewalls 'site-prohibited' page. Any other response (or a real loss) gets logged as a loss and can be used to trigger an alarm.</p>
<p>The probe tries to be nice to the firewall and waits at least X seconds between starting filetransfers, where X is the value of the probe specific `min_interval' variable (1 by default).</p>
<p>Many variables can be specified either in the probe or in the target definition, the target-specific variable will override the prove-specific variable.</p> <h2>VARIABLES</h2>
<p>Supported probe-specific variables:</p>
<dl> 
<dt>forks</dt> 
<dd>Run this many concurrent processes at maximum <p>Example value: 5</p> <p>Default value: 5</p> </dd> 
<dt>maxsize</dt> 
<dd>How much of the webpage should be retrieved. <p>Default value: 2000</p> </dd> 
<dt>min_interval</dt> 
<dd>The minimum interval between each starting GETs in seconds. <p>Example value: 0.1</p> <p>Default value: 1</p> </dd> 
<dt>offset</dt> 
<dd>If you run many probes concurrently you may want to prevent them from hitting your network all at the same time. Using the probe-specific offset parameter you can change the point in time when each probe will be run. Offset is specified in % of total interval, or alternatively as 'random', and the offset from the 'General' section is used if nothing is specified here. Note that this does NOT influence the rrds itself, it is just a matter of when data acquisition is initiated. (This variable is only applicable if the variable 'concurrentprobes' is set in the 'General' section.) <p>Example value: 50%</p> </dd> 
<dt>step</dt> 
<dd>Duration of the base interval that this probe should use, if different from the one specified in the 'Database' section. Note that the step in the RRD files is fixed when they are originally generated, and if you change the step parameter afterwards, you'll have to delete the old RRD files or somehow convert them. (This variable is only applicable if the variable 'concurrentprobes' is set in the 'General' section.) <p>Example value: 300</p> </dd> 
<dt>timeout</dt> 
<dd>How long a single 'ping' takes at maximum <p>Example value: 15</p> <p>Default value: 5</p> </dd> 
<dt>useragent</dt> 
<dd>The web browser we claim to be, just in case the FW is interested <p>Default value: SmokePing/2.x (WebProxyFilter Probe)</p> </dd>
</dl>
<p>Supported target-specific variables:</p>
<dl> 
<dt>/^influx_.+/</dt> 
<dd>This is a tag that will be sent to influxdb and has no impact on the probe measurement. The tag name will be sent without the &quot;influx_&quot; prefix, which will be replaced with &quot;tag_&quot; instead. Tags can be used for filtering. <p>Example value: influx_location = In the basement</p> </dd> 
<dt>deny_re</dt> 
<dd>Regular expression, matching the 'deny' response from the firewall <p>Example value: Access Prohibited</p> </dd> 
<dt>more_hosts</dt> 
<dd>A comma separated list of banned websites to test in addition to the one specified in the <i>host</i> variable. The websites will be tested one after the other in one round, this means that while normal probes do run the same test several times in a row, this one will alter the webpage with each round. The reason for this is, that even though we try to retrieve remote webpages, the answer will come from the firewall every time, so we kill two birds in one go. First we test the firewalls latency and second we make sure its filter works properly. <p>Example value: www.playboy.com, www.our-competition.com</p> </dd> 
<dt>pings</dt> 
<dd>How many pings should be sent to each target, if different from the global value specified in the Database section. Note that the number of pings in the RRD files is fixed when they are originally generated, and if you change this parameter afterwards, you'll have to delete the old RRD files or somehow convert them. <p>Example value: 5</p> </dd> 
<dt>timeout</dt> 
<dd>Timeout in seconds for the test complete. <p>Example value: 2</p> <p>Default value: 2</p> </dd>
</dl> <h2>AUTHORS</h2>
<p>Tobias Oetiker &lt;tobi@oetiker.ch&gt; sponsored by Virtela</p> <h2>BUGS</h2>
<p>This probe is somewhat unortodox, since it regards the successful retrieval of a banned webpage as a loss.</p>
