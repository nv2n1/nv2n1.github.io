---
title: "lmtp(8)"
name: "lmtp"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lmtp/"
description: "smtp, lmtp – Postfix SMTP+LMTP client"
---

<p>smtp, lmtp – Postfix SMTP+LMTP client</p> <h2>SYNOPSIS</h2>
<pre><code>smtp [generic Postfix daemon options] [flags=DORX]
lmtp [generic Postfix daemon options] [flags=DORX]</code></pre><h2>DESCRIPTION</h2><p>The Postfix SMTP+LMTP client implements the SMTP and LMTP mail delivery protocols. It processes message delivery requests from the queue manager. Each request specifies a queue file, a sender address, a domain or host to deliver to, and recipient information. This program expects to be run from the <b><a href="/docs/linux/man/8-master/">master</a></b>(8) process manager. The process name, <b>smtp</b> or <b>lmtp</b>, controls the protocol, and the names of the configuration parameters that will be used.</p>
<p>The SMTP+LMTP client updates the queue file and marks recipients as finished, or it informs the queue manager that delivery should be tried again at a later time. Delivery status reports are sent to the <b><a href="/docs/linux/man/8-bounce/">bounce</a></b>(8), <b><a href="/docs/linux/man/8-defer/">defer</a></b>(8) or <b><a href="/docs/linux/man/8-trace/">trace</a></b>(8) daemon as appropriate.</p>
<p>The server lookup strategy is different for SMTP and LMTP, as described in the sections &quot;SMTP SERVER LOOKUP&quot; and &quot;LMTP SERVER LOOKUP&quot;.</p>
<p>After a successful mail transaction, a connection may be saved to the <b><a href="/docs/linux/man/8-scache/">scache</a></b>(8) connection cache server, so that it may be used by any SMTP+LMTP client for a subsequent transaction.</p>
<p>By default, connection caching is enabled temporarily for destinations that have a high volume of mail in the active queue. Connection caching can be enabled permanently for specific destinations.</p> <h2>SMTP SERVER LOOKUP</h2>
<pre></pre>
<p>The Postfix SMTP client supports multiple destinations separated by comma or whitespace (Postfix 3.5 and later). Each destination is tried in the specified order.</p>
<p>SMTP destinations have the following form:</p>
<dl> 
<dt><i>domainname</i></dt> 
 
<dt><i>domainname</i>:<i>service</i></dt> 
<dd>Look up the mail exchangers for the specified domain, and connect to the specified service (default: <b>smtp</b>). Optionally, mail exchangers may be looked up with SRV queries instead of MX; this requires that <i>service</i> is given in symbolic form.</dd> 
<dt>[<i>hostname</i>]</dt> 
 
<dt>[<i>hostname</i>]:<i>service</i></dt> 
<dd>Look up the address(es) for the specified host, and connect to the specified service (default: <b>smtp</b>).</dd> 
<dt>[<i>address</i>]</dt> 
 
<dt>[<i>address</i>]:<i>service</i></dt> 
<dd>Connect to the host at the specified address, and connect to the specified service (default: <b>smtp</b>). An IPv6 address must be formatted as [<b>ipv6</b>:<i>address</i>].</dd>
</dl> <h2>LMTP SERVER LOOKUP</h2>
<pre></pre>
<p>The Postfix LMTP client supports multiple destinations separated by comma or whitespace (Postfix 3.5 and later). Each destination is tried in the specified order.</p>
<p>LMTP destinations have the following form:</p>
<dl> 
<dt><b>unix</b>:<i>pathname</i></dt> 
<dd>Connect to the local UNIX-domain server that is bound to the specified <i>pathname</i>. If the process runs chrooted, an absolute pathname is interpreted relative to the Postfix queue directory.</dd> 
<dt><b>inet</b>:<i>domainname</i></dt> 
 
<dt><b>inet</b>:<i>domainname</i>:<i>service</i></dt> 
<dd>Look up the LMTP servers for the specified domain and service (default: <b>lmtp</b>). This form is supported when SRV lookups are enabled, and requires that <i>service</i> is in symbolic form.</dd> 
<dt><b>inet</b>:<i>hostname</i></dt> 
 
<dt><b>inet</b>:<i>hostname</i>:<i>service</i></dt> 
<dd>Look up the address(es) for the specified host, and connect to the specified service (default: <b>lmtp</b>). When SRV lookups are enabled, use the form <b>[</b><i>hostname</i><b>]</b> to force address lookups.</dd> 
<dt><b>inet</b>:[<i>address</i>]</dt> 
 
<dt><b>inet</b>:[<i>address</i>]:<i>service</i></dt> 
<dd>Connect to the specified local or remote host and service (default: <b>lmtp</b>). An IPv6 address must be formatted as [<b>ipv6</b>:<i>address</i>].</dd>
</dl> <h2>SINGLE-RECIPIENT DELIVERY</h2>
<pre></pre>
<p>By default, the Postfix SMTP+LMTP client delivers mail to multiple recipients per delivery request. This is undesirable when prepending a <b>Delivered-to:</b> or <b>X-Original-To:</b> message header. To prevent Postfix from sending multiple recipients per delivery request, specify</p>

