---
title: "vcl-probe(7)"
name: "vcl-probe"
section: "7"
letter: "v"
url: "/docs/linux/man/7-vcl-probe/"
description: "VCL-probe – Configuring Backend Health Probes"
---

<p>VCL-probe - Configuring Backend Health Probes</p> <h2>Backend health probes</h2>
<p>Varnish can be configured to periodically send a request to test if a backend is answering and thus &quot;healthy&quot;.</p>
<p>Probes can be configured per backend:</p> 
<pre>backend foo {
    [...]
    .probe = {
        [...]
    }
}
</pre>
<p>They can be named and shared between backends:</p> 
<pre>probe light {
    [...]
}
backend foo {
    .probe = light;
}
backend bar {
    .probe = light;
}
</pre>
<p>Or a <b>default</b> probe can be defined, which applies to all backends without a specific <b>.probe</b> configured:</p> 
<pre>probe default {
    [...]
}
</pre>
<p>The basic syntax is the same as for backends:</p> 
<pre>probe name {
    .attribute1 = value;
    .attribute2 = &quot;value&quot;;
    [...]
}
</pre>
<p>There are no mandatory attributes, they all have defaults.</p> <h2>Attribute .url</h2>
<p>The URL to query. Defaults to <b>/</b>:</p> 
<pre>.url = &quot;/health-probe&quot;;
</pre>
<h2>Attribute .request</h2>
<p>Can be used to specify a full HTTP/1.1 request to be sent:</p> 
<pre>.request = &quot;GET / HTTP/1.1&quot;
    &quot;Host: example.com&quot;
    &quot;X-Magic: We're fine with this.&quot;
    &quot;Connection: close&quot;;
</pre>
<p>Each of the strings will have <b>CRLF</b> appended and a final HTTP header block terminating <b>CRLF</b> will be appended as well.</p>
<p>Because connection shutdown is part of the health check, <b>Connection: close</b> is mandatory.</p> <h2>Attribute .expected_response</h2>
<p>The expected HTTP status, defaults to <b>200</b>:</p> 
<pre>.expected_response = 418;
</pre>
<h2>Attribute .expect_close</h2>
<p>Whether or not to expect the backend to close the underlying connection.</p>
<p>Accepts <b>true</b> or <b>false</b>, defaults to <b>true</b>:</p> 
<pre>.expect_close = false;
</pre>
<p>Warning: when the backend does not close the connection, setting <b>expect_close</b> to <b>false</b> makes probe tasks wait until they time out before inspecting the response.</p> <h2>Attribute .timeout</h2>
<p>How fast the probe must succeed, default is two seconds:</p> 
<pre>.timeout = 10s;
</pre>
<h2>Attribute .interval</h2>
<p>Time between probes, default is five seconds:</p> 
<pre>.interval = 1m;
</pre>
<h2>The backend health shift register</h2>
<p>Backend health probes uses a 64 stage shift register to remember the most recent health probes and to evaluate the total health of the backend.</p>
<p>In the CLI, a good backend health status looks like this:</p> 
<pre>varnish&gt; backend.list -p boot.backend
Backend name    Admin    Probe    Health     Last change
boot.backend    probe    5/5      healthy    Wed, 13 Jan 2021 10:31:50 GMT
 Current states  good:  5 threshold:  4 window:  5
  Average response time of good probes: 0.000793
  Oldest ================================================== Newest
  4444444444444444444444444444444444444444444444444444444444444444 Good IPv4
  XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX Good Xmit
  RRRRRRRRRRRRRRRRRRRRRRR----RRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRR Good Recv
  HHHHHHHHHHHHHHHHHHHHHHH--------HHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHH Happy
</pre>
<p>Starting from the bottom, the last line shows that this backend has been declared &quot;Happy&quot; for most the 64 health probes, but there were some trouble some while ago.</p>
<p>However, in this case the <b>.window</b> is configured to five, and the <b>.threshold</b> is set to four, so at this point in time, the backend is considered fully healthy.</p>
<p>An additional <b>.initial</b> fills that many &quot;happy&quot; entries in the shift register when the VCL is loaded, so that backends can quickly become healthy, even if their health is normally considered over many samples:</p> 
<pre>.interval = 1s;
.window = 60;
.threshold = 45;
.initial = 43;
</pre>
<p>This backend will be considered healthy if three out of four health probes in the last minute were good, but it becomes healthy as soon as two good probes have happened after the VCL was loaded.</p>
<p>The default values are:</p> <ul> <li><b>.window</b> = 8</li> <li><b>.threshold</b> = 3</li> <li><b>.initial</b> = one less than <b>.threshold</b></li>
</ul><p>Note that the default <b>.initial</b> means that the backend will be marked unhealthy until the first probe response come back successful. This means that for backends created on demand (by vmods) cannot use the default value for <b>.initial</b>, as the freshly created backend would very likely still be unhealthy when the backend request happens.</p> <h3>SEE ALSO</h3> <ul> <li><i><a href="/docs/linux/man/1-varnishd/">varnishd</a>(1)</i></li> <li><i><a href="/docs/linux/man/7-vcl/">vcl</a>(7)</i></li> <li><i>vcl-backend(7)</i></li> <li><i><a href="/docs/linux/man/3-vmod_directors/">vmod_directors</a>(3)</i></li> <li><i><a href="/docs/linux/man/3-vmod_std/">vmod_std</a>(3)</i></li>
</ul><h3>HISTORY</h3>
<p>VCL was developed by Poul-Henning Kamp in cooperation with Verdens Gang AS, Redpill Linpro and Varnish Software. This manual page is written by Per Buer, Poul-Henning Kamp, Martin Blix Grydeland, Kristian Lyngstøl, Lasse Karstensen and others.</p> <h3>COPYRIGHT</h3>
<p>This document is licensed under the same license as Varnish itself. See LICENSE for details.</p> <ul> <li>Copyright (c) 2006 Verdens Gang AS</li> <li>Copyright (c) 2006-2021 Varnish Software AS</li>
</ul>
