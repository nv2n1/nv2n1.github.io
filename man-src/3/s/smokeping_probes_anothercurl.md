---
title: "Smokeping_probes_AnotherCurl(3)"
name: "smokeping_probes_anothercurl"
section: "3"
letter: "s"
url: "/docs/linux/man/3-smokeping_probes_anothercurl/"
description: "Smokeping::probes::AnotherCurl – a curl(1) probe for SmokePing"
---

<p>Smokeping::probes::AnotherCurl – a <a href="/docs/linux/man/1-curl/">curl</a>(1) probe for SmokePing</p> <h2>OVERVIEW</h2>
<p>Fetches an HTTP or HTTPS URL using <b><a href="/docs/linux/man/1-curl/">curl</a></b>(1).</p> <h2>SYNOPSIS</h2>
<pre><code> *** Probes ***
 +AnotherCurl
 binary = /usr/bin/curl
 forks = 5
 offset = 50%
 step = 300
 # The following variables can be overridden in each target section
 /^influx_.+/ = influx_location = In the basement
 agent = User-Agent: Lynx/2.8.4rel.1 libwww-FM/2.14 SSL-MM/1.4.1 OpenSSL/0.9.6c
 extraargs = -6 --head --user user:password
 extrare = / /
 follow_redirects = yes
 include_redirects = yes
 insecure_ssl = 1
 interface = eth0
 pings = 5
 ssl2 = 1
 timeout = 20
 urlformat = http://%host%/ # mandatory
 write_out = 
 # [...]
 *** Targets ***
 probe = AnotherCurl # if this should be the default probe
 # [...]
 + mytarget
 # probe = AnotherCurl # if the default probe is something else
 host = my.host
 /^influx_.+/ = influx_location = In the basement
 agent = User-Agent: Lynx/2.8.4rel.1 libwww-FM/2.14 SSL-MM/1.4.1 OpenSSL/0.9.6c
 extraargs = -6 --head --user user:password
 extrare = / /
 follow_redirects = yes
 include_redirects = yes
 insecure_ssl = 1
 interface = eth0
 pings = 5
 ssl2 = 1
 timeout = 20
 urlformat = http://%host%/ # mandatory
 write_out =</code></pre><h2>DESCRIPTION</h2>
