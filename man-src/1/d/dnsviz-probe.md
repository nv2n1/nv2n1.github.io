---
title: "dnsviz-probe(1)"
name: "dnsviz-probe"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dnsviz-probe/"
description: "dnsviz-probe – issue diagnostic DNS queries"
---

<p>dnsviz-probe – issue diagnostic DNS queries</p> <h2>SYNOPSIS</h2>
<pre><code>dnsviz probe [ options ] [ domain_name... ]</code></pre><h2>DESCRIPTION</h2>
<p>Perform a series of diagnostic queries of specified names to either recursive (default) or authoritative DNS servers, the results of which are serialized into JSON format. Its output is used to assess the health of DNS deployments, using, e.g., <b>dnsviz-grok(1)</b> and <b>dnsviz-graph(1)</b>.</p>
<p>Domain names to be processed may be passed either as command-line arguments or in a file (using the <b>-f</b> option). When the <b>-r</b> option is used, then the domain names can simply be implied using the diagnostic query input.</p>
<p>Domain names are extracted from the diagnostic query input in conjunction with <b>-r</b> only when <b>-f</b> is not used and no domain names are supplied on the command line. If the <b>-f</b> option is used, then names may not be specified on the command line.</p>
<p>The domain names passed as input are fully-qualified domain names, such as example.com, www.example.com, _443._tcp.example.com, 1.2.0.192.in-addr.arpa, or 8.b.d.0.1.0.0.2.ip6.arpa. Because it is implied that specified domain names are fully qualified, no trailing dot is necessary.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-f, --names-file <i>filename</i></b></dt> 
<dd>Read names from a file (one name per line), instead of from command line. <p>If this option is used, then names may not be specified on the command line.</p> </dd> 
<dt><b>-d, --debug <i>level</i></b></dt> 
<dd>Set debug level to a value from 0 to 3, with increasing verbosity. The default is &quot;2&quot; (informational-level output).</dd> 
<dt><b>-r, --input-file <i>filename</i></b></dt> 
<dd>Read diagnostic query input from the specified file, instead of querying servers. Specify &quot;-&quot; to read from standard input.</dd> 
<dt><b>-t, --threads <i>threads</i></b></dt> 
<dd>Issue diagnostic queries for different names in parallel using the specified number of threads. The default is to execute diagnostic queries of names serially.</dd> 
<dt><b>-4, --ipv4</b></dt> 
<dd>Use IPv4 only.</dd> 
<dt><b>-6, --ipv6</b></dt> 
<dd>Use IPv6 only.</dd> 
<dt><b>-b, --source-ip <i>address</i></b></dt> 
<dd>Use the specified source IPv4 or IPv6 address for queries, rather than detecting it. <p>This option can be used more than once to supply both an IPv4 and an IPv6 address.</p> <p>The use of this option is sometimes necessary when using a dual-homed machine, and it is desirable to use the non-default interface for queries.</p> </dd> 
<dt><b>-u, --looking-glass-url <i>url</i></b></dt> 
<dd>Issue queries through the DNS looking glass at the specified URL (HTTP(S) or SSH). The queries will appear to come from the looking glass rather than from the local machine.  </dd>
</dl> <p>Examples:</p>
<p>Issue DNS queries from www.example.com using the cgi script dnsviz-lg.cgi:</p>
<p>http://www.example.com/cgi-bin/dnsviz-lg.cgi</p>
<p>Same, but use HTTP Basic authentication:</p>
<p>http://username:password@www.example.com/cgi-bin/dnsviz-lg.cgi</p>
<p>Issue DNS queries from host.example.com on which DNSViz is also installed.</p>
<p>ssh://username@host.example.com</p> <p>Note that a looking glass that uses https is only supported when using python version 2.7.9 or greater.</p> 
<dl> 
<dt><b>-k, --insecure</b></dt> 
<dd>Do not verify the server-side TLS certificate for a HTTPS-based DNS looking glass that was specified using <b>-u</b>.</dd> 
<dt><b>-a, --ancestor <i>ancestor</i></b></dt> 
<dd>Issue diagnostic queries of each domain name through the specified ancestor. The default for recursive mode is &quot;.&quot; (i.e., issue queries all the way to the root). The default for authoritative mode (i.e., with <b>-A</b>) is the domain name itself.</dd> 
<dt><b>-R, --rr-types <i>type</i>[,<i>type...</i>]</b></dt> 
<dd>Issue diagnostic queries for only the specified type(s) (e.g., A, AAAA). The default is to pick query types based on the nature of the name (e.g., the number of labels, whether it is a subdomain of .arpa, labels indicating association to TLSA or SRV records, etc.) and whether there are NS records detected (i.e., it is a zone).</dd> 
<dt><b>-s, --recursive-servers <i>server</i>[,<i>server...</i>]</b></dt> 
<dd>Query the specified recursive resolver(s), rather than using those specified in <i>/etc/resolv.conf</i>. <p>Each server specified may either be an address (IPv4 or IPv6), a domain name (which will be resolved to an address using the standard resolution process), or both, using the syntax <i>name</i><b>=</b><i>address</i>. Note that when both a name and an address are specified (<i>name</i><b>=</b><i>address</i>), the name is only used for identification purposes, and it doesn't matter whether the name resolves to the corresponding address (or at all, for that matter). IPv6 addresses must be wrapped in square brackets, e.g., &quot;[2001:db8::1]&quot;.</p> <p>Each server value may optionally be suffixed with a numeric port on which the server should be contacted. If not specified, the standard DNS port, 53, is used.</p> <p>The following are example server values:</p>  </dd>
</dl> <p>ns1.example.com</p>
<p>ns1.example.com:5333</p>
<p>ns1.example.com=192.0.2.1</p>
<p>ns1.example.com=[2001:db8::1]</p>
<p>ns1.example.com=[2001:db8::1]:5333</p>
<p>192.0.2.1</p> <p>This option cannot be used in conjunction with <b>-A</b>.</p> 
<dl> 
<dt><b>-A, --authoritative-analysis</b></dt> 
<dd>Query authoritative servers, rather than (the default) recursive servers.</dd> 
<dt><b>-x, --authoritative-servers <i>domain</i>[<b>+</b>]<b>:</b><i>server</i>[,<i>server...</i>]</b></dt> 
<dd>Treat the specified servers as authoritative for a domain, rather than learning authoritative servers by following delegations. This option dictates which servers will be queried for a domain, but the servers specified will not be used to check NS or glue record consistency with the child; for that behavior, see <b>-N</b>. <p>The default behavior is to identify and query servers authoritative for ancestors of the specified domain, if other options so dictate. However, if the domain ends in &quot;+&quot;, then queries aren't issued for servers authoritative for ancestor domains of the domain. For example, with the following command:</p>  </dd>
</dl> <p>dnsviz probe -A -x example.com:ns1.example.com example.com</p>
<p>the com servers will be queried for DS records for example.com. However, if the following is used:</p>

