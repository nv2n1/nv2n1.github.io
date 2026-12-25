---

title: "delv(1)"
name: "delv"
section: "1"
letter: "d"
url: "/docs/linux/man/1-delv/"
description: "delv – DNS lookup and validation utility"
---

<p>delv – DNS lookup and validation utility</p> <h2>SYNOPSIS</h2>
<p>delv [@server] [ [-4] | [-6] ] [-a anchor-file] [-b address] [-c class] [-d level] [-i] [-m] [-p port#] [-q name] [-t type] [-x addr] [name] [type] [class] [queryopt...]</p><p>delv [-h]</p><p>delv [-v]</p><p>delv [queryopt...] [query...]</p><h2>DESCRIPTION</h2>
<p><b>delv</b> is a tool for sending DNS queries and validating the results, using the same internal resolver and validator logic as <b>named</b> &lt;#std-iscman-named&gt;.</p>
<p><b>delv</b> sends to a specified name server all queries needed to fetch and validate the requested data; this includes the original requested query, subsequent queries to follow CNAME or DNAME chains, queries for DNSKEY, and DS records to establish a chain of trust for DNSSEC validation. It does not perform iterative resolution, but simulates the behavior of a name server configured for DNSSEC validating and forwarding.</p>
<p>By default, responses are validated using the built-in DNSSEC trust anchor for the root zone (&quot;.&quot;). Records returned by <b>delv</b> are either fully validated or were not signed. If validation fails, an explanation of the failure is included in the output; the validation process can be traced in detail. Because <b>delv</b> does not rely on an external server to carry out validation, it can be used to check the validity of DNS responses in environments where local name servers may not be trustworthy.</p>
<p>Unless it is told to query a specific name server, <b>delv</b> tries each of the servers listed in <b>/etc/resolv.conf</b>. If no usable server addresses are found, <b>delv</b> sends queries to the localhost addresses (127.0.0.1 for IPv4, ::1 for IPv6).</p>
<p>When no command-line arguments or options are given, <b>delv</b> performs an NS query for &quot;.&quot; (the root zone).</p> <h2>SIMPLE USAGE</h2>
<p>A typical invocation of <b>delv</b> looks like:</p> 
<pre>delv @server name type
</pre>
<p>where:</p> <dl> 
<dt><b>server</b></dt> 
<dd>is the name or IP address of the name server to query. This can be an IPv4 address in dotted-decimal notation or an IPv6 address in colon-delimited notation. When the supplied <b>server</b> argument is a hostname, <b>delv</b> resolves that name before querying that name server (note, however, that this initial lookup is <i>not</i> validated by DNSSEC). <p>If no <b>server</b> argument is provided, <b>delv</b> consults <b>/etc/resolv.conf</b>; if an address is found there, it queries the name server at that address. If either of the <b>-4</b> or <b>-6</b> options is in use, then only addresses for the corresponding transport are tried. If no usable addresses are found, <b>delv</b> sends queries to the localhost addresses (127.0.0.1 for IPv4, ::1 for IPv6).</p> </dd>
</dl><dl> 
<dt><b>name</b></dt> 
<dd>is the domain name to be looked up.</dd>
</dl><dl> 
<dt><b>type</b></dt> 
<dd>indicates what type of query is required - ANY, A, MX, etc. <b>type</b> can be any valid query type. If no <b>type</b> argument is supplied, <b>delv</b> performs a lookup for an A record.</dd>
</dl><h2>OPTIONS</h2> <dl> 
<dt><b>-a anchor-file</b></dt> 
<dd>This option specifies a file from which to read an alternate DNSSEC root zone trust anchor. <p>By default, keys that do not match the root zone name (<i>.</i>) are ignored. If an alternate key name is desired, it can be specified using the <b>+root</b> option.</p> <p>Note: When reading trust anchors, <b>delv</b> treats <b>trust-anchors</b>, <b>initial-key</b>, and <b>static-key</b> identically. That is, for a managed key, it is the <i>initial</i> key that is trusted; <b>RFC 5011</b> &lt;https://datatracker.ietf.org/doc/html/rfc5011.html&gt; key management is not supported. <b>delv</b> does not consult the managed-keys database maintained by <b>named</b> &lt;#std-iscman-named&gt;. This means that if the default key built in to <b>delv</b> is revoked, <b>delv</b> must be updated to a newer version in order to continue validating.</p> </dd>
</dl><dl> 
<dt><b>-b address</b></dt> 
<dd>This option sets the source IP address of the query to <b>address</b>. This must be a valid address on one of the host's network interfaces, or <b>0.0.0.0</b>, or <b>::</b>. An optional source port may be specified by appending <b>#&lt;port&gt;</b></dd>
</dl><dl> 
<dt><b>-c class</b></dt> 
<dd>This option sets the query class for the requested data. Currently, only class &quot;IN&quot; is supported in <b>delv</b> and any other value is ignored.</dd>
</dl><dl> 
<dt><b>-d level</b></dt> 
<dd>This option sets the systemwide debug level to <b>level</b>. The allowed range is from 0 to 99. The default is 0 (no debugging). Debugging traces from <b>delv</b> become more verbose as the debug level increases. See the <b>+mtrace</b>, <b>+rtrace</b>, and <b>+vtrace</b> options below for additional debugging details.</dd>
</dl><dl> 
<dt><b>-h</b></dt> 
<dd>This option displays the <b>delv</b> help usage output and exits.</dd>
</dl><dl> 
<dt><b>-i</b></dt> 
<dd>This option sets insecure mode, which disables internal DNSSEC validation. (Note, however, that this does not set the CD bit on upstream queries. If the server being queried is performing DNSSEC validation, then it does not return invalid data; this can cause <b>delv</b> to time out. When it is necessary to examine invalid data to debug a DNSSEC problem, use <b>dig +cd</b> &lt;#cmdoption-dig-arg-cd&gt;.)</dd>
</dl><dl> 
<dt><b>-m</b></dt> 
<dd>This option enables memory usage debugging.</dd>
</dl><dl> 
<dt><b>-p port#</b></dt> 
<dd>This option specifies a destination port to use for queries, instead of the standard DNS port number 53. This option is used with a name server that has been configured to listen for queries on a non-standard port number.</dd>
</dl><dl> 
<dt><b>-q name</b></dt> 
<dd>This option sets the query name to <b>name</b>. While the query name can be specified without using the <b>-q</b> option, it is sometimes necessary to disambiguate names from types or classes (for example, when looking up the name &quot;ns&quot;, which could be misinterpreted as the type NS, or &quot;ch&quot;, which could be misinterpreted as class CH).</dd>
</dl><dl> 
<dt><b>-t type</b></dt> 
<dd>This option sets the query type to <b>type</b>, which can be any valid query type supported in BIND 9 except for zone transfer types AXFR and IXFR. As with <b>-q</b>, this is useful to distinguish query-name types or classes when they are ambiguous. It is sometimes necessary to disambiguate names from types. <p>The default query type is &quot;A&quot;, unless the <b>-x</b> option is supplied to indicate a reverse lookup, in which case it is &quot;PTR&quot;.</p> </dd>
</dl><dl> 
<dt><b>-v</b></dt> 
<dd>This option prints the <b>delv</b> version and exits.</dd>
</dl><dl> 
<dt><b>-x addr</b></dt> 
<dd>This option performs a reverse lookup, mapping an address to a name. <b>addr</b> is an IPv4 address in dotted-decimal notation, or a colon-delimited IPv6 address. When <b>-x</b> is used, there is no need to provide the <b>name</b> or <b>type</b> arguments; <b>delv</b> automatically performs a lookup for a name like <b>11.12.13.10.in-addr.arpa</b> and sets the query type to PTR. IPv6 addresses are looked up using nibble format under the IP6.ARPA domain.</dd>
</dl><dl> 
<dt><b>-4</b></dt> 
<dd>This option forces <b>delv</b> to only use IPv4.</dd>
</dl><dl> 
<dt><b>-6</b></dt> 
<dd>This option forces <b>delv</b> to only use IPv6.</dd>
</dl><h2>QUERY OPTIONS</h2>
<p><b>delv</b> provides a number of query options which affect the way results are displayed, and in some cases the way lookups are performed.</p>
<p>Each query option is identified by a keyword preceded by a plus sign (<b>+</b>). Some keywords set or reset an option. These may be preceded by the string <b>no</b> to negate the meaning of that keyword. Other keywords assign values to options like the timeout interval. They have the form <b>+keyword=value</b>. The query options are:</p> <dl> 
<dt><b>+cdflag, +nocdflag</b></dt> 
<dd>This option controls whether to set the CD (checking disabled) bit in queries sent by <b>delv</b>. This may be useful when troubleshooting DNSSEC problems from behind a validating resolver. A validating resolver blocks invalid responses, making it difficult to retrieve them for analysis. Setting the CD flag on queries causes the resolver to return invalid responses, which <b>delv</b> can then validate internally and report the errors in detail.</dd>
</dl><dl> 
<dt><b>+class, +noclass</b></dt> 
<dd>This option controls whether to display the CLASS when printing a record. The default is to display the CLASS.</dd>
</dl><dl> 
<dt><b>+hint=FILE, +nohint</b></dt> 
<dd>This option specifies a filename from which to load root hints; this will be used to find the root name servers when name server mode (<b>delv +ns</b>) is in use. If the option is not specified, built-in root hints will be used.</dd>
</dl><dl> 
<dt><b>+ns, +nons</b></dt> 
<dd>This option toggles name server mode. When this option is in use, the <b>delv</b> process instantiates a full recursive resolver, and uses that to look up the requested query name and type. Turning on this option also activates <b>+mtrace</b>, <b>+strace</b> and <b>+rtrace</b>, so that every iterative query will be logged, including the full response messages from each authoritatve server. These logged messages will be written to <b>stdout</b> rather than <b>stderr</b> as usual, so that the full trace can be captured more easily. <p>This is intended to be similar to the behavior of <b>dig +trace</b>, but because it uses the same code as <b>named</b>, it much more accurately replicates the behavior of a recursive name server with a cold cache that is processing a recursive query.</p> </dd>
</dl><dl> 
<dt><b>+qmin[=MODE], +noqmin</b></dt> 
<dd>When used with <b>+ns</b>, this option enables QNAME minimization mode. Valid options of MODE are <b>relaxed</b> and <b>strict</b>. By default, QNAME minimization is disabled. If <b>+qmin</b> is specified but MODE is omitted, then <b>relaxed</b> mode will be used.</dd>
</dl><dl> 
<dt><b>+ttl, +nottl</b></dt> 
<dd>This option controls whether to display the TTL when printing a record. The default is to display the TTL.</dd>
</dl><dl> 
<dt><b>+rtrace, +nortrace</b></dt> 
<dd>This option toggles resolver fetch logging. This reports the name and type of each query sent by <b>delv</b> in the process of carrying out the resolution and validation process, including the original query and all subsequent queries to follow CNAMEs and to establish a chain of trust for DNSSEC validation. <p>This is equivalent to setting the debug level to 1 in the &quot;resolver&quot; logging category. Setting the systemwide debug level to 1 using the <b>-d</b> option produces the same output, but affects other logging categories as well.</p> </dd>
</dl><dl> 
<dt><b>+mtrace, +nomtrace</b></dt> 
<dd>This option toggles logging of messages received. This produces a detailed dump of the responses received by <b>delv</b> in the process of carrying out the resolution and validation process. <p>This is equivalent to setting the debug level to 10 for the &quot;packets&quot; module of the &quot;resolver&quot; logging category. Setting the systemwide debug level to 10 using the <b>-d</b> option produces the same output, but affects other logging categories as well.</p> </dd>
</dl><dl> 
<dt><b>+strace, +nostrace</b></dt> 
<dd>This option toggles logging of messages sent. This produces a detailed dump of the queries sent by <b>delv</b> in the process of carrying out the resolution and validation process. Turning on this option also activates <b>+mtrace</b>. <p>This is equivalent to setting the debug level to 11 for the &quot;packets&quot; module of the &quot;resolver&quot; logging category. Setting the systemwide debug level to 11 using the <b>-d</b> option produces the same output, but affects other logging categories as well.</p> </dd>
</dl><dl> 
<dt><b>+vtrace, +novtrace</b></dt> 
<dd>This option toggles validation logging. This shows the internal process of the validator as it determines whether an answer is validly signed, unsigned, or invalid. <p>This is equivalent to setting the debug level to 3 for the &quot;validator&quot; module of the &quot;dnssec&quot; logging category. Setting the systemwide debug level to 3 using the <b>-d</b> option produces the same output, but affects other logging categories as well.</p> </dd>
</dl><dl> 
<dt><b>+short, +noshort</b></dt> 
<dd>This option toggles between verbose and terse answers. The default is to print the answer in a verbose form.</dd>
</dl><dl> 
<dt><b>+comments, +nocomments</b></dt> 
<dd>This option toggles the display of comment lines in the output. The default is to print comments.</dd>
</dl><dl> 
<dt><b>+rrcomments, +norrcomments</b></dt> 
<dd>This option toggles the display of per-record comments in the output (for example, human-readable key information about DNSKEY records). The default is to print per-record comments.</dd>
</dl><dl> 
<dt><b>+crypto, +nocrypto</b></dt> 
<dd>This option toggles the display of cryptographic fields in DNSSEC records. The contents of these fields are unnecessary to debug most DNSSEC validation failures and removing them makes it easier to see the common failures. The default is to display the fields. When omitted, they are replaced by the string <b>[omitted]</b> or, in the DNSKEY case, the key ID is displayed as the replacement, e.g. <b>[ key id = value ]</b>.</dd>
</dl><dl> 
<dt><b>+restarts</b></dt> 
<dd>When name server mode (<b>delv +ns</b>) is in use, this option sets the maximum number of CNAME queries to follow before terminating resolution. This prevents <b>delv</b> from hanging in the event of a CNAME loop. The default is 11.</dd>
</dl><dl> 
<dt><b>+maxqueries</b></dt> 
<dd>This option specifies the maximum number of queries to send to resolve a name before giving up. The default is 50.</dd>
</dl><dl> 
<dt><b>+maxtotalqueries</b></dt> 
<dd>This option specifies the maximum number of queries to send to resolve a client request before giving up. The default is 200.</dd>
</dl><dl> 
<dt><b>+trust, +notrust</b></dt> 
<dd>This option controls whether to display the trust level when printing a record. The default is to display the trust level.</dd>
</dl><dl> 
<dt><b>+split[=W], +nosplit</b></dt> 
<dd>This option splits long hex- or base64-formatted fields in resource records into chunks of <b>W</b> characters (where <b>W</b> is rounded up to the nearest multiple of 4). <b>+nosplit</b> or <b>+split=0</b> causes fields not to be split at all. The default is 56 characters, or 44 characters when multiline mode is active.</dd>
</dl><dl> 
<dt><b>+all, +noall</b></dt> 
<dd>This option sets or clears the display options <b>+comments</b>, <b>+rrcomments</b>, and <b>+trust</b> as a group.</dd>
</dl><dl> 
<dt><b>+multiline, +nomultiline</b></dt> 
<dd>This option prints long records (such as RRSIG, DNSKEY, and SOA records) in a verbose multi-line format with human-readable comments. The default is to print each record on a single line, to facilitate machine parsing of the <b>delv</b> output.</dd>
</dl><dl> 
<dt><b>+dnssec, +nodnssec</b></dt> 
<dd>This option indicates whether to display RRSIG records in the <b>delv</b> output. The default is to do so. Note that (unlike in <b>dig</b> &lt;#std-iscman-dig&gt;) this does <i>not</i> control whether to request DNSSEC records or to validate them. DNSSEC records are always requested, and validation always occurs unless suppressed by the use of <b>-i</b> or <b>+noroot</b>.</dd>
</dl><dl> 
<dt><b>+root[=ROOT], +noroot</b></dt> 
<dd>This option indicates whether to perform conventional DNSSEC validation, and if so, specifies the name of a trust anchor. The default is to validate using a trust anchor of &quot;.&quot; (the root zone), for which there is a built-in key. If specifying a different trust anchor, then <b>-a</b> must be used to specify a file containing the key.</dd>
</dl><dl> 
<dt><b>+tcp, +notcp</b></dt> 
<dd>This option controls whether to use TCP when sending queries. The default is to use UDP unless a truncated response has been received.</dd>
</dl><dl> 
<dt><b>+unknownformat, +nounknownformat</b></dt> 
<dd>This option prints all RDATA in unknown RR-type presentation format (<b>RFC 3597</b> &lt;https://datatracker.ietf.org/doc/html/rfc3597.html&gt;). The default is to print RDATA for known types in the type's presentation format.</dd>
</dl><dl> 
<dt><b>+yaml, +noyaml</b></dt> 
<dd>This option prints response data in YAML format.</dd>
</dl><h2>FILES</h2>
<p><b>/etc/resolv.conf</b></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dig/">dig</a>(1)</b> &lt;#std-iscman-dig&gt;, <b><a href="/docs/linux/man/8-named/">named</a>(8)</b> &lt;#std-iscman-named&gt;, <b>RFC 4034</b> &lt;https://datatracker.ietf.org/doc/html/rfc4034.html&gt;, <b>RFC 4035</b> &lt;https://datatracker.ietf.org/doc/html/rfc4035.html&gt;, <b>RFC 4431</b> &lt;https://datatracker.ietf.org/doc/html/rfc4431.html&gt;, <b>RFC 5074</b> &lt;https://datatracker.ietf.org/doc/html/rfc5074.html&gt;, <b>RFC 5155</b> &lt;https://datatracker.ietf.org/doc/html/rfc5155.html&gt;.</p> <h2>Author</h2>
<p>Internet Systems Consortium</p> <h2>Copyright</h2>
<p>2026, Internet Systems Consortium</p>
