---
title: "blaeu-reach(1)"
name: "blaeu-reach"
section: "1"
letter: "b"
url: "/docs/linux/man/1-blaeu-reach/"
description: "Blaeu – Test reachability of the target, like ping"
---

<p>Blaeu – Test reachability of the target, like ping</p> <h2>SYNOPSIS</h2>
<pre><code>blaeu-reach target-IP-address ...</code></pre><h2>DESCRIPTION</h2> <h3>General options are:</h3>
<p><b>--verbose</b> or <b>-v</b> : makes the program more talkative</p>
<p><b>--help</b> or <b>-h</b> : this message</p>
<p><b>--displayprobes</b> or <b>-o</b> : display the probes numbers (WARNING: big lists)</p>
<p><b>--displayprobeasns</b> : display the (unique) probe ASNumbers (currently only for blaeu-resolve)</p>
<p><b>--cache-probes=</b>&lt;file.json&gt; : cache probe data</p>
<p><b>--country</b>=<i>2LETTERSCODE</i> or <b>-c</b> 2LETTERSCODE : limits the measurements to one country (default is world-wide)</p>
<p><b>--area</b>=<i>AREACODE</i> or <b>-a</b> AREACODE : limits the measurements to one area such as North-Central (default is world-wide)</p>
<p><b>--asn</b>=<i>ASnumber</i> or <b>-n</b> ASnumber : limits the measurements to one AS (default is all ASes)</p>
<p><b>--prefix</b>=<i>IPprefix</i> or <b>-f</b> IPprefix : limits the measurements to one IP prefix (default is all prefixes) WARNING: it must be an *exact* prefix in the global routing table</p>
<p><b>--probes</b>=<i>N</i> or <b>-s</b> N : selects the probes by giving explicit ID (one ID or a comma-separated list)</p>
<p><b>--requested</b>=<i>N</i> or <b>-r</b> N : requests N probes (default is 5)</p>
<p><b>--percentage</b>=<i>X</i> or <b>-p</b> X : stops the program as soon as X % of the probes reported a result (default is 90 %)</p>
<p><b>--measurement-ID</b>=<i>N</i> or <b>-m</b> N : do not start a measurement, just analyze a former one</p>
<p><b>--old-measurement</b> MSMID or <b>-g</b> MSMID : uses the probes of measurement MSMID</p>
<p><b>--include</b> TAGS or <b>-i</b> TAGS : limits the measurements to probes with these tags (a comma-separated list)</p>
<p><b>--exclude</b> TAGS or <b>-e</b> TAGS : excludes from measurements the probes with these tags (a comma-separated list)</p>
<p><b>--port</b>=<i>N</i> or <b>-t</b> N : destination port for TCP (default is 80)</p>
<p><b>--size</b>=<i>N</i> or <b>-z</b> N : number of bytes in the packet (default is 64 bytes)</p>
<p><b>--ipv4</b> or <b>-4</b> : uses IPv4 (default is IPv6, except if the parameter or option is an IP address, then it is automatically found)</p>
<p><b>--tags</b> TAGS : tag the measurement (no relationship with probes tags) (a comma-separated list)</p>
<p><b>--spread</b> or <b>-w</b> : spreads the tests (add a delay before the tests)</p>
<p><b>--private</b> : makes the measurement private</p>
<p><b>--resolve-on-probe</b> : resolve names with the probe's DNS resolver</p>
<p><b>--machine-readable</b> or <b>-b</b> : machine-readable output, to be consumed by tools like grep or cut</p> <h3>Also:</h3>
<p><b>--tests</b>=<i>N</i> or <b>-d</b> N : send N ICMP packets from each probe (default is 3)</p>
<p><b>--by_probe</b> : count the percentage of success by probe, not by test (useless if <b>--tests</b>=<i>1</i>)</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>Blaeu</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>Blaeu</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info Blaeu</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
