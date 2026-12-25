---
title: "cleanup(8)"
name: "cleanup"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cleanup/"
description: "cleanup – canonicalize and enqueue Postfix message"
---

<p>cleanup – canonicalize and enqueue Postfix message</p> <h2>SYNOPSIS</h2>
<pre><code>cleanup [generic Postfix daemon options]</code></pre><h2>DESCRIPTION</h2><p>The <b><a href="/docs/linux/man/8-cleanup/">cleanup</a></b>(8) daemon processes inbound mail, inserts it into the <b>incoming</b> mail queue, and informs the queue manager of its arrival.</p>
<p>The <b><a href="/docs/linux/man/8-cleanup/">cleanup</a></b>(8) daemon performs the following transformations:</p>
<ul> <li>Insert missing message headers: (<b>Resent-</b>) <b>From:</b>, <b>To:</b>, <b>Message-Id:</b>, and <b>Date:</b>. <br/> This is enabled with the <b>local_header_rewrite_clients</b> and <b>always_add_missing_headers</b> parameter settings.</li> <li>Transform envelope and header addresses to the standard <i>user@fully-qualified-domain</i> form that is expected by other Postfix programs. This task depends on the <b><a href="/docs/linux/man/8-trivial-rewrite/">trivial-rewrite</a></b>(8) daemon. <br/> The header transformation is enabled with the <b>local_header_rewrite_clients</b> parameter setting.</li> <li>Eliminate duplicate envelope recipient addresses. <br/> This is enabled with the <b>duplicate_filter_limit</b> parameter setting.</li> <li>Remove message headers: <b>Bcc</b>, <b>Content-Length</b>, <b>Resent-Bcc</b>, <b>Return-Path</b>. <br/> This is enabled with the message_drop_headers parameter setting.</li> <li>Optionally, rewrite all envelope and header addresses according to the mappings specified in the <b><a href="/docs/linux/man/5-canonical/">canonical</a></b>(5) lookup tables. <br/> The header transformation is enabled with the <b>local_header_rewrite_clients</b> parameter setting.</li> <li>Optionally, masquerade envelope sender addresses and message header addresses (i.e. strip host or domain information below all domains listed in the <b>masquerade_domains</b> parameter, except for user names listed in <b>masquerade_exceptions</b>). By default, address masquerading does not affect envelope recipients. <br/> The header transformation is enabled with the <b>local_header_rewrite_clients</b> parameter setting.</li> <li>Optionally, expand envelope recipients according to information found in the <b>virtual_alias_maps</b> lookup tables.</li>
</ul>
<p>The <b><a href="/docs/linux/man/8-cleanup/">cleanup</a></b>(8) daemon performs sanity checks on the content of each message. When it finds a problem, by default it returns a diagnostic status to the cleanup service client, and leaves it up to the client to deal with the problem. Alternatively, the client can request the <b><a href="/docs/linux/man/8-cleanup/">cleanup</a></b>(8) daemon to bounce the message back to the sender in case of trouble.</p> <h2>STANDARDS</h2>
<pre>RFC 822 (ARPA Internet Text Messages)
RFC 2045 (MIME: Format of Internet Message Bodies)
RFC 2046 (MIME: Media Types)
RFC 2822 (Internet Message Format)
RFC 3463 (Enhanced Status Codes)
RFC 3464 (Delivery status notifications)
RFC 5322 (Internet Message Format)
RFC 8689 (TLS-Required: message header)</pre> <h2>DIAGNOSTICS</h2><p>Problems and transactions are logged to <b>syslogd</b>(8) or <b>postlogd</b>(8).</p> <h2>BUGS</h2><p>Table-driven rewriting rules make it hard to express <b>if then</b> <b>else</b> and other logical relationships.</p> <h2>CONFIGURATION PARAMETERS</h2>
<pre></pre>
<p>Changes to <b>main.cf</b> are picked up automatically, as <b><a href="/docs/linux/man/8-cleanup/">cleanup</a></b>(8) processes run for only a limited amount of time. Use the command &quot;<b>postfix reload</b>&quot; to speed up a change.</p>
<p>The text below provides only a parameter summary. See <b><a href="/docs/linux/man/5-postconf/">postconf</a></b>(5) for more details including examples.</p> <h2>COMPATIBILITY CONTROLS</h2>
<pre></pre>
<dl> 
<dt><b>undisclosed_recipients_header (see 'postconf -d' output)</b></dt> 
<dd>Message header that the Postfix <b><a href="/docs/linux/man/8-cleanup/">cleanup</a></b>(8) server inserts when a message contains no To: or Cc: message header.</dd>
</dl>
<p>Available in Postfix version 2.1 only:</p>
<dl> 
<dt><b>enable_errors_to (no)</b></dt> 
<dd>Report mail delivery errors to the address specified with the non-standard Errors-To: message header, instead of the envelope sender address (this feature is removed with Postfix version 2.2, is turned off by default with Postfix version 2.1, and is always turned on with older Postfix versions).</dd>
</dl>
<p>Available in Postfix version 2.6 and later:</p>
<dl> 
<dt><b>always_add_missing_headers (no)</b></dt> 
<dd>Always add (Resent-) From:, To:, Date: or Message-ID: headers when not present.</dd>
</dl>
<p>Available in Postfix version 2.9 and later:</p>
<dl> 
<dt><b>enable_long_queue_ids (no)</b></dt> 
<dd>Enable long, non-repeating, queue IDs (queue file names).</dd>
</dl> <h2>HEADER FORMATTING CONTROLS</h2>
<pre></pre>
<p>Available in Postfix version 3.0 and later:</p>
<dl> 
<dt><b>message_drop_headers (bcc, content-length, resent-bcc, return-path)</b></dt> 
<dd>Names of message headers that the <b><a href="/docs/linux/man/8-cleanup/">cleanup</a></b>(8) daemon will remove after applying <b><a href="/docs/linux/man/5-header_checks/">header_checks</a></b>(5) and before invoking Milter applications.</dd>
</dl>
<p>Available in Postfix version 3.3 and later:</p>
<dl> 
<dt><b>header_from_format (standard)</b></dt> 
<dd>The format of the Postfix-generated <b>From:</b> header.</dd>
</dl>
<p>Available in Postfix version 3.10 and later:</p>
<dl> 
<dt><b>full_name_encoding_charset (utf-8)</b></dt> 
<dd>The character set name (also called &quot;charset&quot;) that Postfix will output when it automatically generates an RFC 2047 encoded full name.</dd> 
<dt><b>non_empty_end_of_header_action (fix_quietly)</b></dt> 
<dd>How the <b><a href="/docs/linux/man/8-cleanup/">cleanup</a></b>(8) daemon will process a message when the primary message header is terminated with a non-empty line.</dd>
</dl> <h2>BUILT-IN CONTENT FILTERING CONTROLS</h2>
<pre></pre>
<p>Postfix built-in content filtering is meant to stop a flood of worms or viruses. It is not a general content filter.</p>
<dl> 
<dt><b>body_checks (empty)</b></dt> 
<dd>Optional lookup tables for content inspection as specified in the <b><a href="/docs/linux/man/5-body_checks/">body_checks</a></b>(5) manual page.</dd> 
<dt><b>header_checks (empty)</b></dt> 
<dd>Optional lookup tables for content inspection of primary non-MIME message headers, as specified in the <b><a href="/docs/linux/man/5-header_checks/">header_checks</a></b>(5) manual page.</dd>
</dl>
<p>Available in Postfix version 2.0 and later:</p>
<dl> 
<dt><b>body_checks_size_limit (51200)</b></dt> 
<dd>How much text in a message body segment (or attachment, if you prefer to use that term) is subjected to body_checks inspection.</dd> 
<dt><b>mime_header_checks ($header_checks)</b></dt> 
<dd>Optional lookup tables for content inspection of MIME related message headers, as described in the <b><a href="/docs/linux/man/5-header_checks/">header_checks</a></b>(5) manual page.</dd> 
<dt><b>nested_header_checks ($header_checks)</b></dt> 
<dd>Optional lookup tables for content inspection of non-MIME message headers in attached messages, as described in the <b><a href="/docs/linux/man/5-header_checks/">header_checks</a></b>(5) manual page.</dd>
</dl>
<p>Available in Postfix version 2.3 and later:</p>
<dl> 
<dt><b>message_reject_characters (empty)</b></dt> 
<dd>The set of characters that Postfix will reject in message content.</dd> 
<dt><b>message_strip_characters (empty)</b></dt> 
<dd>The set of characters that Postfix will remove from message content.</dd>
</dl>
<p>Available in Postfix version 3.9, 3.8.5, 3.7.10, 3.6.14, 3.5.24, and later:</p>
<dl> 
<dt><b>cleanup_replace_stray_cr_lf (yes)</b></dt> 
<dd>Replace each stray &lt;CR&gt; or &lt;LF&gt; character in message content with a space character, to prevent outbound SMTP smuggling, and to make the evaluation of Postfix-added DKIM or other signatures independent from how a remote mail server handles such characters.</dd>
</dl> <h2>BEFORE QUEUE MILTER CONTROLS</h2>
<pre></pre>
<p>As of version 2.3, Postfix supports the Sendmail version 8 Milter (mail filter) protocol. When mail is not received via the <a href="/docs/linux/man/8-smtpd/">smtpd</a>(8) server, the <a href="/docs/linux/man/8-cleanup/">cleanup</a>(8) server will simulate SMTP events to the extent that this is possible. For details see the MILTER_README document.</p>
<dl> 
<dt><b>non_smtpd_milters (empty)</b></dt> 
<dd>A list of Milter (mail filter) applications for new mail that does not arrive via the Postfix <b><a href="/docs/linux/man/8-smtpd/">smtpd</a></b>(8) server.</dd> 
<dt><b>milter_protocol (6)</b></dt> 
<dd>The mail filter protocol version and optional protocol extensions for communication with a Milter application; prior to Postfix 2.6 the default protocol is 2.</dd> 
<dt><b>milter_default_action (Postfix &gt;= 3.11: shutdown; Postfix &lt; 3.11: tempfail)</b></dt> 
<dd>The default action when a Milter (mail filter) response is unavailable (for example, bad Postfix configuration or Milter failure).</dd> 
<dt><b>milter_macro_daemon_name ($myhostname)</b></dt> 
<dd>The {daemon_name} macro value for Milter (mail filter) applications.</dd> 
<dt><b>milter_macro_v ($mail_name $mail_version)</b></dt> 
<dd>The {v} macro value for Milter (mail filter) applications.</dd> 
<dt><b>milter_connect_timeout (30s)</b></dt> 
<dd>The time limit for connecting to a Milter (mail filter) application, and for negotiating protocol options.</dd> 
<dt><b>milter_command_timeout (30s)</b></dt> 
<dd>The time limit for sending an SMTP command to a Milter (mail filter) application, and for receiving the response.</dd> 
<dt><b>milter_content_timeout (300s)</b></dt> 
<dd>The time limit for sending message content to a Milter (mail filter) application, and for receiving the response.</dd> 
<dt><b>milter_connect_macros (see 'postconf -d' output)</b></dt> 
<dd>The macros that are sent to Milter (mail filter) applications after completion of an SMTP connection.</dd> 
<dt><b>milter_helo_macros (see 'postconf -d' output)</b></dt> 
<dd>The macros that are sent to Milter (mail filter) applications after the SMTP HELO or EHLO command.</dd> 
<dt><b>milter_mail_macros (see 'postconf -d' output)</b></dt> 
<dd>The macros that are sent to Milter (mail filter) applications after the SMTP MAIL FROM command.</dd> 
<dt><b>milter_rcpt_macros (see 'postconf -d' output)</b></dt> 
<dd>The macros that are sent to Milter (mail filter) applications after the SMTP RCPT TO command.</dd> 
<dt><b>milter_data_macros (see 'postconf -d' output)</b></dt> 
<dd>The macros that are sent to version 4 or higher Milter (mail filter) applications after the SMTP DATA command.</dd> 
<dt><b>milter_unknown_command_macros (see 'postconf -d' output)</b></dt> 
<dd>The macros that are sent to version 3 or higher Milter (mail filter) applications after an unknown SMTP command.</dd> 
<dt><b>milter_end_of_data_macros (see 'postconf -d' output)</b></dt> 
<dd>The macros that are sent to Milter (mail filter) applications after the message end-of-data.</dd>
</dl>
<p>Available in Postfix version 2.5 and later:</p>
<dl> 
<dt><b>milter_end_of_header_macros (see 'postconf -d' output)</b></dt> 
<dd>The macros that are sent to Milter (mail filter) applications after the end of the message header.</dd>
</dl>
<p>Available in Postfix version 2.7 and later:</p>
<dl> 
<dt><b>milter_header_checks (empty)</b></dt> 
<dd>Optional lookup tables for content inspection of message headers that are produced by Milter applications.</dd>
</dl>
<p>Available in Postfix version 3.1 and later:</p>
<dl> 
<dt><b>milter_macro_defaults (empty)</b></dt> 
<dd>Optional list of <i>name=value</i> pairs that specify default values for arbitrary macros that Postfix may send to Milter applications.</dd>
</dl> <h2>MIME PROCESSING CONTROLS</h2>
<pre></pre>
<p>Available in Postfix version 2.0 and later:</p>
<dl> 
<dt><b>disable_mime_input_processing (no)</b></dt> 
<dd>Turn off MIME processing while receiving mail.</dd> 
<dt><b>mime_boundary_length_limit (2048)</b></dt> 
<dd>The maximal length of MIME multipart boundary strings.</dd> 
<dt><b>mime_nesting_limit (100)</b></dt> 
<dd>The maximal recursion level that the MIME processor will handle.</dd> 
<dt><b>strict_8bitmime (no)</b></dt> 
<dd>Enable both strict_7bit_headers and strict_8bitmime_body.</dd> 
<dt><b>strict_7bit_headers (no)</b></dt> 
<dd>Reject mail with 8-bit text in message headers.</dd> 
<dt><b>strict_8bitmime_body (no)</b></dt> 
<dd>Reject 8-bit message body text without 8-bit MIME content encoding information.</dd> 
<dt><b>strict_mime_encoding_domain (no)</b></dt> 
<dd>Reject mail with invalid Content-Transfer-Encoding: information for the message/* or multipart/* MIME content types.</dd>
</dl>
<p>Available in Postfix version 2.5 and later:</p>
<dl> 
<dt><b>detect_8bit_encoding_header (yes)</b></dt> 
<dd>Automatically detect 8BITMIME body content by looking at Content-Transfer-Encoding: message headers; historically, this behavior was hard-coded to be &quot;always on&quot;.</dd>
</dl> <h2>AUTOMATIC BCC RECIPIENT CONTROLS</h2>
<pre></pre>
<p>Postfix can automatically add BCC (blind carbon copy) when mail enters the mail system:</p>
<dl> 
<dt><b>always_bcc (empty)</b></dt> 
<dd>Optional address that receives a &quot;blind carbon copy&quot; of each message that is received by the Postfix mail system.</dd>
</dl>
<p>Available in Postfix version 2.1 and later:</p>
<dl> 
<dt><b>sender_bcc_maps (empty)</b></dt> 
<dd>Optional BCC (blind carbon-copy) address lookup tables, indexed by envelope sender address.</dd> 
<dt><b>recipient_bcc_maps (empty)</b></dt> 
<dd>Optional BCC (blind carbon-copy) address lookup tables, indexed by envelope recipient address.</dd>
</dl> <h2>ADDRESS TRANSFORMATION CONTROLS</h2>
<pre></pre>
<p>Address rewriting is delegated to the <b><a href="/docs/linux/man/8-trivial-rewrite/">trivial-rewrite</a></b>(8) daemon. The <b><a href="/docs/linux/man/8-cleanup/">cleanup</a></b>(8) server implements table driven address mapping.</p>
<dl> 
<dt><b>empty_address_recipient (MAILER-DAEMON)</b></dt> 
<dd>The recipient of mail addressed to the null address.</dd> 
<dt><b>canonical_maps (empty)</b></dt> 
<dd>Optional address mapping lookup tables for message headers and envelopes.</dd> 
<dt><b>recipient_canonical_maps (empty)</b></dt> 
<dd>Optional address mapping lookup tables for envelope and header recipient addresses.</dd> 
<dt><b>sender_canonical_maps (empty)</b></dt> 
<dd>Optional address mapping lookup tables for envelope and header sender addresses.</dd> 
<dt><b>masquerade_classes (envelope_sender, header_sender, header_recipient)</b></dt> 
<dd>What addresses are subject to address masquerading.</dd> 
<dt><b>masquerade_domains (empty)</b></dt> 
<dd>Optional list of domains whose subdomain structure will be stripped off in email addresses.</dd> 
<dt><b>masquerade_exceptions (empty)</b></dt> 
<dd>Optional list of user names that are not subjected to address masquerading, even when their addresses match $masquerade_domains.</dd> 
<dt><b>propagate_unmatched_extensions (canonical, virtual)</b></dt> 
<dd>What address lookup tables copy an address extension from the lookup key to the lookup result.</dd>
</dl>
<p>Available before Postfix version 2.0:</p>
<dl> 
<dt><b>virtual_maps (empty)</b></dt> 
<dd>Optional lookup tables with a) names of domains for which all addresses are aliased to addresses in other local or remote domains, and b) addresses that are aliased to addresses in other local or remote domains.</dd>
</dl>
<p>Available in Postfix version 2.0 and later:</p>
<dl> 
<dt><b>virtual_alias_maps ($virtual_maps)</b></dt> 
<dd>Optional lookup tables that are often searched with a full email address (including domain) and that apply to all recipients: <b><a href="/docs/linux/man/8-local/">local</a></b>(8), virtual, and remote; this is unlike alias_maps that are only searched with an email address localpart (no domain) and that apply only to <b><a href="/docs/linux/man/8-local/">local</a></b>(8) recipients.</dd>
</dl>
<p>Available in Postfix version 2.2 and later:</p>
<dl> 
<dt><b>canonical_classes (envelope_sender, envelope_recipient, header_sender, header_recipient)</b></dt> 
<dd>What addresses are subject to canonical_maps address mapping.</dd> 
<dt><b>recipient_canonical_classes (envelope_recipient, header_recipient)</b></dt> 
<dd>What addresses are subject to recipient_canonical_maps address mapping.</dd> 
<dt><b>sender_canonical_classes (envelope_sender, header_sender)</b></dt> 
<dd>What addresses are subject to sender_canonical_maps address mapping.</dd> 
<dt><b>remote_header_rewrite_domain (empty)</b></dt> 
<dd>Rewrite or add message headers in mail from remote clients if the remote_header_rewrite_domain parameter value is non-empty, updating incomplete addresses with the domain specified in the remote_header_rewrite_domain parameter, and adding missing headers.</dd>
</dl> <h2>RESOURCE AND RATE CONTROLS</h2>
<pre></pre>
<dl> 
<dt><b>duplicate_filter_limit (1000)</b></dt> 
<dd>The maximal number of addresses remembered by the address duplicate filter for <b><a href="/docs/linux/man/5-aliases/">aliases</a></b>(5) or <b><a href="/docs/linux/man/5-virtual/">virtual</a></b>(5) alias expansion, or for <b><a href="/docs/linux/man/8-showq/">showq</a></b>(8) queue displays.</dd> 
<dt><b>header_size_limit (102400)</b></dt> 
<dd>The maximal amount of memory in bytes for storing a message header.</dd> 
<dt><b>hopcount_limit (50)</b></dt> 
<dd>The maximal number of Received: message headers that is allowed in the primary message headers.</dd> 
<dt><b>in_flow_delay (1s)</b></dt> 
<dd>Time to pause before accepting a new message, when the message arrival rate exceeds the message delivery rate.</dd> 
<dt><b>message_size_limit (10240000)</b></dt> 
<dd>The maximal size in bytes of a message, including envelope information.</dd>
</dl>
<p>Available in Postfix version 2.0 and later:</p>
<dl> 
<dt><b>header_address_token_limit (10240)</b></dt> 
<dd>The maximal number of address tokens are allowed in an address message header.</dd> 
<dt><b>mime_boundary_length_limit (2048)</b></dt> 
<dd>The maximal length of MIME multipart boundary strings.</dd> 
<dt><b>mime_nesting_limit (100)</b></dt> 
<dd>The maximal recursion level that the MIME processor will handle.</dd> 
<dt><b>queue_file_attribute_count_limit (100)</b></dt> 
<dd>The maximal number of (name=value) attributes that may be stored in a Postfix queue file.</dd>
</dl>
<p>Available in Postfix version 2.1 and later:</p>
<dl> 
<dt><b>virtual_alias_expansion_limit (1000)</b></dt> 
<dd>The maximal number of addresses that virtual alias expansion produces from each original recipient.</dd> 
<dt><b>virtual_alias_recursion_limit (1000)</b></dt> 
<dd>The maximal nesting depth of virtual alias expansion.</dd>
</dl>
<p>Available in Postfix version 3.0 and later:</p>
<dl> 
<dt><b>virtual_alias_address_length_limit (1000)</b></dt> 
<dd>The maximal length of an email address after virtual alias expansion.</dd>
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
</dl> <h2>TLS SUPPORT</h2>
<pre></pre>
<p>Available in Postfix version 3.10 and later:</p>
<dl> 
<dt><b>tls_required_enable (yes)</b></dt> 
<dd>Enable support for the &quot;TLS-Required: no&quot; message header, defined in RFC 8689.</dd> 
<dt><b>requiretls_esmtp_header (yes)</b></dt> 
<dd>Record the ESMTP REQUIRETLS request in a &quot;Require-TLS-ESMTP: yes&quot; message header.</dd>
</dl> <h2>MISCELLANEOUS CONTROLS</h2>
<pre></pre>
<dl> 
<dt><b>config_directory (see 'postconf -d' output)</b></dt> 
<dd>The default location of the Postfix main.cf and master.cf configuration files.</dd> 
<dt><b>daemon_timeout (18000s)</b></dt> 
<dd>How much time a Postfix daemon process may take to handle a request before it is terminated by a built-in watchdog timer.</dd> 
<dt><b>delay_logging_resolution_limit (2)</b></dt> 
<dd>The maximal number of digits after the decimal point when logging delay values.</dd> 
<dt><b>delay_warning_time (0h)</b></dt> 
<dd>The time after which the sender receives a copy of the message headers of mail that is still queued.</dd> 
<dt><b>ipc_timeout (3600s)</b></dt> 
<dd>The time limit for sending or receiving information over an internal communication channel.</dd> 
<dt><b>max_idle (100s)</b></dt> 
<dd>The maximum amount of time that an idle Postfix daemon process waits for an incoming connection before terminating voluntarily.</dd> 
<dt><b>max_use (100)</b></dt> 
<dd>The maximal number of incoming connections that a Postfix daemon process will service before terminating voluntarily.</dd> 
<dt><b>myhostname (see 'postconf -d' output)</b></dt> 
<dd>The internet hostname of this mail system.</dd> 
<dt><b>myorigin ($myhostname)</b></dt> 
<dd>The domain name that locally-posted mail appears to come from, and that locally posted mail is delivered to.</dd> 
<dt><b>process_id (read-only)</b></dt> 
<dd>The process ID of a Postfix command or daemon process.</dd> 
<dt><b>process_name (read-only)</b></dt> 
<dd>The process name of a Postfix command or daemon process.</dd> 
<dt><b>queue_directory (see 'postconf -d' output)</b></dt> 
<dd>The location of the Postfix top-level queue directory.</dd> 
<dt><b>soft_bounce (no)</b></dt> 
<dd>Safety net to keep mail queued that would otherwise be returned to the sender.</dd> 
<dt><b>syslog_facility (mail)</b></dt> 
<dd>The syslog facility of Postfix logging.</dd> 
<dt><b>syslog_name (see 'postconf -d' output)</b></dt> 
<dd>A prefix that is prepended to the process name in syslog records, so that, for example, &quot;smtpd&quot; becomes &quot;prefix/smtpd&quot;.</dd>
</dl>
<p>Available in Postfix version 2.1 and later:</p>
<dl> 
<dt><b>enable_original_recipient (yes)</b></dt> 
<dd>Enable support for the original recipient address after an address is rewritten to a different address (for example with aliasing or with canonical mapping).</dd>
</dl>
<p>Available in Postfix 3.3 and later:</p>
<dl> 
<dt><b>service_name (read-only)</b></dt> 
<dd>The master.cf service name of a Postfix daemon process.</dd>
</dl>
<p>Available in Postfix 3.5 and later:</p>
<dl> 
<dt><b>info_log_address_format (external)</b></dt> 
<dd>The email address form that will be used in non-debug logging (info, warning, etc.).</dd>
</dl>
<p>Available in Postfix 3.9 and later:</p>
<dl> 
<dt><b>force_mime_input_conversion (no)</b></dt> 
<dd>Convert body content that claims to be 8-bit into quoted-printable, before header_checks, body_checks, Milters, and before after-queue content filters.</dd>
</dl> <h2>FILES</h2>
<pre>/etc/postfix/canonical*, canonical mapping table
/etc/postfix/virtual*, virtual mapping table</pre> <h2>SEE ALSO</h2>
<pre>trivial-rewrite(8), address rewriting
qmgr(8), queue manager
header_checks(5), message header content inspection
body_checks(5), body parts content inspection
canonical(5), canonical address lookup table format
virtual(5), virtual alias lookup table format
postconf(5), configuration parameters
master(5), generic daemon options
master(8), process manager
postlogd(8), Postfix logging
syslogd(8), system logging</pre> <h2>README FILES</h2>
<pre></pre>
<p>Use &quot;<b>postconf readme_directory</b>&quot; or &quot;<b>postconf html_directory</b>&quot; to locate this information.</p>
<pre>ADDRESS_REWRITING_README Postfix address manipulation
CONTENT_INSPECTION_README content inspection</pre> <h2>LICENSE</h2>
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
Wietse Venema
porcupine.org</pre>