<p>dnsviz probe -A -x example.com+:ns1.example.com example.com</p>
<p>no queries are performed at com servers or above, including DS records for example.com.</p>
<p>See <b>-s</b> for the syntax used for designating servers. However, unlike the <b>-s</b> option, a zone file may be specified in lieu of a server name and/or address, in which case an instance of <b><a href="/docs/linux/man/8-named/">named</a>(8)</b> is started, the zone is served from that instance, and queries for the domain are directed to the local instance of <b><a href="/docs/linux/man/8-named/">named</a>(8)</b> serving that zone. For example, if example.com.zone is a file containing the contents of the example.com zone, the following command could be used to specify that the zone file should be used:</p>

<p>dnsviz probe -A -x example.com:example.com.zone example.com</p>
<p>This option may be used multiple times on the command line.</p>
<p>This option can only be used in conjunction with <b>-A</b>.</p> <dl> 
<dt><b>-N, --delegation-information <i>domain</i><b>:</b><i>server</i>[,<i>server...</i>]</b></dt> 
<dd>Use the specified delegation information for a domain, i.e., the NS and glue records for the domain, which would be served by the domain's parent. This is used for testing new delegations or testing a potential change to a delegation. <p>This option has similar usage to that of the <b>-x</b> option. The major difference is that the server names supplied comprise the NS record set, and the addresses supplied represent glue records. Thus if there are discrepancies between the authoritative responses for the NS RRset and glue and what is supplied on the command line, an error will be reported when the output is subsequently assessed, e.g., using <b>dnsviz-grok(1)</b>.</p> <p>In lieu of specifying the record data itself on the command line, a file may be specified, which contains the delegation NS and glue records for the domain.</p> </dd> 
<dt><b>-D, --ds <i>domain</i><b>:</b><i>ds</i>[,<i>ds...</i>]</b></dt> 
<dd>Use the specified delegation signer (DS) records for a domain. This is used in conjunction with the <b>-N</b> option for testing the introduction or change of DS records. <p>The DS records themselves are specified using the textual representation of their record data. For example the following DS records for example.com:</p>  </dd>
</dl> <p>31589 8 1 3490A6806D47F17A34C29E2CE80E8A999FFBE4BE</p>
<p>31589 8 2 CDE0D742D6998AA554A92D890F8184C698CFAC8A26FA59875A990C03 E576343C</p> <p>would be specified by passing this value to <b>-D</b>:</p>

