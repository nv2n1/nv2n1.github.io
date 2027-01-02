---
title: "ixfrdist(1)"
name: "ixfrdist"
section: "1"
letter: "i"
url: "/docs/linux/man/1-ixfrdist/"
description: "ixfrdist – An IXFR/AXFR-only server that re-distributes zones"
---

<p>ixfrdist – An IXFR/AXFR-only server that re-distributes zones</p> <h2>SYNOPSIS</h2>
<pre><code>ixfrdist [OPTION]...</code></pre><h2>DESCRIPTION</h2>
<p><b>ixfrdist</b> transfers zones from an authoritative server and re-serves these zones over AXFR and IXFR. It checks the SOA serial for all configured domains and downloads new versions to disk.</p>
<p>When a SOA query comes in and the client's address is allowed by the ACL, <b>ixfrdist</b> responds with the latest SOA for the zone it has. This query can be followed up with an IXFR or AXFR query, which will then be served to the client. Should an IXFR be served, <b>ixfrdist</b> will condense all differences it has for the domain into one IXFR.</p>
<p><b>ixfrdist</b> is configured with a configuration file in YAML format. Please see <b>ixfrdist.yml(5)</b> for information.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>--help</b></dt> 
<dd>Show all supported options</dd> 
<dt><b>--verbose</b></dt> 
<dd>Log INFO messages</dd> 
<dt><b>--debug</b></dt> 
<dd>Log INFO and DEBUG messages</dd> 
<dt><b>--version</b></dt> 
<dd>Display the version of ixfrdist</dd> 
<dt><b>--config</b><i> &lt;PATH&gt;</i></dt> 
<dd>Load configuration from <i>PATH</i>, a YAML file. When not set, an <i>ixfrdist.yml</i> is attempted to be read from the SYSCONFDIR.</dd>
</dl><h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-ixplore/">ixplore</a>(1), <a href="/docs/linux/man/1-pdns_server/">pdns_server</a>(1), ixfrdist.yml(5)</p> <h2>AUTHOR</h2>
<p>PowerDNS.COM BV</p> <h2>COPYRIGHT</h2>
<p>PowerDNS.COM BV</p>
