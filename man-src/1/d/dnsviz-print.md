---
title: "dnsviz-print(1)"
name: "dnsviz-print"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dnsviz-print/"
description: "dnsviz-print – print the assessment of diagnostic DNS queries"
---

<p>dnsviz-print – print the assessment of diagnostic DNS queries</p> <h2>SYNOPSIS</h2>
<pre><code>dnsviz print [ options ] [ domain_name... ]</code></pre><h2>DESCRIPTION</h2>
<p>Process the results of diagnostic DNS queries previously performed, e.g., using <b>dnsviz-probe(1)</b>, to assess the health of the associated DNS deployments for one or more domain names specified. The results of this processing are presented in textual output.</p>
<p>The source of the diagnostic query input is either a file specified with <b>-r</b> or standard input.</p>
<p>Domain names to be processed may be passed either as command-line arguments, in a file (using the <b>-f</b> option), or simply implied using the diagnostic query input. The latter is the preferred methodology (and the simplest) and is useful, except in cases where the input contains diagnostic queries for multiple domain names, only a subset of which are to be processed.</p>
<p>If <b>-f</b> is not used and no domain names are supplied on the command line, then the domain names to be processed are extracted from the diagnostic query input. If the <b>-f</b> option is used, then names may not be specified on the command line.</p>
<p>The domain names passed as input are fully-qualified domain names, such as example.com, www.example.com, _443._tcp.example.com, 1.2.0.192.in-addr.arpa, or 8.b.d.0.1.0.0.2.ip6.arpa. Because it is implied that specified domain names are fully qualified, no trailing dot is necessary.</p>
<p>The output is appropriate for terminal or text file output, using colors (where supported by the terminal) and symbols to designate status and errors in a loosely-defined textual format.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-f, --names-file <i>filename</i></b></dt> 
<dd>Read names from a file (one name per line), instead of from command line. <p>If this option is used, then names may not be specified on the command line.</p> </dd> 
<dt><b>-r, --input-file <i>filename</i></b></dt> 
<dd>Read diagnostic query input from the specified file, instead of from standard input.</dd> 
<dt><b>-t, --trusted-keys-file <i>filename</i></b></dt> 
<dd>Use trusted keys from the specified file when processing diagnostic queries. This overrides the default behavior of using the installed keys for the root zone. <p>The format of this file is master zone file format and should contain DNSKEY records that correspond to one more trusted keys for one or more DNS zones.</p> <p>This option may be used multiple times on the command line.</p> </dd> 
<dt><b>-S, --show-colors</b></dt> 
<dd>Use terminal colors even if output is not a TTY or colors are not supported. Normally <b>dnsviz-print(1)</b> detects terminal capabilities and uses colors only where supported. This option overrides this detection and always includes terminal colors in the output.</dd> 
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
<dt><b>-R, --rr-types <i>type</i>[,<i>type...</i>]</b></dt> 
<dd>Process queries of only the specified type(s) (e.g., A, AAAA). The default is to process all types queried as part of the diagnostic input.</dd> 
<dt><b>-O, --derive-filename</b></dt> 
<dd>Save the output to a file, whose name is derived from the domain name. <p>If this option is used when the diagnostic queries of multiple domain names are being processed, a file will be created for each domain name processed.</p> </dd> 
<dt><b>-o, --output-file <i>filename</i></b></dt> 
<dd>Write the output to the specified file instead of to standard output, which is the default. <p>If this option is used when the diagnostic queries of multiple domain name are being processed, a single file (the one specified) will be created, which will contain the collective output for all domain names processed.</p>  </dd> 
<dt><b>-h</b></dt> 
<dd>Display the usage and exit.  </dd>
</dl> <h2>OUTPUT</h2>
<p>The following is an example of the output:</p>
<p><b>.</b> [.]</p>
<p>[.] DNSKEY: 8/1518/256 [.], 8/19036/257 [.]</p>
<p>[.] RRSIG: ./8/19036 (2015-08-20 - 2015-09-03) [.]</p>
<p><b>com</b> [.] [.]</p>
<p>[.] DS: 8/30909/2 [.]</p>
<p>[.] RRSIG: ./8/1518 (2015-08-26 - 2015-09-05) [.]</p>
<p>[.] DNSKEY: 8/30909/257 [.], 8/35864/256 [.]</p>
<p>[.] RRSIG: com/8/30909 (2015-08-24 - 2015-08-31) [.]</p>
<p><b>example.com</b> [.] [.]</p>
<p>[.] DS: 8/31406/1 [.], 8/31406/2 [.], 8/31589/1 [-], 8/31589/2 [-], 8/43547/1 [-], 8/43547/2 [-]</p>
<p>[.] RRSIG: com/8/35864 (2015-08-24 - 2015-08-31) [.]</p>
<p>[.] DNSKEY: 8/54108/256 [.], 8/31406/257 [.], 8/63870/256 [.]</p>
<p>[.] RRSIG: example.com/8/31406 (2015-08-24 - 2015-09-14) [.]</p>
<p><b>www.example.com</b></p>
<p>[.] A: 192.0.2.1</p>
<p>[.] RRSIG: example.com/8/31406 (2015-08-24 - 2015-09-14) [.]</p>
<p><b>non-existent.example.com</b></p>
<p>[.] A: NXDOMAIN</p>
<p>[.] SOA: sns.dns.icann.org. noc.dns.icann.org. 2015082401 7200 3600 1209600 3600</p>
<p>[.] RRSIG: example.com/8/54108 (2015-08-24 - 2015-09-14) [.]</p>
<p>[.] PROOF: [.]</p>
<p>[.] NSEC: example.com. www.example.com. A NS SOA TXT AAAA RRSIG NSEC DNSKEY</p>
<p>[.] RRSIG: example.com/8/54108 (2015-08-21 - 2015-09-11) [.]</p>
 <h3>Domain Names</h3>
