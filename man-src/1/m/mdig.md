---

title: "mdig(1)"
name: "mdig"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mdig/"
description: "mdig – DNS pipelined lookup utility"
---

<p>mdig – DNS pipelined lookup utility</p> <h2>SYNOPSIS</h2>
<p>mdig &lt;{@server&gt;} [-f filename] [-h] [-v] [ [-4] | [-6] ] [-m] [-b address] [-p port#] [-c class] [-t type] [-i] [-x addr] [plusopt...]</p><p>mdig {-h}</p><p>mdig [@server] {global-opt...} { {local-opt...} {query} ...}</p><h2>DESCRIPTION</h2>
<p><b>mdig</b> is a multiple/pipelined query version of <b>dig</b> &lt;#std-iscman-dig&gt;: instead of waiting for a response after sending each query, it begins by sending all queries. Responses are displayed in the order in which they are received, not in the order the corresponding queries were sent.</p>
<p><b>mdig</b> options are a subset of the <b>dig</b> &lt;#std-iscman-dig&gt; options, and are divided into &quot;anywhere options,&quot; which can occur anywhere, &quot;global options,&quot; which must occur before the query name (or they are ignored with a warning), and &quot;local options,&quot; which apply to the next query on the command line.</p>
<p>The <b>@server</b> option is a mandatory global option. It is the name or IP address of the name server to query. (Unlike <b>dig</b> &lt;#std-iscman-dig&gt;, this value is not retrieved from <b>/etc/resolv.conf</b>.) It can be an IPv4 address in dotted-decimal notation, an IPv6 address in colon-delimited notation, or a hostname. When the supplied <b>server</b> argument is a hostname, <b>mdig</b> resolves that name before querying the name server.</p>
<p><b>mdig</b> provides a number of query options which affect the way in which lookups are made and the results displayed. Some of these set or reset flag bits in the query header, some determine which sections of the answer get printed, and others determine the timeout and retry strategies.</p>
<p>Each query option is identified by a keyword preceded by a plus sign (<b>+</b>). Some keywords set or reset an option. These may be preceded by the string <b>no</b> to negate the meaning of that keyword. Other keywords assign values to options like the timeout interval. They have the form <b>+keyword=value</b>.</p> <h2>ANYWHERE OPTIONS</h2> <dl> 
<dt><b>-f</b></dt> 
<dd>This option makes <b>mdig</b> operate in batch mode by reading a list of lookup requests to process from the file <b>filename</b>. The file contains a number of queries, one per line. Each entry in the file should be organized in the same way they would be presented as queries to <b>mdig</b> using the command-line interface.</dd>
</dl><dl> 
<dt><b>-h</b></dt> 
<dd>This option causes <b>mdig</b> to print detailed help information, with the full list of options, and exit.</dd>
</dl><dl> 
<dt><b>-v</b></dt> 
<dd>This option causes <b>mdig</b> to print the version number and exit.</dd>
</dl><h2>GLOBAL OPTIONS</h2> <dl> 
<dt><b>-4</b></dt> 
<dd>This option forces <b>mdig</b> to only use IPv4 query transport.</dd>
</dl><dl> 
<dt><b>-6</b></dt> 
<dd>This option forces <b>mdig</b> to only use IPv6 query transport.</dd>
</dl><dl> 
<dt><b>-b address</b></dt> 
<dd>This option sets the source IP address of the query to <b>address</b>. This must be a valid address on one of the host's network interfaces or &quot;0.0.0.0&quot; or &quot;::&quot;. An optional port may be specified by appending &quot;#&lt;port&gt;&quot;</dd>
</dl><dl> 
<dt><b>-m</b></dt> 
<dd>This option enables memory usage debugging.</dd>
</dl><dl> 
<dt><b>-p port#</b></dt> 
<dd>This option is used when a non-standard port number is to be queried. <b>port#</b> is the port number that <b>mdig</b> sends its queries to, instead of the standard DNS port number 53. This option is used to test a name server that has been configured to listen for queries on a non-standard port number.</dd>
</dl><p>The global query options are:</p> <dl> 
<dt><b>+additional, +noadditional</b></dt> 
<dd>This option displays [or does not display] the additional section of a reply. The default is to display it.</dd>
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
<dt><b>+besteffort, +nobesteffort</b></dt> 
<dd>This option attempts to display [or does not display] the contents of messages which are malformed. The default is to not display malformed answers.</dd>
</dl><dl> 
<dt><b>+burst</b></dt> 
<dd>This option delays queries until the start of the next second.</dd>
</dl><dl> 
<dt><b>+cl, +nocl</b></dt> 
<dd>This option displays [or does not display] the CLASS when printing the record.</dd>
</dl><dl> 
<dt><b>+comments, +nocomments</b></dt> 
<dd>This option toggles the display of comment lines in the output. The default is to print comments.</dd>
</dl><dl> 
<dt><b>+continue, +nocontinue</b></dt> 
<dd>This option toggles continuation on errors (e.g. timeouts).</dd>
</dl><dl> 
<dt><b>+crypto, +nocrypto</b></dt> 
<dd>This option toggles the display of cryptographic fields in DNSSEC records. The contents of these fields are unnecessary to debug most DNSSEC validation failures and removing them makes it easier to see the common failures. The default is to display the fields. When omitted, they are replaced by the string &quot;[omitted]&quot;; in the DNSKEY case, the key ID is displayed as the replacement, e.g., <b>[ key id = value ]</b>.</dd>
</dl><dl> 
<dt><b>+multiline, +nomultiline</b></dt> 
<dd>This option toggles printing of records, like the SOA records, in a verbose multi-line format with human-readable comments. The default is to print each record on a single line, to facilitate machine parsing of the <b>mdig</b> output.</dd>
</dl><dl> 
<dt><b>+question, +noquestion</b></dt> 
<dd>This option prints [or does not print] the question section of a query when an answer is returned. The default is to print the question section as a comment.</dd>
</dl><dl> 
<dt><b>+rrcomments, +norrcomments</b></dt> 
<dd>This option toggles the display of per-record comments in the output (for example, human-readable key information about DNSKEY records). The default is not to print record comments unless multiline mode is active.</dd>
</dl><dl> 
<dt><b>+short, +noshort</b></dt> 
<dd>This option provides [or does not provide] a terse answer. The default is to print the answer in a verbose form.</dd>
</dl><dl> 
<dt><b>+split=W</b></dt> 
<dd>This option splits long hex- or base64-formatted fields in resource records into chunks of <b>W</b> characters (where <b>W</b> is rounded up to the nearest multiple of 4). <b>+nosplit</b> or <b>+split=0</b> causes fields not to be split. The default is 56 characters, or 44 characters when multiline mode is active.</dd>
</dl><dl> 
<dt><b>+tcp, +notcp</b></dt> 
<dd>This option uses [or does not use] TCP when querying name servers. The default behavior is to use UDP.</dd>
</dl><dl> 
<dt><b>+ttlid, +nottlid</b></dt> 
<dd>This option displays [or does not display] the TTL when printing the record.</dd>
</dl><dl> 
<dt><b>+ttlunits, +nottlunits</b></dt> 
<dd>This option displays [or does not display] the TTL in friendly human-readable time units of &quot;s&quot;, &quot;m&quot;, &quot;h&quot;, &quot;d&quot;, and &quot;w&quot;, representing seconds, minutes, hours, days, and weeks. This implies +ttlid.</dd>
</dl><dl> 
<dt><b>+vc, +novc</b></dt> 
<dd>This option uses [or does not use] TCP when querying name servers. This alternate syntax to <b>+tcp</b> is provided for backwards compatibility. The <b>vc</b> stands for &quot;virtual circuit&quot;.</dd>
</dl><h2>LOCAL OPTIONS</h2> <dl> 
<dt><b>-c class</b></dt> 
<dd>This option sets the query class to <b>class</b>. It can be any valid query class which is supported in BIND 9. The default query class is &quot;IN&quot;.</dd>
</dl><dl> 
<dt><b>-t type</b></dt> 
<dd>This option sets the query type to <b>type</b>. It can be any valid query type which is supported in BIND 9. The default query type is &quot;A&quot;, unless the <b>-x</b> option is supplied to indicate a reverse lookup with the &quot;PTR&quot; query type.</dd>
</dl><dl> 
<dt><b>-x addr</b></dt> 
<dd>Reverse lookups - mapping addresses to names - are simplified by this option. <b>addr</b> is an IPv4 address in dotted-decimal notation, or a colon-delimited IPv6 address. <b>mdig</b> automatically performs a lookup for a query name like <b>11.12.13.10.in-addr.arpa</b> and sets the query type and class to PTR and IN respectively. By default, IPv6 addresses are looked up using nibble format under the IP6.ARPA domain.</dd>
</dl><p>The local query options are:</p> <dl> 
<dt><b>+aaflag, +noaaflag</b></dt> 
<dd>This is a synonym for <b>+aaonly</b>, <b>+noaaonly</b>.</dd>
</dl><dl> 
<dt><b>+aaonly, +noaaonly</b></dt> 
<dd>This sets the <b>aa</b> flag in the query.</dd>
</dl><dl> 
<dt><b>+adflag, +noadflag</b></dt> 
<dd>This sets [or does not set] the AD (authentic data) bit in the query. This requests the server to return whether all of the answer and authority sections have all been validated as secure, according to the security policy of the server. AD=1 indicates that all records have been validated as secure and the answer is not from a OPT-OUT range. AD=0 indicates that some part of the answer was insecure or not validated. This bit is set by default.</dd>
</dl><dl> 
<dt><b>+bufsize=B</b></dt> 
<dd>This sets the UDP message buffer size advertised using EDNS0 to <b>B</b> bytes. The maximum and minimum sizes of this buffer are 65535 and 0 respectively. Values outside this range are rounded up or down appropriately. Values other than zero cause a EDNS query to be sent.</dd>
</dl><dl> 
<dt><b>+cdflag, +nocdflag</b></dt> 
<dd>This sets [or does not set] the CD (checking disabled) bit in the query. This requests the server to not perform DNSSEC validation of responses.</dd>
</dl><dl> 
<dt><b>+cookie=####, +nocookie</b></dt> 
<dd>This sends [or does not send] a COOKIE EDNS option, with an optional value. Replaying a COOKIE from a previous response allows the server to identify a previous client. The default is <b>+nocookie</b>.</dd>
</dl><dl> 
<dt><b>+dnssec, +nodnssec</b></dt> 
<dd>This requests that DNSSEC records be sent by setting the DNSSEC OK (DO) bit in the OPT record in the additional section of the query.</dd>
</dl><dl> 
<dt><b>+edns[=#], +noedns</b></dt> 
<dd>This specifies [or does not specify] the EDNS version to query with. Valid values are 0 to 255. Setting the EDNS version causes an EDNS query to be sent. <b>+noedns</b> clears the remembered EDNS version. EDNS is set to 0 by default.</dd>
</dl><dl> 
<dt><b>+ednsflags[=#], +noednsflags</b></dt> 
<dd>This sets the must-be-zero EDNS flag bits (Z bits) to the specified value. Decimal, hex, and octal encodings are accepted. Setting a named flag (e.g. DO) is silently ignored. By default, no Z bits are set.</dd>
</dl><dl> 
<dt><b>+ednsopt[=code[:value]], +noednsopt</b></dt> 
<dd>This specifies [or does not specify] an EDNS option with code point <b>code</b> and an optional payload of <b>value</b> as a hexadecimal string. <b>+noednsopt</b> clears the EDNS options to be sent.</dd>
</dl><dl> 
<dt><b>+expire, +noexpire</b></dt> 
<dd>This toggles sending of an EDNS Expire option.</dd>
</dl><dl> 
<dt><b>+nsid, +nonsid</b></dt> 
<dd>This toggles inclusion of an EDNS name server ID request when sending a query.</dd>
</dl><dl> 
<dt><b>+recurse, +norecurse</b></dt> 
<dd>This toggles the setting of the RD (recursion desired) bit in the query. This bit is set by default, which means <b>mdig</b> normally sends recursive queries.</dd>
</dl><dl> 
<dt><b>+retry=T</b></dt> 
<dd>This sets the number of times to retry UDP queries to server to <b>T</b> instead of the default, 2. Unlike <b>+tries</b>, this does not include the initial query.</dd>
</dl><dl> 
<dt><b>+subnet=addr[/prefix-length], +nosubnet</b></dt> 
<dd>This sends [or does not send] an EDNS Client Subnet option with the specified IP address or network prefix.</dd>
</dl><dl> 
<dt><b><b>mdig +subnet=0.0.0.0/0</b>, or simply <b>mdig +subnet=0</b></b></dt> 
<dd>This sends an EDNS client-subnet option with an empty address and a source prefix-length of zero, which signals a resolver that the client's address information must <i>not</i> be used when resolving this query.</dd>
</dl><dl> 
<dt><b>+timeout=T</b></dt> 
<dd>This sets the timeout for a query to <b>T</b> seconds. The default timeout is 5 seconds for UDP transport and 10 for TCP. An attempt to set <b>T</b> to less than 1 results in a query timeout of 1 second being applied.</dd>
</dl><dl> 
<dt><b>+tries=T</b></dt> 
<dd>This sets the number of times to try UDP queries to server to <b>T</b> instead of the default, 3. If <b>T</b> is less than or equal to zero, the number of tries is silently rounded up to 1.</dd>
</dl><dl> 
<dt><b>+udptimeout=T</b></dt> 
<dd>This sets the timeout between UDP query retries to <b>T</b>.</dd>
</dl><dl> 
<dt><b>+unknownformat, +nounknownformat</b></dt> 
<dd>This prints [or does not print] all RDATA in unknown RR-type presentation format (see <b>RFC 3597</b> &lt;https://datatracker.ietf.org/doc/html/rfc3597.html&gt;). The default is to print RDATA for known types in the type's presentation format.</dd>
</dl><dl> 
<dt><b>+yaml, +noyaml</b></dt> 
<dd>This toggles printing of the responses in a detailed YAML format.</dd>
</dl><dl> 
<dt><b>+zflag, +nozflag</b></dt> 
<dd>This sets [or does not set] the last unassigned DNS header flag in a DNS query. This flag is off by default.</dd>
</dl><h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dig/">dig</a>(1)</b> &lt;#std-iscman-dig&gt;, <b>RFC 1035</b> &lt;https://datatracker.ietf.org/doc/html/rfc1035.html&gt;.</p> <h2>Author</h2>
<p>Internet Systems Consortium</p> <h2>Copyright</h2>
<p>2026, Internet Systems Consortium</p>
