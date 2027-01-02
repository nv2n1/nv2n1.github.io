---
title: "gnunet-zoneimport(1)"
name: "gnunet-zoneimport"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gnunet-zoneimport/"
description: "gnunet-zoneimport – import DNS zone into GNS zone"
---

<p><code>gnunet-zoneimport</code> – import DNS zone into GNS zone</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>gnunet-zoneimport</code></td> <td>[<code>-c</code> <var>FILENAME</var> | <code>--config=</code><var>FILENAME</var>] [<code>-h</code> | <code>--help</code>] [<code>-m</code> <var>RELATIVETIME</var> | <code>--minimum-expiration=</code><var>RELATIVETIME</var>] [<code>-s</code> <var>MAPSIZE</var> | <code>--size=</code><var>MAPSIZE</var>] ⟨<var>IP</var>⟩</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>gnunet-zoneimport</code> reads a list of domain names (FQDN) from stdin and issues DNS queries for each of the domain names given. It then checks if a local ego with a name matching the domain exists. Specifically, if the domain name is &quot;example.fr&quot;, it will check if an ego &quot;fr&quot; exists, while for a domain &quot;example.com.fr&quot; it will look for an ego called &quot;com.fr&quot;). If so, it will convert the DNS records into GNS records (in particular converting NS records and glue records to GNS2DNS records) and add them to the namestore under the label (&quot;example&quot; in the examples above).</p>
<p>The arguments given to gnunet-zoneimport is a list of IP addresses of DNS servers to query.</p>
<p>gnunet-zoneimport will usually never terminate: it will check when DNS records expire, and re-issue requests when the old DNS records have expired so that GNS always has the latest data.</p>
<p>gnunet-zoneimport will issue many DNS queries in parallel, but is rate-limited in various ways, so most DNS servers should easily handle the load. gnunet-zoneimport will perform a limited number of retries if queries fail.</p>
<p>gnunet-zoneimport operates incrementally. It will check if the namestore already has (non-expired) records stored for a given name in the respective zone and not issue those requests again. Thus, it is fine to restart gnunet-zoneimport whenever the list of domain names changes.</p>
<p>Finally, gnunet-zoneimport keeps information for each domain name in memory. This consumes about 200 bytes per domain name, or 1 GB for 5 million labels.</p>
<dl> 
<dt><code>-c</code> <var>FILENAME</var> | <code>--config=</code><var>FILENAME</var></dt> 
<dd>Use the configuration file FILENAME.</dd> 
<dt><code>-h</code> | <code>--help</code></dt> 
<dd>Print short help on options.</dd> 
<dt><code>-m</code> <var>RELATIVETIME</var> | <code>--minimum-expiration=</code><var>RELATIVETIME</var></dt> 
<dd>Ensure that imported DNS records never have an expiration time that is less than RELATIVETIME into the future. RELATIVETIME is a time given like &quot;1 week&quot; or &quot;1 h&quot;. If DNS returns records with a shorter lifetime, gnunet-zoneimport will simply bump the lifetime to the specified value (relative to the time of the import). Default is zero.</dd> 
<dt><code>-s</code> <var>MAPSIZE</var> | <code>--size=</code><var>MAPSIZE</var></dt> 
<dd>Specifies the size (in number of entries) to use for the main hash map. The value provided should be at least twice the number of domain names that will be given to the tool. This option is required for very large zones where the number of records encountered is too large for the automatic growth mechanism to work (that one is limited to at most 16 MB allocations for security reasons). Do not worry about this unless you are importing millions of domain names from a zone.</dd> 
<dt>⟨<var>IP</var>⟩</dt> 
<dd>IP Is the list of IPs given.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Typical invocation would be:</p>

<p><code>$ gnunet-zoneimport 1.2.3.4 &lt; names.txt</code></p> <h2>SEE ALSO</h2>
<p>gnunet-gns(1), gnunet-namestore(1)</p>
<p>The full documentation for gnunet is maintained as a Texinfo manual. If the <a href="/docs/linux/man/1-info/">info</a>(1) and gnunet programs are properly installed at your site, the command</p>

<p><code>info gnunet</code></p>
<p>should give you access to the complete handbook,</p>

<p><code>info gnunet-c-tutorial</code></p>
<p>will give you access to a tutorial for developers.</p>
<p>Depending on your installation, this information is also available in gnunet(7) and gnunet-c-tutorial(7).</p> <h2>BUGS</h2>
<p>Report bugs by using <a href="https://bugs.gnunet.org">https://bugs.gnunet.org</a> or by sending electronic mail to &lt;<a href="mailto:gnunet-developers@gnu.org">gnunet-developers@gnu.org</a>&gt;.</p>
