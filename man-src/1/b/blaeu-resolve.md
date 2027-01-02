---
title: "blaeu-resolve(1)"
name: "blaeu-resolve"
section: "1"
letter: "b"
url: "/docs/linux/man/1-blaeu-resolve/"
description: "Blaeu – Use the DNS to resolve the name"
---

<p>Blaeu – Use the DNS to resolve the name</p> <h2>SYNOPSIS</h2>
<pre><code>blaeu-resolve domain-name</code></pre><h2>DESCRIPTION</h2> <h3>General options are:</h3>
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
<p><b>--displayresolvers</b> or <b>-l</b> : display the resolvers IP addresses (WARNING: big lists)</p>
<p><b>--norecursive</b> or <b>-Z</b> : asks the resolver to NOT recurse (default is to recurse, note <b>--norecursive</b> works ONLY if asking a specific resolver, not with the default one)</p>
<p><b>--dnssec</b> or <b>-D</b> : asks the resolver the DNSSEC records</p>
<p><b>--nsid</b> : asks the resolver with NSID (name server identification)</p>
<p><b>--ede</b> : displays EDE (Extended DNS Errors)</p>
<p><b>--ednssize</b>=<i>N</i> or <b>-B</b> N : asks for EDNS with the &quot;payload size&quot; option (default is very old DNS, without EDNS)</p>
<p><b>--tcp</b>: uses TCP (default is UDP)</p>
<p><b>--tls</b>: uses TLS (implies TCP)</p>
<p><b>--checkingdisabled</b> or <b>-k</b> : asks the resolver to NOT perform DNSSEC validation</p>
<p><b>--displayvalidation</b> or <b>-j</b> : displays the DNSSEC validation status</p>
<p><b>--displayrtt</b> : displays the average RTT</p>
<p><b>--authority</b> : displays the Authority section of the answer</p>
<p><b>--additional</b> : displays the Additional section of the answer</p>
<p><b>--sort</b> or <b>-S</b> : sort the result sets</p>
<p><b>--type</b> or <b>-q</b> : query type (default is AAAA)</p>
<p><b>--class</b> : query class (default is IN)</p>
<p><b>--severalperprobe</b> : count all the resolvers of each probe (default is to count only the first to reply)</p>
<p><b>--nameserver</b>=<i>name_or_IPaddr[</i>,...] or <b>-x</b> name_or_IPaddr : query this name server (default is to query the probe's resolver)</p>
<p><b>--probe_id</b> : prepend probe ID (and timestamp) to the domain name (default is to abstain)</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>Blaeu</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>Blaeu</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info Blaeu</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
