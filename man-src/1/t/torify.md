---

title: "torify(1)"
name: "torify"
section: "1"
letter: "t"
url: "/docs/linux/man/1-torify/"
description: "torify – wrapper for torsocks and tor"
---

<p>torify – wrapper for torsocks and tor</p> <h2>SYNOPSIS</h2>
<pre><code>torify application [application’s
    arguments]</code></pre><h2>DESCRIPTION</h2>
<p><b>torify</b> is a simple wrapper that calls torsocks with a tor-specific configuration file.</p>
<p>It is provided for backward compatibility; instead you should use torsocks.</p> <h2>WARNING</h2>
<p>When used with torsocks, torify should not leak DNS requests or UDP data.</p>
<p>torify can leak ICMP data.</p>
<p>torify will not ensure that different requests are processed on different circuits.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-tor/">tor</a></b>(1), <b><a href="/docs/linux/man/1-torsocks/">torsocks</a></b>(1)</p> <h2>AUTHOR</h2>
<p><b>Tor Project, Inc.</b></p>
<p>Author.</p>
