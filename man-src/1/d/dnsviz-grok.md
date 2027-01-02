---
title: "dnsviz-grok(1)"
name: "dnsviz-grok"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dnsviz-grok/"
description: "dnsviz-grok – assess diagnostic DNS queries"
---

<p>dnsviz-grok – assess diagnostic DNS queries</p> <h2>SYNOPSIS</h2>
<pre><code>dnsviz grok [ options ] [ domain_name... ]</code></pre><h2>DESCRIPTION</h2>
<p>Process the results of diagnostic DNS queries previously performed, e.g., using <b>dnsviz-probe(1)</b>, to assess the health of the associated DNS deployments for one or more domain names specified. The results of this processing are serialized into JSON format for further programmatic diagnostics or alerts.</p>
<p>The source of the diagnostic query input is either a file specified with <b>-r</b> or standard input.</p>
<p>Domain names to be processed may be passed either as command-line arguments, in a file (using the <b>-f</b> option), or simply implied using the diagnostic query input. The latter is the preferred methodology (and the simplest) and is useful, except in cases where the input contains diagnostic queries for multiple domain names, only a subset of which are to be processed.</p>
<p>If <b>-f</b> is not used and no domain names are supplied on the command line, then the domain names to be processed are extracted from the diagnostic query input. If the <b>-f</b> option is used, then names may not be specified on the command line.</p>
<p>The domain names passed as input are fully-qualified domain names, such as example.com, www.example.com, _443._tcp.example.com, 1.2.0.192.in-addr.arpa, or 8.b.d.0.1.0.0.2.ip6.arpa. Because it is implied that specified domain names are fully qualified, no trailing dot is necessary.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-f, --names-file <i>filename</i></b></dt> 
<dd>Read names from a file (one name per line), instead of from command line. <p>If this option is used, then names may not be specified on the command line.</p> </dd> 
<dt><b>-r, --input-file <i>filename</i></b></dt> 
<dd>Read diagnostic query input from the specified file, instead of from standard input.</dd> 
<dt><b>-t, --trusted-keys-file <i>filename</i></b></dt> 
<dd>Use trusted keys from the specified file when processing diagnostic queries. This overrides the default behavior of using the installed keys for the root zone. <p>The format of this file is master zone file format and should contain DNSKEY records that correspond to one more trusted keys for one or more DNS zones.</p> <p>This option may be used multiple times on the command line.</p> </dd> 
<dt><b>-a, --algorithms <i>alg</i>[,<i>alg...</i><i>]</i></b></dt> 
<dd>Support only the DNSSEC algorithms specified. If this option is used, any algorithms not specified will appear as &quot;unsupported.&quot; The status of any RRSIG records corresponding to unsupported algorithms will be unknown. Additionally, when a zone has only DS records with unsupported algorithms, the zone is treated as &quot;insecure&quot;, assuming the DS records are properly authenticated.</dd> 
<dt><b>-d, --digest-algorithms <i>digest_alg</i>[,<i>digest_alg...</i><i>]</i></b></dt> 
<dd>Support only the DNSSEC digest algorithms specified. If this option is used, any digest algorithms not specified will appear as &quot;unsupported.&quot; The status of any DS records corresponding to unsupported digest algorithms will be unknown. Additionally, when a zone has only DS records with unsupported digest algorithms, the zone is treated as &quot;insecure&quot;, assuming the DS records are properly authenticated.</dd> 
<dt><b>--ignore-rfc8624</b></dt> 
<dd>Ignore errors associated with RFC 8624, DNSSEC algorithm implementation requirements. RFC 8624 designates some DNSSEC signing algorithms and some DS digest algorithms as prohibited (&quot;MUST NOT&quot;) or not recommended for validation and/or signing. If this option is used, then no warnings will be issued, and the code will still assess their cryptographic status, rather than ignoring them.</dd> 
<dt><b>--ignore-rfc9276</b></dt> 
<dd>Ignore errors associated with RFC 9276, NSEC3 parameter settings. RFC 9276 specifies that if NSEC3 is used, the iterations count must be 0 and the salt length must be 0. If this option is used, then no warnings will be issued for NSEC3 records that violate this specification.</dd> 
<dt><b>-C, --enforce-cookies</b></dt> 
<dd>Enforce DNS cookies strictly. Require a server to return a &quot;BADCOOKIE&quot; response when a query contains a COOKIE option with no server cookie or with an invalid server cookie.</dd> 
<dt><b>-P, --allow-private</b></dt> 
<dd>Allow private IP addresses for authoritative DNS servers. By default, if the IP address corresponding to an authoritative server is in IP address space designated as &quot;private&quot;, it is flagged as an error. However, there are some cases where this is allowed. For example, if the diagnostic queries are issued to servers in an experimental environment, this might be permissible.</dd> 
<dt><b>--trust-cdnskey-cds</b></dt> 
<dd>Trust all CDNSKEY and CDS records, even if they are not &quot;signed with a key that is represented in both the current DNSKEY and DS RRsets&quot; (RFC 7344). This is allowed if &quot;the Parent uses the CDS or CDNSKEY RRset for initial enrollment; in that case, the Parent validates the CDS/CDNSKEY through some other means&quot; (RFC 7344). Because there is no way for DNSViz to discover the out-of-band means with which the parent might have validated the CDNSKEY and/or CDS records, this trust is signaled with the use of the <b>--trust-cdnskey-cds</b> command-line option.</dd> 
<dt><b>--multi-signer</b></dt> 
<dd>Don't issue errors for missing KSKs with DS RRs. Typically an error is issued if a given DNSKEY is not found in the DNSKEY RRset returned by one or more servers. If <b>--multi-signer</b> is specified, then no error is issued, in the case that 1) the DNSKEY is not signing any non-DNSKEY RRsets (i.e., is a zone-signing key or ZSK) and 2) the DNSKEY corresponds to a DS record in the parent. This corresponds to the Model 2 use case in RFC 8901.</dd> 
<dt><b>-o, --output-file <i>filename</i></b></dt> 
<dd>Write the output to the specified file instead of to standard output, which is the default.</dd> 
<dt><b>-c, --minimize-output</b></dt> 
<dd>Format JSON output minimally instead of &quot;pretty&quot; (i.e., with indentation and newlines).</dd> 
<dt><b>-l, --log-level <i>level</i></b></dt> 
<dd>Display only information at the specified log priority or higher. Valid values (in increasing order of priority) are: &quot;error&quot;, &quot;warning&quot;, &quot;info&quot;, and &quot;debug&quot;. The default is &quot;debug&quot;.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Display the usage and exit.  </dd>
</dl> <h2>EXIT CODES</h2>
<p>The exit codes are:</p>
<dl> 
<dt>0</dt> 
<dd>Program terminated normally.</dd> 
<dt>1</dt> 
<dd>Incorrect usage.</dd> 
<dt>2</dt> 
<dd>Required package dependencies were not found.</dd> 
<dt>3</dt> 
<dd>There was an error processing the input or saving the output.</dd> 
<dt>4</dt> 
<dd>Program execution was interrupted, or an unknown error occurred.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>dnsviz(1),</b> <b>dnsviz-probe(1),</b> <b>dnsviz-graph(1),</b> <b>dnsviz-print(1),</b> <b>dnsviz-query(1)</b></p>
