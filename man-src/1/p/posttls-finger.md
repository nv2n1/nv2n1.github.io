---

title: "posttls-finger(1)"
name: "posttls-finger"
section: "1"
letter: "p"
url: "/docs/linux/man/1-posttls-finger/"
description: "posttls-finger – Probe the TLS properties of an ESMTP or LMTP server."
---

<p>posttls-finger – Probe the TLS properties of an ESMTP or LMTP server.</p> <h2>SYNOPSIS</h2>
<pre><code>posttls-finger [options] [inet:]domain[:port] [match ...]
posttls-finger -S [options] unix:pathname [match ...]</code></pre><h2>DESCRIPTION</h2><p><b><a href="/docs/linux/man/1-posttls-finger/">posttls-finger</a></b>(1) connects to the specified destination and reports TLS-related information about the server. With SMTP, the destination is a domainname; with LMTP it is either a domainname prefixed with <b>inet:</b> or a pathname prefixed with <b>unix:</b>. If Postfix is built without TLS support, the resulting <b><a href="/docs/linux/man/1-posttls-finger/">posttls-finger</a></b>(1) program has very limited functionality, and only the <b>-a</b>, <b>-c</b>, <b>-h</b>, <b>-o</b>, <b>-S</b>, <b>-t</b>, <b>-T</b> and <b>-v</b> options are available.</p>
<p>Note: this is an unsupported test program. No attempt is made to maintain compatibility between successive versions.</p>
<p>For SMTP servers that don't support ESMTP, only the greeting banner and the negative EHLO response are reported. Otherwise, the reported EHLO response details further server capabilities.</p>
<p>If TLS support is enabled when <b><a href="/docs/linux/man/1-posttls-finger/">posttls-finger</a></b>(1) is compiled, and the server supports <b>STARTTLS</b>, a TLS handshake is attempted.</p>
<p>If DNSSEC support is available, the connection TLS security level (<b>-l</b> option) defaults to <b>dane</b>; see TLS_README for details. Otherwise, it defaults to <b>secure</b>. This setting determines the certificate matching policy.</p>
<p>If TLS negotiation succeeds, the TLS protocol and cipher details are reported. The server certificate is then verified in accordance with the policy at the chosen (or default) security level. With public CA-based trust, when the <b>-L</b> option includes <b>certmatch</b>, (true by default) name matching is performed even if the certificate chain is not trusted. This logs the names found in the remote SMTP server certificate and which if any would match, were the certificate chain trusted.</p>
<p>Note: <b><a href="/docs/linux/man/1-posttls-finger/">posttls-finger</a></b>(1) does not perform any table lookups, so the TLS policy table and obsolete per-site tables are not consulted. It does not communicate with the <b><a href="/docs/linux/man/8-tlsmgr/">tlsmgr</a></b>(8) daemon (or any other Postfix daemons); its TLS session cache is held in private memory, and disappears when the process exits.</p>
<p>With the <b>-r </b><i>delay</i> option, if the server assigns a TLS session id, the TLS session is cached. The connection is then closed and re-opened after the specified delay, and <b><a href="/docs/linux/man/1-posttls-finger/">posttls-finger</a></b>(1) then reports whether the cached TLS session was re-used.</p>
<p>When the destination is a load balancer, it may be distributing load between multiple server caches. Typically, each server returns its unique name in its EHLO response. If, upon reconnecting with <b>-r</b>, a new server name is detected, another session is cached for the new server, and the reconnect is repeated up to a maximum number of times (default 5) that can be specified via the <b>-m</b> option.</p>
<p>The choice of SMTP or LMTP (<b>-S</b> option) determines the syntax of the destination argument. With SMTP, one can specify a service on a non-default port as <i>host</i>:<i>service</i>, and disable MX (mail exchanger) DNS lookups with [<i>host</i>] or [<i>host</i>]:<i>port</i>. The [] form is required when you specify an IP address instead of a hostname. An IPv6 address takes the form [<b>ipv6:</b><i>address</i>]. The default port for SMTP is taken from the <b>smtp/tcp</b> entry in /etc/services, defaulting to 25 if the entry is not found.</p>
<p>With LMTP, specify <b>unix:</b><i>pathname</i> to connect to a local server listening on a unix-domain socket bound to the specified pathname; otherwise, specify an optional <b>inet:</b> prefix followed by a <i>domain</i> and an optional port, with the same syntax as for SMTP. The default TCP port for LMTP is 24.</p>
<p>Arguments:</p>
<dl> 
<dt><b>-a</b> <i>family</i> (default: <b>any</b>)</dt> 
<dd>Address family preference: <b>ipv4</b>, <b>ipv6</b> or <b>any</b>. When using <b>any</b>, <b><a href="/docs/linux/man/1-posttls-finger/">posttls-finger</a></b>(1) will randomly select one of the two as the more preferred, and exhaust all MX preferences for the first address family before trying any addresses for the other.</dd> 
<dt><b>-A</b> <i>trust-anchor.pem</i> (default: none)</dt> 
<dd>A list of PEM trust-anchor files that overrides CAfile and CApath trust chain verification. Specify the option multiple times to specify multiple files. See the main.cf documentation for smtp_tls_trust_anchor_file for details.</dd> 
<dt><b>-c</b></dt> 
<dd>Disable SMTP chat logging; only TLS-related information is logged.</dd> 
<dt><b>-C</b></dt> 
<dd>Print the remote SMTP server certificate trust chain in PEM format. The issuer DN, subject DN, certificate and public key fingerprints (see <b>-d </b><i>mdalg</i> option below) are printed above each PEM certificate block. If you specify <b>-F </b><i>CAfile</i> or <b>-P </b><i>CApath</i>, the OpenSSL library may augment the chain with missing issuer certificates. To see the actual chain sent by the remote SMTP server leave <i>CAfile</i> and <i>CApath</i> unset.</dd> 
<dt><b>-d </b><i>mdalg</i> (default: <b>$smtp_tls_fingerprint_digest</b>)</dt> 
<dd>The message digest algorithm to use for reporting remote SMTP server fingerprints and matching against user provided certificate fingerprints (with DANE TLSA records the algorithm is specified in the DNS). In Postfix versions prior to 3.6, the default value was &quot;md5&quot;.</dd> 
<dt><b>-f</b></dt> 
<dd>Look up the associated DANE TLSA RRset even when a hostname is not an alias and its address records lie in an unsigned zone. See smtp_tls_force_insecure_host_tlsa_lookup for details.</dd> 
<dt><b>-F </b><i>CAfile.pem</i> (default: none)</dt> 
<dd>The PEM formatted CAfile for remote SMTP server certificate verification. By default no CAfile is used and no public CAs are trusted.</dd> 
<dt><b>-g </b><i>grade</i> (default: medium)</dt> 
<dd>The minimum TLS cipher grade used by <b><a href="/docs/linux/man/1-posttls-finger/">posttls-finger</a></b>(1). See smtp_tls_mandatory_ciphers for details.</dd> 
<dt><b>-h </b><i>host_lookup</i> (default: <b>dns</b>)</dt> 
<dd>The hostname lookup methods used for the connection. See the documentation of smtp_host_lookup for syntax and semantics.</dd> 
<dt><b>-H </b><i>chainfiles</i> (default: <i>none</i>)</dt> 
<dd>List of files with a sequence PEM-encoded TLS client certificate chains. The list can be built-up incrementally, by specifying the option multiple times, or all at once via a comma or whitespace separated list of filenames. Each chain starts with a private key, which is followed immediately by the corresponding certificate, and optionally by additional issuer certificates. Each new key begins a new chain for the corresponding algorithm. This option is mutually exclusive with the below <b>-k</b> and <b>-K</b> options.</dd> 
<dt><b>-k </b><i>certfile</i> (default: <i>keyfile</i>)</dt> 
<dd>File with PEM-encoded TLS client certificate chain. This defaults to <i>keyfile</i> if one is specified.</dd> 
<dt><b>-K </b><i>keyfile</i> (default: <i>certfile</i>)</dt> 
<dd>File with PEM-encoded TLS client private key. This defaults to <i>certfile</i> if one is specified.</dd> 
<dt><b>-l </b><i>level</i> (default: <b>dane</b> or <b>secure</b>)</dt> 
<dd>The security level for the connection, default <b>dane</b> or <b>secure</b> depending on whether DNSSEC is available. For syntax and semantics, see the documentation of smtp_tls_security_level. When <b>dane</b> or <b>dane-only</b> is supported and selected, if no TLSA records are found, or all the records found are unusable, the <i>secure</i> level will be used instead. The <b>fingerprint</b> security level allows you to test certificate or public-key fingerprint matches before you deploy them in the policy table.</dd> 
 
