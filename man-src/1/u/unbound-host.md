---

title: "unbound-host(1)"
name: "unbound-host"
section: "1"
letter: "u"
url: "/docs/linux/man/1-unbound-host/"
description: "unbound-host – Unbound 1.25.1 DNS lookup utility."
---

<p>unbound-host – Unbound 1.25.1 DNS lookup utility.</p> <h2>SYNOPSIS</h2>
<pre><code>unbound-host [-C configfile] [-vdhr46D] [-c class] [-t type] [-y key] [-f keyfile] [-F namedkeyfile] hostname</code></pre><h2>DESCRIPTION</h2>
<p><b>unbound-host</b> uses the Unbound validating resolver to query for the hostname and display results. With the <i>-v</i> option it displays validation status: secure, insecure, bogus (security failure).</p>
<p>By default it reads no configuration file whatsoever. It attempts to reach the internet root servers. With <i>-C</i> an unbound config file and with <i>-r</i> <b>resolv.conf</b> can be read.</p>
<p>The available options are:</p> <dl> 
<dt><b>hostname</b></dt> 
<dd>This name is resolved (looked up in the DNS). If a IPv4 or IPv6 address is given, a reverse lookup is performed.</dd>
</dl><dl> 
<dt><b>-h</b></dt> 
<dd>Show the version and commandline option help.</dd>
</dl><dl> 
<dt><b>-v</b></dt> 
<dd>Enable verbose output and it shows validation results, on every line. Secure means that the NXDOMAIN (no such domain name), nodata (no such data) or positive data response validated correctly with one of the keys. Insecure means that that domain name has no security set up for it. Bogus (security failure) means that the response failed one or more checks, it is likely wrong, outdated, tampered with, or broken.</dd>
</dl><dl> 
<dt><b>-d</b></dt> 
<dd>Enable debug output to stderr. One <i>-d</i> shows what the resolver and validator are doing and may tell you what is going on. More times, <i>-d</i> <i>-d</i>, gives a lot of output, with every packet sent and received.</dd>
</dl><dl> 
<dt><b>-c &lt;class&gt;</b></dt> 
<dd>Specify the class to lookup for, the default is IN the internet class.</dd>
</dl><dl> 
<dt><b>-t &lt;type&gt;</b></dt> 
<dd>Specify the type of data to lookup. The default looks for IPv4, IPv6 and mail handler data, or domain name pointers for reverse queries.</dd>
</dl><dl> 
<dt><b>-y &lt;key&gt;</b></dt> 
<dd>Specify a public key to use as trust anchor. This is the base for a chain of trust that is built up from the trust anchor to the response, in order to validate the response message. Can be given as a DS or DNSKEY record. For example:</dd>
</dl> 
<pre>-y &quot;example.com DS 31560 5 1 1CFED84787E6E19CCF9372C1187325972FE546CD&quot;
</pre>
<dl> 
<dt><b>-D</b></dt> 
<dd>Enables DNSSEC validation. Reads the root anchor from the default configured root anchor at the default location, <b>/usr/share/dns/root.key</b>.</dd>
</dl><dl> 
<dt><b>-f &lt;keyfile&gt;</b></dt> 
<dd>Reads keys from a file. Every line has a DS or DNSKEY record, in the format as for <i>-y</i>. The zone file format, the same as <b>dig</b> and <b>drill</b> produce.</dd>
</dl><dl> 
<dt><b>-F &lt;namedkeyfile&gt;</b></dt> 
<dd>Reads keys from a BIND-style <b>named.conf</b> file. Only the <b>trusted-key {};</b> entries are read.</dd>
</dl><dl> 
<dt><b>-C &lt;configfile&gt;</b></dt> 
<dd>Uses the specified unbound.conf to prime <i><a href="/docs/linux/man/3-libunbound/">libunbound</a>(3)</i>. Pass it as first argument if you want to override some options from the config file with further arguments on the commandline.</dd>
</dl><dl> 
<dt><b>-r</b></dt> 
<dd>Read <b>/etc/resolv.conf</b>, and use the forward DNS servers from there (those could have been set by DHCP). More info in <i><a href="/docs/linux/man/5-resolv-conf/">resolv.conf</a>(5)</i>. Breaks validation if those servers do not support DNSSEC.</dd>
</dl><dl> 
<dt><b>-4</b></dt> 
<dd>Use solely the IPv4 network for sending packets.</dd>
</dl><dl> 
<dt><b>-6</b></dt> 
<dd>Use solely the IPv6 network for sending packets.</dd>
</dl><h2>EXAMPLES</h2>
<p>Some examples of use. The keys shown below are fakes, thus a security failure is encountered.</p> 
<pre>$ unbound-host www.example.com
$ unbound-host -v -y &quot;example.com DS 31560 5 1 1CFED84787E6E19CCF9372C1187325972FE546CD&quot; www.example.com
$ unbound-host -v -y &quot;example.com DS 31560 5 1 1CFED84787E6E19CCF9372C1187325972FE546CD&quot; 192.0.2.153
</pre>
<h2>EXIT CODE</h2>
<p>The <b>unbound-host</b> program exits with status code 1 on error, 0 on no error. The data may not be available on exit code 0, exit code 1 means the lookup encountered a fatal error.</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/5-unbound-conf/">unbound.conf</a>(5)</i>, <i><a href="/docs/linux/man/8-unbound/">unbound</a>(8)</i>.</p> <h2>AUTHOR</h2>
<p>Unbound developers are mentioned in the CREDITS file in the distribution.</p> <h2>COPYRIGHT</h2>
<p>1999-2026, NLnet Labs</p>