<p>&quot;31589 8 1 3490A6806D47F17A34C29E2CE80E8A999FFBE4BE,</p><p> <br/> 31589 8 2 CDE0D742D6998AA554A92D890F8184C698CFAC8A26FA59875A990C03 E576343C&quot;</p> <p>In lieu of specifying the record data itself on the command line, a file may be specified, which contains the DS records. For example:</p>

<p>dnsviz probe -D example.com:dsset-example.com.</p>
<p>This option must be used in conjunction with the <b>-N</b> option.</p> <dl> 
<dt><b>-n, --nsid</b></dt> 
<dd>Use the NSID EDNS option with every DNS query issued.</dd> 
<dt><b>-e, --client-subnet <i>subnet</i>[<b>:</b><i>prefix_len</i>]</b></dt> 
<dd>Use the EDNS Client Subnet option with every DNS query issued, using the specified <i>subnet</i> and <i>prefix_len</i> as values. If <i>prefix</i> is not specified, the prefix is the length of the entire address.</dd> 
<dt><b>-c, --cookie <i>cookie</i></b></dt> 
<dd>Send the specified DNS client cookie with every DNS query issued. The value specified is for a client cookie only and thus should be exactly 64 bits long. The value for the cookie is specified using hexadecimal representation, e.g., deadbeef1580f00d. <p>If the <b>-c</b> option is not used, the default behavior is for a DNS client cookie to be generated randomly to be sent with queries. If an empty string is specified, then DNS cookies are disabled.</p> </dd> 
<dt><b>-E, --edns</b></dt> 
<dd>Issue queries to check EDNS compatibility of servers. <p>If this option is used, each server probed will be queried with &quot;future&quot; EDNS settings, the respective responses can later be assessed for proper behavior. These settings include future EDNS versions (i.e., &gt; 0), unknown options, and unknown flags.</p> </dd> 
<dt><b>-o, --output-file <i>filename</i></b></dt> 
<dd>Write the output to the specified file instead of to standard output, which is the default.</dd> 
<dt><b>-p, --pretty-output</b></dt> 
<dd>Output &quot;pretty&quot; instead of minimal JSON output, i.e., using indentation and newlines. Note that this is the default when the output is a TTY.</dd> 
<dt><b>-h</b></dt> 
<dd>Display the usage and exit.  </dd>
</dl> <h2>EXIT CODES</h2>
<p>The exit codes are:</p>
<dl> 
<dt>0</dt> 
<dd>Program terminated normally.</dd> 
<dt>1</dt> 
<dd>Incorrect usage.</dd> 
<dt>2</dt> 
<dd>The network was unavailable for diagnostic queries.</dd> 
<dt>3</dt> 
<dd>There was an error processing the input or saving the output.</dd> 
<dt>4</dt> 
<dd>Program execution was interrupted, or an unknown error occurred.</dd> 
<dt>5</dt> 
<dd>No recursive resolvers found in resolv.conf nor given on command line.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>dnsviz(1),</b> <b>dnsviz-grok(1),</b> <b>dnsviz-graph(1),</b> <b>dnsviz-print(1),</b> <b>dnsviz-query(1)</b></p>