<pre>    <i>transport</i><b>_destination_recipient_limit = 1</b></pre>
<p>in the Postfix <b>main.cf</b> file, where <i>transport</i> is the name in the first column of the Postfix <b>master.cf</b> entry for this mail delivery service.</p> <h2>COMMAND ATTRIBUTE SYNTAX</h2>
<pre></pre>
<dl> 
<dt><b>flags=DORX</b> (optional)</dt> 
<dd>Optional message processing flags.</dd>
</dl> <dl> 
<dt><b>D</b></dt> 
<dd>Prepend a &quot;<b>Delivered-To: </b><i>recipient</i>&quot; message header with the envelope recipient address. Note: for this to work, the <i>transport</i><b>_destination_recipient_limit</b> must be 1 (see SINGLE-RECIPIENT DELIVERY above for details). <p>The <b>D</b> flag also enforces loop detection: if a message already contains a <b>Delivered-To:</b> header with the same recipient address, then the message is returned as undeliverable. The address comparison is case insensitive.</p> <p>This feature is available as of Postfix 3.5.</p> </dd> 
<dt><b>O</b></dt> 
<dd>Prepend an &quot;<b>X-Original-To: </b><i>recipient</i>&quot; message header with the recipient address as given to Postfix. Note: for this to work, the <i>transport</i><b>_destination_recipient_limit</b> must be 1 (see SINGLE-RECIPIENT DELIVERY above for details). <p>This feature is available as of Postfix 3.5.</p> </dd> 
<dt><b>R</b></dt> 
<dd>Prepend a &quot;<b>Return-Path: &lt;</b><i>sender</i><b>&gt;</b>&quot; message header with the envelope sender address. <p>This feature is available as of Postfix 3.5.</p> </dd> 
<dt><b>X</b></dt> 
<dd>Indicates that the delivery is final. This flag affects the status reported in &quot;success&quot; DSN (delivery status notification) messages, and changes it from &quot;relayed&quot; into &quot;delivered&quot;. <p>This feature is available as of Postfix 3.5.</p> </dd>
</dl> <h2>SECURITY</h2>
<pre></pre>
<p>The SMTP+LMTP client is moderately security-sensitive. It talks to SMTP or LMTP servers and to DNS servers on the network. The SMTP+LMTP client can be run chrooted at fixed low privilege.</p> <h2>STANDARDS</h2>
<pre>RFC 821 (SMTP protocol)
RFC 822 (ARPA Internet Text Messages)
RFC 1651 (SMTP service extensions)
RFC 1652 (8bit-MIME transport)
RFC 1870 (Message Size Declaration)
RFC 2033 (LMTP protocol)
RFC 2034 (SMTP Enhanced Error Codes)
RFC 2045 (MIME: Format of Internet Message Bodies)
RFC 2046 (MIME: Media Types)
RFC 2554 (AUTH command)
RFC 2821 (SMTP protocol)
RFC 2782 (SRV resource records)
RFC 2920 (SMTP Pipelining)
RFC 3207 (STARTTLS command)
RFC 3461 (SMTP DSN Extension)
RFC 3463 (Enhanced Status Codes)
RFC 4954 (AUTH command)
RFC 5321 (SMTP protocol)
RFC 6531 (Internationalized SMTP)
RFC 6533 (Internationalized Delivery Status Notifications)
RFC 7672 (SMTP security via opportunistic DANE TLS)
RFC 8689 (SMTP REQUIRETLS extension, TLS-Required header)</pre> <h2>DIAGNOSTICS</h2><p>Problems and transactions are logged to <b>syslogd</b>(8) or <b>postlogd</b>(8). Corrupted message files are marked so that the queue manager can move them to the <b>corrupt</b> queue for further inspection.</p>
<p>Depending on the setting of the <b>notify_classes</b> parameter, the postmaster is notified of bounces, protocol problems, and of other trouble.</p> <h2>BUGS</h2><p>SMTP and LMTP connection reuse for TLS (without closing the SMTP or LMTP connection) is not supported before Postfix 3.4.</p>
<p>SMTP and LMTP connection reuse assumes that SASL credentials are valid for all destinations that map onto the same IP address and TCP port.</p> <h2>CONFIGURATION PARAMETERS</h2>
<pre></pre>
<p>Postfix versions 2.3 and later implement the SMTP and LMTP client with the same program, and choose the protocol and configuration parameters based on the process name, <b>smtp</b> or <b>lmtp</b>.</p>
<p>Most smtp_<i>xxx</i> configuration parameters have an lmtp_<i>xxx</i> &quot;mirror&quot; parameter for the equivalent LMTP feature. This document describes only those LMTP-related parameters that aren't simply &quot;mirror&quot; parameters.</p>
<p>Changes to <b>main.cf</b> are picked up automatically, as <b><a href="/docs/linux/man/8-smtp/">smtp</a></b>(8) processes run for only a limited amount of time. Use the command &quot;<b>postfix reload</b>&quot; to speed up a change.</p>
<p>The text below provides only a parameter summary. See <b><a href="/docs/linux/man/5-postconf/">postconf</a></b>(5) for more details including examples.</p> <h2>COMPATIBILITY CONTROLS</h2>
<pre></pre>
<dl> 
<dt><b>ignore_mx_lookup_error (no)</b></dt> 
<dd>Ignore DNS MX lookups that produce no response.</dd> 
<dt><b>smtp_always_send_ehlo (yes)</b></dt> 
<dd>Always send EHLO at the start of an SMTP session.</dd> 
<dt><b>smtp_never_send_ehlo (no)</b></dt> 
<dd>Never send EHLO at the start of an SMTP session.</dd> 
<dt><b>smtp_defer_if_no_mx_address_found (no)</b></dt> 
<dd>Defer mail delivery when no MX record resolves to an IP address.</dd> 
<dt><b>smtp_line_length_limit (998)</b></dt> 
<dd>The maximal length of message header and body lines that Postfix will send via SMTP.</dd> 
<dt><b>smtp_pix_workaround_delay_time (10s)</b></dt> 
<dd>How long the Postfix SMTP client pauses before sending &quot;.&lt;CR&gt;&lt;LF&gt;&quot; in order to work around the PIX firewall &quot;&lt;CR&gt;&lt;LF&gt;.&lt;CR&gt;&lt;LF&gt;&quot; bug.</dd> 
<dt><b>smtp_pix_workaround_threshold_time (500s)</b></dt> 
<dd>How long a message must be queued before the Postfix SMTP client turns on the PIX firewall &quot;&lt;CR&gt;&lt;LF&gt;.&lt;CR&gt;&lt;LF&gt;&quot; bug workaround for delivery through firewalls with &quot;smtp fixup&quot; mode turned on.</dd> 
<dt><b>smtp_pix_workarounds (disable_esmtp, delay_dotcrlf)</b></dt> 
<dd>A list that specifies zero or more workarounds for CISCO PIX firewall bugs.</dd> 
<dt><b>smtp_pix_workaround_maps (empty)</b></dt> 
<dd>Lookup tables, indexed by the remote SMTP server address, with per-destination workarounds for CISCO PIX firewall bugs.</dd> 
<dt><b>smtp_quote_rfc821_envelope (yes)</b></dt> 
<dd>Quote addresses in Postfix SMTP client MAIL FROM and RCPT TO commands as required by RFC 5321.</dd> 
<dt><b>smtp_reply_filter (empty)</b></dt> 
<dd>A mechanism to transform replies from remote SMTP servers one line at a time.</dd> 
<dt><b>smtp_skip_5xx_greeting (yes)</b></dt> 
<dd>Skip remote SMTP servers that greet with a 5XX status code.</dd> 
<dt><b>smtp_skip_quit_response (yes)</b></dt> 
<dd>Do not wait for the response to the SMTP QUIT command.</dd>
</dl>
<p>Available in Postfix version 2.0 and earlier:</p>
<dl> 
<dt><b>smtp_skip_4xx_greeting (yes)</b></dt> 
<dd>Skip SMTP servers that greet with a 4XX status code (go away, try again later).</dd>
</dl>
<p>Available in Postfix version 2.2 and later:</p>
<dl> 
<dt><b>smtp_discard_ehlo_keyword_address_maps (empty)</b></dt> 
<dd>Lookup tables, indexed by the remote SMTP server address, with case insensitive lists of EHLO keywords (pipelining, starttls, auth, etc.) that the Postfix SMTP client will ignore in the EHLO response from a remote SMTP server.</dd> 
<dt><b>smtp_discard_ehlo_keywords (empty)</b></dt> 
<dd>A case insensitive list of EHLO keywords (pipelining, starttls, auth, etc.) that the Postfix SMTP client will ignore in the EHLO response from a remote SMTP server.</dd> 
<dt><b>smtp_generic_maps (empty)</b></dt> 
<dd>Optional lookup tables that perform address rewriting in the Postfix SMTP client, typically to transform a locally valid address into a globally valid address when sending mail across the Internet.</dd>
</dl>
<p>Available in Postfix version 2.2.9 and later:</p>
<dl> 
<dt><b>smtp_cname_overrides_servername (version dependent)</b></dt> 
<dd>When the remote SMTP servername is a DNS CNAME, replace the servername with the result from CNAME expansion for the purpose of logging, SASL password lookup, TLS policy decisions, or TLS certificate verification.</dd>
</dl>
<p>Available in Postfix version 2.3 and later:</p>
<dl> 
<dt><b>lmtp_discard_lhlo_keyword_address_maps (empty)</b></dt> 
<dd>Lookup tables, indexed by the remote LMTP server address, with case insensitive lists of LHLO keywords (pipelining, starttls, auth, etc.) that the Postfix LMTP client will ignore in the LHLO response from a remote LMTP server.</dd> 
<dt><b>lmtp_discard_lhlo_keywords (empty)</b></dt> 
<dd>A case insensitive list of LHLO keywords (pipelining, starttls, auth, etc.) that the Postfix LMTP client will ignore in the LHLO response from a remote LMTP server.</dd>
</dl>
<p>Available in Postfix version 2.4.4 and later:</p>
<dl> 
<dt><b>send_cyrus_sasl_authzid (no)</b></dt> 
<dd>When authenticating to a remote SMTP or LMTP server with the default setting &quot;no&quot;, send no SASL authoriZation ID (authzid); send only the SASL authentiCation ID (authcid) plus the authcid's password.</dd>
</dl>
<p>Available in Postfix version 2.5 and later:</p>
<dl> 
<dt><b>smtp_header_checks (empty)</b></dt> 
<dd>Restricted <b><a href="/docs/linux/man/5-header_checks/">header_checks</a></b>(5) tables for the Postfix SMTP client.</dd> 
<dt><b>smtp_mime_header_checks (empty)</b></dt> 
<dd>Restricted <b>mime_header_checks</b>(5) tables for the Postfix SMTP client.</dd> 
<dt><b>smtp_nested_header_checks (empty)</b></dt> 
<dd>Restricted <b>nested_header_checks</b>(5) tables for the Postfix SMTP client.</dd> 
<dt><b>smtp_body_checks (empty)</b></dt> 
<dd>Restricted <b><a href="/docs/linux/man/5-body_checks/">body_checks</a></b>(5) tables for the Postfix SMTP client.</dd>
</dl>
<p>Available in Postfix version 2.6 and later:</p>
<dl> 
<dt><b>tcp_windowsize (0)</b></dt> 
<dd>An optional workaround for routers that break TCP window scaling.</dd>
</dl>
<p>Available in Postfix version 2.8 and later:</p>
<dl> 
<dt><b>smtp_dns_resolver_options (empty)</b></dt> 
<dd>DNS Resolver options for the Postfix SMTP client.</dd>
</dl>
<p>Available in Postfix version 2.9 - 3.6:</p>
<dl> 
<dt><b>smtp_per_record_deadline (no)</b></dt> 
<dd>Change the behavior of the smtp_*_timeout time limits, from a time limit per read or write system call, to a time limit to send or receive a complete record (an SMTP command line, SMTP response line, SMTP message content line, or TLS protocol message).</dd>
</dl>
<p>Available in Postfix version 2.9 and later:</p>
<dl> 
<dt><b>smtp_send_dummy_mail_auth (no)</b></dt> 
<dd>Whether or not to append the &quot;AUTH=&lt;&gt;&quot; option to the MAIL FROM command in SASL-authenticated SMTP sessions.</dd>
</dl>
<p>Available in Postfix version 2.11 and later:</p>
<dl> 
<dt><b>smtp_dns_support_level (empty)</b></dt> 
<dd>Level of DNS support in the Postfix SMTP client.</dd>
</dl>
<p>Available in Postfix version 3.0 and later:</p>
<dl> 
<dt><b>smtp_delivery_status_filter ($default_delivery_status_filter)</b></dt> 
<dd>Optional filter for the <b><a href="/docs/linux/man/8-smtp/">smtp</a></b>(8) delivery agent to change the delivery status code or explanatory text of successful or unsuccessful deliveries.</dd> 
<dt><b>smtp_dns_reply_filter (empty)</b></dt> 
<dd>Optional filter for Postfix SMTP client DNS lookup results.</dd>
</dl>
<p>Available in Postfix version 3.3 and later:</p>
<dl> 
<dt><b>smtp_balance_inet_protocols (yes)</b></dt> 
<dd>When a remote destination resolves to a combination of IPv4 and IPv6 addresses, ensure that the Postfix SMTP client can try both address types before it runs into the smtp_mx_address_limit.</dd>
</dl>
<p>Available in Postfix 3.5 and later:</p>
<dl> 
<dt><b>info_log_address_format (external)</b></dt> 
<dd>The email address form that will be used in non-debug logging (info, warning, etc.).</dd>
</dl>
<p>Available in Postfix 3.6 and later:</p>
<dl> 
<dt><b>dnssec_probe (ns:.)</b></dt> 
<dd>The DNS query type (default: &quot;ns&quot;) and DNS query name (default: &quot;.&quot;) that Postfix may use to determine whether DNSSEC validation is available.</dd> 
<dt><b>known_tcp_ports (lmtp=24, smtp=25, smtps=submissions=465, submission=587)</b></dt> 
<dd>Optional setting that avoids lookups in the <b><a href="/docs/linux/man/5-services/">services</a></b>(5) database.</dd>
</dl>
<p>Available in Postfix version 3.7 and later:</p>
<dl> 
<dt><b>smtp_per_request_deadline (no)</b></dt> 
<dd>Change the behavior of the smtp_*_timeout time limits, from a time limit per plaintext or TLS read or write call, to a combined time limit for sending a complete SMTP request and for receiving a complete SMTP response.</dd> 
<dt><b>smtp_min_data_rate (500)</b></dt> 
<dd>The minimum plaintext data transfer rate in bytes/second for DATA requests, when deadlines are enabled with smtp_per_request_deadline.</dd> 
<dt><b>header_from_format (standard)</b></dt> 
<dd>The format of the Postfix-generated <b>From:</b> header.</dd>
</dl>
<p>Available in Postfix version 3.8 and later:</p>
<dl> 
<dt><b>use_srv_lookup (empty)</b></dt> 
<dd>Enables discovery for the specified service(s) using DNS SRV records.</dd> 
<dt><b>ignore_srv_lookup_error (no)</b></dt> 
<dd>When SRV record lookup fails, fall back to MX or IP address lookup as if SRV record lookup was not enabled.</dd> 
<dt><b>allow_srv_lookup_fallback (no)</b></dt> 
<dd>When SRV record lookup fails or no SRV record exists, fall back to MX or IP address lookup as if SRV record lookup was not enabled.</dd>
</dl> <h2>MIME PROCESSING CONTROLS</h2>
<pre></pre>
<p>Available in Postfix version 2.0 and later:</p>
<dl> 
<dt><b>disable_mime_output_conversion (no)</b></dt> 
<dd>Disable the conversion of 8BITMIME format to 7BIT format.</dd> 
<dt><b>mime_boundary_length_limit (2048)</b></dt> 
<dd>The maximal length of MIME multipart boundary strings.</dd> 
<dt><b>mime_nesting_limit (100)</b></dt> 
<dd>The maximal recursion level that the MIME processor will handle.</dd>
</dl> <h2>EXTERNAL CONTENT INSPECTION CONTROLS</h2>
<pre></pre>
<p>Available in Postfix version 2.1 and later:</p>
<dl> 
<dt><b>smtp_send_xforward_command (no)</b></dt> 
<dd>Send the non-standard XFORWARD command when the Postfix SMTP server EHLO response announces XFORWARD support.</dd>
</dl> <h2>SASL AUTHENTICATION CONTROLS</h2>
<pre></pre>
<dl> 
<dt><b>smtp_sasl_auth_enable (no)</b></dt> 
<dd>Enable SASL authentication in the Postfix SMTP client.</dd> 
<dt><b>smtp_sasl_password_maps (empty)</b></dt> 
<dd>Optional Postfix SMTP client lookup tables with one username:password entry per sender, remote hostname or next-hop domain.</dd> 
<dt><b>smtp_sasl_security_options (noplaintext, noanonymous)</b></dt> 
<dd>Postfix SMTP client SASL security options; as of Postfix 2.3 the list of available features depends on the SASL client implementation that is selected with <b>smtp_sasl_type</b>.</dd>
</dl>
<p>Available in Postfix version 2.2 and later:</p>
<dl> 
<dt><b>smtp_sasl_mechanism_filter (empty)</b></dt> 
<dd>If non-empty, a Postfix SMTP client filter for the remote SMTP server's list of offered SASL mechanisms.</dd>
</dl>
<p>Available in Postfix version 2.3 and later:</p>
<dl> 
<dt><b>smtp_sender_dependent_authentication (no)</b></dt> 
<dd>Enable sender-dependent authentication in the Postfix SMTP client; this is available only with SASL authentication, and disables SMTP connection caching to ensure that mail from different senders will use the appropriate credentials.</dd> 
<dt><b>smtp_sasl_path (empty)</b></dt> 
<dd>Implementation-specific information that the Postfix SMTP client passes through to the SASL plug-in implementation that is selected with <b>smtp_sasl_type</b>.</dd> 
<dt><b>smtp_sasl_type (cyrus)</b></dt> 
<dd>The SASL plug-in type that the Postfix SMTP client should use for authentication.</dd>
</dl>
<p>Available in Postfix version 2.5 and later:</p>
<dl> 
<dt><b>smtp_sasl_auth_cache_name (empty)</b></dt> 
<dd>An optional table to prevent repeated SASL authentication failures with the same remote SMTP server hostname, username and password.</dd> 
<dt><b>smtp_sasl_auth_cache_time (90d)</b></dt> 
<dd>The maximal age of an smtp_sasl_auth_cache_name entry before it is removed.</dd> 
<dt><b>smtp_sasl_auth_soft_bounce (yes)</b></dt> 
<dd>When a remote SMTP server rejects a SASL authentication request with a 535 reply code, defer mail delivery instead of returning mail as undeliverable.</dd>
</dl>
<p>Available in Postfix version 2.9 and later:</p>
<dl> 
<dt><b>smtp_send_dummy_mail_auth (no)</b></dt> 
<dd>Whether or not to append the &quot;AUTH=&lt;&gt;&quot; option to the MAIL FROM command in SASL-authenticated SMTP sessions.</dd>
</dl>
<p>Available in Postfix version 3.9 and later:</p>
<dl> 
<dt><b>smtp_sasl_password_result_delimiter (:)</b></dt> 
<dd>The delimiter between username and password in sasl_passwd_maps lookup results.</dd>
</dl> <h2>TLS SUPPORT CONTROLS</h2>
<pre></pre>
<p>Detailed information about STARTTLS configuration may be found in the TLS_README document.</p>
<dl> 
<dt><b>smtp_tls_security_level (Postfix &gt;= 3.11: may; Postfix &lt; 3.11: empty)</b></dt> 
<dd>The default SMTP TLS security level for the Postfix SMTP client.</dd> 
<dt><b>smtp_sasl_tls_security_options ($smtp_sasl_security_options)</b></dt> 
<dd>The SASL authentication security options that the Postfix SMTP client uses for TLS encrypted SMTP sessions.</dd> 
<dt><b>smtp_starttls_timeout (300s)</b></dt> 
<dd>Time limit for Postfix SMTP client write and read operations during TLS startup and shutdown handshake procedures.</dd> 
<dt><b>smtp_tls_CAfile (empty)</b></dt> 
<dd>A file containing CA certificates of root CAs trusted to sign either remote SMTP server certificates or intermediate CA certificates.</dd> 
<dt><b>smtp_tls_CApath (empty)</b></dt> 
<dd>Directory with PEM format Certification Authority certificates that the Postfix SMTP client uses to verify a remote SMTP server certificate.</dd> 
<dt><b>smtp_tls_cert_file (empty)</b></dt> 
<dd>File with the Postfix SMTP client RSA certificate in PEM format.</dd> 
<dt><b>smtp_tls_mandatory_ciphers (medium)</b></dt> 
<dd>The minimum TLS cipher grade that the Postfix SMTP client will use with mandatory TLS encryption.</dd> 
<dt><b>smtp_tls_exclude_ciphers (empty)</b></dt> 
<dd>List of ciphers or cipher types to exclude from the Postfix SMTP client cipher list at all TLS security levels.</dd> 
<dt><b>smtp_tls_mandatory_exclude_ciphers (empty)</b></dt> 
<dd>Additional list of ciphers or cipher types to exclude from the Postfix SMTP client cipher list at mandatory TLS security levels.</dd> 
<dt><b>smtp_tls_dcert_file (empty)</b></dt> 
<dd>File with the Postfix SMTP client DSA certificate in PEM format.</dd> 
<dt><b>smtp_tls_dkey_file ($smtp_tls_dcert_file)</b></dt> 
<dd>File with the Postfix SMTP client DSA private key in PEM format.</dd> 
<dt><b>smtp_tls_key_file ($smtp_tls_cert_file)</b></dt> 
<dd>File with the Postfix SMTP client RSA private key in PEM format.</dd> 
<dt><b>smtp_tls_loglevel (0)</b></dt> 
<dd>Enable additional Postfix SMTP client logging of TLS activity.</dd> 
<dt><b>smtp_tls_note_starttls_offer (no)</b></dt> 
<dd>Log the hostname of a remote SMTP server that offers STARTTLS, when TLS is not already enabled for that server.</dd> 
<dt><b>smtp_tls_policy_maps (empty)</b></dt> 
<dd>Optional lookup tables with the Postfix SMTP client TLS security policy by next-hop destination; when a non-empty value is specified, this overrides the obsolete smtp_tls_per_site parameter.</dd> 
<dt><b>smtp_tls_mandatory_protocols (see 'postconf -d' output)</b></dt> 
<dd>TLS protocols that the Postfix SMTP client will use with mandatory TLS encryption.</dd> 
<dt><b>smtp_tls_scert_verifydepth (9)</b></dt> 
<dd>The verification depth for remote SMTP server certificates.</dd> 
<dt><b>smtp_tls_secure_cert_match (nexthop, dot-nexthop)</b></dt> 
<dd>How the Postfix SMTP client verifies the server certificate peername for the &quot;secure&quot; TLS security level.</dd> 
<dt><b>smtp_tls_session_cache_database (empty)</b></dt> 
<dd>Name of the file containing the optional Postfix SMTP client TLS session cache.</dd> 
<dt><b>smtp_tls_session_cache_timeout (3600s)</b></dt> 
<dd>The expiration time of Postfix SMTP client TLS session cache information.</dd> 
<dt><b>smtp_tls_verify_cert_match (hostname)</b></dt> 
<dd>How the Postfix SMTP client verifies the server certificate peername for the &quot;verify&quot; TLS security level.</dd> 
<dt><b>tls_daemon_random_bytes (32)</b></dt> 
<dd>The number of pseudo-random bytes that an <b><a href="/docs/linux/man/8-smtp/">smtp</a></b>(8) or <b><a href="/docs/linux/man/8-smtpd/">smtpd</a></b>(8) process requests from the <b><a href="/docs/linux/man/8-tlsmgr/">tlsmgr</a></b>(8) server in order to seed its internal pseudo random number generator (PRNG).</dd> 
<dt><b>tls_high_cipherlist (see 'postconf -d' output)</b></dt> 
<dd>The OpenSSL cipherlist for &quot;high&quot; grade ciphers.</dd> 
<dt><b>tls_medium_cipherlist (see 'postconf -d' output)</b></dt> 
<dd>The OpenSSL cipherlist for &quot;medium&quot; or higher grade ciphers.</dd> 
<dt><b>tls_null_cipherlist (eNULL:!aNULL)</b></dt> 
<dd>The OpenSSL cipherlist for &quot;NULL&quot; grade ciphers that provide authentication without encryption.</dd>
</dl>
<p>Available in in Postfix version 2.3..3.7:</p>
<dl> 
<dt><b>tls_low_cipherlist (see 'postconf -d' output)</b></dt> 
<dd>The OpenSSL cipherlist for &quot;low&quot; or higher grade ciphers.</dd> 
<dt><b>tls_export_cipherlist (see 'postconf -d' output)</b></dt> 
<dd>The OpenSSL cipherlist for &quot;export&quot; or higher grade ciphers.</dd>
</dl>
<p>Available in Postfix version 2.4 and later:</p>
<dl> 
<dt><b>smtp_sasl_tls_verified_security_options ($smtp_sasl_tls_security_options)</b></dt> 
<dd>The SASL authentication security options that the Postfix SMTP client uses for TLS encrypted SMTP sessions with a verified server certificate.</dd>
</dl>
<p>Available in Postfix version 2.5 and later:</p>
<dl> 
<dt><b>smtp_tls_fingerprint_cert_match (empty)</b></dt> 
<dd>List of acceptable remote SMTP server certificate fingerprints for the &quot;fingerprint&quot; TLS security level (<b>smtp_tls_security_level</b> = fingerprint).</dd> 
<dt><b>smtp_tls_fingerprint_digest (see 'postconf -d' output)</b></dt> 
<dd>The message digest algorithm used to construct remote SMTP server certificate fingerprints.</dd>
</dl>
<p>Available in Postfix version 2.6 and later:</p>
<dl> 
<dt><b>smtp_tls_protocols (see 'postconf -d' output)</b></dt> 
<dd>TLS protocols that the Postfix SMTP client will use with opportunistic TLS encryption.</dd> 
<dt><b>smtp_tls_ciphers (medium)</b></dt> 
<dd>The minimum TLS cipher grade that the Postfix SMTP client will use with opportunistic TLS encryption.</dd> 
<dt><b>smtp_tls_eccert_file (empty)</b></dt> 
<dd>File with the Postfix SMTP client ECDSA certificate in PEM format.</dd> 
<dt><b>smtp_tls_eckey_file ($smtp_tls_eccert_file)</b></dt> 
<dd>File with the Postfix SMTP client ECDSA private key in PEM format.</dd>
</dl>
<p>Available in Postfix version 2.7 and later:</p>
<dl> 
<dt><b>smtp_tls_block_early_mail_reply (no)</b></dt> 
<dd>Try to detect a mail hijacking attack based on a TLS protocol vulnerability (CVE-2009-3555), where an attacker prepends malicious HELO, MAIL, RCPT, DATA commands to a Postfix SMTP client TLS session.</dd>
</dl>
<p>Available in Postfix version 2.8 and later:</p>
<dl> 
<dt><b>tls_disable_workarounds (see 'postconf -d' output)</b></dt> 
<dd>List or bit-mask of OpenSSL bug work-arounds to disable.</dd>
</dl>
<p>Available in Postfix version 2.11-3.1:</p>
<dl> 
<dt><b>tls_dane_digest_agility (on)</b></dt> 
<dd>Configure RFC7671 DANE TLSA digest algorithm agility.</dd> 
<dt><b>tls_dane_trust_anchor_digest_enable (yes)</b></dt> 
<dd>Enable support for RFC 6698 (DANE TLSA) DNS records that contain digests of trust-anchors with certificate usage &quot;2&quot;.</dd>
</dl>
<p>Available in Postfix version 2.11 and later:</p>
<dl> 
<dt><b>smtp_tls_trust_anchor_file (empty)</b></dt> 
<dd>Zero or more PEM-format files with trust-anchor certificates and/or public keys.</dd> 
<dt><b>smtp_tls_force_insecure_host_tlsa_lookup (no)</b></dt> 
<dd>Lookup the associated DANE TLSA RRset even when a hostname is not an alias and its address records lie in an unsigned zone.</dd> 
<dt><b>tlsmgr_service_name (tlsmgr)</b></dt> 
<dd>The name of the <b><a href="/docs/linux/man/8-tlsmgr/">tlsmgr</a></b>(8) service entry in master.cf.</dd>
</dl>
<p>Available in Postfix version 3.0 and later:</p>
<dl> 
<dt><b>smtp_tls_wrappermode (no)</b></dt> 
<dd>Request that the Postfix SMTP client connects using the SUBMISSIONS (formerly called SMTPS) protocol instead of using the STARTTLS command.</dd>
</dl>
<p>Available in Postfix version 3.1 and later:</p>
<dl> 
<dt><b>smtp_tls_dane_insecure_mx_policy (dane)</b></dt> 
<dd>The TLS policy for MX hosts with &quot;secure&quot; TLSA records when the nexthop destination security level is <b>dane</b>, but the MX record was found via an &quot;insecure&quot; MX lookup.</dd>
</dl>
<p>Available in Postfix version 3.2 and later:</p>
<dl> 
<dt><b>tls_eecdh_auto_curves (see 'postconf -d' output)</b></dt> 
<dd>The prioritized list of elliptic curves, that should be enabled in the Postfix SMTP client and server.</dd>
</dl>
<p>Available in Postfix version 3.4 and later:</p>
<dl> 
<dt><b>smtp_tls_connection_reuse (no)</b></dt> 
<dd>Try to make multiple deliveries per TLS-encrypted connection.</dd> 
<dt><b>smtp_tls_chain_files (empty)</b></dt> 
<dd>List of one or more PEM files, each holding one or more private keys directly followed by a corresponding certificate chain.</dd> 
<dt><b>smtp_tls_servername (empty)</b></dt> 
<dd>Optional name to send to the remote SMTP server in the TLS Server Name Indication (SNI) extension.</dd>
</dl>
<p>Available in Postfix 3.5, 3.4.6, 3.3.5, 3.2.10, 3.1.13 and later:</p>
<dl> 
<dt><b>tls_fast_shutdown_enable (yes)</b></dt> 
<dd>A workaround for implementations that hang Postfix while shutting down a TLS session, until Postfix times out.</dd>
</dl>
<p>Available in Postfix version 3.8 and later:</p>
<dl> 
<dt><b>tls_ffdhe_auto_groups (see 'postconf -d' output)</b></dt> 
<dd>The prioritized list of finite-field Diffie-Hellman ephemeral (FFDHE) key exchange groups supported by the Postfix SMTP client and server.</dd>
</dl>
<p>Available in Postfix 3.9, 3.8.1, 3.7.6, 3.6.10, 3.5.20 and later:</p>
<dl> 
<dt><b>tls_config_file (default)</b></dt> 
<dd>Optional configuration file with baseline OpenSSL settings.</dd> 
<dt><b>tls_config_name (empty)</b></dt> 
<dd>The application name passed by Postfix to OpenSSL library initialization functions.</dd>
</dl>
<p>Available in Postfix version 3.9 and later:</p>
<dl> 
<dt><b>smtp_tls_enable_rpk (no)</b></dt> 
<dd>Request that remote SMTP servers send an RFC7250 raw public key instead of an X.509 certificate.</dd>
</dl>
<p>Available in Postfix version 3.10 and later:</p>
<dl> 
<dt><b>smtp_tlsrpt_enable (no)</b></dt> 
<dd>Enable support for RFC 8460 TLSRPT notifications.</dd> 
<dt><b>smtp_tlsrpt_socket_name (empty)</b></dt> 
<dd>The pathname of a UNIX-domain datagram socket that is managed by a local TLSRPT reporting service.</dd> 
<dt><b>smtp_tlsrpt_skip_reused_handshakes (Postfix &gt;= 3.11: no, Postfix 3.10: yes)</b></dt> 
<dd>When set to &quot;yes&quot;, report the TLSRPT status only for &quot;new&quot; TLS sessions.</dd> 
<dt><b>tls_required_enable (yes)</b></dt> 
<dd>Enable support for the &quot;TLS-Required: no&quot; message header, defined in RFC 8689.</dd>
</dl>
<p>Available in Postfix version 3.10.5 and later:</p>
<dl> 
<dt><b>smtp_tls_enforce_sts_mx_patterns (yes)</b></dt> 
<dd>Transform the TLS policy from an STS policy plugin: connect to an MX host only if its name matches any STS policy MX host pattern, and match the server certificate against the MX hostname.</dd>
</dl>
<p>Available in Postfix version 3.11 and later:</p>
<dl> 
<dt><b>requiretls_enable (yes)</b></dt> 
<dd>Enable support for the ESMTP verb &quot;REQUIRETLS&quot; in the &quot;MAIL FROM&quot; command.</dd> 
<dt><b>smtp_requiretls_policy (see 'postconf -d smtp_requiretls_policy' output)</b></dt> 
<dd>How the Postfix SMTP and LMTP client will enforce REQUIRETLS for messages received with the REQUIRETLS option.</dd> 
<dt><b>smtp_log_tls_feature_status (yes)</b></dt> 
<dd>Enable logging of TLS feature information in delivery status logging.</dd>
</dl> <h2>OBSOLETE TLS CONTROLS</h2>
<pre></pre>
<p>The following configuration parameters exist for compatibility with Postfix versions before 2.3. Support for these will be removed in a future release.</p>
<dl> 
<dt><b>smtp_use_tls (no)</b></dt> 
<dd>Opportunistic mode: use TLS when a remote SMTP server announces STARTTLS support, otherwise send the mail in the clear.</dd> 
<dt><b>smtp_enforce_tls (no)</b></dt> 
<dd>Enforcement mode: require that remote SMTP servers use TLS encryption, and never send mail in the clear.</dd> 
<dt><b>smtp_tls_enforce_peername (yes)</b></dt> 
<dd>With mandatory TLS encryption, require that the remote SMTP server hostname matches the information in the remote SMTP server certificate.</dd> 
<dt><b>smtp_tls_per_site (empty)</b></dt> 
<dd>Optional lookup tables with the Postfix SMTP client TLS usage policy by next-hop destination and by remote SMTP server hostname.</dd> 
<dt><b>smtp_tls_cipherlist (empty)</b></dt> 
<dd>Obsolete Postfix &lt; 2.3 control for the Postfix SMTP client TLS cipher list.</dd>
</dl> <h2>RESOURCE AND RATE CONTROLS</h2>
<pre></pre>
<dl> 
<dt><b>smtp_connect_timeout (30s)</b></dt> 
<dd>The Postfix SMTP client time limit for completing a TCP connection, or zero (use the operating system built-in time limit).</dd> 
<dt><b>smtp_helo_timeout (300s)</b></dt> 
<dd>The Postfix SMTP client time limit for sending the HELO or EHLO command, and for receiving the initial remote SMTP server response.</dd> 
<dt><b>lmtp_lhlo_timeout (300s)</b></dt> 
<dd>The Postfix LMTP client time limit for sending the LHLO command, and for receiving the initial remote LMTP server response.</dd> 
<dt><b>smtp_xforward_timeout (300s)</b></dt> 
<dd>The Postfix SMTP client time limit for sending the XFORWARD command, and for receiving the remote SMTP server response.</dd> 
<dt><b>smtp_mail_timeout (300s)</b></dt> 
<dd>The Postfix SMTP client time limit for sending the MAIL FROM command, and for receiving the remote SMTP server response.</dd> 
<dt><b>smtp_rcpt_timeout (300s)</b></dt> 
<dd>The Postfix SMTP client time limit for sending the SMTP RCPT TO command, and for receiving the remote SMTP server response.</dd> 
<dt><b>smtp_data_init_timeout (120s)</b></dt> 
<dd>The Postfix SMTP client time limit for sending the SMTP DATA command, and for receiving the remote SMTP server response.</dd> 
<dt><b>smtp_data_xfer_timeout (180s)</b></dt> 
<dd>The Postfix SMTP client time limit for sending the SMTP message content.</dd> 
<dt><b>smtp_data_done_timeout (600s)</b></dt> 
<dd>The Postfix SMTP client time limit for sending the SMTP &quot;.&quot;, and for receiving the remote SMTP server response.</dd> 
<dt><b>smtp_quit_timeout (300s)</b></dt> 
<dd>The Postfix SMTP client time limit for sending the QUIT command, and for receiving the remote SMTP server response.</dd>
</dl>
<p>Available in Postfix version 2.1 and later:</p>
<dl> 
<dt><b>smtp_mx_address_limit (5)</b></dt> 
<dd>The maximal number of MX (mail exchanger) IP addresses that can result from Postfix SMTP client mail exchanger lookups, or zero (no limit).</dd> 
<dt><b>smtp_mx_session_limit (2)</b></dt> 
<dd>The maximal number of SMTP sessions per delivery request before the Postfix SMTP client gives up or delivers to a fall-back relay host, or zero (no limit).</dd> 
<dt><b>smtp_rset_timeout (20s)</b></dt> 
<dd>The Postfix SMTP client time limit for sending the RSET command, and for receiving the remote SMTP server response.</dd>
</dl>
<p>Available in Postfix version 2.2 and earlier:</p>
<dl> 
<dt><b>lmtp_cache_connection (yes)</b></dt> 
<dd>Keep Postfix LMTP client connections open for up to $max_idle seconds.</dd>
</dl>
<p>Available in Postfix version 2.2 and later:</p>
<dl> 
<dt><b>smtp_connection_cache_destinations (empty)</b></dt> 
<dd>Permanently enable SMTP connection caching for the specified destinations.</dd> 
<dt><b>smtp_connection_cache_on_demand (yes)</b></dt> 
<dd>Temporarily enable SMTP connection caching while a destination has a high volume of mail in the active queue.</dd> 
<dt><b>smtp_connection_reuse_time_limit (300s)</b></dt> 
<dd>The amount of time during which Postfix will use an SMTP connection repeatedly.</dd> 
<dt><b>smtp_connection_cache_time_limit (2s)</b></dt> 
<dd>When SMTP connection caching is enabled, the amount of time that an unused SMTP client socket is kept open before it is closed.</dd>
</dl>
<p>Available in Postfix version 2.3 and later:</p>
<dl> 
<dt><b>connection_cache_protocol_timeout (5s)</b></dt> 
<dd>Time limit for connection cache connect, send or receive operations.</dd>
</dl>
<p>Available in Postfix version 2.9 - 3.6:</p>
<dl> 
<dt><b>smtp_per_record_deadline (no)</b></dt> 
<dd>Change the behavior of the smtp_*_timeout time limits, from a time limit per read or write system call, to a time limit to send or receive a complete record (an SMTP command line, SMTP response line, SMTP message content line, or TLS protocol message).</dd>
</dl>
<p>Available in Postfix version 2.11 and later:</p>
<dl> 
<dt><b>smtp_connection_reuse_count_limit (0)</b></dt> 
<dd>When SMTP connection caching is enabled, the number of times that an SMTP session may be reused before it is closed, or zero (no limit).</dd>
</dl>
<p>Available in Postfix version 3.4 and later:</p>
<dl> 
<dt><b>smtp_tls_connection_reuse (no)</b></dt> 
<dd>Try to make multiple deliveries per TLS-encrypted connection.</dd>
</dl>
<p>Available in Postfix version 3.7 and later:</p>
<dl> 
<dt><b>smtp_per_request_deadline (no)</b></dt> 
<dd>Change the behavior of the smtp_*_timeout time limits, from a time limit per plaintext or TLS read or write call, to a combined time limit for sending a complete SMTP request and for receiving a complete SMTP response.</dd> 
<dt><b>smtp_min_data_rate (500)</b></dt> 
<dd>The minimum plaintext data transfer rate in bytes/second for DATA requests, when deadlines are enabled with smtp_per_request_deadline.</dd>
</dl>
<p>Implemented in the <a href="/docs/linux/man/8-qmgr/">qmgr</a>(8) daemon:</p>
<dl> 
<dt><b>transport_destination_concurrency_limit ($default_destination_concurrency_limit)</b></dt> 
<dd>A transport-specific override for the default_destination_concurrency_limit parameter value, where <i>transport</i> is the master.cf name of the message delivery transport.</dd> 
<dt><b>transport_destination_recipient_limit ($default_destination_recipient_limit)</b></dt> 
<dd>A transport-specific override for the default_destination_recipient_limit parameter value, where <i>transport</i> is the master.cf name of the message delivery transport.</dd>
</dl> <h2>SMTPUTF8 CONTROLS</h2>
<pre></pre>
<p>Preliminary SMTPUTF8 support is introduced with Postfix 3.0.</p>
<dl> 
<dt><b>smtputf8_enable (yes)</b></dt> 
<dd>Enable preliminary SMTPUTF8 support for the protocols described in RFC 6531, RFC 6532, and RFC 6533.</dd> 
<dt><b>smtputf8_autodetect_classes (sendmail, verify)</b></dt> 
<dd>Detect that a message requires SMTPUTF8 support for the specified mail origin classes.</dd>
</dl>
<p>Available in Postfix version 3.2 and later:</p>
<dl> 
<dt><b>enable_idna2003_compatibility (no)</b></dt> 
<dd>Enable 'transitional' compatibility between IDNA2003 and IDNA2008, when converting UTF-8 domain names to/from the ASCII form that is used for DNS lookups.</dd>
</dl> <h2>TROUBLE SHOOTING CONTROLS</h2>
<pre></pre>
<dl> 
<dt><b>debug_peer_level (2)</b></dt> 
<dd>The increment in verbose logging level when a nexthop destination, remote client or server name or network address matches a pattern given with the debug_peer_list parameter.</dd> 
<dt><b>debug_peer_list (empty)</b></dt> 
<dd>Optional list of nexthop destination, remote client or server name or network address patterns that, if matched, cause the verbose logging level to increase by the amount specified in $debug_peer_level.</dd> 
<dt><b>error_notice_recipient (postmaster)</b></dt> 
<dd>The recipient of postmaster notifications about mail delivery problems that are caused by policy, resource, software or protocol errors.</dd> 
<dt><b>internal_mail_filter_classes (empty)</b></dt> 
<dd>What categories of Postfix-generated mail are subject to before-queue content inspection by non_smtpd_milters, header_checks and body_checks.</dd> 
<dt><b>notify_classes (resource, software)</b></dt> 
<dd>The list of error classes that are reported to the postmaster.</dd>
</dl> <h2>MISCELLANEOUS CONTROLS</h2>
<pre></pre>
<dl> 
<dt><b>best_mx_transport (empty)</b></dt> 
<dd>Where the Postfix SMTP client should deliver mail when it detects a &quot;mail loops back to myself&quot; error condition.</dd> 
<dt><b>config_directory (see 'postconf -d' output)</b></dt> 
<dd>The default location of the Postfix main.cf and master.cf configuration files.</dd> 
<dt><b>daemon_timeout (18000s)</b></dt> 
<dd>How much time a Postfix daemon process may take to handle a request before it is terminated by a built-in watchdog timer.</dd> 
<dt><b>delay_logging_resolution_limit (2)</b></dt> 
<dd>The maximal number of digits after the decimal point when logging delay values.</dd> 
<dt><b>disable_dns_lookups (no)</b></dt> 
<dd>Disable DNS lookups in the Postfix SMTP and LMTP clients.</dd> 
<dt><b>inet_interfaces (all)</b></dt> 
<dd>The local network interface addresses that this mail system receives mail on.</dd> 
<dt><b>inet_protocols (see 'postconf -d' output)</b></dt> 
<dd>The Internet protocols Postfix will attempt to use when making or accepting connections.</dd> 
<dt><b>ipc_timeout (3600s)</b></dt> 
<dd>The time limit for sending or receiving information over an internal communication channel.</dd> 
<dt><b>lmtp_assume_final (no)</b></dt> 
<dd>When a remote LMTP server announces no DSN support, assume that the server performs final delivery, and send &quot;delivered&quot; delivery status notifications instead of &quot;relayed&quot;.</dd> 
<dt><b>lmtp_tcp_port (24)</b></dt> 
<dd>The default TCP port that the Postfix LMTP client connects to.</dd> 
<dt><b>max_idle (100s)</b></dt> 
<dd>The maximum amount of time that an idle Postfix daemon process waits for an incoming connection before terminating voluntarily.</dd> 
<dt><b>max_use (100)</b></dt> 
<dd>The maximal number of incoming connections that a Postfix daemon process will service before terminating voluntarily.</dd> 
<dt><b>process_id (read-only)</b></dt> 
<dd>The process ID of a Postfix command or daemon process.</dd> 
<dt><b>process_name (read-only)</b></dt> 
<dd>The process name of a Postfix command or daemon process.</dd> 
<dt><b>proxy_interfaces (empty)</b></dt> 
<dd>The remote network interface addresses that this mail system receives mail on by way of a proxy or network address translation unit.</dd> 
<dt><b>smtp_address_preference (any)</b></dt> 
<dd>The address type (&quot;ipv6&quot;, &quot;ipv4&quot; or &quot;any&quot;) that the Postfix SMTP client will try first, when a destination has IPv6 and IPv4 addresses with equal MX preference.</dd> 
<dt><b>smtp_bind_address (empty)</b></dt> 
<dd>An optional numerical network address that the Postfix SMTP client should bind to when making an IPv4 connection.</dd> 
<dt><b>smtp_bind_address6 (empty)</b></dt> 
<dd>An optional numerical network address that the Postfix SMTP client should bind to when making an IPv6 connection.</dd> 
<dt><b>smtp_helo_name ($myhostname)</b></dt> 
<dd>The hostname to send in the SMTP HELO or EHLO command.</dd> 
<dt><b>lmtp_lhlo_name ($myhostname)</b></dt> 
<dd>The hostname to send in the LMTP LHLO command.</dd> 
<dt><b>smtp_host_lookup (dns)</b></dt> 
<dd>What mechanisms the Postfix SMTP client uses to look up a host's IP address.</dd> 
<dt><b>smtp_randomize_addresses (yes)</b></dt> 
<dd>Randomize the order of equal-preference MX host addresses.</dd> 
<dt><b>syslog_facility (mail)</b></dt> 
<dd>The syslog facility of Postfix logging.</dd> 
<dt><b>syslog_name (see 'postconf -d' output)</b></dt> 
<dd>A prefix that is prepended to the process name in syslog records, so that, for example, &quot;smtpd&quot; becomes &quot;prefix/smtpd&quot;.</dd>
</dl>
<p>Available with Postfix 2.2 and earlier:</p>
<dl> 
<dt><b>fallback_relay (empty)</b></dt> 
<dd>Optional list of relay hosts for SMTP destinations that can't be found or that are unreachable.</dd>
</dl>
<p>Available with Postfix 2.3 and later:</p>
<dl> 
<dt><b>smtp_fallback_relay ($fallback_relay)</b></dt> 
<dd>Optional list of relay destinations that will be used when an SMTP destination is not found, or when delivery fails due to a non-permanent error.</dd>
</dl>
<p>Available with Postfix 3.0 and later:</p>
<dl> 
<dt><b>smtp_address_verify_target (rcpt)</b></dt> 
<dd>In the context of email address verification, the SMTP protocol stage that determines whether an email address is deliverable.</dd>
</dl>
<p>Available with Postfix 3.1 and later:</p>
<dl> 
<dt><b>lmtp_fallback_relay (empty)</b></dt> 
<dd>Optional list of relay hosts for LMTP destinations that can't be found or that are unreachable.</dd>
</dl>
<p>Available with Postfix 3.2 and later:</p>
<dl> 
<dt><b>smtp_tcp_port (smtp)</b></dt> 
<dd>The default TCP port that the Postfix SMTP client connects to.</dd>
</dl>
<p>Available in Postfix 3.3 and later:</p>
<dl> 
<dt><b>service_name (read-only)</b></dt> 
<dd>The master.cf service name of a Postfix daemon process.</dd>
</dl>
<p>Available in Postfix 3.7 and later:</p>
<dl> 
<dt><b>smtp_bind_address_enforce (no)</b></dt> 
<dd>Defer delivery when the Postfix SMTP client cannot apply the smtp_bind_address or smtp_bind_address6 setting.</dd>
</dl> <h2>SEE ALSO</h2>
<pre>generic(5), output address rewriting
header_checks(5), message header content inspection
body_checks(5), body parts content inspection
qmgr(8), queue manager
bounce(8), delivery status reports
scache(8), connection cache server
postconf(5), configuration parameters
master(5), generic daemon options
master(8), process manager
tlsmgr(8), TLS session and PRNG management
postlogd(8), Postfix logging
syslogd(8), system logging</pre> <h2>README FILES</h2>
<pre></pre>
<p>Use &quot;<b>postconf readme_directory</b>&quot; or &quot;<b>postconf html_directory</b>&quot; to locate this information.</p>
<pre>SASL_README, Postfix SASL howto
TLS_README, Postfix STARTTLS howto</pre> <h2>LICENSE</h2>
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
Command pipelining in cooperation with:
Jon Ribbens
Oaktree Internet Solutions Ltd.,
Internet House,
Canal Basin,
Coventry,
CV1 4LY, United Kingdom.
SASL support originally by:
Till Franke
SuSE Rhein/Main AG
65760 Eschborn, Germany
TLS support originally by:
Lutz Jaenicke
BTU Cottbus
Allgemeine Elektrotechnik
Universitaetsplatz 3-4
D-03044 Cottbus, Germany
Revised TLS and SMTP connection cache support by:
Victor Duchovni
Morgan Stanley</pre>