<dd>Note, since <b><a href="/docs/linux/man/1-posttls-finger/">posttls-finger</a></b>(1) does not actually deliver any email, the <b>none</b>, <b>may</b> and <b>encrypt</b> security levels are not very useful. Since <b>may</b> and <b>encrypt</b> don't require peer certificates, they will often negotiate anonymous TLS ciphersuites, so you won't learn much about the remote SMTP server's certificates at these levels if it also supports anonymous TLS (though you may learn that the server supports anonymous TLS).</dd> 
<dt><b>-L </b><i>logopts</i> (default: <b>routine,certmatch</b>)</dt> 
<dd>Fine-grained TLS logging options. To tune the TLS features logged during the TLS handshake, specify one or more of:</dd>
</dl> <dl> 
<dt><b>0, none</b></dt> 
<dd>These yield no TLS logging; you'll generally want more, but this is handy if you just want the trust chain:</dd>
</dl> <pre>$ posttls-finger -cC -L none destination</pre> <dl> 
<dt><b>1, routine, summary</b></dt> 
<dd>These synonymous values yield a normal one-line summary of the TLS connection.</dd> 
<dt><b>2, debug</b></dt> 
<dd>These synonymous values combine routine, ssl-debug, cache and verbose.</dd> 
<dt><b>3, ssl-expert</b></dt> 
<dd>These synonymous values combine debug with ssl-handshake-packet-dump. For experts only.</dd> 
<dt><b>4, ssl-developer</b></dt> 
<dd>These synonymous values combine ssl-expert with ssl-session-packet-dump. For experts only, and in most cases, use wireshark instead.</dd> 
<dt><b>ssl-debug</b></dt> 
<dd>Turn on OpenSSL logging of the progress of the SSL handshake. This includes detailed output of decoded handshake messages.</dd> 
<dt><b>ssl-handshake-packet-dump</b></dt> 
<dd>Log hexadecimal packet dumps of the SSL handshake; for experts only.</dd> 
<dt><b>ssl-session-packet-dump</b></dt> 
<dd>Log hexadecimal packet dumps of the entire SSL session; only useful to those who can debug SSL protocol problems from hex dumps.</dd> 
<dt><b>untrusted</b></dt> 
<dd>Logs trust chain verification problems. This is turned on automatically at security levels that use peer names signed by Certification Authorities to validate certificates. So while this setting is recognized, you should never need to set it explicitly.</dd> 
<dt><b>peercert</b></dt> 
<dd>This logs a one line summary of the remote SMTP server certificate subject, issuer, and fingerprints.</dd> 
<dt><b>certmatch</b></dt> 
<dd>This logs remote SMTP server certificate matching, showing the CN and each subjectAltName and which name matched. With DANE, logs matching of TLSA record trust-anchor and end-entity certificates.</dd> 
<dt><b>cache</b></dt> 
<dd>This logs session cache operations, showing whether session caching is effective with the remote SMTP server. Automatically used when reconnecting with the <b>-r</b> option; rarely needs to be set explicitly.</dd> 
<dt><b>verbose</b></dt> 
<dd>Enables verbose logging in the Postfix TLS driver; includes all of peercert..cache and more.</dd>
</dl> <dl> 
 
