---
title: "sdig(1)"
name: "sdig"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sdig/"
description: "sdig – Perform a DNS query and show the results"
---

<p>sdig – Perform a DNS query and show the results</p> <h2>SYNOPSIS</h2>
<pre><code>sdig IP-ADDRESS-OR-DOH-URL PORT QNAME QTYPE [OPTION]</code></pre><h2>DESCRIPTION</h2>
<p><b>sdig</b> sends a DNS query to <i>IP-ADDRESS-OR-DOH-URL</i> on port <i>PORT</i> and displays the answer in a formatted way. If the address starts with an <b>h</b>, it is assumed to be a DoH endpoint, and <i>PORT</i> is ignored. If qname and qtype are both <i>-</i> and tcp is used, multiple lines are read from stdin, where each line contains a qname and a type. If the address is <b>stdin</b>, a DNS packet is read from stdin instead of from the network, and <i>PORT</i> is ignored. All input is literal and case-sensitive. Queries need option <i>recurse</i> to expect a resource record reply if the query target is not known to be the authoritative server for that record.</p> <h2>OPTIONS</h2>
<p>These options can be added to the commandline in any order.</p> <dl> 
<dt><b>class <i>CLASSNUM</i></b></dt> 
<dd>Send the query in the numbered class (like 3 for CHAOS) instead of the default 1 (for IN).</dd> 
<dt><b>dnssec</b></dt> 
<dd>Set the DO bit to request DNSSEC information.</dd> 
<dt><b>ednssubnet <i>SUBNET</i></b></dt> 
<dd>Send <i>SUBNET</i> in the edns-client-subnet option. If this option is not set, no edns-client-subnet option is set in the query.</dd> 
<dt><b>hidesoadetails</b></dt> 
<dd>Don't show the SOA serial in the response.</dd> 
<dt><b>hidettl</b></dt> 
<dd>Replace TTLs with <i>[ttl]</i> in the response.</dd> 
<dt><b>proxy <i>TCP?</i> <i>SRC</i> <i>DST</i></b></dt> 
<dd>Wrap query in PROXYv2 protocol with these parameters. The first parameter accepts 0 for UDP and 1 for TCP. The second and third take IP addresses and port.</dd> 
<dt><b>recurse</b></dt> 
<dd>Set the RD bit in the question.</dd> 
<dt><b>showflags</b></dt> 
<dd>Show the NSEC3 flags in the response (they are hidden by default).</dd> 
<dt><b>dumpluaraw</b></dt> 
<dd>Display record contents in a form suitable for dnsdist's <i>SpoofRawAction</i>.</dd> 
<dt><b>tcp</b></dt> 
<dd>Use TCP instead of UDP to send the query.</dd> 
<dt><b>dot</b></dt> 
<dd>use DoT instead of UDP to send a query. Implies tcp.</dd> 
<dt><b>insecure</b></dt> 
<dd>when using DoT, do not validate the server certificate.</dd> 
<dt><b>fastOpen</b></dt> 
<dd>when using TCP or, DoT, enable TCP Fast Open</dd> 
<dt><b>subjectName <i>name</i></b></dt> 
<dd>when using DoT, verify the server certificate is issued for <i>name</i>. The <i>openssl</i> provider will accept an empty name and still make sure the certificate is issued by a trusted CA, <i>gnutls</i> will only do the validation if a name is given. Default is the empty name. Also, note that older provide libraries might not validate at all.</dd> 
<dt><b>caStore <i>file</i></b></dt> 
<dd>when using DoT, read the trusted CA certificates from <i>file</i>. Default is to use the system provided CA store.</dd> 
<dt><b>tlsProvider <i>name</i></b></dt> 
<dd>when using DoT, use TLS provider <i>name</i>. Currently supported (if compiled in): <i>openssl</i> and <i>gnutls</i>. Default is <i>openssl</i> if available.</dd> 
<dt><b>opcode <i>OPNUM</i></b></dt> 
<dd>Use opcode <i>OPNUM</i> instead of 0 (Query). For example, <b>sdig 192.0.2.1 53 example.com SOA opcode 4</b> sends a <b>NOTIFY</b>.</dd> 
<dt><b>cookie <i>COOKIE</i></b></dt> 
<dd>if <i>COOKIE</i> is <b>-</b> send a random client cookie. Otherwise, send the given cookie, which should be a hex string received from a server earlier.</dd> 
<dt><b>traceid <i>TraceID</i></b></dt> 
<dd>include a TraceID and an empty SpanID value into the EDNS data. If TraceID is <b>-</b>, a random TraceID is generated; otherwise, it is a hex string.</dd>
</dl><h2>EXAMPLES</h2> <dl> 
<dt><b>Simple queries to local resolvers</b></dt> 
<dd><b>sdig 127.0.0.1 53 example.com AAAA recurse</b> <p><b>sdig ::1 53 example.com A recurse</b></p> </dd> 
<dt><b>Query to a DNS-over-HTTPS server requesting dnssec and recursion</b></dt> 
<dd><b>sdig https://dns.example.net/dns-query 443 example.com A dnssec recurse</b></dd>
</dl><h2>AUTHOR</h2>
<p>PowerDNS.COM BV</p> <h2>COPYRIGHT</h2>
<p>PowerDNS.COM BV</p>