<p>The output above is divided into several sections, each corresponding to the domain name that starts the section (e.g., example.com). Following the headers of names that correspond to zones are two sets of characters, each within brackets. The characters within the first set of brackets represent the status of the zone. The characters within the second set of brackets represent the status of the delegation (note that this second set of bracketed characters will not be present for the root zone).</p>
<p>The first character within each set of brackets is one of the following:</p>

<dl> 
<dt>.</dt> 
<dd>secure zone or delegation</dd> 
<dt>-</dt> 
<dd>insecure zone or delegation</dd> 
<dt>!</dt> 
<dd>bogus zone or delegation</dd> 
<dt>?</dt> 
<dd>lame or incomplete delegation  </dd>
</dl>
<p>If there is a second character within the brackets, it represents the following:</p>

<dl> 
<dt>!</dt> 
<dd>errors are present</dd> 
<dt>?</dt> 
<dd>warnings are present  </dd>
</dl>
<p>For example, an insecure delegation with warnings is represented as: [-?] And a secure delegation with no errors is shown as: [.]</p>
 <h3>Query Responses</h3>
<p>The lines in each section, below the header, represent responses to queries for that name from one or more servers. The bracketed characters at the far left of each line represent the status of the response or response component on the rest of the line. The first character in the brackets represents the authentication status:</p>

<dl> 
<dt>.</dt> 
<dd>secure</dd> 
<dt>-</dt> 
<dd>insecure</dd> 
<dt>!</dt> 
<dd>bogus  </dd>
</dl>
<p>If there is a second character within the brackets, it represents the following:</p>

<dl> 
<dt>!</dt> 
<dd>errors are present</dd> 
<dt>?</dt> 
<dd>warnings are present  </dd>
</dl>
<p>For example, an insecure status with warnings is represented as: [-?] And a secure status with no errors is shown as: [.]</p>
<p>The status of the response is followed by the type corresponding to the query or response. For example, &quot;A&quot; means that data following is in response to a query of type A (IPv4 address) for the name of the corresponding section. When the response is positive (i.e., there is data in the answer section), the corresponding data is shown on the right (with some exceptions) as a comma-separated set of records within the RRset. DNSKEY, DS, and RRSIG records show an abbreviated format of their records, as follows:</p>

<dl> 
<dt>DNSKEY:</dt> 
<dd>&lt;algorithm number&gt;/&lt;key tag&gt;/&lt;flags&gt; <p>Example: 8/35864/256</p> </dd> 
<dt>DS:</dt> 
<dd>&lt;algorithm number&gt;/&lt;key tag&gt;/&lt;digest type&gt; <p>Example: 8/30909/2</p> </dd> 
<dt>RRSIG:</dt> 
<dd>&lt;signer&gt;/&lt;algorithm number&gt;/&lt;key tag&gt; (&lt;inception&gt; - &lt;expiration&gt;) <p>Example: com/8/35864 (2015-08-24 - 2015-08-31)</p>  </dd>
</dl>
<p>Following each record within a DNSKEY, DS, or RRSIG response is a bracketed set of characters, the first of which represents validity:</p>

<dl> 
<dt>.</dt> 
<dd>valid  </dd> 
<dt>-</dt> 
<dd>indeterminate  </dd> 
<dt>!</dt> 
<dd>invalid/expired/premature  </dd> 
<dt>?</dt> 
<dd>indeterminate due to unknown algorithm  </dd>
</dl>
<p>If there is a second character within the brackets, it represents the following:</p>

<dl> 
<dt>!</dt> 
<dd>errors are present</dd> 
<dt>?</dt> 
<dd>warnings are present  </dd>
</dl>
<p>For example, a DNSKEY with warnings is shown as: [.?] A DS corresponding to a non-existent DNSKEY is represented as: [-].</p>
<p>RRSIGs are shown below the RRset they cover, indented from the RRset.</p>
 <h3>Negative Responses</h3>
<p>If a response is negative, then the appropriate &quot;NODATA&quot; or &quot;NXDOMAIN&quot; text is shown adjacent the type queried, e.g., &quot;A: NXDOMAIN&quot;. If there was an SOA record and/or NSEC(3) proof, then they are listed below, indented from the query type.</p>
<p>The NSEC or NSEC3 records (and their RRSIGs) comprising a proof are grouped by indentation under the title &quot;PROOF&quot; which is itself indented under the negative response line. Following &quot;PROOF&quot; is a bracketed set of characters with the same meaning as those used for DS, DNSKEY, and RRSIG.</p>
 <h3>Errors and Warnings</h3>
<p>Textual errors and warnings are listed below the response components with which the issues are associated. Each error or warning is listed on its own line and prefaced with &quot;E:&quot; or &quot;W:&quot;, signifying whether it is an error or warning, respectively.</p>
 <h2>EXIT CODES</h2>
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
<p><b>dnsviz(1),</b> <b>dnsviz-probe(1),</b> <b>dnsviz-grok(1),</b> <b>dnsviz-graph(1),</b> <b>dnsviz-query(1)</b></p>