<dd>The default is <b>routine,certmatch</b>. After a reconnect, <b>peercert</b>, <b>certmatch</b> and <b>verbose</b> are automatically disabled while <b>cache</b> and <b>summary</b> are enabled.</dd> 
<dt><b>-m </b><i>count</i> (default: <b>5</b>)</dt> 
<dd>When the <b>-r </b><i>delay</i> option is specified, the <b>-m</b> option determines the maximum number of reconnect attempts to use with a server behind a load balancer, to see whether connection caching is likely to be effective for this destination. Some MTAs don't expose the underlying server identity in their EHLO response; with these servers there will never be more than 1 reconnection attempt.</dd> 
<dt><b>-M </b><i>insecure_mx_policy</i> (default: <b>dane</b>)</dt> 
<dd>The TLS policy for MX hosts with &quot;secure&quot; TLSA records when the nexthop destination security level is <b>dane</b>, but the MX record was found via an &quot;insecure&quot; MX lookup. See the main.cf documentation for smtp_tls_dane_insecure_mx_policy for details.</dd> 
<dt><b>-o </b><i>name=value</i></dt> 
<dd>Specify zero or more times to override the value of the main.cf parameter <i>name</i> with <i>value</i>. Possible use-cases include overriding the values of TLS library parameters, or &quot;myhostname&quot; to configure the SMTP EHLO name sent to the remote server.</dd> 
<dt><b>-p </b><i>protocols</i> (default: &gt;=TLSv1)</dt> 
<dd>TLS protocols that <b><a href="/docs/linux/man/1-posttls-finger/">posttls-finger</a></b>(1) will exclude or include. See smtp_tls_mandatory_protocols for details.</dd> 
<dt><b>-P </b><i>CApath/</i> (default: none)</dt> 
<dd>The OpenSSL CApath/ directory (indexed via c_rehash(1)) for remote SMTP server certificate verification. By default no CApath is used and no public CAs are trusted.</dd> 
<dt><b>-r </b><i>delay</i></dt> 
<dd>With a cacheable TLS session, disconnect and reconnect after <i>delay</i> seconds. Report whether the session is re-used. Retry if a new server is encountered, up to 5 times or as specified with the <b>-m</b> option. By default reconnection is disabled, specify a positive delay to enable this behavior.</dd> 
<dt><b>-R</b></dt> 
<dd>Use SRV lookup instead of MX.</dd> 
<dt><b>-s </b><i>servername</i></dt> 
<dd>The server name to send with the TLS Server Name Indication (SNI) extension. When the server has DANE TLSA records, this parameter is ignored and the TLSA base domain is used instead. Otherwise, SNI is not used by default, but can be enabled by specifying the desired value with this option.</dd> 
<dt><b>-S</b></dt> 
<dd>Disable SMTP; that is, connect to an LMTP server. The default port for LMTP over TCP is 24. Alternative ports can specified by appending &quot;<i>:servicename</i>&quot; or &quot;:<i>portnumber</i>&quot; to the destination argument.</dd> 
<dt><b>-t </b><i>timeout</i> (default: <b>30</b>)</dt> 
<dd>The TCP connection timeout to use. This is also the timeout for reading the remote server's 220 banner.</dd> 
<dt><b>-T </b><i>timeout</i> (default: <b>30</b>)</dt> 
<dd>The SMTP/LMTP command timeout for EHLO/LHLO, STARTTLS and QUIT.</dd> 
<dt><b>-v</b></dt> 
<dd>Enable verbose Postfix logging. Specify more than once to increase the level of verbose logging.</dd> 
<dt><b>-w</b></dt> 
<dd>Enable outgoing TLS wrapper mode, or SUBMISSIONS/SMTPS support. This is typically provided on port 465 by servers that are compatible with the SMTP-in-SSL protocol, rather than the STARTTLS protocol. The destination <i>domain</i>:<i>port</i> must of course provide such a service.</dd> 
<dt><b>-x</b></dt> 
<dd>Prefer RFC7250 non-X.509 raw public key (RPK) server credentials. By default only X.509 certificates are accepted. This is analogous to setting <b>smtp_tls_enable_rpk = yes</b> in the <a href="/docs/linux/man/8-smtp/">smtp</a>(8) client. At the fingerprint security level, when raw public keys are enabled, only public key (and not certificate) fingerprints will be compared against the specified list of <i>match</i> arguments. Certificate fingerprints are fragile when raw public keys are solicited, the server may at some point in time start returning only the public key.</dd> 
<dt><b>-X</b></dt> 
<dd>Enable <b><a href="/docs/linux/man/8-tlsproxy/">tlsproxy</a></b>(8) mode. This is an unsupported mode, for program development only.</dd> 
<dt>[<b>inet:</b>]<i>domain</i>[:<i>port</i>]</dt> 
<dd>Connect via TCP to domain <i>domain</i>, port <i>port</i>. The default port is <b>smtp</b> (or 24 with LMTP). With SMTP an MX lookup is performed to resolve the domain to a host, unless the domain is enclosed in <b>[]</b>. If you want to connect to a specific MX host, for instance <i>mx1.example.com</i>, specify [<i>mx1.example.com</i>] as the destination and <i>example.com</i> as a <b>match</b> argument. When using DNS, the destination domain is assumed fully qualified and no default domain or search suffixes are applied; you must use fully-qualified names or also enable <b>native</b> host lookups (these don't support <b>dane</b> or <b>dane-only</b> as no DNSSEC validation information is available via <b>native</b> lookups).</dd> 
<dt><b>unix:</b><i>pathname</i></dt> 
<dd>Connect to the UNIX-domain socket at <i>pathname</i>. LMTP only.</dd> 
<dt><b>match ...</b></dt> 
<dd>With no match arguments specified, certificate peername matching uses the compiled-in default strategies for each security level. If you specify one or more arguments, these will be used as the list of certificate or public-key digests to match for the <b>fingerprint</b> level, or as the list of DNS names to match in the certificate at the <b>verify</b> and <b>secure</b> levels. If the security level is <b>dane</b>, or <b>dane-only</b> the match names are ignored, and <b>hostname, nexthop</b> strategies are used.</dd>
</dl> <h2>ENVIRONMENT</h2>
<pre></pre>
<dl> 
<dt><b>MAIL_CONFIG</b></dt> 
<dd>Read configuration parameters from a non-default location.</dd> 
<dt><b>MAIL_VERBOSE</b></dt> 
<dd>Same as <b>-v</b> option.</dd>
</dl> <h2>SEE ALSO</h2>
<pre>smtp-source(1), SMTP/LMTP message source
smtp-sink(1), SMTP/LMTP message dump
</pre> <h2>README FILES</h2>
<pre></pre>
<p>Use &quot;<b>postconf readme_directory</b>&quot; or &quot;<b>postconf</b> <b>html_directory</b>&quot; to locate this information.</p>
<pre>TLS_README, Postfix STARTTLS howto</pre> <h2>LICENSE</h2>
<pre></pre>
<p>The Secure Mailer license must be distributed with this software.</p> <h2>AUTHOR(S)</h2>
<pre>Wietse Venema
IBM T.J. Watson Research
P.O. Box 704
Yorktown Heights, NY 10598, USA
Wietse Venema
Google, Inc.
111 8th Avenue
New York, NY 10011, USA
Viktor Dukhovni</pre>
