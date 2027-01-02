---
title: "ipfixcol2-timecheck-output(7)"
name: "ipfixcol2-timecheck-output"
section: "7"
letter: "i"
url: "/docs/linux/man/7-ipfixcol2-timecheck-output/"
description: "ipfixcol2-timecheck-output – Time Check (output plugin)"
---

<p>ipfixcol2-timecheck-output - Time Check (output plugin)</p> <h2>Description</h2>
<p>The plugin checks that start and end timestamps of each flow record are relatively recent. Based on configured parameters it reports flows with timestamps from the future (i.e. greater than the current system time) and timestamps from the distant past.</p>
<p>Timestamp anomalies are usually caused by missing clock synchronization (e.g. NTP) or invalid implementation on side of the exporter. If the anomaly is detected, the plugin will print details on the standard output.</p>
<p>Only following standard IANA timestamps are supported:</p> <ul> <li>ID 150 (flowStartSeconds)</li> <li>ID 151 (flowEndSeconds)</li> <li>ID 152 (flowStartMilliseconds)</li> <li>ID 153 (flowEndMilliseconds)</li> <li>ID 154 (flowStartMicroseconds)</li> <li>ID 155 (flowEndMicroseconds)</li> <li>ID 156 (flowStartNanoseconds)</li> <li>ID 157 (flowEndNanoseconds)</li>
</ul><h2>Example configuration</h2> 
<pre>&lt;output&gt;
    &lt;name&gt;TimeCheck output&lt;/name&gt;
    &lt;plugin&gt;timecheck&lt;/plugin&gt;
    &lt;params&gt;
        &lt;devPast&gt;600&lt;/devPast&gt;
        &lt;devFuture&gt;0&lt;/devFuture&gt;
    &lt;/params&gt;
&lt;/output&gt;
</pre>
<h2>Parameters</h2> <dl> 
<dt><b><b>devPast</b></b></dt> 
<dd>Maximum allowed deviation between the current system time and timestamps from the past in seconds. The value must be greater than active and inactive timeouts of exporters and must also include a possible delay between expiration and processing on the collector. For example, let's say that active timeout and inactive timeout are 5 minutes and 30 seconds, respectively. Value 600 (i.e. 10 minutes) should be always enough for all flow data to be received and processed at the collector.</dd> 
<dt><b><b>devFuture</b></b></dt> 
<dd>Maximum allowed deviation between the current time and timestamps from the future in seconds. The collector should never receive flows with timestamp from the future, therefore, the value should be usually set to 0.</dd>
</dl><h2>Author</h2>
<p>Lukáš Huták (lukas.hutak@cesnet.cz)</p> <h2>Copyright</h2>
<p>Copyright © 2019 CESNET, z.s.p.o.</p>