<p>(see <b><a href="/docs/linux/man/1-curl/">curl</a></b>(1) for details of the options below)</p> <h2>VARIABLES</h2>
<p>Supported probe-specific variables:</p>
<dl> 
<dt>binary</dt> 
<dd>The location of your curl binary. <p>Default value: /usr/bin/curl</p> </dd> 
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
<dt>agent</dt> 
<dd>The &quot;-A&quot; <b><a href="/docs/linux/man/1-curl/">curl</a></b>(1) option. This is a full HTTP User-Agent header including the words &quot;User-Agent:&quot;. Note that it does not need any quotes around it. <p>Example value: User-Agent: Lynx/2.8.4rel.1 libwww-FM/2.14 SSL-MM/1.4.1 OpenSSL/0.9.6c</p> </dd> 
<dt>extraargs</dt> 
<dd>Any extra arguments you might want to hand to <b><a href="/docs/linux/man/1-curl/">curl</a></b>(1). The arguments should be separated by the regexp specified in &quot;extrare&quot;, which contains just the space character (&quot; &quot;) by default. <p>Note that curl will be called with the resulting list of arguments without any shell expansion. If you need to specify any arguments containing spaces, you should set &quot;extrare&quot; to something else.</p> <p>As a complicated example, to explicitly set the &quot;Host:&quot; header in Curl requests, you need to set &quot;extrare&quot; to something else, eg. &quot;/;/&quot;, and then specify &quot;extraargs = --header;Host: www.example.com&quot;.</p> <p>Example value: -6 --head --user user:password</p> </dd> 
<dt>extrare</dt> 
<dd>The regexp used to split the extraargs string into an argument list, in the &quot;/regexp/&quot; notation. This contains just the space character (&quot; &quot;) by default, but if you need to specify any arguments containing spaces, you can set this variable to a different value. <p>Example value: / /</p> <p>Default value: / /</p> </dd> 
<dt>follow_redirects</dt> 
<dd>If this variable is set to 'yes', curl will follow any HTTP redirection steps (the '-L' option). If set to 'no', HTTP Location: headers will not be followed. See also 'include_redirects'. <p>Example value: yes</p> <p>Default value: no</p> </dd> 
<dt>include_redirects</dt> 
<dd>If this variable is set to 'yes', the measurement result will include the time spent on following any HTTP redirection steps. If set to 'no', only the last step is measured. See also 'follow_redirects'. <p>Example value: yes</p> <p>Default value: no</p> </dd> 
<dt>insecure_ssl</dt> 
<dd>The &quot;-k&quot; <b><a href="/docs/linux/man/1-curl/">curl</a></b>(1) option. Accept SSL connections that don't have a secure certificate chain to a trusted CA. Note that if you are going to monitor https targets, you'll probably have to either enable this option or specify the CA path to curl through extraargs below. For more info, see the <b><a href="/docs/linux/man/1-curl/">curl</a></b>(1) manual page. <p>Example value: 1</p> </dd> 
<dt>interface</dt> 
<dd>The &quot;--interface&quot; <b><a href="/docs/linux/man/1-curl/">curl</a></b>(1) option. Bind to a specific interface, IP address or host name. <p>Example value: eth0</p> </dd> 
<dt>pings</dt> 
<dd>How many pings should be sent to each target, if different from the global value specified in the Database section. Note that the number of pings in the RRD files is fixed when they are originally generated, and if you change this parameter afterwards, you'll have to delete the old RRD files or somehow convert them. <p>Example value: 5</p> </dd> 
<dt>ssl2</dt> 
<dd>The &quot;-2&quot; <b><a href="/docs/linux/man/1-curl/">curl</a></b>(1) option. Force SSL2. <p>Example value: 1</p> </dd> 
<dt>timeout</dt> 
<dd>The &quot;-m&quot; <b><a href="/docs/linux/man/1-curl/">curl</a></b>(1) option. Maximum timeout in seconds. <p>Example value: 20</p> <p>Default value: 10</p> </dd> 
<dt>urlformat</dt> 
<dd>The template of the URL to fetch. Can be any one that curl supports. Any occurrence of the string '%host%' will be replaced with the host to be probed. <p>Example value: http://%host%/</p> <p>This setting is mandatory.</p> </dd> 
<dt>write_out</dt> 
<dd>Choose which write-out value you want to send to Smokeping. Value can be one of: 'time_appconnect', 'time_connect', 'time_namelookup', 'time_pretransfer', 'time_redirect', 'time_starttransfer', 'time_total'. <p>Default behaviour is the same as legacy Curl probe one.</p> </dd>
</dl> <h2>AUTHORS</h2>
<pre> Gerald Combs &lt;gerald [AT] ethereal.com&gt;
 Niko Tyni &lt;ntyni@iki.fi&gt;
 Jean Baptiste Favre &lt;smokeping@jbfavre.org&gt;
</pre> <h2>NOTES</h2>
<p>You should consider setting a lower value for the &quot;pings&quot; variable than the default 20, as repetitive URL fetching may be quite heavy on the server.</p>
<p>The URL to be tested used to be specified by the variable 'url' in earlier versions of Smokeping, and the 'host' setting did not influence it in any way. The variable name has now been changed to 'urlformat', and it can (and in most cases should) contain a placeholder for the 'host' variable.</p>
<p>Legacy Curl probe only returns page load time. With AnotherCurl, you can specify which 'write-out' value you want to get (please refer to <b><a href="/docs/linux/man/1-curl/">curl</a></b>(1) for more details about write_out option.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-curl/">curl</a></b>(1), &lt;http://curl.haxx.se/&gt;</p>
