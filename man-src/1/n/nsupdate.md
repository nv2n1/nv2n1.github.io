---

title: "nsupdate(1)"
name: "nsupdate"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nsupdate/"
description: "nsupdate – dynamic DNS update utility"
---

<p>nsupdate – dynamic DNS update utility</p> <h2>SYNOPSIS</h2>
<pre><code>nsupdate [-d] [-D] [-i] [-L
    level] [ [-g] | [-o] | [-l] | [-y
    [hmac:]keyname:secret] | [-k keyfile] ] [ [-S] [-K
    tlskeyfile] [-E tlscertfile] [-A tlscafile] [-H
    tlshostname] [-O] ] [-t timeout] [-u udptimeout] [-r
    udpretries] [-v] [-T] [-P] [-V] [ [-4] |
    [-6] ] [filename]</code></pre><h2>DESCRIPTION</h2>
<p><b>nsupdate</b> is used to submit Dynamic DNS Update requests, as defined in <b>RFC 2136</b> &lt;https://datatracker.ietf.org/doc/html/rfc2136.html&gt;, to a name server. This allows resource records to be added or removed from a zone without manually editing the zone file. A single update request can contain requests to add or remove more than one resource record.</p>
<p>Zones that are under dynamic control via <b>nsupdate</b> or a DHCP server should not be edited by hand. Manual edits could conflict with dynamic updates and cause data to be lost.</p>
<p>The resource records that are dynamically added or removed with <b>nsupdate</b> must be in the same zone. Requests are sent to the zone's primary server, which is identified by the MNAME field of the zone's SOA record.</p>
<p>Transaction signatures can be used to authenticate the Dynamic DNS updates. These use the TSIG resource record type described in <b>RFC 2845</b> &lt;https://datatracker.ietf.org/doc/html/rfc2845.html&gt;, the SIG(0) record described in <b>RFC 2535</b> &lt;https://datatracker.ietf.org/doc/html/rfc2535.html&gt; and <b>RFC 2931</b> &lt;https://datatracker.ietf.org/doc/html/rfc2931.html&gt;, or GSS-TSIG as described in <b>RFC 3645</b> &lt;https://datatracker.ietf.org/doc/html/rfc3645.html&gt;.</p>
<p>TSIG relies on a shared secret that should only be known to <b>nsupdate</b> and the name server. For instance, suitable <b>key</b> and <b>server</b> statements are added to <b>/etc/bind/named.conf</b> so that the name server can associate the appropriate secret key and algorithm with the IP address of the client application that is using TSIG authentication. <b>ddns-confgen</b> &lt;#std-iscman-ddns-confgen&gt; can generate suitable configuration fragments. <b>nsupdate</b> uses the <b>-y</b> or <b>-k</b> options to provide the TSIG shared secret; these options are mutually exclusive.</p>
<p>SIG(0) uses public key cryptography. To use a SIG(0) key, the public key must be stored in a KEY record in a zone served by the name server.</p>
<p>GSS-TSIG uses Kerberos credentials. Standard GSS-TSIG mode is switched on with the <b>-g</b> flag. A non-standards-compliant variant of GSS-TSIG used by Windows 2000 can be switched on with the <b>-o</b> flag.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-4</b></dt> 
<dd>This option sets use of IPv4 only.</dd>
</dl><dl> 
<dt><b>-6</b></dt> 
<dd>This option sets use of IPv6 only.</dd>
</dl><dl> 
<dt><b>-A tlscafile</b></dt> 
<dd>This option specifies the file of the certificate authorities (CA) certificates (in PEM format) in order to verify the remote server TLS certificate when using DNS-over-TLS (DoT), to achieve Strict or Mutual TLS. When used, it will override the certificates from the global certificates store, which are otherwise used by default when <b>-S</b> is enabled. This option can not be used in conjuction with <b>-O</b>, and it implies <b>-S</b>.</dd>
</dl><dl> 
<dt><b>-C</b></dt> 
<dd>Overrides the default <i>resolv.conf</i> file. This is only intended for testing.</dd>
</dl><dl> 
<dt><b>-d</b></dt> 
<dd>This option sets debug mode, which provides tracing information about the update requests that are made and the replies received from the name server.</dd>
</dl><dl> 
<dt><b>-D</b></dt> 
<dd>This option sets extra debug mode.</dd>
</dl><dl> 
<dt><b>-E tlscertfile</b></dt> 
<dd>This option sets the certificate(s) file for authentication for the DNS-over-TLS (DoT) transport to the remote server. The certificate chain file is expected to be in PEM format. This option implies <b>-S</b>, and can only be used with <b>-K</b>.</dd>
</dl><dl> 
<dt><b>-g</b></dt> 
<dd>This option enables standard GSS-TSIG mode.</dd>
</dl><dl> 
<dt><b>-H tlshostname</b></dt> 
<dd>This option makes <b>nsupdate</b> use the provided hostname during remote server TLS certificate verification. Otherwise, the DNS server name is used. This option implies <b>-S</b>.</dd>
</dl><dl> 
<dt><b>-i</b></dt> 
<dd>This option forces interactive mode, even when standard input is not a terminal.</dd>
</dl><dl> 
<dt><b>-k keyfile</b></dt> 
<dd>This option indicates the file containing the TSIG authentication key. Keyfiles may be in two formats: a single file containing a <b>named.conf</b> &lt;#std-iscman-named.conf&gt;-format <b>key</b> statement, which may be generated automatically by <b>ddns-confgen</b> &lt;#std-iscman-ddns-confgen&gt;; or a pair of files whose names are of the format <b>K{name}.+157.+{random}.key</b> and <b>K{name}.+157.+{random}.private</b>, which can be generated by <b>dnssec-keygen</b> &lt;#std-iscman-dnssec-keygen&gt;. The <b>-k</b> option can also be used to specify a SIG(0) key used to authenticate Dynamic DNS update requests. In this case, the key specified is not an HMAC-MD5 key.</dd>
</dl><dl> 
<dt><b>-K tlskeyfile</b></dt> 
<dd>This option sets the key file for authenticated encryption for the DNS-over-TLS (DoT) transport with the remote server. The private key file is expected to be in PEM format. This option implies <b>-S</b>, and can only be used with <b>-E</b>.</dd>
</dl><dl> 
<dt><b>-l</b></dt> 
<dd>This option sets local-host only mode, which sets the server address to localhost (disabling the <b>server</b> so that the server address cannot be overridden). Connections to the local server use a TSIG key found in <b>/run/session.key</b>, which is automatically generated by <b>named</b> &lt;#std-iscman-named&gt; if any local <b>primary</b> zone has set <b>update-policy</b> to <b>local</b>. The location of this key file can be overridden with the <b>-k</b> option.</dd>
</dl><dl> 
<dt><b>-L level</b></dt> 
<dd>This option sets the logging debug level. If zero, logging is disabled.</dd>
</dl><dl> 
<dt><b>-o</b></dt> 
<dd>This option is deprecated. Previously, it enabled a non-standards-compliant variant of GSS-TSIG that was used by Windows 2000. Since that OS is now long past its end of life, this option is now treated as a synonym for <b>-g</b>.</dd>
</dl><dl> 
<dt><b>-O</b></dt> 
<dd>This option enables Opportunistic TLS. When used, the remote peer's TLS certificate will not be verified. This option should be used for debugging purposes only, and it is not recommended to use it in production. This option can not be used in conjuction with <b>-A</b>, and it implies <b>-S</b>.</dd>
</dl><dl> 
<dt><b>-p port</b></dt> 
<dd>This option sets the port to use for connections to a name server. The default is 53.</dd>
</dl><dl> 
<dt><b>-P</b></dt> 
<dd>This option prints the list of private BIND-specific resource record types whose format is understood by <b>nsupdate</b>. See also the <b>-T</b> option.</dd>
</dl><dl> 
<dt><b>-r udpretries</b></dt> 
<dd>This option sets the number of UDP retries. The default is 3. If zero, only one update request is made.</dd>
</dl><dl> 
<dt><b>-S</b></dt> 
<dd>This option indicates whether to use DNS-over-TLS (DoT) when querying name servers specified by <b>server servername port</b> syntax in the input file, and the primary server discovered through a SOA request. When the <b>-K</b> and <b>-E</b> options are used, then the specified TLS client certificate and private key pair are used for authentication (Mutual TLS). This option implies <b>-v</b>.</dd>
</dl><dl> 
<dt><b>-t timeout</b></dt> 
<dd>This option sets the maximum time an update request can take before it is aborted. The default is 300 seconds. If zero, the timeout is disabled for TCP mode. For UDP mode, the option <b>-u</b> takes precedence over this option, unless the option <b>-u</b> is set to zero, in which case the interval is computed from the <b>-t</b> timeout interval and the number of UDP retries. For UDP mode, the timeout can not be disabled, and will be rounded up to 1 second in case if both <b>-t</b> and <b>-u</b> are set to zero.</dd>
</dl><dl> 
<dt><b>-T</b></dt> 
<dd>This option prints the list of IANA standard resource record types whose format is understood by <b>nsupdate</b>. <b>nsupdate</b> exits after the lists are printed. The <b>-T</b> option can be combined with the <b>-P</b> option. <p>Other types can be entered using <b>TYPEXXXXX</b> where <b>XXXXX</b> is the decimal value of the type with no leading zeros. The rdata, if present, is parsed using the UNKNOWN rdata format, (&lt;backslash&gt; &lt;hash&gt; &lt;space&gt; &lt;length&gt; &lt;space&gt; &lt;hexstring&gt;).</p> </dd>
</dl><dl> 
<dt><b>-u udptimeout</b></dt> 
<dd>This option sets the UDP retry interval. The default is 3 seconds. If zero, the interval is computed from the timeout interval and number of UDP retries.</dd>
</dl><dl> 
<dt><b>-v</b></dt> 
<dd>This option specifies that TCP should be used even for small update requests. By default, <b>nsupdate</b> uses UDP to send update requests to the name server unless they are too large to fit in a UDP request, in which case TCP is used. TCP may be preferable when a batch of update requests is made.</dd>
</dl><dl> 
<dt><b>-V</b></dt> 
<dd>This option prints the version number and exits.</dd>
</dl><dl> 
<dt><b>-y [hmac:]keyname:secret</b></dt> 
<dd>This option sets the literal TSIG authentication key. <b>keyname</b> is the name of the key, and <b>secret</b> is the base64 encoded shared secret. <b>hmac</b> is the name of the key algorithm; valid choices are <b>hmac-md5</b>, <b>hmac-sha1</b>, <b>hmac-sha224</b>, <b>hmac-sha256</b>, <b>hmac-sha384</b>, or <b>hmac-sha512</b>. If <b>hmac</b> is not specified, the default is <b>hmac-md5</b>, or if MD5 was disabled, <b>hmac-sha256</b>. <p>NOTE: Use of the <b>-y</b> option is discouraged because the shared secret is supplied as a command-line argument in clear text. This may be visible in the output from ps1 or in a history file maintained by the user's shell.</p> </dd>
</dl><h2>INPUT FORMAT</h2>
<p><b>nsupdate</b> reads input from <b>filename</b> or standard input. Each command is supplied on exactly one line of input. Some commands are for administrative purposes; others are either update instructions or prerequisite checks on the contents of the zone. These checks set conditions that some name or set of resource records (RRset) either exists or is absent from the zone. These conditions must be met if the entire update request is to succeed. Updates are rejected if the tests for the prerequisite conditions fail.</p>
<p>Every update request consists of zero or more prerequisites and zero or more updates. This allows a suitably authenticated update request to proceed if some specified resource records are either present or missing from the zone. A blank input line (or the <b>send</b> command) causes the accumulated commands to be sent as one Dynamic DNS update request to the name server.</p>
<p>The command formats and their meanings are as follows:</p> <dl> 
<dt><b><b>server servername port</b></b></dt> 
<dd>This command sends all dynamic update requests to the name server <b>servername</b>. When no server statement is provided, <b>nsupdate</b> sends updates to the primary server of the correct zone. The MNAME field of that zone's SOA record identify the primary server for that zone. <b>port</b> is the port number on <b>servername</b> where the dynamic update requests are sent. If no port number is specified, the default DNS port number of 53 is used. <p><b>Note:</b></p> </dd>
</dl> <p>This command has no effect when GSS-TSIG is in use.</p><dl> 
<dt><b><b>local address port</b></b></dt> 
<dd>This command sends all dynamic update requests using the local <b>address</b>. When no local statement is provided, <b>nsupdate</b> sends updates using an address and port chosen by the system. <b>port</b> can also be used to force requests to come from a specific port. If no port number is specified, the system assigns one.</dd> 
<dt><b><b>zone zonename</b></b></dt> 
<dd>This command specifies that all updates are to be made to the zone <b>zonename</b>. If no <b>zone</b> statement is provided, <b>nsupdate</b> attempts to determine the correct zone to update based on the rest of the input.</dd> 
<dt><b><b>class classname</b></b></dt> 
<dd>This command specifies the default class. If no <b>class</b> is specified, the default class is <b>IN</b>.</dd> 
<dt><b><b>ttl seconds</b></b></dt> 
<dd>This command specifies the default time-to-live, in seconds, for records to be added. The value <b>none</b> clears the default TTL.</dd> 
<dt><b><b>key hmac:keyname secret</b></b></dt> 
<dd>This command specifies that all updates are to be TSIG-signed using the <b>keyname</b>-<b>secret</b> pair. If <b>hmac</b> is specified, it sets the signing algorithm in use. The default is <b>hmac-md5</b>; if MD5 was disabled, the default is <b>hmac-sha256</b>. The <b>key</b> command overrides any key specified on the command line via <b>-y</b> or <b>-k</b>.</dd> 
<dt><b><b>gsstsig</b></b></dt> 
<dd>This command uses GSS-TSIG to sign the updates. This is equivalent to specifying <b>-g</b> on the command line.</dd> 
<dt><b><b>oldgsstsig</b></b></dt> 
<dd>This command is deprecated and will be removed in a future release. Previously, it caused <b>nsupdate</b> to use the Windows 2000 version of GSS-TSIG to sign updates. It is now treated as a synonym for <b>gsstsig</b>.</dd> 
<dt><b><b>realm [realm_name]</b></b></dt> 
<dd>When using GSS-TSIG, this command specifies the use of <b>realm_name</b> rather than the default realm in <b>krb5.conf</b>. If no realm is specified, the saved realm is cleared.</dd> 
<dt><b><b>check-names [boolean]</b></b></dt> 
<dd>This command turns on or off check-names processing on records to be added. Check-names has no effect on prerequisites or records to be deleted. By default check-names processing is on. If check-names processing fails, the record is not added to the UPDATE message.</dd> 
<dt><b><b>check-svbc [boolean]</b></b></dt> 
<dd>This command turns on or off check-svcb processing on records to be added. Check-svcb has no effect on prerequisites or records to be deleted. By default check-svcb processing is on. If check-svcb processing fails, the record is not added to the UPDATE message.</dd> 
<dt><b><b>lease time [keytime]</b></b></dt> 
<dd>Set the EDNS Update Lease (UL) option to value to <b>time</b> and optionally also set the key lease time to <b>keytime</b> in seconds. If <b>time</b> is <b>none</b> the lease times are cleared.</dd> 
<dt><b><b>prereq nxdomain domain-name</b></b></dt> 
<dd>This command requires that no resource record of any type exist with the name <b>domain-name</b>.</dd> 
<dt><b><b>prereq yxdomain domain-name</b></b></dt> 
<dd>This command requires that <b>domain-name</b> exist (as at least one resource record, of any type).</dd> 
<dt><b><b>prereq nxrrset domain-name class type</b></b></dt> 
<dd>This command requires that no resource record exist of the specified <b>type</b>, <b>class</b>, and <b>domain-name</b>. If <b>class</b> is omitted, IN (Internet) is assumed.</dd> 
<dt><b><b>prereq yxrrset domain-name class type</b></b></dt> 
<dd>This command requires that a resource record of the specified <b>type</b>, <b>class</b> and <b>domain-name</b> exist. If <b>class</b> is omitted, IN (internet) is assumed.</dd> 
<dt><b><b>prereq yxrrset domain-name class type data</b></b></dt> 
<dd>With this command, the <b>data</b> from each set of prerequisites of this form sharing a common <b>type</b>, <b>class</b>, and <b>domain-name</b> are combined to form a set of RRs. This set of RRs must exactly match the set of RRs existing in the zone at the given <b>type</b>, <b>class</b>, and <b>domain-name</b>. The <b>data</b> are written in the standard text representation of the resource record's RDATA. <p>Note RDATA which is empty (e.g. APL with an zero length rdata) needs to be entered using <b>\# 0</b> form.</p> </dd> 
<dt><b><b>update delete domain-name ttl class type data</b></b></dt> 
<dd>This command deletes any resource records named <b>domain-name</b>. If <b>type</b> and <b>data</b> are provided, only matching resource records are removed. The Internet class is assumed if <b>class</b> is not supplied. The <b>ttl</b> is ignored, and is only allowed for compatibility. <p>Note RDATA which is empty (e.g. APL with an zero length rdata) needs to be entered using <b>\# 0</b> form.</p> </dd> 
<dt><b><b>update add domain-name ttl class type data</b></b></dt> 
<dd>This command adds a new resource record with the specified <b>ttl</b>, <b>class</b>, and <b>data</b>. <p>Note RDATA which is empty (e.g. APL with an zero length rdata) needs to be entered using <b>\# 0</b> form.</p> </dd> 
<dt><b><b>show</b></b></dt> 
<dd>This command displays the current message, containing all of the prerequisites and updates specified since the last send.</dd> 
<dt><b><b>send</b></b></dt> 
<dd>This command sends the current message. This is equivalent to entering a blank line.</dd> 
<dt><b><b>answer</b></b></dt> 
<dd>This command displays the answer.</dd> 
<dt><b><b>debug</b></b></dt> 
<dd>This command turns on debugging.</dd> 
<dt><b><b>version</b></b></dt> 
<dd>This command prints the version number.</dd> 
<dt><b><b>help</b></b></dt> 
<dd>This command prints a list of commands.</dd>
</dl><p>Lines beginning with a semicolon (;) are comments and are ignored.</p> <h2>EXAMPLES</h2>
<p>The examples below show how <b>nsupdate</b> can be used to insert and delete resource records from the <b>example.com</b> zone. Notice that the input in each example contains a trailing blank line, so that a group of commands is sent as one dynamic update request to the primary name server for <b>example.com</b>.</p> 
<pre># nsupdate
&gt; update delete oldhost.example.com A
&gt; update add newhost.example.com 86400 A 172.16.1.1
&gt; send
</pre>
<p>Any A records for <b>oldhost.example.com</b> are deleted, and an A record for <b>newhost.example.com</b> with IP address 172.16.1.1 is added. The newly added record has a TTL of 1 day (86400 seconds).</p> 
<pre># nsupdate
&gt; prereq nxdomain nickname.example.com
&gt; update add nickname.example.com 86400 CNAME somehost.example.com
&gt; send
</pre>
<p>The prerequisite condition tells the name server to verify that there are no resource records of any type for <b>nickname.example.com</b>. If there are, the update request fails. If this name does not exist, a CNAME for it is added. This ensures that when the CNAME is added, it cannot conflict with the long-standing rule in <b>RFC 1034</b> &lt;https://datatracker.ietf.org/doc/html/rfc1034.html&gt; that a name must not exist as any other record type if it exists as a CNAME. (The rule has been updated for DNSSEC in <b>RFC 2535</b> &lt;https://datatracker.ietf.org/doc/html/rfc2535.html&gt; to allow CNAMEs to have RRSIG, DNSKEY, and NSEC records.)</p> <h2>FILES</h2> <dl> 
<dt><b><b>/etc/resolv.conf</b></b></dt> 
<dd>Used to identify the default name server</dd> 
<dt><b><b>/run/session.key</b></b></dt> 
<dd>Sets the default TSIG key for use in local-only mode</dd> 
<dt><b><b>K{name}.+157.+{random}.key</b></b></dt> 
<dd>Base-64 encoding of the HMAC-MD5 key created by <b>dnssec-keygen</b> &lt;#std-iscman-dnssec-keygen&gt;.</dd> 
<dt><b><b>K{name}.+157.+{random}.private</b></b></dt> 
<dd>Base-64 encoding of the HMAC-MD5 key created by <b>dnssec-keygen</b> &lt;#std-iscman-dnssec-keygen&gt;.</dd>
</dl><h2>SEE ALSO</h2>
<p><b>RFC 2136</b> &lt;https://datatracker.ietf.org/doc/html/rfc2136.html&gt;, <b>RFC 3007</b> &lt;https://datatracker.ietf.org/doc/html/rfc3007.html&gt;, <b>RFC 2104</b> &lt;https://datatracker.ietf.org/doc/html/rfc2104.html&gt;, <b>RFC 2845</b> &lt;https://datatracker.ietf.org/doc/html/rfc2845.html&gt;, <b>RFC 1034</b> &lt;https://datatracker.ietf.org/doc/html/rfc1034.html&gt;, <b>RFC 2535</b> &lt;https://datatracker.ietf.org/doc/html/rfc2535.html&gt;, <b>RFC 2931</b> &lt;https://datatracker.ietf.org/doc/html/rfc2931.html&gt;, <b><a href="/docs/linux/man/8-named/">named</a>(8)</b> &lt;#std-iscman-named&gt;, <b><a href="/docs/linux/man/8-dnssec-keygen/">dnssec-keygen</a>(8)</b> &lt;#std-iscman-dnssec-keygen&gt;, <b>tsig-keygen(8)</b> &lt;#std-iscman-tsig-keygen&gt;.</p> <h2>BUGS</h2>
<p>The TSIG key is redundantly stored in two separate files. This is a consequence of <b>nsupdate</b> using the DST library for its cryptographic operations, and may change in future releases.</p> <h2>Author</h2>
<p>Internet Systems Consortium</p> <h2>Copyright</h2>
<p>2026, Internet Systems Consortium</p>
