---

title: "dig(1)"
name: "dig"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dig/"
description: "dig – DNS lookup utility"
---

<p>dig – DNS lookup utility</p> <h2>SYNOPSIS</h2>
<p>dig [@server] [-b address] [-c class] [-f filename] [-k filename] [-m] [-p port#] [-q name] [-t type] [-v] [-x addr] [-y [hmac:]name:key] [ [-4] | [-6] ] [name] [type] [class] [queryopt...]</p><p>dig [-h]</p><p>dig [global-queryopt...] [query...]</p><h2>DESCRIPTION</h2>
<p><b>dig</b> is a flexible tool for interrogating DNS name servers. It performs DNS lookups and displays the answers that are returned from the name server(s) that were queried. Most DNS administrators use <b>dig</b> to troubleshoot DNS problems because of its flexibility, ease of use, and clarity of output. Other lookup tools tend to have less functionality than <b>dig</b>.</p>
<p>Although <b>dig</b> is normally used with command-line arguments, it also has a batch mode of operation for reading lookup requests from a file. A brief summary of its command-line arguments and options is printed when the <b>-h</b> option is given. The BIND 9 implementation of <b>dig</b> allows multiple lookups to be issued from the command line.</p>
<p>Unless it is told to query a specific name server, <b>dig</b> tries each of the servers listed in <b>/etc/resolv.conf</b>. If no usable server addresses are found, <b>dig</b> sends the query to the local host.</p>
<p>When no command-line arguments or options are given, <b>dig</b> performs an NS query for &quot;.&quot; (the root).</p>
<p>It is possible to set per-user defaults for <b>dig</b> via <b>${HOME}/.digrc</b>. This file is read and any options in it are applied before the command-line arguments. The <b>-r</b> option disables this feature, for scripts that need predictable behavior.</p>
<p>The IN and CH class names overlap with the IN and CH top-level domain names. Either use the <b>-t</b> and <b>-c</b> options to specify the type and class, use the <b>-q</b> to specify the domain name, or use &quot;IN.&quot; and &quot;CH.&quot; when looking up these top-level domains.</p> <h2>SIMPLE USAGE</h2>
<p>A typical invocation of <b>dig</b> looks like:</p> 
<pre>dig @server name type
</pre>
<p>where:</p> <dl> 
<dt><b>server</b></dt> 
<dd>is the name or IP address of the name server to query. This can be an IPv4 address in dotted-decimal notation or an IPv6 address in colon-delimited notation. When the supplied <b>server</b> argument is a hostname, <b>dig</b> resolves that name before querying that name server. <p>If no <b>server</b> argument is provided, <b>dig</b> consults <b>/etc/resolv.conf</b>; if an address is found there, it queries the name server at that address. If either of the <b>-4</b> or <b>-6</b> options are in use, then only addresses for the corresponding transport are tried. If no usable addresses are found, <b>dig</b> sends the query to the local host. The reply from the name server that responds is displayed.</p> </dd>
</dl><dl> 
<dt><b>name</b></dt> 
<dd>is the name of the resource record that is to be looked up.</dd>
</dl><dl> 
<dt><b>type</b></dt> 
<dd>indicates what type of query is required - ANY, A, MX, SIG, etc. <b>type</b> can be any valid query type. If no <b>type</b> argument is supplied, <b>dig</b> performs a lookup for an A record.</dd>
</dl><h2>OPTIONS</h2> <dl> 
<dt><b>-4</b></dt> 
<dd>This option indicates that only IPv4 should be used.</dd>
</dl><dl> 
<dt><b>-6</b></dt> 
<dd>This option indicates that only IPv6 should be used.</dd>
</dl><dl> 
<dt><b>-b address[#port]</b></dt> 
<dd>This option sets the source IP address of the query. The <b>address</b> must be a valid address on one of the host's network interfaces, or &quot;0.0.0.0&quot; or &quot;::&quot;. An optional port may be specified by appending <b>#port</b>.</dd>
</dl><dl> 
<dt><b>-c class</b></dt> 
<dd>This option sets the query class. The default <b>class</b> is IN; other classes are HS for Hesiod records or CH for Chaosnet records.</dd>
</dl><dl> 
<dt><b>-f file</b></dt> 
<dd>This option sets batch mode, in which <b>dig</b> reads a list of lookup requests to process from the given <b>file</b>. Each line in the file should be organized in the same way it would be presented as a query to <b>dig</b> using the command-line interface.</dd>
</dl><dl> 
<dt><b>-h</b></dt> 
<dd>Print a usage summary.</dd>
</dl><dl> 
<dt><b>-k keyfile</b></dt> 
<dd>This option tells <b>dig</b> to sign queries using TSIG or SIG(0) using a key read from the given file. Key files can be generated using <b>tsig-keygen</b> &lt;#std-iscman-tsig-keygen&gt;. When using TSIG authentication with <b>dig</b>, the name server that is queried needs to know the key and algorithm that is being used. In BIND, this is done by providing appropriate <b>key</b> and <b>server</b> statements in <b>named.conf</b> &lt;#std-iscman-named.conf&gt; for TSIG and by looking up the KEY record in zone data for SIG(0).</dd>
</dl><dl> 
<dt><b>-m</b></dt> 
<dd>This option enables memory usage debugging.</dd>
</dl><dl> 
<dt><b>-p port</b></dt> 
<dd>This option sends the query to a non-standard port on the server, instead of the default port 53. This option is used to test a name server that has been configured to listen for queries on a non-standard port number.</dd>
</dl><dl> 
<dt><b>-q name</b></dt> 
<dd>This option specifies the domain name to query. This is useful to distinguish the <b>name</b> from other arguments.</dd>
</dl><dl> 
<dt><b>-r</b></dt> 
<dd>This option indicates that options from <b>${HOME}/.digrc</b> should not be read. This is useful for scripts that need predictable behavior.</dd>
</dl><dl> 
<dt><b>-t type</b></dt> 
<dd>This option indicates the resource record type to query, which can be any valid query type. If it is a resource record type supported in BIND 9, it can be given by the type mnemonic (such as <b>NS</b> or <b>AAAA</b>). The default query type is <b>A</b>, unless the <b>-x</b> option is supplied to indicate a reverse lookup. A zone transfer can be requested by specifying a type of AXFR. When an incremental zone transfer (IXFR) is required, set the <b>type</b> to <b>ixfr=N</b>. The incremental zone transfer contains all changes made to the zone since the serial number in the zone's SOA record was <b>N</b>. <p>All resource record types can be expressed as <b>TYPEnn</b>, where <b>nn</b> is the number of the type. If the resource record type is not supported in BIND 9, the result is displayed as described in <b>RFC 3597</b> &lt;https://datatracker.ietf.org/doc/html/rfc3597.html&gt;.</p> </dd>
</dl><dl> 
<dt><b>-u</b></dt> 
<dd>This option indicates that print query times should be provided in microseconds instead of milliseconds.</dd>
</dl><dl> 
<dt><b>-v</b></dt> 
<dd>This option prints the version number and exits.</dd>
</dl><dl> 
<dt><b>-x addr</b></dt> 
<dd>This option sets simplified reverse lookups, for mapping addresses to names. The <b>addr</b> is an IPv4 address in dotted-decimal notation, or a colon-delimited IPv6 address. When the <b>-x</b> option is used, there is no need to provide the <b>name</b>, <b>class</b>, and <b>type</b> arguments. <b>dig</b> automatically performs a lookup for a name like <b>94.2.0.192.in-addr.arpa</b> and sets the query type and class to PTR and IN respectively. IPv6 addresses are looked up using nibble format under the IP6.ARPA domain.</dd>
</dl><dl> 
<dt><b>-y [hmac:]keyname:secret</b></dt> 
<dd>This option signs queries using TSIG with the given authentication key. <b>keyname</b> is the name of the key, and <b>secret</b> is the base64-encoded shared secret. <b>hmac</b> is the name of the key algorithm; valid choices are <b>hmac-md5</b>, <b>hmac-sha1</b>, <b>hmac-sha224</b>, <b>hmac-sha256</b>, <b>hmac-sha384</b>, or <b>hmac-sha512</b>. If <b>hmac</b> is not specified, the default is <b>hmac-md5</b>; if MD5 was disabled, the default is <b>hmac-sha256</b>.</dd>
</dl><p><b>Note:</b></p> <p>Only the <b>-k</b> option should be used, rather than the <b>-y</b> option, because with <b>-y</b> the shared secret is supplied as a command-line argument in clear text. This may be visible in the output from <b>ps1</b> or in a history file maintained by the user's shell.</p><h2>QUERY OPTIONS</h2>
<p><b>dig</b> provides a number of query options which affect the way in which lookups are made and the results displayed. Some of these set or reset flag bits in the query header, some determine which sections of the answer get printed, and others determine the timeout and retry strategies.</p>
<p>Each query option is identified by a keyword preceded by a plus sign (<b>+</b>). Some keywords set or reset an option; these may be preceded by the string <b>no</b> to negate the meaning of that keyword. Other keywords assign values to options, like the timeout interval. They have the form <b>+keyword=value</b>. Keywords may be abbreviated, provided the abbreviation is unambiguous; for example, <b>+cd</b> is equivalent to <b>+cdflag</b>. Query options are order sensitive. The query options are:</p> <dl> 
<dt><b>+aaflag, +noaaflag</b></dt> 
<dd>This option is a synonym for <b>+aaonly</b>, <b>+noaaonly</b>.</dd>
</dl><dl> 
<dt><b>+aaonly, +noaaonly</b></dt> 
<dd>This option sets the <b>aa</b> flag in the query.</dd>
</dl><dl> 
<dt><b>+additional, +noadditional</b></dt> 
<dd>This option displays [or does not display] the additional section of a reply. The default is to display it.</dd>
</dl><dl> 
<dt><b>+adflag, +noadflag</b></dt> 
<dd>This option sets [or does not set] the AD (authentic data) bit in the query. This requests the server to return whether all of the answer and authority sections have been validated as secure, according to the security policy of the server. <b>AD=1</b> indicates that all records have been validated as secure and the answer is not from a OPT-OUT range. <b>AD=0</b> indicates that some part of the answer was insecure or not validated. This bit is set by default.</dd>
</dl><dl> 
<dt><b>+all, +noall</b></dt> 
<dd>This option sets or clears all display flags.</dd>
</dl><dl> 
<dt><b>+answer, +noanswer</b></dt> 
<dd>This option displays [or does not display] the answer section of a reply. The default is to display it.</dd>
</dl><dl> 
<dt><b>+authority, +noauthority</b></dt> 
<dd>This option displays [or does not display] the authority section of a reply. The default is to display it.</dd>
</dl><dl> 
<dt><b>+badcookie, +nobadcookie</b></dt> 
<dd>This option retries the lookup with a new server cookie if a BADCOOKIE response is received.</dd>
</dl><dl> 
<dt><b>+besteffort, +nobesteffort</b></dt> 
<dd>This option attempts to display the contents of messages which are malformed. The default is to not display malformed answers.</dd>
</dl><dl> 
<dt><b>+bufsize[=B]</b></dt> 
<dd>This option sets the UDP message buffer size advertised using EDNS0 to <b>B</b> bytes. The maximum and minimum sizes of this buffer are 65535 and 0, respectively. <b>+bufsize</b> restores the default buffer size.</dd>
</dl><dl> 
<dt><b>+cd, +cdflag, +nocdflag</b></dt> 
<dd>This option sets [or does not set] the CD (checking disabled) bit in the query. This requests the server to not perform DNSSEC validation of responses.</dd>
</dl><dl> 
<dt><b>+class, +noclass</b></dt> 
<dd>This option displays [or does not display] the CLASS when printing the record.</dd>
</dl><dl> 
<dt><b>+cmd, +nocmd</b></dt> 
<dd>This option toggles the printing of the initial comment in the output, identifying the version of <b>dig</b> and the query options that have been applied. This option always has a global effect; it cannot be set globally and then overridden on a per-lookup basis. The default is to print this comment.</dd>
</dl><dl> 
<dt><b>+coflag, +co, +nocoflag, +noco</b></dt> 
<dd>This option sets [or does not set] the CO (Compact denial of existence Ok) EDNS bit in the query. If set, it tells servers that Compact Denial of Existence responses are acceptable when replying to queries. The default is <b>+nocoflag</b>.</dd>
</dl><dl> 
<dt><b>+comments, +nocomments</b></dt> 
<dd>This option toggles the display of some comment lines in the output, with information about the packet header and OPT pseudosection, and the names of the response section. The default is to print these comments. <p>Other types of comments in the output are not affected by this option, but can be controlled using other command-line switches. These include <b>+cmd</b>, <b>+question</b>, <b>+stats</b>, and <b>+rrcomments</b>.</p> </dd>
</dl><dl> 
<dt><b>+cookie=####, +nocookie</b></dt> 
<dd>This option sends [or does not send] a COOKIE EDNS option, with an optional value. Replaying a COOKIE from a previous response allows the server to identify a previous client. The default is <b>+cookie</b>. <p><b>+cookie</b> is also set when <b>+trace</b> is set to better emulate the default queries from a nameserver.</p> </dd>
</dl><dl> 
<dt><b>+crypto, +nocrypto</b></dt> 
<dd>This option toggles the display of cryptographic fields in DNSSEC records. The contents of these fields are unnecessary for debugging most DNSSEC validation failures and removing them makes it easier to see the common failures. The default is to display the fields. When omitted, they are replaced by the string <b>[omitted]</b> or, in the DNSKEY case, the key ID is displayed as the replacement, e.g. <b>[ key id = value ]</b>.</dd>
</dl><dl> 
<dt><b>+defname, +nodefname</b></dt> 
<dd>This option, which is deprecated, is treated as a synonym for <b>+search</b>, <b>+nosearch</b>.</dd>
</dl><dl> 
<dt><b>+dns64prefix, +nodns64prefix</b></dt> 
<dd>Lookup IPV4ONLY.ARPA AAAA and print any DNS64 prefixes found.</dd>
</dl><dl> 
<dt><b>+dnssec, +do, +nodnssec, +nodo</b></dt> 
<dd>This option requests that DNSSEC records be sent by setting the DNSSEC OK (DO) bit in the OPT record in the additional section of the query.</dd>
</dl><dl> 
<dt><b>+domain=somename</b></dt> 
<dd>This option sets the search list to contain the single domain <b>somename</b>, as if specified in a <b>domain</b> directive in <b>/etc/resolv.conf</b>, and enables search list processing as if the <b>+search</b> option were given.</dd>
</dl><dl> 
<dt><b>+edns[=#], +noedns</b></dt> 
<dd>This option specifies the EDNS version to query with. Valid values are 0 to 255. Setting the EDNS version causes an EDNS query to be sent. <b>+noedns</b> clears the remembered EDNS version. EDNS is set to 0 by default.</dd>
</dl><dl> 
<dt><b>+ednsflags[=#], +noednsflags</b></dt> 
<dd>This option sets the must-be-zero EDNS flags bits (Z bits) to the specified value. Decimal, hex, and octal encodings are accepted. Setting a named flag (e.g. DO, CO) is silently ignored. By default, no Z bits are set.</dd>
</dl><dl> 
<dt><b>+ednsnegotiation, +noednsnegotiation</b></dt> 
<dd>This option enables/disables EDNS version negotiation. By default, EDNS version negotiation is enabled.</dd>
</dl><dl> 
<dt><b>+ednsopt[=code[:value]], +noednsopt</b></dt> 
<dd>This option specifies the EDNS option with code point <b>code</b> and an optional payload of <b>value</b> as a hexadecimal string. <b>code</b> can be either an EDNS option name (for example, <b>NSID</b> or <b>ECS</b>) or an arbitrary numeric value. <b>+noednsopt</b> clears the EDNS options to be sent.</dd>
</dl><dl> 
<dt><b>+expire, +noexpire</b></dt> 
<dd>This option sends an EDNS Expire option.</dd>
</dl><dl> 
<dt><b>+fail, +nofail</b></dt> 
<dd>This option indicates that <b>named</b> &lt;#std-iscman-named&gt; should try [or not try] the next server if a SERVFAIL is received. The default is to not try the next server, which is the reverse of normal stub resolver behavior.</dd>
</dl><dl> 
<dt><b>+fuzztime[=value], +nofuzztime</b></dt> 
<dd>This option allows the signing time to be specified when generating signed messages. If a value is specified it is the seconds since 00:00:00 January 1, 1970 UTC ignoring leap seconds. If no value is specified 1646972129 (Fri 11 Mar 2022 04:15:29 UTC) is used. The default is <b>+nofuzztime</b> and the current time is used.</dd>
</dl><dl> 
<dt><b>+header-only, +noheader-only</b></dt> 
<dd>This option sends a query with a DNS header without a question section. The default is to add a question section. The query type and query name are ignored when this is set.</dd>
</dl><dl> 
<dt><b>+https[=value], +nohttps</b></dt> 
<dd>This option indicates whether to use DNS over HTTPS (DoH) when querying name servers. When this option is in use, the port number defaults to 443. The HTTP POST request mode is used when sending the query. <p>If <b>value</b> is specified, it will be used as the HTTP endpoint in the query URI; the default is <b>/dns-query</b>. So, for example, <b>dig</b> <b>@example.com +https</b> will use the URI <b>https://example.com/dns-query</b>.</p> </dd>
</dl><dl> 
<dt><b>+https-get[=value], +nohttps-get</b></dt> 
<dd>Similar to <b>+https</b>, except that the HTTP GET request mode is used when sending the query.</dd>
</dl><dl> 
<dt><b>+https-post[=value], +nohttps-post</b></dt> 
<dd>Same as <b>+https</b>.</dd>
</dl><dl> 
<dt><b>+http-plain[=value], +nohttp-plain</b></dt> 
<dd>Similar to <b>+https</b>, except that HTTP queries will be sent over a non-encrypted channel. When this option is in use, the port number defaults to 80 and the HTTP request mode is POST.</dd>
</dl><dl> 
<dt><b>+http-plain-get[=value], +nohttp-plain-get</b></dt> 
<dd>Similar to <b>+http-plain</b>, except that the HTTP request mode is GET.</dd>
</dl><dl> 
<dt><b>+http-plain-post[=value], +nohttp-plain-post</b></dt> 
<dd>Same as <b>+http-plain</b>.</dd>
</dl><dl> 
<dt><b>+identify, +noidentify</b></dt> 
<dd>This option shows [or does not show] the IP address and port number that supplied the answer, when the <b>+short</b> option is enabled. If short form answers are requested, the default is not to show the source address and port number of the server that provided the answer.</dd>
</dl><dl> 
<dt><b>+idn, +noidn</b></dt> 
<dd>Enable or disable IDN processing. By default IDN is enabled for input query names, and for display when the output is a terminal. <p>You can also turn off <b>dig</b>'s IDN processing by setting the <b>IDN_DISABLE</b> environment variable.</p> </dd>
</dl><dl> 
<dt><b>+ignore, +noignore</b></dt> 
<dd>This option ignores [or does not ignore] truncation in UDP responses instead of retrying with TCP. By default, TCP retries are performed.</dd>
</dl><dl> 
<dt><b>+keepalive, +nokeepalive</b></dt> 
<dd>This option sends [or does not send] an EDNS Keepalive option.</dd>
</dl><dl> 
<dt><b>+keepopen, +nokeepopen</b></dt> 
<dd>This option keeps [or does not keep] the TCP socket open between queries, and reuses it rather than creating a new TCP socket for each lookup. The default is <b>+nokeepopen</b>.</dd>
</dl><dl> 
<dt><b>+multiline, +nomultiline</b></dt> 
<dd>This option prints [or does not print] records, like the SOA records, in a verbose multi-line format with human-readable comments. The default is to print each record on a single line to facilitate machine parsing of the <b>dig</b> output.</dd>
</dl><dl> 
<dt><b>+ndots=D</b></dt> 
<dd>This option sets the number of dots (<b>D</b>) that must appear in <b>name</b> for it to be considered absolute. The default value is that defined using the <b>ndots</b> statement in <b>/etc/resolv.conf</b>, or 1 if no <b>ndots</b> statement is present. Names with fewer dots are interpreted as relative names, and are searched for in the domains listed in the <b>search</b> or <b>domain</b> directive in <b>/etc/resolv.conf</b> if <b>+search</b> is set.</dd>
</dl><dl> 
<dt><b>+nsid, +nonsid</b></dt> 
<dd>When enabled, this option includes an EDNS name server ID request when sending a query.</dd>
</dl><dl> 
<dt><b>+nssearch, +nonssearch</b></dt> 
<dd>When this option is set, <b>dig</b> attempts to find the authoritative name servers for the zone containing the name being looked up, and display the SOA record that each name server has for the zone. Addresses of servers that did not respond are also printed.</dd>
</dl><dl> 
<dt><b>+onesoa, +noonesoa</b></dt> 
<dd>When enabled, this option prints only one (starting) SOA record when performing an AXFR. The default is to print both the starting and ending SOA records.</dd>
</dl><dl> 
<dt><b>+opcode=value, +noopcode</b></dt> 
<dd>When enabled, this option sets (restores) the DNS message opcode to the specified value. The default value is QUERY (0).</dd>
</dl><dl> 
<dt><b>+padding=value</b></dt> 
<dd>This option pads the size of the query packet using the EDNS Padding option to blocks of <b>value</b> bytes. For example, <b>+padding=32</b> causes a 48-byte query to be padded to 64 bytes. The default block size is 0, which disables padding; the maximum is 512. Values are ordinarily expected to be powers of two, such as 128; however, this is not mandatory. Responses to padded queries may also be padded, but only if the query uses TCP or DNS COOKIE.</dd>
</dl><dl> 
<dt><b>+proxy[=src_addr[#src_port]-dst_addr[#dst_port]], +noproxy</b></dt> 
<dd>When this option is set, <b>dig</b> adds PROXYv2 headers to the queries. When source and destination addresses are specified, the headers contain them and use the <b>PROXY</b> command. It means for the remote peer that the queries were sent on behalf of another node and that the PROXYv2 header reflects the original connection endpoints. The default source port is <b>0</b> and destination port is <i>53</i>. <p>For encrypted DNS transports, to prevent accidental information leakage, encryption is applied to the PROXYv2 headers: the headers are sent right after the handshake process has been completed.</p> <p>For plain DNS transports, no encryption is applied to the PROXYv2 headers.</p> <p>If the addressees are omitted, PROXYv2 headers, that use the <b>LOCAL</b> command set, are added instead. For the remote peer, that means that the queries were sent on purpose without being relayed, so the real connection endpoint addresses must be used.</p> </dd>
</dl><dl> 
<dt><b>+proxy-plain[=src_addr[#src_port]-dst_addr[#dst_port], +noproxy-plain</b></dt> 
<dd>The same as <b>+[no]proxy</b>, but instructs <b>dig</b> to send PROXYv2 headers ahead of any encryption, before any handshake messages are sent. That makes <b>dig</b> behave exactly how it is described in the PROXY protocol specification, but not all software expects such behaviour. <p>Please consult the software documentation to find out if you need this option. (for example, <b>dnsdist</b> expects encrypted PROXYv2 headers sent over TLS when encryption is used, while <b>HAProxy</b> and many other software packages expect plain ones).</p> <p>For plain DNS transports the option is effectively an alias for the <b>+[no]proxy</b> described above.</p> </dd>
</dl><dl> 
<dt><b>+qid=value</b></dt> 
<dd>This option specifies the query ID to use when sending queries.</dd>
</dl><dl> 
<dt><b>+qr, +noqr</b></dt> 
<dd>This option toggles the display of the query message as it is sent. By default, the query is not printed.</dd>
</dl><dl> 
<dt><b>+question, +noquestion</b></dt> 
<dd>This option toggles the display of the question section of a query when an answer is returned. The default is to print the question section as a comment.</dd>
</dl><dl> 
<dt><b>+raflag, +noraflag</b></dt> 
<dd>This option sets [or does not set] the RA (Recursion Available) bit in the query. The default is <b>+noraflag</b>. This bit is ignored by the server for QUERY.</dd>
</dl><dl> 
<dt><b>+rdflag, +nordflag</b></dt> 
<dd>This option is a synonym for <b>+recurse</b>, <b>+norecurse</b>.</dd>
</dl><dl> 
<dt><b>+recurse, +norecurse</b></dt> 
<dd>This option toggles the setting of the RD (recursion desired) bit in the query. This bit is set by default, which means <b>dig</b> normally sends recursive queries. Recursion is automatically disabled when the <b>+nssearch</b> or <b>+trace</b> query option is used.</dd>
</dl><dl> 
<dt><b>+retry=T</b></dt> 
<dd>This option sets the number of times to retry UDP and TCP queries to server to <b>T</b> instead of the default, 2. Unlike <b>+tries</b>, this does not include the initial query.</dd>
</dl><dl> 
<dt><b>+rrcomments, +norrcomments</b></dt> 
<dd>This option toggles the display of per-record comments in the output (for example, human-readable key information about DNSKEY records). The default is not to print record comments unless multiline mode is active.</dd>
</dl><dl> 
<dt><b>+search, +nosearch</b></dt> 
<dd>This option uses [or does not use] the search list defined by the searchlist or domain directive in <b>resolv.conf</b>, if any. The search list is not used by default. <p><b>ndots</b> from <b>resolv.conf</b> (default 1), which may be overridden by <b>+ndots</b>, determines whether the name is treated as relative and hence whether a search is eventually performed.</p> </dd>
</dl><dl> 
<dt><b>+short, +noshort</b></dt> 
<dd>This option toggles whether a terse answer is provided. The default is to print the answer in a verbose form. This option always has a global effect; it cannot be set globally and then overridden on a per-lookup basis.</dd>
</dl><dl> 
<dt><b>+showbadcookie, +noshowbadcookie</b></dt> 
<dd>This option toggles whether to show the message containing the BADCOOKIE rcode before retrying the request or not. The default is to not show the messages.</dd>
</dl><dl> 
<dt><b>+showbadvers, +noshowbadvers</b></dt> 
<dd>This option toggles whether to show the message containing the BADVERS rcode before retrying the request or not. The default is to not show the messages.</dd>
</dl><dl> 
<dt><b>+showsearch, +noshowsearch</b></dt> 
<dd>This option performs [or does not perform] a search showing intermediate results.</dd>
</dl><dl> 
<dt><b>+split=W</b></dt> 
<dd>This option splits long hex- or base64-formatted fields in resource records into chunks of <b>W</b> characters (where <b>W</b> is rounded up to the nearest multiple of 4). <b>+nosplit</b> or <b>+split=0</b> causes fields not to be split at all. The default is 56 characters, or 44 characters when multiline mode is active.</dd>
</dl><dl> 
<dt><b>+stats, +nostats</b></dt> 
<dd>This option toggles the printing of statistics: when the query was made, the size of the reply, etc. The default behavior is to print the query statistics as a comment after each lookup.</dd>
</dl><dl> 
<dt><b>+subnet=addr[/prefix-length], +nosubnet</b></dt> 
<dd>This option sends [or does not send] an EDNS CLIENT-SUBNET option with the specified IP address or network prefix. <p><b>dig +subnet=0.0.0.0/0</b>, or simply <b>dig +subnet=0</b> for short, sends an EDNS CLIENT-SUBNET option with an empty address and a source prefix-length of zero, which signals a resolver that the client's address information must <i>not</i> be used when resolving this query.</p> </dd>
</dl><dl> 
<dt><b>+tcflag, +notcflag</b></dt> 
<dd>This option sets [or does not set] the TC (TrunCation) bit in the query. The default is <b>+notcflag</b>. This bit is ignored by the server for QUERY.</dd>
</dl><dl> 
<dt><b>+tcp, +notcp</b></dt> 
<dd>This option indicates whether to use TCP when querying name servers. The default behavior is to use UDP unless a type <b>any</b> or <b>ixfr=N</b> query is requested, in which case the default is TCP. AXFR queries always use TCP. To prevent retry over TCP when TC=1 is returned from a UDP query, use <b>+ignore</b>.</dd>
</dl><dl> 
<dt><b>+timeout=T</b></dt> 
<dd>This option sets the timeout for a query to <b>T</b> seconds. The default timeout is 5 seconds. An attempt to set <b>T</b> to less than 1 is silently set to 1.</dd>
</dl><dl> 
<dt><b>+tls, +notls</b></dt> 
<dd>This option indicates whether to use DNS over TLS (DoT) when querying name servers. When this option is in use, the port number defaults to 853.</dd>
</dl><dl> 
<dt><b>+tls-ca[=file-name], +notls-ca</b></dt> 
<dd>This option enables remote server TLS certificate validation for DNS transports, relying on TLS. Certificate authorities certificates are loaded from the specified PEM file (<b>file-name</b>). If the file is not specified, the default certificates from the global certificates store are used.</dd>
</dl><dl> 
<dt><b>+tls-certfile=file-name, +tls-keyfile=file-name, +notls-certfile, +notls-keyfile</b></dt> 
<dd>These options set the state of certificate-based client authentication for DNS transports, relying on TLS. Both certificate chain file and private key file are expected to be in PEM format. Both options must be specified at the same time.</dd>
</dl><dl> 
<dt><b>+tls-hostname=hostname, +notls-hostname</b></dt> 
<dd>This option makes <b>dig</b> use the provided hostname during remote server TLS certificate verification. Otherwise, the DNS server name is used. This option has no effect if <b>+tls-ca</b> is not specified.</dd>
</dl><dl> 
<dt><b>+trace, +notrace</b></dt> 
<dd>This option toggles tracing of the delegation path from the root name servers for the name being looked up. Tracing is disabled by default. When tracing is enabled, <b>dig</b> makes iterative queries to resolve the name being looked up. It follows referrals from the root servers, showing the answer from each server that was used to resolve the lookup. <p>If <b>@server</b> is also specified, it affects only the initial query for the root zone name servers.</p> <p><b>+dnssec</b> is set when <b>+trace</b> is set, to better emulate the default queries from a name server.</p> <p>Note that the <b>delv +ns</b> option can also be used for tracing the resolution of a name from the root (see <b>delv</b> &lt;#std-iscman-delv&gt;).</p> </dd>
</dl><dl> 
<dt><b>+tries=T</b></dt> 
<dd>This option sets the number of times to try UDP and TCP queries to server to <b>T</b> instead of the default, 3. If <b>T</b> is less than or equal to zero, the number of tries is silently rounded up to 1.</dd>
</dl><dl> 
<dt><b>+ttlid, +nottlid</b></dt> 
<dd>This option displays [or does not display] the TTL when printing the record.</dd>
</dl><dl> 
<dt><b>+ttlunits, +nottlunits</b></dt> 
<dd>This option displays [or does not display] the TTL in friendly human-readable time units of <b>s</b>, <b>m</b>, <b>h</b>, <b>d</b>, and <b>w</b>, representing seconds, minutes, hours, days, and weeks. This implies <b>+ttlid</b>.</dd>
</dl><dl> 
<dt><b>+unknownformat, +nounknownformat</b></dt> 
<dd>This option prints all RDATA in unknown RR type presentation format (<b>RFC 3597</b> &lt;https://datatracker.ietf.org/doc/html/rfc3597.html&gt;). The default is to print RDATA for known types in the type's presentation format.</dd>
</dl><dl> 
<dt><b>+vc, +novc</b></dt> 
<dd>This option uses [or does not use] TCP when querying name servers. This alternate syntax to <b>+tcp</b> is provided for backwards compatibility. The <b>vc</b> stands for &quot;virtual circuit.&quot;</dd>
</dl><dl> 
<dt><b>+yaml, +noyaml</b></dt> 
<dd>When enabled, this option prints the responses (and, if <b>+qr</b> is in use, also the outgoing queries) in a detailed YAML format.</dd>
</dl><dl> 
<dt><b>+zflag, +nozflag</b></dt> 
<dd>This option sets [or does not set] the last unassigned DNS header flag in a DNS query. This flag is off by default.</dd>
</dl><h2>MULTIPLE QUERIES</h2>
<p>The BIND 9 implementation of <b>dig</b> supports specifying multiple queries on the command line (in addition to supporting the <b>-f</b> batch file option). Each of those queries can be supplied with its own set of flags, options, and query options.</p>
<p>In this case, each <b>query</b> argument represents an individual query in the command-line syntax described above. Each consists of any of the standard options and flags, the name to be looked up, an optional query type and class, and any query options that should be applied to that query.</p>
<p>A global set of query options, which should be applied to all queries, can also be supplied. These global query options must precede the first tuple of name, class, type, options, flags, and query options supplied on the command line. Any global query options (except <b>+cmd</b> and <b>+short</b> options) can be overridden by a query-specific set of query options. For example:</p> 
<pre>dig +qr www.isc.org any -x 127.0.0.1 isc.org ns +noqr
</pre>
<p>shows how <b>dig</b> can be used from the command line to make three lookups: an ANY query for <b>www.isc.org</b>, a reverse lookup of 127.0.0.1, and a query for the NS records of <b>isc.org</b>. A global query option of <b>+qr</b> is applied, so that <b>dig</b> shows the initial query it made for each lookup. The final query has a local query option of <b>+noqr</b> which means that <b>dig</b> does not print the initial query when it looks up the NS records for <b>isc.org</b>.</p> <h2>RETURN CODES</h2>
<p><b>dig</b> return codes are:</p> <dl> 
<dt><b><b>0</b></b></dt> 
<dd>DNS response received, including NXDOMAIN status</dd> 
<dt><b><b>1</b></b></dt> 
<dd>Usage error</dd> 
<dt><b><b>8</b></b></dt> 
<dd>Couldn't open batch file</dd> 
<dt><b><b>9</b></b></dt> 
<dd>No reply from server</dd> 
<dt><b><b>10</b></b></dt> 
<dd>Internal error</dd>
</dl><h2>FILES</h2>
<p><b>/etc/resolv.conf</b></p>
<p><b>${HOME}/.digrc</b></p> <h2>EXAMPLES</h2>
<p>Only display the IP address(es) for example.com:</p> 
<pre>dig +short example.com
</pre>
<p>Query the nameserver f.gtld-servers.net for example.com:</p> 
<pre>dig @f.gtld-servers.net example.com
</pre>
<p>Look up the TXT record for example.com:</p> 
<pre>dig txt example.com
</pre>
<p>Look up the hostname for an IP with reverse DNS:</p> 
<pre>dig -x 192.0.2.1
</pre>
<p>Display a much shorter output with just the name, record type, TTL, and value for each answer:</p> 
<pre>dig +noall +answer example.com
</pre>
<h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-delv/">delv</a>(1)</b> &lt;#std-iscman-delv&gt;, <b><a href="/docs/linux/man/1-host/">host</a>(1)</b> &lt;#std-iscman-host&gt;, <b><a href="/docs/linux/man/8-named/">named</a>(8)</b> &lt;#std-iscman-named&gt;, <b><a href="/docs/linux/man/8-dnssec-keygen/">dnssec-keygen</a>(8)</b> &lt;#std-iscman-dnssec-keygen&gt;, <b>RFC 1035</b> &lt;https://datatracker.ietf.org/doc/html/rfc1035.html&gt;.</p> <h2>BUGS</h2>
<p>There are probably too many query options.</p> <h2>Author</h2>
<p>Internet Systems Consortium</p> <h2>Copyright</h2>
<p>2026, Internet Systems Consortium</p>
