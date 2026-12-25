---
title: "postconf(5)"
name: "postconf"
section: "5"
letter: "p"
url: "/docs/linux/man/5-postconf/"
description: "postconf – Postfix configuration parameters"
---

<p>postconf – Postfix configuration parameters</p> <h2>SYNOPSIS</h2>
<pre><code>postconf parameter ...
postconf -e "parameter=value" ...</code></pre><h2>DESCRIPTION</h2><p>The Postfix main.cf configuration file specifies parameters that control the operation of the Postfix mail system. Typically the file contains only a small subset of all parameters; parameters not specified are left at their default values.</p>
<p>The general format of the main.cf file is as follows:</p>
<ul> <li>Each logical line has the form &quot;parameter = value&quot;. Whitespace around the &quot;=&quot; is ignored, as is whitespace at the end of a logical line.</li> <li>Empty lines and whitespace-only lines are ignored, as are lines whose first non-whitespace character is a `#'.</li> <li>A logical line starts with non-whitespace text. A line that starts with whitespace continues a logical line.</li> <li>A parameter value may refer to functions or other parameters.</li>
</ul> <ul> <li>The expressions &quot;$name&quot; and &quot;${name}&quot; are recursively replaced with the value of the named parameter. The parameter name must contain only characters from the set [a-zA-Z0-9_]. An undefined parameter value is replaced with the empty value.</li> <li>The expressions &quot;${name?value}&quot; and &quot;${name?{value}}&quot; are replaced with &quot;value&quot; when &quot;$name&quot; is non-empty. The parameter name must contain only characters from the set [a-zA-Z0-9_]. These forms are supported with Postfix versions &gt;= 2.2 and &gt;= 3.0, respectively.</li> <li>The expressions &quot;${name:value}&quot; and &quot;${name:{value}}&quot; are replaced with &quot;value&quot; when &quot;$name&quot; is empty. The parameter name must contain only characters from the set [a-zA-Z0-9_]. These forms are supported with Postfix versions &gt;= 2.2 and &gt;= 3.0, respectively.</li> <li>The expression &quot;${name?{value1}:{value2}}&quot; is replaced with &quot;value1&quot; when &quot;$name&quot; is non-empty, and with &quot;value2&quot; when &quot;$name&quot; is empty. The &quot;{}&quot; is required for &quot;value1&quot;, optional for &quot;value2&quot;. The parameter name must contain only characters from the set [a-zA-Z0-9_]. This form is supported with Postfix versions &gt;= 3.0.</li> <li>The first item inside &quot;${...}&quot; may be a relational expression of the form: &quot;{value3} == {value4}&quot;. Besides the &quot;==&quot; (equality) operator Postfix supports &quot;!=&quot; (inequality), &quot;&lt;&quot;, &quot;&lt;=&quot;, &quot;&gt;=&quot;, and &quot;&gt;&quot;. The comparison is numerical when both operands are all digits, otherwise the comparison is lexicographical. These forms are supported with Postfix versions &gt;= 3.0.</li> <li>The expression &quot;${name{value}}&quot; is replaced with the result from calling the function <i>name</i> with the argument <i>value</i> after stripping whitespace between the &quot;{&quot;, the value, and the &quot;}&quot;. An example is the domain_to_ascii{} function.</li> <li>Each &quot;value&quot; is subject to recursive named parameter and relational expression evaluation, except where noted.</li> <li>Whitespace before or after each &quot;{value}&quot; is ignored.</li> <li>Specify &quot;$$&quot; to produce a single &quot;$&quot; character.</li> <li>The legacy form &quot;$(...)&quot; is equivalent to the preferred form &quot;${...}&quot;.</li>
</ul> <ul> <li>When the same parameter is defined multiple times, only the last instance is remembered.</li> <li>Otherwise, the order of main.cf parameter definitions does not matter.</li>
</ul>
<p>The remainder of this document is a description of all Postfix configuration parameters. Default values are shown after the parameter name in parentheses, and can be looked up with the &quot;<b>postconf -d</b>&quot; command.</p>
<p>Note: this is not an invitation to make changes to Postfix configuration parameters. Unnecessary changes can impair the operation of the mail system.</p> <h2>2bounce_notice_recipient (default: postmaster)</h2>
<p>The recipient of undeliverable mail that cannot be returned to the sender. This feature is enabled with the notify_classes parameter.</p> <h2>access_map_defer_code (default: 450)</h2>
<p>The numerical Postfix SMTP server response code for an <b><a href="/docs/linux/man/5-access/">access</a></b>(5) map &quot;defer&quot; action, including &quot;defer_if_permit&quot; or &quot;defer_if_reject&quot;. Prior to Postfix 2.6, the response is hard-coded as &quot;450&quot;.</p>
<p>Do not change this unless you have a complete understanding of RFC 5321.</p>
<p>This feature is available in Postfix 2.6 and later.</p> <h2>access_map_reject_code (default: 554)</h2>
<p>The numerical Postfix SMTP server response code for an <b><a href="/docs/linux/man/5-access/">access</a></b>(5) map &quot;reject&quot; action.</p>
<p>Do not change this unless you have a complete understanding of RFC 5321.</p> <h2>address_verify_cache_cleanup_interval (default: 12h)</h2>
<p>The amount of time between <b><a href="/docs/linux/man/8-verify/">verify</a></b>(8) address verification database cleanup runs. This feature requires that the database supports the &quot;delete&quot; and &quot;sequence&quot; operators. Specify a zero interval to disable database cleanup.</p>
<p>After each database cleanup run, the <b><a href="/docs/linux/man/8-verify/">verify</a></b>(8) daemon logs the number of entries that were retained and dropped. A cleanup run is logged as &quot;partial&quot; when the daemon terminates early after &quot;<b>postfix</b> <b>reload</b>&quot;, &quot;<b>postfix stop</b>&quot;, or no requests for $max_idle seconds.</p>
<p>Specify a non-negative time value (an integral value plus an optional one-letter suffix that specifies the time unit). Time units: s (seconds), m (minutes), h (hours), d (days), w (weeks). The default time unit is h (hours).</p>
<p>This feature is available in Postfix 2.7.</p> <h2>address_verify_default_transport (default: $default_transport)</h2>
<p>Overrides the default_transport parameter setting for address verification probes.</p>
<p>This feature is available in Postfix 2.1 and later.</p> <h2>address_verify_local_transport (default: $local_transport)</h2>
<p>Overrides the local_transport parameter setting for address verification probes.</p>
<p>This feature is available in Postfix 2.1 and later.</p> <h2>address_verify_map (default: Postfix &gt;= 3.11: $default_cache_db_type:$data_directory/verify_cache; Postfix &lt; 3.11: btree:$data_directory/verify_cache)</h2>
<p>Lookup table for persistent address verification status storage. The table is maintained by the <b><a href="/docs/linux/man/8-verify/">verify</a></b>(8) service, and is opened before the process releases privileges.</p>
<p>The lookup table is persistent by default (Postfix 2.7 and later). Specify an empty table name to keep the information in volatile memory which is lost after &quot;<b>postfix reload</b>&quot; or &quot;<b>postfix</b> <b>stop</b>&quot;. This is the default with Postfix version 2.6 and earlier.</p>
<p>Specify a location in a file system that will not fill up. If the database becomes corrupted, the world comes to an end. To recover, delete (NOT: truncate) the file and do &quot;<b>postfix reload</b>&quot;.</p>
<p>Postfix daemon processes do not use root privileges when opening this file (Postfix 2.5 and later). The file must therefore be stored under a Postfix-owned directory such as the data_directory. As a migration aid, an attempt to open the file under a non-Postfix directory is redirected to the Postfix-owned data_directory, and a warning is logged.</p>
<p>Examples:</p>

<pre>address_verify_map = $default_cache_db_type:$data_directory/verify_cache
address_verify_map = lmdb:/var/lib/postfix/verify_cache
address_verify_map = btree:/var/lib/postfix/verify_cache</pre>
<p>This feature is available in Postfix 2.1 and later.</p> <h2>address_verify_negative_cache (default: yes)</h2>
<p>Enable caching of failed address verification probe results. When this feature is enabled, the cache may pollute quickly with garbage. When this feature is disabled, Postfix will generate an address probe for every lookup.</p>
<p>This feature is available in Postfix 2.1 and later.</p> <h2>address_verify_negative_expire_time (default: 3d)</h2>
<p>The time after which a failed probe expires from the address verification cache.</p>
<p>Specify a non-zero time value (an integral value plus an optional one-letter suffix that specifies the time unit). Time units: s (seconds), m (minutes), h (hours), d (days), w (weeks). The default time unit is d (days).</p>
<p>This feature is available in Postfix 2.1 and later.</p> <h2>address_verify_negative_refresh_time (default: 3h)</h2>
<p>The time after which a failed address verification probe needs to be refreshed.</p>
<p>Specify a non-zero time value (an integral value plus an optional one-letter suffix that specifies the time unit). Time units: s (seconds), m (minutes), h (hours), d (days), w (weeks). The default time unit is h (hours).</p>
<p>This feature is available in Postfix 2.1 and later.</p> <h2>address_verify_pending_request_limit (default: see postconf -d output)</h2>
<p>A safety limit that prevents address verification requests from overwhelming the Postfix queue. By default, the number of pending requests is limited to 1/4 of the active queue maximum size (qmgr_message_active_limit). The queue manager enforces the limit by tempfailing requests that exceed the limit. This affects only unknown addresses and inactive addresses that have expired, because the <b><a href="/docs/linux/man/8-verify/">verify</a></b>(8) daemon automatically refreshes an active address before it expires.</p>
<p>This feature is available in Postfix 3.1 and later.</p> <h2>address_verify_poll_count (default: normal: 3, overload: 1)</h2>
<p>How many times to query the <b><a href="/docs/linux/man/8-verify/">verify</a></b>(8) service for the completion of an address verification request in progress.</p>
<p>By default, the Postfix SMTP server polls the <b><a href="/docs/linux/man/8-verify/">verify</a></b>(8) service up to three times under non-overload conditions, and only once when under overload. With Postfix version 2.5 and earlier, the SMTP server always polls the <b><a href="/docs/linux/man/8-verify/">verify</a></b>(8) service up to three times by default.</p>
<p>Specify 1 to implement a crude form of greylisting, that is, always defer the first delivery request for a new address.</p>
<p>Examples:</p>

<pre># Postfix &lt;= 2.6 default
address_verify_poll_count = 3
# Poor man's greylisting
address_verify_poll_count = 1</pre>
<p>This feature is available in Postfix 2.1 and later.</p> <h2>address_verify_poll_delay (default: 3s)</h2>
<p>The delay between queries for the completion of an address verification request in progress.</p>
<p>The default polling delay is 3 seconds.</p>
<p>Specify a non-zero time value (an integral value plus an optional one-letter suffix that specifies the time unit). Time units: s (seconds), m (minutes), h (hours), d (days), w (weeks). The default time unit is s (seconds).</p>
<p>This feature is available in Postfix 2.1 and later.</p> <h2>address_verify_positive_expire_time (default: 31d)</h2>
<p>The time after which a successful probe expires from the address verification cache.</p>
<p>Specify a non-zero time value (an integral value plus an optional one-letter suffix that specifies the time unit). Time units: s (seconds), m (minutes), h (hours), d (days), w (weeks). The default time unit is d (days).</p>
<p>This feature is available in Postfix 2.1 and later.</p> <h2>address_verify_positive_refresh_time (default: 7d)</h2>
<p>The time after which a successful address verification probe needs to be refreshed. The address verification status is not updated when the probe fails (optimistic caching).</p>
<p>Specify a non-zero time value (an integral value plus an optional one-letter suffix that specifies the time unit). Time units: s (seconds), m (minutes), h (hours), d (days), w (weeks). The default time unit is d (days).</p>
<p>This feature is available in Postfix 2.1 and later.</p> <h2>address_verify_relay_transport (default: $relay_transport)</h2>
<p>Overrides the relay_transport parameter setting for address verification probes.</p>
<p>This feature is available in Postfix 2.1 and later.</p> <h2>address_verify_relayhost (default: $relayhost)</h2>
<p>Overrides the relayhost parameter setting for address verification probes. This information can be overruled with the <b><a href="/docs/linux/man/5-transport/">transport</a></b>(5) table.</p>
<p>This feature is available in Postfix 2.1 and later.</p> <h2>address_verify_sender (default: $double_bounce_sender)</h2>
<p>The sender address to use in address verification probes; prior to Postfix 2.5 the default was &quot;postmaster&quot;. To avoid problems with address probes that are sent in response to address probes, the Postfix SMTP server excludes the probe sender address from all SMTPD access blocks.</p>
<p>Specify an empty value (address_verify_sender =) or &lt;&gt; if you want to use the null sender address. Beware, some sites reject mail from &lt;&gt;, even though RFCs require that such addresses be accepted.</p>
<p>Examples:</p>

<pre>address_verify_sender = &lt;&gt;
address_verify_sender = postmaster@mydomain</pre>
<p>This feature is available in Postfix 2.1 and later.</p> <h2>address_verify_sender_dependent_default_transport_maps (default: $sender_dependent_default_transport_maps)</h2>
<p>Overrides the sender_dependent_default_transport_maps parameter setting for address verification probes.</p>
<p>This feature is available in Postfix 2.7 and later.</p> <h2>address_verify_sender_dependent_relayhost_maps (default: $sender_dependent_relayhost_maps)</h2>
<p>Overrides the sender_dependent_relayhost_maps parameter setting for address verification probes.</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>address_verify_sender_ttl (default: 0s)</h2>
<p>The time between changes in the time-dependent portion of address verification probe sender addresses. The time-dependent portion is appended to the localpart of the address specified with the address_verify_sender parameter. This feature is ignored when the probe sender addresses is the null sender, i.e. the address_verify_sender value is empty or &lt;&gt;.</p>
<p>Historically, the probe sender address was fixed. This has caused such addresses to end up on spammer mailing lists, and has resulted in wasted network and processing resources.</p>
<p>To enable time-dependent probe sender addresses, specify a non-zero time value. Specify a value of at least several hours, to avoid problems with senders that use greylisting. Avoid nice TTL values, to make the result less predictable.</p>
<p>Specify a non-negative time value (an integral value plus an optional one-letter suffix that specifies the time unit). Time units: s (seconds), m (minutes), h (hours), d (days), w (weeks). The default time unit is s (seconds).</p>
<p>This feature is available in Postfix 2.9 and later.</p> <h2>address_verify_service_name (default: verify)</h2>
<p>The name of the <b><a href="/docs/linux/man/8-verify/">verify</a></b>(8) address verification service. This service maintains the status of sender and/or recipient address verification probes, and generates probes on request by other Postfix processes.</p> <h2>address_verify_transport_maps (default: $transport_maps)</h2>
<p>Overrides the transport_maps parameter setting for address verification probes.</p>
<p>This feature is available in Postfix 2.1 and later.</p> <h2>address_verify_virtual_transport (default: $virtual_transport)</h2>
<p>Overrides the virtual_transport parameter setting for address verification probes.</p>
<p>This feature is available in Postfix 2.1 and later.</p> <h2>alias_database (default: see postconf -d output)</h2>
<p>The alias databases for <b><a href="/docs/linux/man/8-local/">local</a></b>(8) delivery that are updated with &quot;<b>newaliases</b>&quot; or with &quot;<b>sendmail -bi</b>&quot;.</p>
<p>This is a separate configuration parameter because not all the tables specified with $alias_maps have to be local files.</p>
<p>Examples:</p>

<pre>alias_database = $default_database_type:/etc/aliases
alias_database = lmdb:/etc/aliases
alias_database = lmdb:/etc/mail/aliases</pre>
<p>Instead of lmdb:, some systems use cdb:, hash:, or dbm:.</p> <h2>alias_maps (default: see postconf -d output)</h2>
<p>Optional lookup tables that are searched only with an email address localpart (no domain) and that apply only to <b><a href="/docs/linux/man/8-local/">local</a></b>(8) recipients; this is unlike virtual_alias_maps that are often searched with a full email address (including domain) and that apply to all recipients: <b><a href="/docs/linux/man/8-local/">local</a></b>(8), virtual, and remote. The alias_maps table format and lookups are documented in <b><a href="/docs/linux/man/5-aliases/">aliases</a></b>(5). For an overview of Postfix address manipulations see the ADDRESS_REWRITING_README document.</p>
<p>Specify zero or more &quot;type:name&quot; lookup tables, separated by whitespace or comma. Tables will be searched in the specified order until a match is found. Note: these lookups are recursive.</p>
<p>The default list is system dependent. On systems with NIS, the default is to search the local alias database, then the NIS alias database.</p>
<p>The <b><a href="/docs/linux/man/8-local/">local</a></b>(8) delivery agent disallows regular expression substitution of $1 etc. in alias_maps, because that would open a security hole.</p>
<p>The <b><a href="/docs/linux/man/8-local/">local</a></b>(8) delivery agent will silently ignore requests to use the <b><a href="/docs/linux/man/8-proxymap/">proxymap</a></b>(8) server within alias_maps. Instead it will open the table directly. Before Postfix version 2.2, the <b><a href="/docs/linux/man/8-local/">local</a></b>(8) delivery agent will terminate with a fatal error.</p>
<p>Examples:</p>

<pre>alias_maps = $default_database_type:/etc/aliases, nis:mail.aliases
alias_maps = $default_database_type:/etc/aliases
alias_maps = lmdb:/etc/mail/aliases
alias_maps = lmdb:/etc/aliases</pre>
<p>Instead of lmdb:, some systems use cdb:, hash:, or dbm:.</p>
<p>Execute the command &quot;postalias <i>/path/to/aliases</i>&quot; after you change the aliases file, to (re)build a default-type indexed file. Execute &quot;postalias <i>type:/path/to/aliases</i>&quot; to specify an explicit type.</p>
<p>The default indexed file type is configured with the default_database_type parameter. To list available explicit types, execute the command &quot;postconf -m&quot;.</p>
<p>Configuration changes will become visible after a minute or so. Use &quot;postfix reload&quot; to eliminate the delay.</p> <h2>allow_mail_to_commands (default: alias, forward)</h2>
<p>Restrict <b><a href="/docs/linux/man/8-local/">local</a></b>(8) mail delivery to external commands. The default is to disallow delivery to &quot;|command&quot; in :include: files (see <b><a href="/docs/linux/man/5-aliases/">aliases</a></b>(5) for the text that defines this terminology).</p>
<p>Specify zero or more of: <b>alias</b>, <b>forward</b> or <b>include</b>, in order to allow commands in <b><a href="/docs/linux/man/5-aliases/">aliases</a></b>(5), .forward files or in :include: files, respectively.</p>
<p>Example:</p>

<pre>allow_mail_to_commands = alias,forward,include</pre> <h2>allow_mail_to_files (default: alias, forward)</h2>
<p>Restrict <b><a href="/docs/linux/man/8-local/">local</a></b>(8) mail delivery to external files. The default is to disallow &quot;/file/name&quot; destinations in :include: files (see <b><a href="/docs/linux/man/5-aliases/">aliases</a></b>(5) for the text that defines this terminology).</p>
<p>Specify zero or more of: <b>alias</b>, <b>forward</b> or <b>include</b>, in order to allow &quot;/file/name&quot; destinations in <b><a href="/docs/linux/man/5-aliases/">aliases</a></b>(5), .forward files and in :include: files, respectively.</p>
<p>Example:</p>

<pre>allow_mail_to_files = alias,forward,include</pre> <h2>allow_min_user (default: no)</h2>
<p>Allow a sender or recipient address to have `-' as the first character. By default, this is not allowed, to avoid accidents with software that passes email addresses via the command line. Such software would not be able to distinguish a malicious address from a bona fide command-line option. Although this can be prevented by inserting a &quot;--&quot; option terminator into the command line, this is difficult to enforce consistently and globally.</p>
<p>As of Postfix version 2.5, this feature is implemented by trivial-<b>rewrite</b>(8). With earlier versions this feature was implemented by <b><a href="/docs/linux/man/8-qmgr/">qmgr</a></b>(8) and was limited to recipient addresses only.</p> <h2>allow_percent_hack (default: yes)</h2>
<p>Enable the rewriting of the form &quot;user%domain&quot; to &quot;user@domain&quot;. This is enabled by default.</p>
<p>Note: as of Postfix version 2.2, message header address rewriting happens only when one of the following conditions is true:</p>
<ul> <li>The message is received with the Postfix <b><a href="/docs/linux/man/1-sendmail/">sendmail</a></b>(1) command,</li> <li>The message is received from a network client that matches $local_header_rewrite_clients,</li> <li>The message is received from the network, and the remote_header_rewrite_domain parameter specifies a non-empty value.</li>
</ul>
<p>To get the behavior before Postfix version 2.2, specify &quot;local_header_rewrite_clients = static:all&quot;.</p>
<p>Example:</p>

<pre>allow_percent_hack = no</pre> <h2>allow_srv_lookup_fallback (default: no)</h2>
<p>When SRV record lookup fails or no SRV record exists, fall back to MX or IP address lookup as if SRV record lookup was not enabled.</p>
<p>This feature is available in Postfix 3.8 and later.</p> <h2>allow_untrusted_routing (default: no)</h2>
<p>Forward mail with sender-specified routing (user[@%!]remote[@%!]site) from untrusted clients to destinations matching $relay_domains.</p>
<p>By default, this feature is turned off. This closes a nasty open relay loophole where a backup MX host can be tricked into forwarding junk mail to a primary MX host which then spams it out to the world.</p>
<p>This parameter also controls if non-local addresses with sender-specified routing can match Postfix access tables. By default, such addresses cannot match Postfix access tables, because the address is ambiguous.</p> <h2>alternate_config_directories (default: empty)</h2>
<p>A list of non-default Postfix configuration directories that may be specified with &quot;-c config_directory&quot; on the command line (in the case of <b><a href="/docs/linux/man/1-sendmail/">sendmail</a></b>(1), with the &quot;-C&quot; option), or via the MAIL_CONFIG environment parameter.</p>
<p>This list must be specified in the default Postfix main.cf file, and will be used by set-gid Postfix commands such as <b><a href="/docs/linux/man/1-postqueue/">postqueue</a></b>(1) and <b><a href="/docs/linux/man/1-postdrop/">postdrop</a></b>(1).</p>
<p>Specify absolute pathnames, separated by comma or space. Note: $name expansion is not supported.</p> <h2>always_add_missing_headers (default: no)</h2>
<p>Always add (Resent-) From:, To:, Date: or Message-ID: headers when not present. Postfix 2.6 and later add these headers only when clients match the local_header_rewrite_clients parameter setting. Earlier Postfix versions always add these headers; this may break DKIM signatures that cover non-existent headers. The undisclosed_recipients_header parameter setting determines whether a To: header will be added.</p> <h2>always_bcc (default: empty)</h2>
<p>Optional address that receives a &quot;blind carbon copy&quot; of each message that is received by the Postfix mail system.</p>
<p>Note: with Postfix 2.3 and later the BCC address is added as if it was specified with NOTIFY=NONE. The sender will not be notified when the BCC address is undeliverable, as long as all down-stream software implements RFC 3461.</p>
<p>Note: with Postfix 2.2 and earlier the sender will be notified when the BCC address is undeliverable.</p>
<p>Note: automatic BCC recipients are produced only for new mail. To avoid mailer loops, automatic BCC recipients are not generated after Postfix forwards mail internally, or after Postfix generates mail itself.</p>
<p>Note: automatic BCC recipients are subject to address canonicalization (add missing domain), canonical_maps, masquerade_domains, and virtual_alias_maps.</p> <h2>anvil_rate_time_unit (default: 60s)</h2>
<p>The time unit over which client connection rates and other rates are calculated.</p>
<p>This feature is implemented by the <b><a href="/docs/linux/man/8-anvil/">anvil</a></b>(8) service which is available in Postfix version 2.2 and later.</p>
<p>The default interval is relatively short. Because of the high frequency of updates, the <b><a href="/docs/linux/man/8-anvil/">anvil</a></b>(8) server uses volatile memory only. Thus, information is lost whenever the process terminates.</p>
<p>Specify a non-zero time value (an integral value plus an optional one-letter suffix that specifies the time unit). Time units: s (seconds), m (minutes), h (hours), d (days), w (weeks). The default time unit is s (seconds).</p> <h2>anvil_status_update_time (default: 600s)</h2>
<p>How frequently the <b><a href="/docs/linux/man/8-anvil/">anvil</a></b>(8) connection and rate limiting server logs peak usage information.</p>
<p>Specify a non-zero time value (an integral value plus an optional one-letter suffix that specifies the time unit). Time units: s (seconds), m (minutes), h (hours), d (days), w (weeks). The default time unit is s (seconds).</p>
<p>This feature is available in Postfix 2.2 and later.</p> <h2>append_at_myorigin (default: yes)</h2>
<p>With locally submitted mail, append the string &quot;@$myorigin&quot; to mail addresses without domain information. With remotely submitted mail, append the string &quot;@$remote_header_rewrite_domain&quot; instead.</p>
<p>Note 1: this feature is enabled by default and must not be turned off. Postfix does not support domain-less addresses.</p>
<p>Note 2: with Postfix version 2.2, message header address rewriting happens only when one of the following conditions is true:</p>
<ul> <li>The message is received with the Postfix <b><a href="/docs/linux/man/1-sendmail/">sendmail</a></b>(1) command,</li> <li>The message is received from a network client that matches $local_header_rewrite_clients,</li> <li>The message is received from the network, and the remote_header_rewrite_domain parameter specifies a non-empty value.</li>
</ul>
<p>To get the behavior before Postfix version 2.2, specify &quot;local_header_rewrite_clients = static:all&quot;.</p> <h2>append_dot_mydomain (default: Postfix &gt;= 3.0: no, Postfix &lt; 3.0: yes)</h2>
<p>With locally submitted mail, append the string &quot;.$mydomain&quot; to addresses that have no &quot;.domain&quot; information. With remotely submitted mail, append the string &quot;.$remote_header_rewrite_domain&quot; instead.</p>
<p>Note 1: When disabled (Postfix 3.0 and later), users will not be able to send mail to &quot;user@partialdomainname&quot; but will have to specify full domain names instead.</p>
<p>Note 2: with Postfix version 2.2, message header address rewriting happens only when one of the following conditions is true:</p>
<ul> <li>The message is received with the Postfix <b><a href="/docs/linux/man/1-sendmail/">sendmail</a></b>(1) command,</li> <li>The message is received from a network client that matches $local_header_rewrite_clients,</li> <li>The message is received from the network, and the remote_header_rewrite_domain parameter specifies a non-empty value.</li>
</ul>
<p>To get the behavior before Postfix version 2.2, specify &quot;local_header_rewrite_clients = static:all&quot;.</p> <h2>application_event_drain_time (default: 100s)</h2>
<p>How long the <b><a href="/docs/linux/man/1-postkick/">postkick</a></b>(1) command waits for a request to enter the Postfix daemon process input buffer before giving up.</p>
<p>Specify a non-zero time value (an integral value plus an optional one-letter suffix that specifies the time unit). Time units: s (seconds), m (minutes), h (hours), d (days), w (weeks). The default time unit is s (seconds).</p>
<p>This feature is available in Postfix 2.1 and later.</p> <h2>authorized_flush_users (default: static:anyone)</h2>
<p>List of users who are authorized to flush the queue.</p>
<p>By default, all users are allowed to flush the queue. Access is always granted if the invoking user is the super-user or the $mail_owner user. Otherwise, the real UID of the process is looked up in the system password file, and access is granted only if the corresponding login name is on the access list. The username &quot;unknown&quot; is used for processes whose real UID is not found in the password file.</p>
<p>Specify a list of user names, &quot;/file/name&quot; or &quot;type:table&quot; patterns, separated by commas and/or whitespace. The list is matched left to right, and the search stops on the first match. A &quot;/file/name&quot; pattern is replaced by its contents; a &quot;type:table&quot; lookup table is matched when a name matches a lookup key (the lookup result is ignored). Continue long lines by starting the next line with whitespace. Specify &quot;!pattern&quot; to exclude a name from the list. The form &quot;!/file/name&quot; is supported only in Postfix version 2.4 and later.</p>
<p>This feature is available in Postfix 2.2 and later.</p> <h2>authorized_mailq_users (default: static:anyone)</h2>
<p>List of users who are authorized to view the queue.</p>
<p>By default, all users are allowed to view the queue. Access is always granted if the invoking user is the super-user or the $mail_owner user. Otherwise, the real UID of the process is looked up in the system password file, and access is granted only if the corresponding login name is on the access list. The username &quot;unknown&quot; is used for processes whose real UID is not found in the password file.</p>
<p>Specify a list of user names, &quot;/file/name&quot; or &quot;type:table&quot; patterns, separated by commas and/or whitespace. The list is matched left to right, and the search stops on the first match. A &quot;/file/name&quot; pattern is replaced by its contents; a &quot;type:table&quot; lookup table is matched when a name matches a lookup key (the lookup result is ignored). Continue long lines by starting the next line with whitespace. Specify &quot;!pattern&quot; to exclude a user name from the list. The form &quot;!/file/name&quot; is supported only in Postfix version 2.4 and later.</p>
<p>This feature is available in Postfix 2.2 and later.</p> <h2>authorized_submit_users (default: static:anyone)</h2>
<p>List of users who are authorized to submit mail with the <b><a href="/docs/linux/man/1-sendmail/">sendmail</a></b>(1) command (and with the privileged <b><a href="/docs/linux/man/1-postdrop/">postdrop</a></b>(1) helper command).</p>
<p>By default, all users are allowed to submit mail. Otherwise, the real UID of the process is looked up in the system password file, and access is granted only if the corresponding login name is on the access list. The username &quot;unknown&quot; is used for processes whose real UID is not found in the password file. To deny mail submission access to all users specify an empty list.</p>
<p>Specify a list of user names, &quot;/file/name&quot; or &quot;type:table&quot; patterns, separated by commas and/or whitespace. The list is matched left to right, and the search stops on the first match. A &quot;/file/name&quot; pattern is replaced by its contents; a &quot;type:table&quot; lookup table is matched when a name matches a lookup key (the lookup result is ignored). Continue long lines by starting the next line with whitespace. Specify &quot;!pattern&quot; to exclude a user name from the list. The form &quot;!/file/name&quot; is supported only in Postfix version 2.4 and later.</p>
<p>Example:</p>

<pre>authorized_submit_users = !www, static:all</pre>
<p>This feature is available in Postfix 2.2 and later.</p> <h2>authorized_verp_clients (default: $mynetworks)</h2>
<p>What remote SMTP clients are allowed to specify the XVERP command. This command requests that mail be delivered one recipient at a time with a per recipient return address.</p>
<p>By default, only trusted clients are allowed to specify XVERP.</p>
<p>This parameter was introduced with Postfix version 1.1. Postfix version 2.1 renamed this parameter to smtpd_authorized_verp_clients and changed the default to none.</p>
<p>Specify a list of network/netmask patterns, separated by commas and/or whitespace. The mask specifies the number of bits in the network part of a host address. You can also specify hostnames or .domain names (the initial dot causes the domain to match any name below it), &quot;/file/name&quot; or &quot;type:table&quot; patterns. A &quot;/file/name&quot; pattern is replaced by its contents; a &quot;type:table&quot; lookup table is matched when a table entry matches a lookup string (the lookup result is ignored). Continue long lines by starting the next line with whitespace. Specify &quot;!pattern&quot; to exclude an address or network block from the list. The form &quot;!/file/name&quot; is supported only in Postfix version 2.4 and later.</p>
<p>Note: IP version 6 address information must be specified inside [] in the authorized_verp_clients value, and in files specified with &quot;/file/name&quot;. IP version 6 addresses contain the &quot;:&quot; character, and would otherwise be confused with a &quot;type:table&quot; pattern.</p> <h2>backwards_bounce_logfile_compatibility (default: yes)</h2>
<p>Produce additional <b><a href="/docs/linux/man/8-bounce/">bounce</a></b>(8) logfile records that can be read by Postfix versions before 2.0. The current and more extensible &quot;name = value&quot; format is needed in order to implement more sophisticated functionality.</p>
<p>This feature is available in Postfix 2.1 and later.</p> <h2>berkeley_db_create_buffer_size (default: 16777216)</h2>
<p>The per-table I/O buffer size for programs that create Berkeley DB hash or btree tables. Specify a byte count.</p>
<p>This feature is available in Postfix 2.0 and later.</p> <h2>berkeley_db_read_buffer_size (default: 131072)</h2>
<p>The per-table I/O buffer size for programs that read Berkeley DB hash or btree tables. Specify a byte count.</p>
<p>This feature is available in Postfix 2.0 and later.</p> <h2>best_mx_transport (default: empty)</h2>
<p>Where the Postfix SMTP client should deliver mail when it detects a &quot;mail loops back to myself&quot; error condition. This happens when the local MTA is the best SMTP mail exchanger for a destination not listed in $mydestination, $inet_interfaces, $proxy_interfaces, $virtual_alias_domains, or $virtual_mailbox_domains. By default, the Postfix SMTP client returns such mail as undeliverable.</p>
<p>Specify, for example, &quot;best_mx_transport = local&quot; to pass the mail from the Postfix SMTP client to the <b><a href="/docs/linux/man/8-local/">local</a></b>(8) delivery agent. You can specify any message delivery &quot;transport&quot; or &quot;transport:nexthop&quot; that is defined in the master.cf file. See the <b><a href="/docs/linux/man/5-transport/">transport</a></b>(5) manual page for the syntax and meaning of &quot;transport&quot; or &quot;transport:nexthop&quot;.</p>
<p>However, this feature is expensive because it ties up a Postfix SMTP client process while the <b><a href="/docs/linux/man/8-local/">local</a></b>(8) delivery agent is doing its work. It is more efficient (for Postfix) to list all hosted domains in a table or database.</p> <h2>biff (default: yes)</h2>
<p>Whether or not to use the local biff service. This service sends &quot;new mail&quot; notifications to users who have requested new mail notification with the UNIX command &quot;biff y&quot;.</p>
<p>For compatibility reasons this feature is on by default. On systems with lots of interactive users, the biff service can be a performance drain. Specify &quot;biff = no&quot; in main.cf to disable.</p> <h2>body_checks (default: empty)</h2>
<p>Optional lookup tables for content inspection as specified in the <b><a href="/docs/linux/man/5-body_checks/">body_checks</a></b>(5) manual page.</p>
<p>Note: with Postfix versions before 2.0, these rules inspect all content after the primary message headers.</p> <h2>body_checks_size_limit (default: 51200)</h2>
<p>How much text in a message body segment (or attachment, if you prefer to use that term) is subjected to body_checks inspection. The amount of text is limited to avoid scanning huge attachments.</p>
<p>This feature is available in Postfix 2.0 and later.</p> <h2>bounce_notice_recipient (default: postmaster)</h2>
<p>The recipient of postmaster notifications with the message headers of mail that Postfix did not deliver and of SMTP conversation transcripts of mail that Postfix did not receive. This feature is enabled with the notify_classes parameter.</p> <h2>bounce_queue_lifetime (default: 5d)</h2>
<p>Consider a bounce message as undeliverable, when delivery fails with a temporary error, and the time in the queue has reached the bounce_queue_lifetime limit. By default, this limit is the same as for regular mail.</p>
<p>Specify a non-negative time value (an integral value plus an optional one-letter suffix that specifies the time unit). Time units: s (seconds), m (minutes), h (hours), d (days), w (weeks). The default time unit is d (days).</p>
<p>Specify 0 when mail delivery should be tried only once.</p>
<p>This feature is available in Postfix 2.1 and later.</p> <h2>bounce_service_name (default: bounce)</h2>
<p>The name of the <b><a href="/docs/linux/man/8-bounce/">bounce</a></b>(8) service. This service maintains a record of failed delivery attempts and generates non-delivery notifications.</p>
<p>This feature is available in Postfix 2.0 and later.</p> <h2>bounce_size_limit (default: 50000)</h2>
<p>The maximal amount of original message text that is sent in a non-delivery notification. Specify a byte count. A message is returned as either message/rfc822 (the complete original) or as text/rfc822-headers (the headers only). With Postfix version 2.4 and earlier, a message is always returned as message/rfc822 and is truncated when it exceeds the size limit.</p>
<p>Notes:</p>
<ul> <li>If you increase this limit, then you should increase the mime_nesting_limit value proportionally.</li> <li>Be careful when making changes. Excessively large values will result in the loss of non-delivery notifications, when a bounce message size exceeds a local or remote MTA's message size limit.</li>
</ul> <h2>bounce_template_file (default: empty)</h2>
<p>Pathname of a configuration file with bounce message templates. These override the built-in templates of delivery status notification (DSN) messages for undeliverable mail, delayed mail, successful delivery, or delivery verification. The <b><a href="/docs/linux/man/5-bounce/">bounce</a></b>(5) manual page describes how to edit and test template files.</p>
<p>Template message body text may contain $name references to Postfix configuration parameters. The result of $name expansion can be previewed with &quot;<b>postconf -b </b><i>file_name</i>&quot; before the file is placed into the Postfix configuration directory.</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>broken_sasl_auth_clients (default: no)</h2>
<p>Enable interoperability with remote SMTP clients that implement an obsolete version of the AUTH command (RFC 4954). Examples of such clients are MicroSoft Outlook Express version 4 and MicroSoft Exchange version 5.0.</p>
<p>Specify &quot;broken_sasl_auth_clients = yes&quot; to have Postfix advertise AUTH support in a non-standard way.</p> <h2>canonical_classes (default: envelope_sender, envelope_recipient, header_sender, header_recipient)</h2>
<p>What addresses are subject to canonical_maps address mapping. By default, canonical_maps address mapping is applied to envelope sender and recipient addresses, and to header sender and header recipient addresses.</p>
<p>Specify one or more of: envelope_sender, envelope_recipient, header_sender, header_recipient</p>
<p>This feature is available in Postfix 2.2 and later.</p> <h2>canonical_maps (default: empty)</h2>
<p>Optional address mapping lookup tables for message headers and envelopes. The mapping is applied to both sender and recipient addresses, in both envelopes and in headers, as controlled with the canonical_classes parameter. This is typically used to clean up dirty addresses from legacy mail systems, or to replace login names by Firstname.Lastname. The table format and lookups are documented in <b><a href="/docs/linux/man/5-canonical/">canonical</a></b>(5). For an overview of Postfix address manipulations see the ADDRESS_REWRITING_README document.</p>
<p>Specify zero or more &quot;type:name&quot; lookup tables, separated by whitespace or comma. Tables will be searched in the specified order until a match is found. Note: these lookups are recursive.</p>
<p>Note: with Postfix version 2.2, message header address mapping happens only when message header address rewriting is enabled:</p>
<ul> <li>The message is received with the Postfix <b><a href="/docs/linux/man/1-sendmail/">sendmail</a></b>(1) command,</li> <li>The message is received from a network client that matches $local_header_rewrite_clients,</li> <li>The message is received from the network, and the remote_header_rewrite_domain parameter specifies a non-empty value.</li>
</ul>
<p>To get the behavior before Postfix version 2.2, specify &quot;local_header_rewrite_clients = static:all&quot;.</p>
<p>Examples:</p>

<pre>canonical_maps = lmdb:/etc/postfix/canonical</pre>
<p>Instead of lmdb:, some systems use cdb:, hash:, or dbm:.</p>
<p>Execute the command &quot;postmap /etc/postfix/canonical&quot; after you change the canonical file, to (re)build a default-type indexed file. Execute &quot;postmap <i>type</i>:/etc/postfix/canonical&quot; to specify an explicit type.</p>
<p>The default indexed file type is configured with the default_database_type parameter. To list available explicit types, execute the command &quot;postconf -m&quot;.</p>
<p>Configuration changes will become visible after a minute or so. Use &quot;postfix reload&quot; to eliminate the delay.</p> <h2>cleanup_replace_stray_cr_lf (default: yes)</h2>
<p>Replace each stray &lt;CR&gt; or &lt;LF&gt; character in message content with a space character, to prevent outbound SMTP smuggling, and to make the evaluation of Postfix-added DKIM or other signatures independent from how a remote mail server handles such characters.</p>
<p>SMTP does not allow such characters unless they are part of a &lt;CR&gt;&lt;LF&gt; sequence, and different mail systems handle such stray characters in an implementation-dependent manner. Stray &lt;CR&gt; or &lt;LF&gt; characters could be used for outbound SMTP smuggling, where an attacker uses a Postfix server to send message content with a non-standard End-of-DATA sequence that triggers inbound SMTP smuggling at a remote SMTP server.</p>
<p>The replacement happens before all other content management, and before Postfix may add a DKIM etc. signature; if the signature were created first, the replacement could invalidate the signature.</p>
<p>In addition to preventing SMTP smuggling, replacing stray &lt;CR&gt; or &lt;LF&gt; characters ensures that the result of signature validation by later mail system will not depend on how that mail system handles those stray characters in an implementation-dependent manner.</p>
<p>Note: this feature is disabled with &quot;receive_override_options = no_header_body_checks&quot;.</p>
<p>This feature is available in Postfix &gt;= 3.9, 3.8.5, 3.7.10, 3.6.14, and 3.5.24.</p> <h2>cleanup_service_name (default: cleanup)</h2>
<p>The name of the <b><a href="/docs/linux/man/8-cleanup/">cleanup</a></b>(8) service. This service rewrites addresses into the standard form, and performs <b><a href="/docs/linux/man/5-canonical/">canonical</a></b>(5) address mapping and <b><a href="/docs/linux/man/5-virtual/">virtual</a></b>(5) aliasing.</p>
<p>This feature is available in Postfix 2.0 and later.</p> <h2>command_directory (default: see postconf -d output)</h2>
<p>The location of all postfix administrative commands.</p> <h2>command_execution_directory (default: empty)</h2>
<p>The <b><a href="/docs/linux/man/8-local/">local</a></b>(8) delivery agent working directory for delivery to external commands. Failure to change directory causes the delivery to be deferred.</p>
<p>The command_execution_directory value is not subject to Postfix configuration parameter $name expansion. Instead, the following $name expansions are done on command_execution_directory before the directory is used. Expansion happens in the context of the delivery request. The result of $name expansion is filtered with the character set that is specified with the execution_directory_expansion_filter parameter.</p>
<dl> 
<dt><b>$user</b></dt> 
<dd>The recipient's username.</dd> 
<dt><b>$shell</b></dt> 
<dd>The recipient's login shell pathname.</dd> 
<dt><b>$home</b></dt> 
<dd>The recipient's home directory.</dd> 
<dt><b>$recipient</b></dt> 
<dd>The full recipient address.</dd> 
<dt><b>$extension</b></dt> 
<dd>The optional recipient address extension.</dd> 
<dt><b>$domain</b></dt> 
<dd>The recipient domain.</dd> 
<dt><b>$local</b></dt> 
<dd>The entire recipient localpart.</dd> 
<dt><b>$recipient_delimiter</b></dt> 
<dd>The address extension delimiter that was found in the recipient address (Postfix 2.11 and later), or the system-wide recipient address extension delimiter (Postfix 2.10 and earlier).</dd> 
<dt><b>${name?value}</b></dt> 
 
<dt><b>${name?{value}}</b> (Postfix &gt;= 3.0)</dt> 
<dd>Expands to <i>value</i> when <i>$name</i> is non-empty.</dd> 
<dt><b>${name:value}</b></dt> 
 
<dt><b>${name:{value}}</b> (Postfix &gt;= 3.0)</dt> 
<dd>Expands to <i>value</i> when <i>$name</i> is empty.</dd> 
<dt><b>${name?{value1}:{value2}}</b> (Postfix &gt;= 3.0)</dt> 
<dd>Expands to <i>value1</i> when <i>$name</i> is non-empty, <i>value2</i> otherwise.</dd>
</dl>
<p>Instead of $name you can also specify ${name} or $(name).</p>
<p>This feature is available in Postfix 2.2 and later.</p> <h2>command_expansion_filter (default: see postconf -d output)</h2>
<p>Restrict the characters that the <b><a href="/docs/linux/man/8-local/">local</a></b>(8) delivery agent allows in $name expansions of $mailbox_command and $command_execution_directory. Characters outside the allowed set are replaced by underscores.</p> <h2>command_time_limit (default: 1000s)</h2>
<p>Time limit for delivery to external commands. This limit is used by the <b><a href="/docs/linux/man/8-local/">local</a></b>(8) delivery agent, and is the default time limit for delivery by the <b><a href="/docs/linux/man/8-pipe/">pipe</a></b>(8) delivery agent.</p>
<p>Note: if you set this time limit to a large value you must update the global ipc_timeout parameter as well.</p> <h2>compatibility_level (default: 0)</h2>
<p>A safety net that causes Postfix to run with backwards-compatible default settings after an upgrade to a newer Postfix version.</p>
<p>With backwards compatibility turned on (the main.cf compatibility_level value is less than the Postfix built-in value), Postfix looks for settings that are left at their implicit default value, and logs a message when a backwards-compatible default setting is required.</p>

<pre>using backwards-compatible default setting <i>name=value</i>
    to [accept a specific client request]

using backwards-compatible default setting <i>name=value</i>
    to [enable specific Postfix behavior]</pre><p>See COMPATIBILITY_README for specific message details. If such a message is logged in the context of a legitimate request, the system administrator should make the backwards-compatible setting permanent in main.cf or master.cf, for example:</p>

<pre># <b>postconf</b> <i>name=value</i>
# <b>postfix reload</b></pre><p>When no more backwards-compatible settings need to be made permanent, the administrator should turn off backwards compatibility by updating the compatibility_level setting in main.cf:</p>

<pre># <b>postconf compatibility_level=</b><i>N</i>
# <b>postfix reload</b></pre><p>For <i>N</i> specify the number that is logged in your <b><a href="/docs/linux/man/1-postfix/">postfix</a></b>(1) warning message:</p>

<pre>warning: To disable backwards compatibility use &quot;postconf
    compatibility_level=<i>N</i>&quot; and &quot;postfix reload&quot;</pre><p>Starting with Postfix version 3.6, the compatibility level in the above warning message is the Postfix version that introduced the last incompatible change. The level is formatted as <i>major.minor.patch</i>, where <i>patch</i> is usually omitted and defaults to zero. Earlier compatibility levels are 0, 1 and 2.</p>
<p>NOTE: this also introduces support for the &quot;&lt;level&quot;, &quot;&lt;=level&quot;, and other operators to compare compatibility levels. With the standard operators &quot;&lt;&quot;, &quot;&lt;=&quot;, etc., compatibility level &quot;3.10&quot; would be smaller than &quot;3.9&quot; which is undesirable.</p>
<p>This feature is available in Postfix 3.0 and later.</p> <h2>config_directory (default: see postconf -d output)</h2>
<p>The default location of the Postfix main.cf and master.cf configuration files. This can be overruled via the following mechanisms:</p>
<ul> <li>The MAIL_CONFIG environment variable (daemon processes and commands).</li> <li>The &quot;-c&quot; command-line option (commands only).</li>
</ul>
<p>With Postfix commands that run with set-gid privileges, a config_directory override either requires root privileges, or it requires that the directory is listed with the alternate_config_directories parameter in the default main.cf file.</p> <h2>confirm_delay_cleared (default: no)</h2>
<p>After sending a &quot;your message is delayed&quot; notification, inform the sender when the delay clears up. This can result in a sudden burst of notifications at the end of a prolonged network outage, and is therefore disabled by default.</p>
<p>See also: delay_warning_time.</p>
<p>This feature is available in Postfix 3.0 and later.</p> <h2>connection_cache_protocol_timeout (default: 5s)</h2>
<p>Time limit for connection cache connect, send or receive operations. The time limit is enforced in the client.</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>connection_cache_service_name (default: scache)</h2>
<p>The name of the <b><a href="/docs/linux/man/8-scache/">scache</a></b>(8) connection cache service. This service maintains a limited pool of cached sessions.</p>
<p>This feature is available in Postfix 2.2 and later.</p> <h2>connection_cache_status_update_time (default: 600s)</h2>
<p>How frequently the <b><a href="/docs/linux/man/8-scache/">scache</a></b>(8) server logs usage statistics with connection cache hit and miss rates for logical destinations and for physical endpoints.</p> <h2>connection_cache_ttl_limit (default: 2s)</h2>
<p>The maximal time-to-live value that the <b><a href="/docs/linux/man/8-scache/">scache</a></b>(8) connection cache server allows. Requests that specify a larger TTL will be stored with the maximum allowed TTL. The purpose of this additional control is to protect the infrastructure against careless people. The cache TTL is already bounded by $max_idle.</p> <h2>content_filter (default: empty)</h2>
<p>After the message is queued, send the entire message to the specified <i>transport:destination</i>. The <i>transport</i> name specifies the first field of a mail delivery agent definition in master.cf; the syntax of the next-hop <i>destination</i> is described in the manual page of the corresponding delivery agent. More information about external content filters is in the Postfix FILTER_README file.</p>
<p>Notes:</p>
<ul> <li>This setting has lower precedence than a FILTER action that is specified in an <b><a href="/docs/linux/man/5-access/">access</a></b>(5), <b><a href="/docs/linux/man/5-header_checks/">header_checks</a></b>(5) or <b><a href="/docs/linux/man/5-body_checks/">body_checks</a></b>(5) table.</li> <li>The meaning of an empty next-hop filter <i>destination</i> is version dependent. Postfix 2.7 and later will use the recipient domain; earlier versions will use $myhostname. Specify &quot;default_filter_nexthop = $myhostname&quot; for compatibility with Postfix 2.6 or earlier, or specify a content_filter value with an explicit next-hop <i>destination</i>.</li>
</ul> <h2>cyrus_sasl_config_path (default: empty)</h2>
<p>Search path for Cyrus SASL application configuration files, currently used only to locate the $smtpd_sasl_path.conf file. Specify zero or more directories separated by a colon character, or an empty value to use Cyrus SASL's built-in search path.</p>
<p>Note: some Debian-based Postfix distributions ignore the &quot;cyrus_sasl_config_path&quot; parameter setting, and force Postfix to open the file &lt;code&gt;/etc/postfix/sasl/smtpd.conf&lt;/code&gt;.</p>
<p>This feature is available in Postfix 2.5 and later when compiled with Cyrus SASL 2.1.22 or later.</p> <h2>daemon_directory (default: see postconf -d output)</h2>
<p>The directory with Postfix support programs and daemon programs. These should not be invoked directly by humans. The directory must be owned by root.</p> <h2>daemon_table_open_error_is_fatal (default: no)</h2>
<p>How a Postfix daemon process handles errors while opening lookup tables: gradual degradation or immediate termination.</p>
<dl> 
<dt><b> no </b> (default)</dt> 
<dd>Gradual degradation: a daemon process logs a message of type &quot;error&quot; and continues execution with reduced functionality. Features that do not depend on the unavailable table will work normally, while features that depend on the table will result in a type &quot;warning&quot; message. <br/> When the notify_classes parameter value contains the &quot;data&quot; class, the Postfix SMTP server and client will report transcripts of sessions with an error because a table is unavailable.</dd> 
<dt><b> yes </b> (historical behavior)</dt> 
<dd>Immediate termination: a daemon process logs a type &quot;fatal&quot; message and terminates immediately. This option reduces the number of possible code paths through Postfix, and may therefore be slightly more secure than the default.</dd>
</dl>
<p>For the sake of sanity, the number of type &quot;error&quot; messages is limited to 13 over the lifetime of a daemon process.</p>
<p>This feature is available in Postfix 2.9 and later.</p> <h2>daemon_timeout (default: 18000s)</h2>
<p>How much time a Postfix daemon process may take to handle a request before it is terminated by a built-in watchdog timer.</p>
<p>Specify a non-zero time value (an integral value plus an optional one-letter suffix that specifies the time unit). Time units: s (seconds), m (minutes), h (hours), d (days), w (weeks). The default time unit is s (seconds).</p> <h2>data_directory (default: see postconf -d output)</h2>
<p>The directory with Postfix-writable data files (for example: caches, pseudo-random numbers). This directory must be owned by the mail_owner account, and must not be shared with non-Postfix software.</p>
<p>This feature is available in Postfix 2.5 and later.</p> <h2>debug_peer_level (default: 2)</h2>
<p>The increment in verbose logging level when a nexthop destination, remote client or server name or network address matches a pattern given with the debug_peer_list parameter.</p>
<p>Per-nexthop debug logging is available in Postfix 3.6 and later.</p> <h2>debug_peer_list (default: empty)</h2>
<p>Optional list of nexthop destination, remote client or server name or network address patterns that, if matched, cause the verbose logging level to increase by the amount specified in $debug_peer_level.</p>
<p>Per-nexthop debug logging is available in Postfix 3.6 and later.</p>
<p>Specify domain names, network/netmask patterns, &quot;/file/name&quot; patterns or &quot;type:table&quot; lookup tables. The right-hand side result from &quot;type:table&quot; lookups is ignored. An IPv6 address must be enclosed in [].</p>
<p>Pattern matching of domain names is controlled by the presence or absence of &quot;debug_peer_list&quot; in the parent_domain_matches_subdomains parameter value.</p>
<p>Examples:</p>

<pre>debug_peer_list = 127.0.0.1
debug_peer_list = example.com</pre> <h2>debugger_command (default: empty)</h2>
<p>The external command to execute when a Postfix daemon program is invoked with the -D option.</p>
<p>Use &quot;command .. &amp; sleep 5&quot; so that the debugger can attach before the process marches on. If you use an X-based debugger, be sure to set up your XAUTHORITY environment variable before starting Postfix.</p>
<p>Note: the command is subject to $name expansion, before it is passed to the default command interpreter. Specify &quot;$$&quot; to produce a single &quot;$&quot; character.</p>
<p>Example:</p>

<pre>debugger_command =
    PATH=/usr/bin:/usr/X11R6/bin
    ddd $daemon_directory/$process_name $process_id &amp; sleep 5</pre> <h2>default_cache_db_type (default: see 'postconf -d default_cache_db_type' output)</h2>
<p>The default database type for address_verify_map and postscreen_cache_map. Before Postfix 3.11 those caches used btree by default.</p>
<p>This feature is available in Postfix &gt;= 3.11.</p> <h2>default_database_type (default: see postconf -d output)</h2>
<p>The default database type for use in <b><a href="/docs/linux/man/1-newaliases/">newaliases</a></b>(1), <b><a href="/docs/linux/man/1-postalias/">postalias</a></b>(1) and <b><a href="/docs/linux/man/1-postmap/">postmap</a></b>(1) commands. On many UNIX systems the default type is either <b>lmdb</b> or <b>hash</b>. The default setting is frozen when the Postfix system is built.</p>
<p>Examples:</p>

<pre>default_database_type = lmdb
default_database_type = hash</pre> <h2>default_delivery_slot_cost (default: 5)</h2>
<p>How often the Postfix queue manager's scheduler is allowed to preempt delivery of one message with another.</p>
<p>Each transport maintains a so-called &quot;available delivery slot counter&quot; for each message. One message can be preempted by another one when the other message can be delivered using no more delivery slots (i.e., invocations of delivery agents) than the current message counter has accumulated (or will eventually accumulate - see about slot loans below). This parameter controls how often the counter is incremented - it happens after each default_delivery_slot_cost recipients have been delivered.</p>
<p>The cost of 0 is used to disable the preempting scheduling completely. The minimum value the scheduling algorithm can use is 2 - use it if you want to maximize the message throughput rate. Although there is no maximum, it doesn't make much sense to use values above say 50.</p>
<p>The only reason why the value of 2 is not the default is the way this parameter affects the delivery of mailing-list mail. In the worst case, delivery can take somewhere between (cost+1/cost) and (cost/cost-1) times more than if the preemptive scheduler was disabled. The default value of 5 turns out to provide reasonable message response times while making sure the mailing-list deliveries are not extended by more than 20-25 percent even in the worst case.</p>
<p>Use <i>transport</i>_delivery_slot_cost to specify a transport-specific override, where <i>transport</i> is the master.cf name of the message delivery transport.</p>
<p>Examples:</p>

<pre>default_delivery_slot_cost = 0
default_delivery_slot_cost = 2</pre> <h2>default_delivery_slot_discount (default: 50)</h2>
<p>The default value for transport-specific _delivery_slot_discount settings.</p>
<p>This parameter speeds up the moment when a message preemption can happen. Instead of waiting until the full amount of delivery slots required is available, the preemption can happen when <i>transport</i>_delivery_slot_discount percent of the required amount plus <i>transport</i>_delivery_slot_loan still remains to be accumulated. Note that the full amount will still have to be accumulated before another preemption can take place later.</p>
<p>Use <i>transport</i>_delivery_slot_discount to specify a transport-specific override, where <i>transport</i> is the master.cf name of the message delivery transport.</p> <h2>default_delivery_slot_loan (default: 3)</h2>
<p>The default value for transport-specific _delivery_slot_loan settings.</p>
<p>This parameter speeds up the moment when a message preemption can happen. Instead of waiting until the full amount of delivery slots required is available, the preemption can happen when transport_delivery_slot_discount percent of the required amount plus transport_delivery_slot_loan still remains to be accumulated. Note that the full amount will still have to be accumulated before another preemption can take place later.</p>
<p>Use <i>transport</i>_delivery_slot_loan to specify a transport-specific override, where <i>transport</i> is the master.cf name of the message delivery transport.</p> <h2>default_delivery_status_filter (default: empty)</h2>
<p>Optional filter in Postfix delivery agents, to replace the delivery status code or explanatory text of successful or unsuccessful deliveries. This allows the replacement of a temporary error status code (4.X.X) with a permanent error status code (5.X.X) or vice versa, but does not allow the replacement of a successful status code (2.X.X) with an unsuccessful status code (4.X.X or 5.X.X) or vice versa.</p>
<p>Note: the (smtp|lmtp)_delivery_status_filter is applied only once per recipient: when delivery is successful, when delivery is rejected with 5XX, or when there are no more alternate MX or A destinations. Use smtp_reply_filter or lmtp_reply_filter to inspect responses for all delivery attempts.</p>
<p>The following parameters can be used to implement a filter for specific delivery agents: lmtp_delivery_status_filter, local_delivery_status_filter, pipe_delivery_status_filter, smtp_delivery_status_filter or virtual_delivery_status_filter. These parameters support the same filter syntax as described here.</p>
<p>Specify zero or more &quot;type:table&quot; lookup table names, separated by comma or whitespace. For each successful or unsuccessful delivery to a recipient, the tables are queried in the specified order with one line of text that is structured as follows:</p>
<p> <br/> enhanced-status-code SPACE explanatory-text <br/>
</p>
<p>The first table match wins. The lookup result must have the same structure as the query, a successful status code (2.X.X) must be replaced with a successful status code, an unsuccessful status code (4.X.X or 5.X.X) must be replaced with an unsuccessful status code, and the explanatory text field must be non-empty. Other results will result in a warning.</p>
<p>Example 1: convert specific soft TLS errors into hard errors, by overriding the first number in the enhanced status code.</p>

<pre>/etc/postfix/main.cf:
    smtp_delivery_status_filter = pcre:/etc/postfix/smtp_dsn_filter</pre>
<pre>/etc/postfix/smtp_dsn_filter:
    /^4(\.\d+\.\d+ TLS is required, but host \S+ refused to start TLS: .+)/
        5$1
    /^4(\.\d+\.\d+ TLS is required, but was not offered by host .+)/
        5$1
    # Do not change the following into hard bounces. They may
    # result from a local configuration problem.
    # 4.\d+.\d+ TLS is required, but our TLS engine is unavailable
    # 4.\d+.\d+ TLS is required, but unavailable
    # 4.\d+.\d+ Cannot start TLS: handshake failure</pre><p>Example 2: censor the per-recipient delivery status text so that it does not reveal the destination command or filename when a remote sender requests confirmation of successful delivery.</p>

<pre>/etc/postfix/main.cf:
    local_delivery_status_filter = pcre:/etc/postfix/local_dsn_filter</pre>
<pre>/etc/postfix/local_dsn_filter:
    /^(2\S+ delivered to file).+/    $1
    /^(2\S+ delivered to command).+/ $1</pre><p>Notes:</p>
<ul> <li>This feature will NOT override the soft_bounce safety net.</li> <li>This feature will change the enhanced status code and text that is logged to the maillog file, and that is reported to the sender in delivery confirmation or non-delivery notifications.</li>
</ul>
<p>This feature is available in Postfix 3.0 and later.</p> <h2>default_destination_concurrency_failed_cohort_limit (default: 1)</h2>
<p>How many pseudo-cohorts must suffer connection or handshake failure before a specific destination is considered unavailable (and further delivery is suspended). Specify zero to disable this feature. A destination's pseudo-cohort failure count is reset each time a delivery completes without connection or handshake failure for that specific destination.</p>
<p>A pseudo-cohort is the number of deliveries equal to a destination's delivery concurrency.</p>
<p>Use <i>transport</i>_destination_concurrency_failed_cohort_limit to specify a transport-specific override, where <i>transport</i> is the master.cf name of the message delivery transport.</p>
<p>This feature is available in Postfix 2.5. The default setting is compatible with earlier Postfix versions.</p> <h2>default_destination_concurrency_limit (default: 20)</h2>
<p>The default maximal number of parallel deliveries to the same destination. This is the default limit for delivery via the <b><a href="/docs/linux/man/8-lmtp/">lmtp</a></b>(8), <b><a href="/docs/linux/man/8-pipe/">pipe</a></b>(8), <b><a href="/docs/linux/man/8-smtp/">smtp</a></b>(8) and <b><a href="/docs/linux/man/8-virtual/">virtual</a></b>(8) delivery agents. With a per-destination recipient limit &gt; 1, a destination is a domain, otherwise it is a recipient.</p>
<p>Use <i>transport</i>_destination_concurrency_limit to specify a transport-specific override, where <i>transport</i> is the master.cf name of the message delivery transport.</p> <h2>default_destination_concurrency_negative_feedback (default: 1)</h2>
<p>The per-destination amount of delivery concurrency negative feedback, after a delivery completes with a connection or handshake failure. Feedback values are in the range 0..1 inclusive. With negative feedback, concurrency is decremented at the beginning of a sequence of length 1/feedback. This is unlike positive feedback, where concurrency is incremented at the end of a sequence of length 1/feedback.</p>
<p>As of Postfix version 2.5, negative feedback cannot reduce delivery concurrency to zero. Instead, a destination is marked dead (further delivery suspended) after the failed pseudo-cohort count reaches $default_destination_concurrency_failed_cohort_limit (or $<i>transport</i>_destination_concurrency_failed_cohort_limit). To make the scheduler completely immune to connection or handshake failures, specify a zero feedback value and a zero failed pseudo-cohort limit.</p>
<p>Specify one of the following forms:</p>
<dl> 
<dt><b></b><i>number</i> </dt> 
 
<dt><b></b><i>number</i> / <i>number</i> </dt> 
<dd>Constant feedback. The value must be in the range 0..1 inclusive. The default setting of &quot;1&quot; is compatible with Postfix versions before 2.5, where a destination's delivery concurrency is throttled down to zero (and further delivery suspended) after a single failed pseudo-cohort.</dd> 
<dt><b></b><i>number</i> / concurrency </dt> 
<dd>Variable feedback of &quot;<i>number</i> / (delivery concurrency)&quot;. The <i>number</i> must be in the range 0..1 inclusive. With <i>number</i> equal to &quot;1&quot;, a destination's delivery concurrency is decremented by 1 after each failed pseudo-cohort.</dd>
</dl>
<p>A pseudo-cohort is the number of deliveries equal to a destination's delivery concurrency.</p>
<p>Use <i>transport</i>_destination_concurrency_negative_feedback to specify a transport-specific override, where <i>transport</i> is the master.cf name of the message delivery transport.</p>
<p>This feature is available in Postfix 2.5. The default setting is compatible with earlier Postfix versions.</p> <h2>default_destination_concurrency_positive_feedback (default: 1)</h2>
<p>The per-destination amount of delivery concurrency positive feedback, after a delivery completes without connection or handshake failure. Feedback values are in the range 0..1 inclusive. The concurrency increases until it reaches the per-destination maximal concurrency limit. With positive feedback, concurrency is incremented at the end of a sequence with length 1/feedback. This is unlike negative feedback, where concurrency is decremented at the start of a sequence of length 1/feedback.</p>
<p>Specify one of the following forms:</p>
<dl> 
<dt><b></b><i>number</i> </dt> 
 
<dt><b></b><i>number</i> / <i>number</i> </dt> 
<dd>Constant feedback. The value must be in the range 0..1 inclusive. The default setting of &quot;1&quot; is compatible with Postfix versions before 2.5, where a destination's delivery concurrency doubles after each successful pseudo-cohort.</dd> 
<dt><b></b><i>number</i> / concurrency </dt> 
<dd>Variable feedback of &quot;<i>number</i> / (delivery concurrency)&quot;. The <i>number</i> must be in the range 0..1 inclusive. With <i>number</i> equal to &quot;1&quot;, a destination's delivery concurrency is incremented by 1 after each successful pseudo-cohort.</dd>
</dl>
<p>A pseudo-cohort is the number of deliveries equal to a destination's delivery concurrency.</p>
<p>Use <i>transport</i>_destination_concurrency_positive_feedback to specify a transport-specific override, where <i>transport</i> is the master.cf name of the message delivery transport.</p>
<p>This feature is available in Postfix 2.5 and later.</p> <h2>default_destination_rate_delay (default: 0s)</h2>
<p>The default amount of delay that is inserted between individual message deliveries to the same destination and over the same message delivery transport. Specify a non-zero value to rate-limit those message deliveries to at most one per $default_destination_rate_delay.</p>
<p>The resulting behavior depends on the value of the corresponding per-destination recipient limit.</p>
<ul> <li>With a corresponding per-destination recipient limit &gt; 1, the rate delay specifies the time between deliveries to the <i>same domain</i>. Different domains are delivered in parallel, subject to the process limits specified in master.cf.</li> <li>With a corresponding per-destination recipient limit equal to 1, the rate delay specifies the time between deliveries to the <i>same recipient</i>. Different recipients are delivered in parallel, subject to the process limits specified in master.cf.</li>
</ul>
<p>To enable the delay, specify a non-zero time value (an integral value plus an optional one-letter suffix that specifies the time unit).</p>
<p>Time units: s (seconds), m (minutes), h (hours), d (days), w (weeks). The default time unit is s (seconds).</p>
<p>NOTE: the delay is enforced by the queue manager. The delay timer state does not survive &quot;<b>postfix reload</b>&quot; or &quot;<b>postfix</b> <b>stop</b>&quot;.</p>
<p>Use <i>transport</i>_destination_rate_delay to specify a transport-specific override, where <i>transport</i> is the master.cf name of the message delivery transport.</p>
<p>NOTE: with a non-zero _destination_rate_delay, specify a <i>transport</i>_destination_concurrency_failed_cohort_limit of 10 or more to prevent Postfix from deferring all mail for the same destination after only one connection or handshake error.</p>
<p>This feature is available in Postfix 2.5 and later.</p> <h2>default_destination_recipient_limit (default: 50)</h2>
<p>The default maximal number of recipients per message delivery. This is the default limit for delivery via the <b><a href="/docs/linux/man/8-lmtp/">lmtp</a></b>(8), <b><a href="/docs/linux/man/8-pipe/">pipe</a></b>(8), <b><a href="/docs/linux/man/8-smtp/">smtp</a></b>(8) and <b><a href="/docs/linux/man/8-virtual/">virtual</a></b>(8) delivery agents.</p>
<p>Setting this parameter to a value of 1 affects email deliveries as follows:</p>
<ul> <li>It changes the meaning of the corresponding per-destination concurrency limit, from concurrency of deliveries to the <i>same</i> <i>domain</i> into concurrency of deliveries to the <i>same recipient</i>. Different recipients are delivered in parallel, subject to the process limits specified in master.cf.</li> <li>It changes the meaning of the corresponding per-destination rate delay, from the delay between deliveries to the <i>same</i> <i>domain</i> into the delay between deliveries to the <i>same</i> <i>recipient</i>. Again, different recipients are delivered in parallel, subject to the process limits specified in master.cf.</li> <li>It changes the meaning of other corresponding per-destination settings in a similar manner, from settings for delivery to the <i>same domain</i> into settings for delivery to the <i>same</i> <i>recipient</i>.</li>
</ul>
<p>Use <i>transport</i>_destination_recipient_limit to specify a transport-specific override, where <i>transport</i> is the master.cf name of the message delivery transport.</p> <h2>default_extra_recipient_limit (default: 1000)</h2>
<p>The default value for the extra per-transport limit imposed on the number of in-memory recipients. This extra recipient space is reserved for the cases when the Postfix queue manager's scheduler preempts one message with another and suddenly needs some extra recipient slots for the chosen message in order to avoid performance degradation.</p>
<p>Use <i>transport</i>_extra_recipient_limit to specify a transport-specific override, where <i>transport</i> is the master.cf name of the message delivery transport.</p> <h2>default_filter_nexthop (default: empty)</h2>
<p>When a content_filter or FILTER request specifies no explicit next-hop destination, use $default_filter_nexthop instead; when that value is empty, use the domain in the recipient address. Specify &quot;default_filter_nexthop = $myhostname&quot; for compatibility with Postfix version 2.6 and earlier, or specify an explicit next-hop destination with each content_filter value or FILTER action.</p>
<p>This feature is available in Postfix 2.7 and later.</p> <h2>default_minimum_delivery_slots (default: 3)</h2>
<p>How many recipients a message must have in order to invoke the Postfix queue manager's scheduling algorithm at all. Messages which would never accumulate at least this many delivery slots (subject to slot cost parameter as well) are never preempted.</p>
<p>Use <i>transport</i>_minimum_delivery_slots to specify a transport-specific override, where <i>transport</i> is the master.cf name of the message delivery transport.</p> <h2>default_privs (default: nobody)</h2>
<p>The default rights used by the <b><a href="/docs/linux/man/8-local/">local</a></b>(8) delivery agent for delivery to an external file or command. These rights are used when delivery is requested from an <b><a href="/docs/linux/man/5-aliases/">aliases</a></b>(5) file that is owned by <b>root</b>, or when delivery is done on behalf of <b>root</b>. <b>DO NOT SPECIFY A</b> <b>PRIVILEGED USER OR THE POSTFIX OWNER</b>.</p> <h2>default_process_limit (default: 100)</h2>
<p>The default maximal number of Postfix child processes that provide a given service. This limit can be overruled for specific services in the master.cf file.</p> <h2>default_rbl_reply (default: see postconf -d output)</h2>
<p>The default Postfix SMTP server response template for a request that is rejected by an RBL-based restriction. This template can be overruled by specific entries in the optional rbl_reply_maps lookup table.</p>
<p>This feature is available in Postfix 2.0 and later.</p>
<p>The template does not support Postfix configuration parameter $name substitution. Instead, it supports exactly one level of $name substitution for the following attributes:</p>
<dl> 
<dt><b>$client</b></dt> 
<dd>The client hostname and IP address, formatted as name[address].</dd> 
<dt><b>$client_address</b></dt> 
<dd>The client IP address.</dd> 
<dt><b>$client_name</b></dt> 
<dd>The client hostname or &quot;unknown&quot;. See reject_unknown_client_hostname for more details.</dd> 
<dt><b>$reverse_client_name</b></dt> 
<dd>The client hostname from address-&gt;name lookup, or &quot;unknown&quot;. See reject_unknown_reverse_client_hostname for more details.</dd> 
<dt><b>$helo_name</b></dt> 
<dd>The hostname given in HELO or EHLO command or empty string.</dd> 
<dt><b>$rbl_class</b></dt> 
<dd>The denylisted entity type: Client host, Helo command, Sender address, or Recipient address.</dd> 
<dt><b>$rbl_code</b></dt> 
<dd>The numerical SMTP response code, as specified with the maps_rbl_reject_code configuration parameter. Note: The numerical SMTP response code is required, and must appear at the start of the reply. With Postfix version 2.3 and later this information may be followed by an RFC 3463 enhanced status code.</dd> 
<dt><b>$rbl_domain</b></dt> 
<dd>The RBL domain (without any <i>=address-filter</i>) where $rbl_what is denylisted.</dd> 
<dt><b>$rbl_reason</b></dt> 
<dd>The reason why $rbl_what is denylisted, or an empty string.</dd> 
<dt><b>$rbl_what</b></dt> 
<dd>The entity that is denylisted (an IP address, a hostname, a domain name, or an email address whose domain was denylisted).</dd> 
<dt><b>$recipient</b></dt> 
<dd>The recipient address or &lt;&gt; in case of the null address.</dd> 
<dt><b>$recipient_domain</b></dt> 
<dd>The recipient domain or empty string.</dd> 
<dt><b>$recipient_name</b></dt> 
<dd>The recipient address localpart or &lt;&gt; in case of null address.</dd> 
<dt><b>$sender</b></dt> 
<dd>The sender address or &lt;&gt; in case of the null address.</dd> 
<dt><b>$sender_domain</b></dt> 
<dd>The sender domain or empty string.</dd> 
<dt><b>$sender_name</b></dt> 
<dd>The sender address localpart or &lt;&gt; in case of the null address.</dd> 
<dt><b>${name?value}</b></dt> 
 
<dt><b>${name?{value}}</b> (Postfix &gt;= 3.0)</dt> 
<dd>Expands to <i>value</i> when <i>$name</i> is non-empty.</dd> 
<dt><b>${name:value}</b></dt> 
 
<dt><b>${name:{value}}</b> (Postfix &gt;= 3.0)</dt> 
<dd>Expands to <i>value</i> when <i>$name</i> is empty.</dd> 
<dt><b>${name?{value1}:{value2}}</b> (Postfix &gt;= 3.0)</dt> 
<dd>Expands to <i>value1</i> when <i>$name</i> is non-empty, <i>value2</i> otherwise.</dd>
</dl>
<p>Instead of $name you can also specify ${name} or $(name).</p>
<p>Note: when an enhanced status code is specified in an RBL reply template, it is subject to modification. The following transformations are needed when the same RBL response template is used for client, helo, sender, or recipient access restrictions.</p>
<ul> <li>When rejecting a sender address, the Postfix SMTP server will transform a recipient DSN status (e.g., 4.1.1-4.1.6) into the corresponding sender DSN status, and vice versa.</li> <li>When rejecting non-address information (such as the HELO command argument or the client hostname/address), the Postfix SMTP server will transform a sender or recipient DSN status into a generic non-address DSN status (e.g., 4.0.0).</li>
</ul> <h2>default_recipient_limit (default: 20000)</h2>
<p>The default per-transport upper limit on the number of in-memory recipients. These limits take priority over the global qmgr_message_recipient_limit after the message has been assigned to the respective transports. See also default_extra_recipient_limit and qmgr_message_recipient_minimum.</p>
<p>Use <i>transport</i>_recipient_limit to specify a transport-specific override, where <i>transport</i> is the master.cf name of the message delivery transport.</p> <h2>default_recipient_refill_delay (default: 5s)</h2>
<p>The default per-transport maximum delay between refilling recipients. When not all message recipients fit into memory at once, keep loading more of them at least once every this many seconds. This is used to make sure the recipients are refilled in a timely manner even when $default_recipient_refill_limit is too high for too slow deliveries.</p>
<p>Use <i>transport</i>_recipient_refill_delay to specify a transport-specific override, where <i>transport</i> is the master.cf name of the message delivery transport.</p>
<p>This feature is available in Postfix 2.4 and later.</p> <h2>default_recipient_refill_limit (default: 100)</h2>
<p>The default per-transport limit on the number of recipients refilled at once. When not all message recipients fit into memory at once, keep loading more of them in batches of at least this many at a time. See also $default_recipient_refill_delay, which may result in recipient batches lower than this when this limit is too high for too slow deliveries.</p>
<p>Use <i>transport</i>_recipient_refill_limit to specify a transport-specific override, where <i>transport</i> is the master.cf name of the message delivery transport.</p>
<p>This feature is available in Postfix 2.4 and later.</p> <h2>default_transport (default: smtp)</h2>
<p>The default mail delivery transport and next-hop destination for the default domain class: recipient domains that do not match $mydestination, $inet_interfaces, $proxy_interfaces, $virtual_alias_domains, $virtual_mailbox_domains, or $relay_domains. This information will not be used when sender_dependent_default_transport_maps returns a result, and may be overridden with the <b><a href="/docs/linux/man/5-transport/">transport</a></b>(5) table.</p>
<p>For recipient domains in the default domain class:</p>
<ul> <li>In order of decreasing precedence, the delivery transport is taken from 1) $transport_maps, 2) $sender_dependent_default_transport_maps or $default_transport.</li> <li>In order of decreasing precedence, the nexthop destination is taken from 1) $transport_maps, 2) $sender_dependent_default_transport_maps or $default_transport, 3) $sender_dependent_relayhost_maps or $relayhost or the recipient domain.</li>
</ul>
<p>Specify a string of the form <i>transport:nexthop</i>, where <i>transport</i> is the name of a mail delivery transport defined in master.cf. The <i>:nexthop</i> destination is optional; its syntax is documented in the manual page of the corresponding delivery agent. In the case of SMTP or LMTP, specify one or more destinations separated by comma or whitespace (with Postfix 3.5 and later).</p>
<p>Example:</p>

<pre>default_transport = uucp:relayhostname</pre> <h2>default_transport_rate_delay (default: 0s)</h2>
<p>The default amount of delay that is inserted between individual message deliveries over the same message delivery transport, regardless of destination. Specify a non-zero value to rate-limit those message deliveries to at most one per $default_transport_rate_delay.</p>
<p>Use <i>transport</i>_transport_rate_delay to specify a transport-specific override, where the initial <i>transport</i> is the master.cf name of the message delivery transport.</p>
<p>Example: throttle outbound SMTP mail to at most 3 deliveries per minute.</p>

<pre>/etc/postfix/main.cf:
    smtp_transport_rate_delay = 20s</pre>
<p>To enable the delay, specify a non-zero time value (an integral value plus an optional one-letter suffix that specifies the time unit).</p>
<p>Time units: s (seconds), m (minutes), h (hours), d (days), w (weeks). The default time unit is s (seconds).</p>
<p>NOTE: the delay is enforced by the queue manager.</p>
<p>This feature is available in Postfix 3.1 and later.</p> <h2>default_verp_delimiters (default: +=)</h2>
<p>The two default VERP delimiter characters. These are used when no explicit delimiters are specified with the SMTP XVERP command or with the &quot;<b>sendmail -XV</b>&quot; command-line option (Postfix 2.2 and earlier: <b>-V</b>). Specify characters that are allowed by the verp_delimiter_filter setting.</p>
<p>This feature is available in Postfix 1.1 and later.</p> <h2>defer_code (default: 450)</h2>
<p>The numerical Postfix SMTP server response code when a remote SMTP client request is rejected by the &quot;defer&quot; restriction.</p>
<p>Do not change this unless you have a complete understanding of RFC 5321.</p> <h2>defer_service_name (default: defer)</h2>
<p>The name of the defer service. This service is implemented by the <b><a href="/docs/linux/man/8-bounce/">bounce</a></b>(8) daemon and maintains a record of failed delivery attempts and generates non-delivery notifications.</p>
<p>This feature is available in Postfix 2.0 and later.</p> <h2>defer_transports (default: empty)</h2>
<p>The names of message delivery transports that should not deliver mail unless someone issues &quot;<b>sendmail -q</b>&quot; or equivalent. Specify zero or more mail delivery transport names that appear in the first field of master.cf.</p>
<p>Example:</p>

<pre>defer_transports = smtp</pre> <h2>delay_logging_resolution_limit (default: 2)</h2>
<p>The maximal number of digits after the decimal point when logging delay values. Specify a number in the range 0..6.</p>
<p>To improve readability, delays are logged with only a limited number of significant digits:</p>
<ul> <li>Delays &gt;= 100s are rounded off to an integral number of seconds.</li> <li>Delays &lt; 10^-$delay_logging_resolution_limit are rounded off to &quot;0&quot;.</li> <li>Other delays are rounded off to two significant digits, or fewer if the result would exceed the delay_logging_resolution_limit.</li>
</ul>
<p>The format of the &quot;delays=a/b/c/d&quot; logging is as follows:</p>
<ul> <li>a = Time from message arrival to last active queue entry.</li> <li>b = Time from last active queue entry to the beginning of connection setup.</li> <li>c = Time in connection setup. With SMTP, that is the time before sending the MAIL FROM command: with a new connection, that includes DNS lookups, and protocol handshakes with TCP, EHLO, and STARTTLS; with a reused connection, that includes DNS lookups, connection cache lookup by domain or IP address, and a liveness probe with RSET.</li> <li>d = Time in message transmission. With SMTP, that starts with sending MAIL FROM.</li>
</ul>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>delay_notice_recipient (default: postmaster)</h2>
<p>The recipient of postmaster notifications with the message headers of mail that cannot be delivered within $delay_warning_time time units.</p>
<p>See also: delay_warning_time, notify_classes.</p> <h2>delay_warning_time (default: 0h)</h2>
<p>The time after which the sender receives a copy of the message headers of mail that is still queued. The confirm_delay_cleared parameter controls sender notification when the delay clears up.</p>
<p>To enable this feature, specify a non-zero time value (an integral value plus an optional one-letter suffix that specifies the time unit).</p>
<p>Time units: s (seconds), m (minutes), h (hours), d (days), w (weeks). The default time unit is h (hours).</p>
<p>See also: delay_notice_recipient, notify_classes, confirm_delay_cleared.</p> <h2>deliver_lock_attempts (default: 20)</h2>
<p>The maximal number of attempts to acquire an exclusive lock on a mailbox file or <b><a href="/docs/linux/man/8-bounce/">bounce</a></b>(8) logfile.</p> <h2>deliver_lock_delay (default: 1s)</h2>
<p>The time between attempts to acquire an exclusive lock on a mailbox file or <b><a href="/docs/linux/man/8-bounce/">bounce</a></b>(8) logfile.</p>
<p>Specify a non-zero time value (an integral value plus an optional one-letter suffix that specifies the time unit). Time units: s (seconds), m (minutes), h (hours), d (days), w (weeks). The default time unit is s (seconds).</p> <h2>destination_concurrency_feedback_debug (default: no)</h2>
<p>Make the queue manager's feedback algorithm verbose for performance analysis purposes.</p>
<p>This feature is available in Postfix 2.5 and later.</p> <h2>detect_8bit_encoding_header (default: yes)</h2>
<p>Automatically detect 8BITMIME body content by looking at Content-Transfer-Encoding: message headers; historically, this behavior was hard-coded to be &quot;always on&quot;.</p>
<p>This feature is available in Postfix 2.5 and later.</p> <h2>disable_dns_lookups (default: no)</h2>
<p>Disable DNS lookups in the Postfix SMTP and LMTP clients. When disabled, hosts are looked up with the getaddrinfo() system library routine which normally also looks in /etc/hosts. As of Postfix 2.11, this parameter is deprecated; use smtp_dns_support_level instead.</p>
<p>DNS lookups are enabled by default.</p> <h2>disable_mime_input_processing (default: no)</h2>
<p>Turn off MIME processing while receiving mail. This means that no special treatment is given to Content-Type: message headers, and that all text after the initial message headers is considered to be part of the message body.</p>
<p>This feature is available in Postfix 2.0 and later.</p>
<p>Mime input processing is enabled by default, and is needed in order to recognize MIME headers in message content.</p> <h2>disable_mime_output_conversion (default: no)</h2>
<p>Disable the conversion of 8BITMIME format to 7BIT format. Mime output conversion is needed when the destination does not advertise 8BITMIME support.</p>
<p>This feature is available in Postfix 2.0 and later.</p> <h2>disable_verp_bounces (default: no)</h2>
<p>Disable sending one bounce report per recipient.</p>
<p>The default, one per recipient, is what ezmlm needs.</p>
<p>This feature is available in Postfix 1.1 and later.</p> <h2>disable_vrfy_command (default: no)</h2>
<p>Disable the SMTP VRFY command. This stops some techniques used to harvest email addresses.</p>
<p>Example:</p>

<pre>disable_vrfy_command = no</pre> <h2>dns_ncache_ttl_fix_enable (default: no)</h2>
<p>Enable a workaround for future libc incompatibility. The Postfix implementation of RFC 2308 negative reply caching relies on the promise that res_query() and res_search() invoke res_send(), which returns the server response in an application buffer even if the requested record does not exist. If this promise is broken, specify &quot;yes&quot; to enable a workaround for DNS reputation lookups.</p>
<p>This feature is available in Postfix 3.1 and later.</p> <h2>dnsblog_reply_delay (default: 0s)</h2>
<p>A debugging aid to artificially delay DNS responses.</p>
<p>This feature is available in Postfix 2.8.</p> <h2>dnsblog_service_name (default: dnsblog)</h2>
<p>The name of the <b><a href="/docs/linux/man/8-dnsblog/">dnsblog</a></b>(8) service entry in master.cf. This service performs DNS allow/denylist lookups.</p>
<p>This feature is available in Postfix 2.8 and later.</p> <h2>dnssec_probe (default: ns:.)</h2>
<p>The DNS query type (default: &quot;ns&quot;) and DNS query name (default: &quot;.&quot;) that Postfix may use to determine whether DNSSEC validation is available.</p>
<p>Background: DNSSEC validation is needed for Postfix DANE support; this ensures that Postfix receives TLSA records with secure TLS server certificate info. When DNSSEC validation is unavailable, mail deliveries using <i>opportunistic</i> DANE will not be protected by server certificate info in TLSA records, and mail deliveries using <i>mandatory</i> DANE will not be made at all.</p>
<p>By default, a Postfix process will send a DNSSEC probe after 1) the process made a DNS query that requested DNSSEC validation, 2) the process did not receive a DNSSEC validated response to this query or to an earlier query, and 3) the process did not already send a DNSSEC probe.</p>
<p>When the DNSSEC probe has no response, or when the response is not DNSSEC validated, Postfix logs a warning that DNSSEC validation may be unavailable.</p>
<p>Example:</p>

<pre>warning: DNSSEC validation may be unavailable
warning: reason: dnssec_probe 'ns:.' received a response that is not DNSSEC validated
warning: reason: dnssec_probe 'ns:.' received no response: Server failure</pre>
<p>Possible reasons why DNSSEC validation may be unavailable:</p>
<ul> <li>The local /etc/resolv.conf file specifies a DNS resolver that does not validate DNSSEC signatures (that's $queue_directory/etc/resolv.conf when a Postfix daemon runs in a chroot jail).</li> <li>The local system library does not pass on the &quot;DNSSEC validated&quot; bit to Postfix, or Postfix does not know how to ask the library to do that.</li>
</ul>
<p>By default, the DNSSEC probe asks for the DNS root zone NS records, because resolvers should always have that information cached. If Postfix runs on a network where the DNS root zone is not reachable, specify a different probe, or specify an empty dnssec_probe value to disable the feature.</p>
<p>This feature is available in Postfix 3.6 and later. It was backported to Postfix versions 3.5.9, 3.4.19, 3.3.16. 3.2.21.</p> <h2>domain_to_ascii (default: no default)</h2>
<p>A function that returns the ASCII representation of its domain name argument. If the argument contains only (7-bit) ASCII characters (A-label form), then domain_to_ascii{} will return the same value. If the argument contains a valid non-ASCII domain name (U-label form), then domain_to_ascii{} will return the corresponding Punycode (A-label form). Other argument values may result in a program start-up error.</p>
<p>Examples:</p>
<ul> <li>The examples below assume that smtp_requiretls_policy contains the default setting:  <pre>smtp_requiretls_policy = inline:{
    { ${domain_to_ascii{$mydomain}} = opportunistic },
    { .${domain_to_ascii{$mydomain}} = opportunistic },
     ...</pre> </li> <li>Example 1: when mydomain contains only ASCII characters, domain_to_ascii{} returns the same value.  <pre># postconf -o 'mydomain=foo.example' -x smtp_requiretls_policy
smtp_requiretls_policy = inline:{
    { foo.example = opportunistic },
    { .foo.example = opportunistic },
     ...</pre> </li> <li>Example 2: when mydomain contains non-ASCII characters, domain_to_ascii{} returns the Punycode representation.  <pre># postconf -o 'mydomain=π.example' -x smtp_requiretls_policy
smtp_requiretls_policy = inline:{
    { xn--1xa.example = opportunistic },
    { .xn--1xa.example = opportunistic },
     ...</pre> </li>
</ul>
<p>This feature is available in Postfix &gt;= 3.11.</p> <h2>dont_remove (default: 0)</h2>
<p>Don't remove queue files and save them to the &quot;saved&quot; mail queue. This is a debugging aid. To inspect the envelope information and content of a Postfix queue file, use the <b><a href="/docs/linux/man/1-postcat/">postcat</a></b>(1) command.</p> <h2>double_bounce_sender (default: double-bounce)</h2>
<p>The sender address of postmaster notifications that are generated by the mail system. All mail to this address is silently discarded, in order to terminate mail bounce loops.</p> <h2>duplicate_filter_limit (default: 1000)</h2>
<p>The maximal number of addresses remembered by the address duplicate filter for <b><a href="/docs/linux/man/5-aliases/">aliases</a></b>(5) or <b><a href="/docs/linux/man/5-virtual/">virtual</a></b>(5) alias expansion, or for <b><a href="/docs/linux/man/8-showq/">showq</a></b>(8) queue displays.</p> <h2>empty_address_default_transport_maps_lookup_key (default: &lt;&gt;)</h2>
<p>The sender_dependent_default_transport_maps search string that will be used instead of the null sender address.</p>
<p>This feature is available in Postfix 2.7 and later.</p> <h2>empty_address_local_login_sender_maps_lookup_key (default: &lt;&gt;)</h2>
<p>The lookup key to be used in local_login_sender_maps tables, instead of the null sender address.</p>
<p>This feature is available in Postfix 3.6 and later.</p> <h2>empty_address_recipient (default: MAILER-DAEMON)</h2>
<p>The recipient of mail addressed to the null address. Postfix does not accept such addresses in SMTP commands, but they may still be created locally as the result of configuration or software error.</p> <h2>empty_address_relayhost_maps_lookup_key (default: &lt;&gt;)</h2>
<p>The sender_dependent_relayhost_maps search string that will be used instead of the null sender address.</p>
<p>This feature is available in Postfix 2.5 and later. With earlier versions, sender_dependent_relayhost_maps lookups were skipped for the null sender address.</p> <h2>enable_errors_to (default: no)</h2>
<p>Report mail delivery errors to the address specified with the non-standard Errors-To: message header, instead of the envelope sender address (this feature is removed with Postfix version 2.2, is turned off by default with Postfix version 2.1, and is always turned on with older Postfix versions).</p> <h2>enable_idna2003_compatibility (default: no)</h2>
<p>Enable 'transitional' compatibility between IDNA2003 and IDNA2008, when converting UTF-8 domain names to/from the ASCII form that is used for DNS lookups. Specify &quot;yes&quot; for compatibility with Postfix &lt;= 3.1 (not recommended). This affects the conversion of domain names that contain for example the German sz and the Greek sigma. See https://unicode.org/cldr/utility/idna.jsp for more examples.</p>
<p>This feature is available in Postfix 3.2 and later.</p> <h2>enable_long_queue_ids (default: no)</h2>
<p>Enable long, non-repeating, queue IDs (queue file names). The benefit of non-repeating names is simpler logfile analysis and easier queue migration (there is no need to run &quot;postsuper&quot; to change queue file names that don't match their message file inode number).</p>
<p>Note: see below for how to convert long queue file names to Postfix &lt;= 2.8.</p>
<p>Changing the parameter value to &quot;yes&quot; has the following effects:</p>
<ul> <li>Existing queue file names are not affected.</li> <li>New queue files are created with names such as 3Pt2mN2VXxznjll. These are encoded in a 52-character alphabet that contains digits (0-9), upper-case letters (B-Z) and lower-case letters (b-z). For safety reasons the vowels (AEIOUaeiou) are excluded from the alphabet. The name format is: 6 or more characters for the time in seconds, 4 characters for the time in microseconds, the 'z'; the remainder is the file inode number encoded in the first 51 characters of the 52-character alphabet.</li> <li>New messages have a Message-ID header with <i>queueID</i>@<i>myhostname</i>.</li> <li>The mailq (postqueue -p) output has a wider Queue ID column. The number of whitespace-separated fields is not changed.</li> <li>The hash_queue_depth algorithm uses the first characters of the queue file creation time in microseconds, after conversion into hexadecimal representation. This produces the same queue hashing behavior as if the queue file name was created with &quot;enable_long_queue_ids = no&quot;.</li>
</ul>
<p>Changing the parameter value to &quot;no&quot; has the following effects:</p>
<ul> <li>Existing long queue file names are renamed to the short form (while running &quot;postfix reload&quot; or &quot;postsuper&quot;).</li> <li>New queue files are created with names such as C3CD21F3E90 from a hexadecimal alphabet that contains digits (0-9) and upper-case letters (A-F). The name format is: 5 characters for the time in microseconds; the remainder is the file inode number.</li> <li>New messages have a Message-ID header with <i>YYYYMMDDHHMMSS.queueid</i>@<i>myhostname</i>, where <i>YYYYMMDDHHMMSS</i> are the year, month, day, hour, minute and second.</li> <li>The mailq (postqueue -p) output has the same format as with Postfix &lt;= 2.8.</li> <li>The hash_queue_depth algorithm uses the first characters of the queue file name, with the hexadecimal representation of the file creation time in microseconds.</li>
</ul>
<p>Before migration to Postfix &lt;= 2.8, the following commands are required to convert long queue file names into short names:</p>

<pre># postfix stop
# postconf enable_long_queue_ids=no
# postsuper</pre>
<p>Repeat the postsuper command until it reports no more queue file name changes.</p>
<p>This feature is available in Postfix 2.9 and later.</p> <h2>enable_original_recipient (default: yes)</h2>
<p>Enable support for the original recipient address after an address is rewritten to a different address (for example with aliasing or with canonical mapping).</p>
<p>The original recipient address is used as follows:</p>
<dl> 
<dt>Final delivery</dt> 
<dd>With &quot;enable_original_recipient = yes&quot;, the original recipient address is stored in the <b>X-Original-To</b> message header. This header may be used to distinguish between different recipients that share the same mailbox.</dd> 
<dt>Recipient deduplication</dt> 
<dd>With &quot;enable_original_recipient = yes&quot;, the <b><a href="/docs/linux/man/8-cleanup/">cleanup</a></b>(8) daemon performs duplicate recipient elimination based on the content of (original recipient, maybe-rewritten recipient) pairs. Otherwise, the <b><a href="/docs/linux/man/8-cleanup/">cleanup</a></b>(8) daemon performs duplicate recipient elimination based only on the maybe-rewritten recipient address.</dd>
</dl>
<p>Note: with Postfix &lt;= 3.2 the &quot;setting enable_original_recipient = <b>no</b>&quot; breaks address verification for addresses that are aliased or otherwise rewritten (Postfix is unable to store the address verification result under the original probe destination address; instead, it can store the result only under the rewritten address).</p>
<p>This feature is available in Postfix 2.1 and later. Postfix version 2.0 behaves as if this parameter is always set to <b>yes</b>. Postfix versions before 2.0 have no support for the original recipient address.</p> <h2>enable_threaded_bounces (default: no)</h2>
<p>Enable non-delivery, success, and delay notifications that link to the original message by including a References: and In-Reply-To: header with the original Message-ID value. There are advantages and disadvantages to consider.</p>
<dl> 
<dt><b> advantage </b></dt> 
<dd>This allows mail readers to present a delivery status notification in the same email thread as the original message.</dd> 
<dt><b> disadvantage </b></dt> 
<dd>This makes it easy for users to mistakenly delete the whole email thread (all related messages), instead of deleting only the non-delivery notification.</dd>
</dl>
<p>This feature is available in Postfix 3.6 and later.</p> <h2>error_notice_recipient (default: postmaster)</h2>
<p>The recipient of postmaster notifications about mail delivery problems that are caused by policy, resource, software or protocol errors. These notifications are enabled with the notify_classes parameter.</p> <h2>error_service_name (default: error)</h2>
<p>The name of the <b><a href="/docs/linux/man/8-error/">error</a></b>(8) pseudo delivery agent. This service always returns mail as undeliverable.</p>
<p>This feature is available in Postfix 2.0 and later.</p> <h2>execution_directory_expansion_filter (default: see postconf -d output)</h2>
<p>Restrict the characters that the <b><a href="/docs/linux/man/8-local/">local</a></b>(8) delivery agent allows in $name expansions of $command_execution_directory. Characters outside the allowed set are replaced by underscores.</p>
<p>This feature is available in Postfix 2.2 and later.</p> <h2>expand_owner_alias (default: no)</h2>
<p>When delivering to an alias &quot;<i>aliasname</i>&quot; that has an &quot;owner-<i>aliasname</i>&quot; companion alias, set the envelope sender address to the expansion of the &quot;owner-<i>aliasname</i>&quot; alias. Normally, Postfix sets the envelope sender address to the name of the &quot;owner-<i>aliasname</i>&quot; alias.</p> <h2>export_environment (default: see postconf -d output)</h2>
<p>The list of environment variables that a Postfix process will export to non-Postfix processes. The TZ variable is needed for sane time keeping on System-V-ish systems.</p>
<p>Specify a list of names and/or name=value pairs, separated by whitespace or comma. Specify &quot;{ name=value }&quot; to protect whitespace or comma in parameter values (whitespace after the opening &quot;{&quot; and before the closing &quot;}&quot; is ignored). The form name=value is supported with Postfix version 2.1 and later; the use of {} is supported with Postfix 3.0 and later.</p>
<p>Example:</p>

<pre>export_environment = TZ PATH=/bin:/usr/bin</pre> <h2>extract_recipient_limit (default: 10240)</h2>
<p>The maximal number of recipient addresses that Postfix will extract from message headers when mail is submitted with &quot;<b>sendmail -t</b>&quot;.</p>
<p>This feature was removed in Postfix version 2.1.</p> <h2>fallback_relay (default: empty)</h2>
<p>Optional list of relay hosts for SMTP destinations that can't be found or that are unreachable. With Postfix 2.3 this parameter is renamed to smtp_fallback_relay.</p>
<p>By default, mail is returned to the sender when a destination is not found, and delivery is deferred when a destination is unreachable.</p>
<p>The fallback relays must be SMTP destinations. Specify a domain, host, host:port, [host]:port, [address] or [address]:port; the form [host] turns off MX lookups. If you specify multiple SMTP destinations, Postfix will try them in the specified order.</p>
<p>Note: before Postfix 2.2, do not use the fallback_relay feature when relaying mail for a backup or primary MX domain. Mail would loop between the Postfix MX host and the fallback_relay host when the final destination is unavailable.</p>
<ul> <li>In main.cf specify &quot;relay_transport = relay&quot;,</li> <li>In master.cf specify &quot;-o fallback_relay =&quot; (i.e., empty) at the end of the relay entry.</li> <li>In transport maps, specify &quot;relay:<i>nexthop...</i>&quot; as the right-hand side for backup or primary MX domain entries.</li>
</ul>
<p>Postfix version 2.2 and later will not use the fallback_relay feature for destinations that it is MX host for.</p> <h2>fallback_transport (default: empty)</h2>
<p>Optional message delivery transport that the <b><a href="/docs/linux/man/8-local/">local</a></b>(8) delivery agent should use for names that are not found in the <b><a href="/docs/linux/man/5-aliases/">aliases</a></b>(5) or UNIX password database.</p>
<p>The precedence of <b><a href="/docs/linux/man/8-local/">local</a></b>(8) delivery features from high to low is: aliases, .forward files, mailbox_transport_maps, mailbox_transport, mailbox_command_maps, mailbox_command, home_mailbox, mail_spool_directory, fallback_transport_maps, fallback_transport and luser_relay.</p> <h2>fallback_transport_maps (default: empty)</h2>
<p>Optional lookup tables with per-recipient message delivery transports for recipients that the <b><a href="/docs/linux/man/8-local/">local</a></b>(8) delivery agent could not find in the <b><a href="/docs/linux/man/5-aliases/">aliases</a></b>(5) or UNIX password database.</p>
<p>The precedence of <b><a href="/docs/linux/man/8-local/">local</a></b>(8) delivery features from high to low is: aliases, .forward files, mailbox_transport_maps, mailbox_transport, mailbox_command_maps, mailbox_command, home_mailbox, mail_spool_directory, fallback_transport_maps, fallback_transport and luser_relay.</p>
<p>For safety reasons, this feature does not allow $number substitutions in regular expression maps.</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>fast_flush_domains (default: $relay_domains)</h2>
<p>Optional list of destinations that are eligible for per-destination logfiles with mail that is queued to those destinations.</p>
<p>By default, Postfix maintains &quot;fast flush&quot; logfiles only for destinations that the Postfix SMTP server is willing to relay to (i.e. the default is: &quot;fast_flush_domains = $relay_domains&quot;; see the relay_domains parameter in the <b><a href="/docs/linux/man/5-postconf/">postconf</a></b>(5) manual).</p>
<p>Specify a list of hosts or domains, &quot;/file/name&quot; patterns or &quot;type:table&quot; lookup tables, separated by commas and/or whitespace. Continue long lines by starting the next line with whitespace. A &quot;/file/name&quot; pattern is replaced by its contents; a &quot;type:table&quot; lookup table is matched when the domain or its parent domain appears as lookup key.</p>
<p>Pattern matching of domain names is controlled by the presence or absence of &quot;fast_flush_domains&quot; in the parent_domain_matches_subdomains parameter value.</p>
<p>Specify &quot;fast_flush_domains =&quot; (i.e., empty) to disable the feature altogether.</p> <h2>fast_flush_purge_time (default: 7d)</h2>
<p>The time after which an empty per-destination &quot;fast flush&quot; logfile is deleted.</p>
<p>You can specify the time as a number, or as a number followed by a letter that indicates the time unit: s=seconds, m=minutes, h=hours, d=days, w=weeks. The default time unit is days.</p> <h2>fast_flush_refresh_time (default: 12h)</h2>
<p>The time after which a non-empty but unread per-destination &quot;fast flush&quot; logfile needs to be refreshed. The contents of a logfile are refreshed by requesting delivery of all messages listed in the logfile.</p>
<p>You can specify the time as a number, or as a number followed by a letter that indicates the time unit: s=seconds, m=minutes, h=hours, d=days, w=weeks. The default time unit is hours.</p> <h2>fault_injection_code (default: 0)</h2>
<p>Force specific internal tests to fail, to test the handling of errors that are difficult to reproduce otherwise.</p> <h2>flush_service_name (default: flush)</h2>
<p>The name of the <b><a href="/docs/linux/man/8-flush/">flush</a></b>(8) service. This service maintains per-destination logfiles with the queue file names of mail that is queued for those destinations.</p>
<p>This feature is available in Postfix 2.0 and later.</p> <h2>force_mime_input_conversion (default: no)</h2>
<p>Convert body content that claims to be 8-bit into quoted-printable, before header_checks, body_checks, Milters, and before after-queue content filters. This feature does not affect messages that are sent into smtpd_proxy_filter.</p>
<p>The typical use case is an MTA that applies this conversion before signing outbound messages, so that the signatures will remain valid when a message is later delivered to an MTA that does not announce 8BITMIME support, or when a message line exceeds the SMTP length limit.</p>
<p>This feature is available in Postfix &gt;= 3.9.</p> <h2>fork_attempts (default: 5)</h2>
<p>The maximal number of attempts to fork() a child process.</p> <h2>fork_delay (default: 1s)</h2>
<p>The delay between attempts to fork() a child process.</p>
<p>Specify a non-zero time value (an integral value plus an optional one-letter suffix that specifies the time unit). Time units: s (seconds), m (minutes), h (hours), d (days), w (weeks). The default time unit is s (seconds).</p> <h2>forward_expansion_filter (default: see postconf -d output)</h2>
<p>Restrict the characters that the <b><a href="/docs/linux/man/8-local/">local</a></b>(8) delivery agent allows in $name expansions of $forward_path. Characters outside the allowed set are replaced by underscores.</p> <h2>forward_path (default: see postconf -d output)</h2>
<p>The <b><a href="/docs/linux/man/8-local/">local</a></b>(8) delivery agent search list for finding a .forward file with user-specified delivery methods. The first file that is found is used.</p>
<p>The forward_path value is not subject to Postfix configuration parameter $name expansion. Instead, the following $name expansions are done on forward_path before the search actually happens. The result of $name expansion is filtered with the character set that is specified with the forward_expansion_filter parameter.</p>
<dl> 
<dt><b>$user</b></dt> 
<dd>The recipient's username.</dd> 
<dt><b>$shell</b></dt> 
<dd>The recipient's login shell pathname.</dd> 
<dt><b>$home</b></dt> 
<dd>The recipient's home directory.</dd> 
<dt><b>$recipient</b></dt> 
<dd>The full recipient address.</dd> 
<dt><b>$extension</b></dt> 
<dd>The optional recipient address extension.</dd> 
<dt><b>$domain</b></dt> 
<dd>The recipient domain.</dd> 
<dt><b>$local</b></dt> 
<dd>The entire recipient localpart.</dd> 
<dt><b>$recipient_delimiter</b></dt> 
<dd>The address extension delimiter that was found in the recipient address (Postfix 2.11 and later), or the 'first' delimiter specified with the system-wide recipient address extension delimiter (Postfix 3.5.22, 3.6.12, 3.7.8, 3.8.3 and later). Historically, this was always the system-wide recipient address extension delimiter (Postfix 2.10 and earlier).</dd> 
<dt><b>${name?value}</b></dt> 
 
<dt><b>${name?{value}}</b> (Postfix &gt;= 3.0)</dt> 
<dd>Expands to <i>value</i> when <i>$name</i> is non-empty.</dd> 
<dt><b>${name:value}</b></dt> 
 
<dt><b>${name:{value}}</b> (Postfix &gt;= 3.0)</dt> 
<dd>Expands to <i>value</i> when <i>$name</i> is empty.</dd> 
<dt><b>${name?{value1}:{value2}}</b> (Postfix &gt;= 3.0)</dt> 
<dd>Expands to <i>value1</i> when <i>$name</i> is non-empty, <i>value2</i> otherwise.</dd>
</dl>
<p>Instead of $name you can also specify ${name} or $(name).</p>
<p>Examples:</p>

<pre>forward_path = /var/forward/$user
forward_path =
    /var/forward/$user/.forward$recipient_delimiter$extension,
    /var/forward/$user/.forward</pre> <h2>frozen_delivered_to (default: yes)</h2>
<p>Update the <b><a href="/docs/linux/man/8-local/">local</a></b>(8) delivery agent's idea of the Delivered-To: address (see prepend_delivered_header) only once, at the start of a delivery attempt; do not update the Delivered-To: address while expanding aliases or .forward files.</p>
<p>This feature is available in Postfix 2.3 and later. With older Postfix releases, the behavior is as if this parameter is set to &quot;no&quot;. The old setting can be expensive with deeply nested aliases or .forward files. When an alias or .forward file changes the Delivered-To: address, it ties up one queue file and one cleanup process instance while mail is being forwarded.</p> <h2>full_name_encoding_charset (default: utf-8)</h2>
<p>The character set name (also called &quot;charset&quot;) that Postfix will output when it automatically generates an RFC 2047 encoded full name. Encoding non-ASCII full names can avoid the need to use SMTPUTF8, and therefore can avoid incompatibility with sites that do not support SMTPUTF8.</p>
<p>The encoded names look like &quot;=?charset?q?gibberish?=&quot; with quoted-printable encoding, or &quot;=?charset?b?gibberish?=&quot; with base64 encoding. Postfix uses quoted-printable encoding for a full name that is short or mostly printable ASCII, and uses base64 otherwise.</p>
<p>Background: when a message without a From: header is submitted with the Postfix <b><a href="/docs/linux/man/1-sendmail/">sendmail</a></b>(1) command, the Postfix <b><a href="/docs/linux/man/8-cleanup/">cleanup</a></b>(8) daemon will add a From: header and will try to use the sender's full name specified with the Postfix <b><a href="/docs/linux/man/1-sendmail/">sendmail</a></b>(1) &quot;-F&quot; option, with the Postfix <b><a href="/docs/linux/man/1-sendmail/">sendmail</a></b>(1) &quot;NAME&quot; environment variable, or with the GECOS field in the UNIX password database. In the latter case, Postfix will replace the &quot;&amp;&quot; character with the login name, with a lowercase ASCII first character converted to uppercase.</p>
<p>NOTE: Postfix does not convert between character sets. The full_name_encoding_charset parameter specifies the character set of the full name in the Postfix sendmail &quot;-F&quot; option, in the Postfix sendmail &quot;NAME&quot; environment variable, or in the GECOS field of the UNIX password database. The parameter value is also part of the encoded full name, and informs a Mail User Agent how to display the decoded gibberish.</p>
<p>Specify a valid character set name such as &quot;utf-8&quot; or &quot;iso-8859-1 (specify the latter for full names that use the Latin1 encoding). The character set name is case insensitive. When a character set name violates RFC 2047 syntax, Postfix will log a warning and will skip the full name.</p>
<p>This feature is available in Postfix &gt;= 3.10.</p> <h2>hash_queue_depth (default: 1)</h2>
<p>The number of subdirectory levels for queue directories listed with the hash_queue_names parameter. Queue hashing is implemented by creating one or more levels of directories with one-character names. Originally, these directory names were equal to the first characters of the queue file name, with the hexadecimal representation of the file creation time in microseconds.</p>
<p>With long queue file names, queue hashing produces the same results as with short names. The file creation time in microseconds is converted into hexadecimal form before the result is used for queue hashing. The base 16 encoding gives finer control over the number of subdirectories than is possible with the base 52 encoding of long queue file names.</p>
<p>After changing the hash_queue_names or hash_queue_depth parameter, execute the command &quot;<b>postfix reload</b>&quot;.</p> <h2>hash_queue_names (default: deferred, defer)</h2>
<p>The names of queue directories that are split across multiple subdirectory levels.</p>
<p>Before Postfix version 2.2, the default list of hashed queues was significantly larger. Claims about improvements in file system technology suggest that hashing of the incoming and active queues is no longer needed. Fewer hashed directories speed up the time needed to restart Postfix.</p>
<p>After changing the hash_queue_names or hash_queue_depth parameter, execute the command &quot;<b>postfix reload</b>&quot;.</p> <h2>header_address_token_limit (default: 10240)</h2>
<p>The maximal number of address tokens are allowed in an address message header. Information that exceeds the limit is discarded. The limit is enforced by the <b><a href="/docs/linux/man/8-cleanup/">cleanup</a></b>(8) server.</p> <h2>header_checks (default: empty)</h2>
<p>Optional lookup tables for content inspection of primary non-MIME message headers, as specified in the <b><a href="/docs/linux/man/5-header_checks/">header_checks</a></b>(5) manual page.</p> <h2>header_from_format (default: standard)</h2>
<p>The format of the Postfix-generated <b>From:</b> header. This setting affects the appearance of 'full name' information when a local program such as /bin/mail submits a message without a From: header through the Postfix <b><a href="/docs/linux/man/1-sendmail/">sendmail</a></b>(1) command.</p>
<p>Specify one of the following:</p>
<dl> 
<dt><b>standard</b> (default)</dt> 
<dd>Produce a header formatted as &quot;<b>From:</b> <i>name</i><b> &lt;</b><i>address</i><b>&gt;</b>&quot;. This is the default as of Postfix 3.3.</dd> 
<dt><b>obsolete</b></dt> 
<dd>Produce a header formatted as &quot;<b>From:</b> <i>address</i> <b>(</b><i>name</i><b>)</b>&quot;. This is the behavior prior to Postfix 3.3.</dd>
</dl>
<p>Notes:</p>
<ul> <li>Postfix generates the format &quot;<b>From:</b> <i>address</i>&quot; when <i>name</i> information is unavailable or the envelope sender address is empty. This is the same behavior as prior to Postfix 3.3.</li> <li>In the <b>standard</b> form, the <i>name</i> will be quoted if it contains <b>specials</b> as defined in RFC 5322, or the &quot;!%&quot; address operators.</li> <li>The Postfix <b><a href="/docs/linux/man/1-sendmail/">sendmail</a></b>(1) command gets <i>name</i> information from the <b>-F</b> command-line option, from the <b>NAME</b> environment variable, or from the UNIX password file.</li>
</ul>
<p>This feature is available in Postfix 3.3 and later.</p> <h2>header_size_limit (default: 102400)</h2>
<p>The maximal amount of memory in bytes for storing a message header. If a header is larger, the excess is discarded. The limit is enforced by the <b><a href="/docs/linux/man/8-cleanup/">cleanup</a></b>(8) server.</p> <h2>helpful_warnings (default: yes)</h2>
<p>Log warnings about problematic configuration settings, and provide helpful suggestions.</p>
<p>This feature is available in Postfix 2.0 and later.</p> <h2>home_mailbox (default: empty)</h2>
<p>Optional pathname of a mailbox file relative to a <b><a href="/docs/linux/man/8-local/">local</a></b>(8) user's home directory.</p>
<p>Specify a pathname ending in &quot;/&quot; for qmail-style delivery.</p>
<p>The precedence of <b><a href="/docs/linux/man/8-local/">local</a></b>(8) delivery features from high to low is: aliases, .forward files, mailbox_transport_maps, mailbox_transport, mailbox_command_maps, mailbox_command, home_mailbox, mail_spool_directory, fallback_transport_maps, fallback_transport and luser_relay.</p>
<p>Examples:</p>

<pre>home_mailbox = Mailbox
home_mailbox = Maildir/</pre> <h2>hopcount_limit (default: 50)</h2>
<p>The maximal number of Received: message headers that is allowed in the primary message headers. A message that exceeds the limit is bounced, in order to stop a mailer loop.</p> <h2>html_directory (default: see postconf -d output)</h2>
<p>The location of Postfix HTML files that describe how to build, configure or operate a specific Postfix subsystem or feature.</p> <h2>ignore_mx_lookup_error (default: no)</h2>
<p>Ignore DNS MX lookups that produce no response. By default, the Postfix SMTP client defers delivery and tries again after some delay. This behavior is required by the SMTP standard.</p>
<p>Specify &quot;ignore_mx_lookup_error = yes&quot; to force a DNS A record lookup instead. This violates the SMTP standard and can result in mis-delivery of mail.</p> <h2>ignore_srv_lookup_error (default: no)</h2>
<p>When SRV record lookup fails, fall back to MX or IP address lookup as if SRV record lookup was not enabled.</p>
<p>This feature is available in Postfix 3.8 and later.</p> <h2>import_environment (default: see postconf -d output)</h2>
<p>The list of environment variables that a privileged Postfix process will import from a non-Postfix parent process, or name=value environment overrides. Unprivileged utilities will enforce the name=value overrides, but otherwise will not change their process environment. Examples of relevant environment variables:</p>
<dl> 
<dt><b>TZ</b></dt> 
<dd>May be needed for sane time keeping on most System-V-ish systems.</dd> 
<dt><b>DISPLAY</b></dt> 
<dd>Needed for debugging Postfix daemons with an X-windows debugger.</dd> 
<dt><b>XAUTHORITY</b></dt> 
<dd>Needed for debugging Postfix daemons with an X-windows debugger.</dd> 
<dt><b>MAIL_CONFIG</b></dt> 
<dd>Needed to make &quot;<b>postfix -c</b>&quot; work.</dd> 
<dt><b>POSTLOG_HOSTNAME</b></dt> 
<dd>Needed to make &quot;<b>maillog_file</b>&quot; work during daemon process initialization.</dd> 
<dt><b>POSTLOG_SERVICE</b></dt> 
<dd>Needed to make &quot;<b>maillog_file</b>&quot; work during daemon process initialization.</dd> 
<dt><b>XDG_RUNTIME_DIR</b></dt> 
<dd>Needed for debugging Postfix daemons with an XDG-style debugger.</dd>
</dl>
<p>Specify a list of names and/or name=value pairs, separated by whitespace or comma. Specify &quot;{ name=value }&quot; to protect whitespace or comma in environment variable values (whitespace after the opening &quot;{&quot; and before the closing &quot;}&quot; is ignored). The form name=value is supported with Postfix version 2.1 and later; the use of {} is supported with Postfix 3.0 and later.</p> <h2>in_flow_delay (default: 1s)</h2>
<p>Time to pause before accepting a new message, when the message arrival rate exceeds the message delivery rate. This feature is turned on by default (it's disabled on SCO UNIX due to an SCO bug).</p>
<p>With the default 100 Postfix SMTP server process limit, &quot;in_flow_delay = 1s&quot; limits the mail inflow to 100 messages per second above the number of messages delivered per second.</p>
<p>Specify 0 to disable the feature. Valid delays are 0..10.</p> <h2>inet_interfaces (default: all)</h2>
<p>The local network interface addresses that this mail system receives mail on. Specify &quot;all&quot; to receive mail on all network interfaces (default), &quot;loopback-only&quot; to receive mail on loopback network interfaces only (Postfix version 2.2 and later), or zero or more IPv4 or IPv6 addresses (IPv6 is supported in Postfix version 2.2 and later). The parameter also controls whether Postfix will accept mail for user@[ip.address], and prevents Postfix from delivering mail to a host that has equal or larger MX preference. Specify an empty value if Postfix does not receive mail over the network, or if all network listeners have an explicit IP address in master.cf.</p>
<p>Note 1: you need to stop and start Postfix when this parameter changes.</p>
<p>Note 2: address information may be enclosed inside [], but this form is not required here.</p>
<p>When smtp_bind_address and/or smtp_bind_address6 are not specified, the inet_interfaces setting may constrain the source IP address for an outbound SMTP or LMTP connection as described below.</p>
<p>The following text is specific to SMTP and IPv4. The same reasoning applies to the IPv6 protocol, and to the Postfix LMTP client. To disable IPv4 or IPv6 support in the Postfix SMTP and LMTP client, use inet_protocols.</p>
<ul> <li>When inet_interfaces specifies one IPv4 address, and that is not a loopback address, the Postfix SMTP client uses that as the source address for outbound IPv4 connections.</li> <li>Otherwise, the Postfix SMTP client does not constrain the source IPv4 address, and connects using a system-chosen source IPv4 address. This includes the cases where inet_interfaces is empty, where it specifies <b>all</b>, or where it contains no IPv4 address, one IPv4 address that is a loopback address, or multiple IPv4 addresses.</li>
</ul>
<p>A Postfix SMTP client may fail to reach some remote SMTP servers when the client source IP address is constrained explicitly with smtp_bind_address or smtp_bind_address6, or implicitly with inet_interfaces. This can happen when Postfix runs on a multi-homed system such as a firewall, the Postfix SMTP source client IP address is constrained to one specific network interface, and the remote SMTP server must be reached through a different interface. Setting smtp_bind_address to 0.0.0.0 avoids the potential problem for IPv4, and setting smtp_bind_address6 to :: solves the problem for IPv6.</p>
<p>A better solution for multi-homed systems is to leave inet_interfaces at the default value and instead use explicit IP addresses in the master.cf SMTP server definitions. This preserves the Postfix SMTP client's loop detection, by ensuring that each side of the firewall knows that the other IP address is still the same host. Setting $inet_interfaces to a single IPv4 and/or IPV6 address is primarily useful with virtual hosting of domains on secondary IP addresses, when each IP address serves a different domain (and has a different $myhostname setting).</p>
<p>See also the proxy_interfaces parameter, for network addresses that are forwarded to Postfix by way of a proxy or address translator.</p>
<p>Examples:</p>

<pre>inet_interfaces = all (DEFAULT)
inet_interfaces = loopback-only (Postfix version 2.2 and later)
inet_interfaces = 127.0.0.1
inet_interfaces = 127.0.0.1, [::1] (Postfix version 2.2 and later)
inet_interfaces = 192.168.1.2, 127.0.0.1</pre> <h2>inet_protocols (default: see 'postconf -d' output)</h2>
<p>The Internet protocols Postfix will attempt to use when making or accepting connections. Specify one or more of &quot;ipv4&quot; or &quot;ipv6&quot;, separated by whitespace or commas. The form &quot;all&quot; is equivalent to &quot;ipv4, ipv6&quot; or &quot;ipv4&quot;, depending on whether the operating system implements IPv6.</p>
<p>With Postfix 2.8 and earlier the default is &quot;ipv4&quot;. For backwards compatibility with these releases, the Postfix 2.9 and later upgrade procedure appends an explicit &quot;inet_protocols = ipv4&quot; setting to main.cf when no explicit setting is present. This compatibility workaround will be phased out as IPv6 deployment becomes more common.</p>
<p>This feature is available in Postfix 2.2 and later.</p>
<p>Note: you MUST stop and start Postfix after changing this parameter.</p>
<p>On systems that pre-date IPV6_V6ONLY support (RFC 3493), an IPv6 server will also accept IPv4 connections, even when IPv4 is turned off with the inet_protocols parameter. On systems with IPV6_V6ONLY support, Postfix will use separate server sockets for IPv6 and IPv4, and each will accept only connections for the corresponding protocol.</p>
<p>When IPv4 support is enabled via the inet_protocols parameter, Postfix will look up DNS type A records, and will convert IPv4-in-IPv6 client IP addresses (::ffff:1.2.3.4) to their original IPv4 form (1.2.3.4). The latter is needed on hosts that pre-date IPV6_V6ONLY support (RFC 3493).</p>
<p>When IPv6 support is enabled via the inet_protocols parameter, Postfix will do DNS type AAAA record lookups.</p>
<p>When both IPv4 and IPv6 support are enabled, the Postfix SMTP client will choose the protocol as specified with the smtp_address_preference parameter. Postfix versions before 2.8 attempt to connect via IPv6 before attempting to use IPv4.</p>
<p>Examples:</p>

<pre>inet_protocols = ipv4
inet_protocols = all (DEFAULT)
inet_protocols = ipv6
inet_protocols = ipv4, ipv6</pre> <h2>info_log_address_format (default: external)</h2>
<p>The email address form that will be used in non-debug logging (info, warning, etc.). As of Postfix 3.5 when an address localpart contains spaces or other special characters, the localpart will be quoted, for example:</p>

<pre>    from=&lt;&quot;name with spaces&quot;@example.com&gt;</pre><p>Older Postfix versions would log the internal (unquoted) form:</p>

<pre>    from=&lt;name with spaces@example.com&gt;</pre><p>The external and internal forms are identical for the vast majority of email addresses that contain no spaces or other special characters in the localpart.</p>
<p>The logging in external form is consistent with the address form that Postfix 3.2 and later prefer for most table lookups. This is therefore the more useful form for non-debug logging.</p>
<p>Specify &quot;<b>info_log_address_format = internal</b>&quot; for backwards compatibility.</p>
<p>Postfix uses the unquoted form internally, because an attacker can specify an email address in different forms by playing games with quotes and backslashes. An attacker should not be able to use such games to circumvent Postfix access policies.</p>
<p>This feature is available in Postfix 3.5 and later.</p> <h2>initial_destination_concurrency (default: 5)</h2>
<p>The initial per-destination concurrency level for parallel delivery to the same destination. With per-destination recipient limit &gt; 1, a destination is a domain, otherwise it is a recipient.</p>
<p>Use <i>transport</i>_initial_destination_concurrency to specify a transport-specific override, where <i>transport</i> is the master.cf name of the message delivery transport (Postfix 2.5 and later).</p>
<p>Warning: with concurrency of 1, one bad message can be enough to block all mail to a site.</p> <h2>internal_mail_filter_classes (default: empty)</h2>
<p>What categories of Postfix-generated mail are subject to before-queue content inspection by non_smtpd_milters, header_checks and body_checks. Specify zero or more of the following, separated by whitespace or comma.</p>
<dl> 
<dt><b>bounce</b></dt> 
<dd>Inspect the content of delivery status notifications.</dd> 
<dt><b>notify</b></dt> 
<dd>Inspect the content of postmaster notifications by the <b><a href="/docs/linux/man/8-smtp/">smtp</a></b>(8) and <b><a href="/docs/linux/man/8-smtpd/">smtpd</a></b>(8) processes.</dd>
</dl>
<p>NOTE: It's generally not safe to enable content inspection of Postfix-generated email messages. The user is warned.</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>invalid_hostname_reject_code (default: 501)</h2>
<p>The numerical Postfix SMTP server response code when the client HELO or EHLO command parameter is rejected by the reject_invalid_helo_hostname restriction.</p>
<p>Do not change this unless you have a complete understanding of RFC 5321.</p> <h2>ipc_idle (default: version dependent)</h2>
<p>The time after which a client closes an idle internal communication channel. The purpose is to allow Postfix daemon processes to terminate voluntarily after they become idle. This is used, for example, by the Postfix address resolving and rewriting clients.</p>
<p>With Postfix 2.4 the default value was reduced from 100s to 5s.</p>
<p>Specify a non-zero time value (an integral value plus an optional one-letter suffix that specifies the time unit). Time units: s (seconds), m (minutes), h (hours), d (days), w (weeks). The default time unit is s (seconds).</p> <h2>ipc_timeout (default: 3600s)</h2>
<p>The time limit for sending or receiving information over an internal communication channel. The purpose is to break out of deadlock situations. If the time limit is exceeded the software aborts with a fatal error.</p>
<p>Specify a non-zero time value (an integral value plus an optional one-letter suffix that specifies the time unit). Time units: s (seconds), m (minutes), h (hours), d (days), w (weeks). The default time unit is s (seconds).</p> <h2>ipc_ttl (default: 1000s)</h2>
<p>The time after which a client closes an active internal communication channel. The purpose is to allow Postfix daemon processes to terminate voluntarily after reaching their client limit. This is used, for example, by the Postfix address resolving and rewriting clients.</p>
<p>Specify a non-zero time value (an integral value plus an optional one-letter suffix that specifies the time unit). Time units: s (seconds), m (minutes), h (hours), d (days), w (weeks). The default time unit is s (seconds).</p>
<p>This feature is available in Postfix 2.1 and later.</p> <h2>known_tcp_ports (default: lmtp=24, smtp=25, smtps=submissions=465, submission=587)</h2>
<p>Optional setting that avoids lookups in the <b><a href="/docs/linux/man/5-services/">services</a></b>(5) database. This feature was implemented to address inconsistencies in the name of the port &quot;465&quot; service. The ABNF is:</p>
<p> <br/> known_tcp_ports = empty | name-to-port *(&quot;,&quot; name-to-port) <br/> name-to-port = 1*(service-name &quot;=') port-number <br/>
</p>
<p>The comma is required. Whitespace is optional but it cannot appear inside a service name or port number.</p>
<p>This feature is available in Postfix 3.6 and later.</p> <h2>line_length_limit (default: 2048)</h2>
<p>Upon input, long lines are chopped up into pieces of at most this length; upon delivery, long lines are reconstructed.</p> <h2>lmdb_map_size (default: 16777216)</h2>
<p>The initial OpenLDAP LMDB database size limit in bytes. Each time a database becomes full, its size limit is doubled.</p>
<p>This feature is available in Postfix 2.11 and later.</p> <h2>lmtp_address_preference (default: ipv6)</h2>
<p>The LMTP-specific version of the smtp_address_preference configuration parameter. See there for details.</p>
<p>This feature is available in Postfix 2.8 and later.</p> <h2>lmtp_address_verify_target (default: rcpt)</h2>
<p>The LMTP-specific version of the smtp_address_verify_target configuration parameter. See there for details.</p>
<p>This feature is available in Postfix 3.0 and later.</p> <h2>lmtp_assume_final (default: no)</h2>
<p>When a remote LMTP server announces no DSN support, assume that the server performs final delivery, and send &quot;delivered&quot; delivery status notifications instead of &quot;relayed&quot;. The default setting is backwards compatible to avoid the infinitesimal possibility of breaking existing LMTP-based content filters.</p> <h2>lmtp_balance_inet_protocols (default: yes)</h2>
<p>The LMTP-specific version of the smtp_balance_inet_protocols configuration parameter. See there for details.</p>
<p>This feature is available in Postfix 3.3 and later.</p> <h2>lmtp_bind_address (default: empty)</h2>
<p>The LMTP-specific version of the smtp_bind_address configuration parameter. See there for details.</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>lmtp_bind_address6 (default: empty)</h2>
<p>The LMTP-specific version of the smtp_bind_address6 configuration parameter. See there for details.</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>lmtp_bind_address_enforce (default: empty)</h2>
<p>The LMTP-specific version of the smtp_bind_address_enforce configuration parameter. See there for details.</p>
<p>This feature is available in Postfix 3.7 and later.</p> <h2>lmtp_body_checks (default: empty)</h2>
<p>The LMTP-specific version of the smtp_body_checks configuration parameter. See there for details.</p>
<p>This feature is available in Postfix 2.5 and later.</p> <h2>lmtp_cache_connection (default: yes)</h2>
<p>Keep Postfix LMTP client connections open for up to $max_idle seconds. When the LMTP client receives a request for the same connection the connection is reused.</p>
<p>This parameter is available in Postfix version 2.2 and earlier. With Postfix version 2.3 and later, see lmtp_connection_cache_on_demand, lmtp_connection_cache_destinations, or lmtp_connection_reuse_time_limit.</p>
<p>The effectiveness of cached connections will be determined by the number of remote LMTP servers in use, and the concurrency limit specified for the Postfix LMTP client. Cached connections are closed under any of the following conditions:</p>
<ul> <li>The Postfix LMTP client idle time limit is reached. This limit is specified with the Postfix max_idle configuration parameter.</li> <li>A delivery request specifies a different destination than the one currently cached.</li> <li>The per-process limit on the number of delivery requests is reached. This limit is specified with the Postfix max_use configuration parameter.</li> <li>Upon the onset of another delivery request, the remote LMTP server associated with the current session does not respond to the RSET command.</li>
</ul>
<p>Most of these limitations have been with the Postfix connection cache that is shared among multiple LMTP client programs.</p> <h2>lmtp_cname_overrides_servername (default: yes)</h2>
<p>The LMTP-specific version of the smtp_cname_overrides_servername configuration parameter. See there for details.</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>lmtp_connect_timeout (default: 0s)</h2>
<p>The Postfix LMTP client time limit for completing a TCP connection, or zero (use the operating system built-in time limit). When no connection can be made within the deadline, the LMTP client tries the next address on the mail exchanger list.</p>
<p>Specify a non-negative time value (an integral value plus an optional one-letter suffix that specifies the time unit). Time units: s (seconds), m (minutes), h (hours), d (days), w (weeks). The default time unit is s (seconds).</p>
<p>Example:</p>

<pre>lmtp_connect_timeout = 30s</pre> <h2>lmtp_connection_cache_destinations (default: empty)</h2>
<p>The LMTP-specific version of the smtp_connection_cache_destinations configuration parameter. See there for details.</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>lmtp_connection_cache_on_demand (default: yes)</h2>
<p>The LMTP-specific version of the smtp_connection_cache_on_demand configuration parameter. See there for details.</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>lmtp_connection_cache_time_limit (default: 2s)</h2>
<p>The LMTP-specific version of the smtp_connection_cache_time_limit configuration parameter. See there for details.</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>lmtp_connection_reuse_count_limit (default: 0)</h2>
<p>The LMTP-specific version of the smtp_connection_reuse_count_limit configuration parameter. See there for details.</p>
<p>This feature is available in Postfix 2.11 and later.</p> <h2>lmtp_connection_reuse_time_limit (default: 300s)</h2>
<p>The LMTP-specific version of the smtp_connection_reuse_time_limit configuration parameter. See there for details.</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>lmtp_data_done_timeout (default: 600s)</h2>
<p>The Postfix LMTP client time limit for sending the LMTP &quot;.&quot;, and for receiving the remote LMTP server response. When no response is received within the deadline, a warning is logged that the mail may be delivered multiple times.</p>
<p>Specify a non-zero time value (an integral value plus an optional one-letter suffix that specifies the time unit). Time units: s (seconds), m (minutes), h (hours), d (days), w (weeks). The default time unit is s (seconds).</p> <h2>lmtp_data_init_timeout (default: 120s)</h2>
<p>The Postfix LMTP client time limit for sending the LMTP DATA command, and for receiving the remote LMTP server response.</p>
<p>Specify a non-zero time value (an integral value plus an optional one-letter suffix that specifies the time unit). Time units: s (seconds), m (minutes), h (hours), d (days), w (weeks). The default time unit is s (seconds).</p> <h2>lmtp_data_xfer_timeout (default: 180s)</h2>
<p>The Postfix LMTP client time limit for sending the LMTP message content. When the connection stalls for more than $lmtp_data_xfer_timeout the LMTP client terminates the transfer.</p>
<p>Specify a non-zero time value (an integral value plus an optional one-letter suffix that specifies the time unit). Time units: s (seconds), m (minutes), h (hours), d (days), w (weeks). The default time unit is s (seconds).</p> <h2>lmtp_defer_if_no_mx_address_found (default: no)</h2>
<p>The LMTP-specific version of the smtp_defer_if_no_mx_address_found configuration parameter. See there for details.</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>lmtp_delivery_status_filter (default: empty)</h2>
<p>The LMTP-specific version of the smtp_delivery_status_filter configuration parameter. See there for details.</p>
<p>This feature is available in Postfix 3.0 and later.</p> <h2>lmtp_destination_concurrency_limit (default: $default_destination_concurrency_limit)</h2>
<p>The maximal number of parallel deliveries to the same destination via the lmtp message delivery transport. This limit is enforced by the queue manager. The message delivery transport name is the first field in the entry in the master.cf file.</p> <h2>lmtp_destination_recipient_limit (default: $default_destination_recipient_limit)</h2>
<p>The maximal number of recipients per message for the lmtp message delivery transport. This limit is enforced by the queue manager. The message delivery transport name is the first field in the entry in the master.cf file.</p>
<p>Setting this parameter to a value of 1 changes the meaning of lmtp_destination_concurrency_limit from concurrency per domain into concurrency per recipient.</p> <h2>lmtp_discard_lhlo_keyword_address_maps (default: empty)</h2>
<p>Lookup tables, indexed by the remote LMTP server address, with case insensitive lists of LHLO keywords (pipelining, starttls, auth, etc.) that the Postfix LMTP client will ignore in the LHLO response from a remote LMTP server. See lmtp_discard_lhlo_keywords for details. The table is not indexed by hostname for consistency with smtpd_discard_ehlo_keyword_address_maps.</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>lmtp_discard_lhlo_keywords (default: empty)</h2>
<p>A case insensitive list of LHLO keywords (pipelining, starttls, auth, etc.) that the Postfix LMTP client will ignore in the LHLO response from a remote LMTP server.</p>
<p>This feature is available in Postfix 2.3 and later.</p>
<p>Notes:</p>
<ul> <li>Specify the <b>silent-discard</b> pseudo keyword to prevent this action from being logged.</li> <li>Use the lmtp_discard_lhlo_keyword_address_maps feature to discard LHLO keywords selectively.</li>
</ul> <h2>lmtp_dns_reply_filter (default: empty)</h2>
<p>Optional filter for Postfix LMTP client DNS lookup results. See smtp_dns_reply_filter for details including an example.</p>
<p>This feature is available in Postfix 3.0 and later.</p> <h2>lmtp_dns_resolver_options (default: empty)</h2>
<p>The LMTP-specific version of the smtp_dns_resolver_options configuration parameter. See there for details.</p>
<p>This feature is available in Postfix 2.8 and later.</p> <h2>lmtp_dns_support_level (default: empty)</h2>
<p>The LMTP-specific version of the smtp_dns_support_level configuration parameter. See there for details.</p>
<p>This feature is available in Postfix 2.11 and later.</p> <h2>lmtp_enforce_tls (default: no)</h2>
<p>The LMTP-specific version of the smtp_enforce_tls configuration parameter. See there for details.</p>
<p>This feature is deprecated as of Postfix 3.9. Specify lmtp_tls_security_level instead.</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>lmtp_fallback_relay (default: empty)</h2>
<p>Optional list of relay hosts for LMTP destinations that can't be found or that are unreachable. In main.cf elements are separated by whitespace or commas.</p>
<p>By default, mail is returned to the sender when a destination is not found, and delivery is deferred when a destination is unreachable.</p>
<p>The fallback relays must be TCP destinations, specified without a leading &quot;inet:&quot; prefix. Specify a host or host:port. Since MX lookups do not apply with LMTP, there is no need to use the &quot;[host]&quot; or &quot;[host]:port&quot; forms. If you specify multiple LMTP destinations, Postfix will try them in the specified order.</p>
<p>This feature is available in Postfix 3.1 and later.</p> <h2>lmtp_generic_maps (default: empty)</h2>
<p>The LMTP-specific version of the smtp_generic_maps configuration parameter. See there for details.</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>lmtp_header_checks (default: empty)</h2>
<p>The LMTP-specific version of the smtp_header_checks configuration parameter. See there for details.</p>
<p>This feature is available in Postfix 2.5 and later.</p> <h2>lmtp_host_lookup (default: dns)</h2>
<p>The LMTP-specific version of the smtp_host_lookup configuration parameter. See there for details.</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>lmtp_lhlo_name (default: $myhostname)</h2>
<p>The hostname to send in the LMTP LHLO command.</p>
<p>The default value is the machine hostname. Specify a hostname or [ip.add.re.ss] or [ip:v6:add:re::ss].</p>
<p>This information can be specified in the main.cf file for all LMTP clients, or it can be specified in the master.cf file for a specific client, for example:</p>

<pre>/etc/postfix/master.cf:
    mylmtp ... lmtp -o lmtp_lhlo_name=foo.bar.com</pre><p>This feature is available in Postfix 2.3 and later.</p> <h2>lmtp_lhlo_timeout (default: 300s)</h2>
<p>The Postfix LMTP client time limit for sending the LHLO command, and for receiving the initial remote LMTP server response.</p>
<p>Time units: s (seconds), m (minutes), h (hours), d (days), w (weeks). The default time unit is s (seconds).</p> <h2>lmtp_line_length_limit (default: 998)</h2>
<p>The LMTP-specific version of the smtp_line_length_limit configuration parameter. See there for details.</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>lmtp_log_tls_feature_status (default: yes)</h2>
<p>The LMTP-specific version of the smtp_log_tls_feature_status configuration parameter. See there for details.</p>
<p>This feature is available in Postfix &gt;= 3.11.</p> <h2>lmtp_mail_timeout (default: 300s)</h2>
<p>The Postfix LMTP client time limit for sending the MAIL FROM command, and for receiving the remote LMTP server response.</p>
<p>Specify a non-zero time value (an integral value plus an optional one-letter suffix that specifies the time unit). Time units: s (seconds), m (minutes), h (hours), d (days), w (weeks). The default time unit is s (seconds).</p> <h2>lmtp_mime_header_checks (default: empty)</h2>
<p>The LMTP-specific version of the smtp_mime_header_checks configuration parameter. See there for details.</p>
<p>This feature is available in Postfix 2.5 and later.</p> <h2>lmtp_min_data_rate (default: 500)</h2>
<p>The LMTP-specific version of the smtp_min_data_rate configuration parameter. See there for details.</p>
<p>This feature is available in Postfix 3.7 and later.</p> <h2>lmtp_mx_address_limit (default: 5)</h2>
<p>The LMTP-specific version of the smtp_mx_address_limit configuration parameter. See there for details.</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>lmtp_mx_session_limit (default: 2)</h2>
<p>The LMTP-specific version of the smtp_mx_session_limit configuration parameter. See there for details.</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>lmtp_nested_header_checks (default: empty)</h2>
<p>The LMTP-specific version of the smtp_nested_header_checks configuration parameter. See there for details.</p>
<p>This feature is available in Postfix 2.5 and later.</p> <h2>lmtp_per_record_deadline (default: no)</h2>
<p>The LMTP-specific version of the smtp_per_record_deadline configuration parameter. See there for details.</p>
<p>This feature is available in Postfix 2.9 and later.</p> <h2>lmtp_per_request_deadline (default: no)</h2>
<p>The LMTP-specific version of the smtp_per_request_deadline configuration parameter. See there for details.</p>
<p>This feature is available in Postfix 3.7 and later.</p> <h2>lmtp_pix_workaround_delay_time (default: 10s)</h2>
<p>The LMTP-specific version of the smtp_pix_workaround_delay_time configuration parameter. See there for details.</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>lmtp_pix_workaround_maps (default: empty)</h2>
<p>The LMTP-specific version of the smtp_pix_workaround_maps configuration parameter. See there for details.</p>
<p>This feature is available in Postfix 2.4 and later.</p> <h2>lmtp_pix_workaround_threshold_time (default: 500s)</h2>
<p>The LMTP-specific version of the smtp_pix_workaround_threshold_time configuration parameter. See there for details.</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>lmtp_pix_workarounds (default: empty)</h2>
<p>The LMTP-specific version of the smtp_pix_workaround configuration parameter. See there for details.</p>
<p>This feature is available in Postfix 2.4 and later.</p> <h2>lmtp_quit_timeout (default: 300s)</h2>
<p>The Postfix LMTP client time limit for sending the QUIT command, and for receiving the remote LMTP server response.</p>
<p>Specify a non-zero time value (an integral value plus an optional one-letter suffix that specifies the time unit). Time units: s (seconds), m (minutes), h (hours), d (days), w (weeks). The default time unit is s (seconds).</p> <h2>lmtp_quote_rfc821_envelope (default: yes)</h2>
<p>The LMTP-specific version of the smtp_quote_rfc821_envelope configuration parameter. See there for details.</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>lmtp_randomize_addresses (default: yes)</h2>
<p>The LMTP-specific version of the smtp_randomize_addresses configuration parameter. See there for details.</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>lmtp_rcpt_timeout (default: 300s)</h2>
<p>The Postfix LMTP client time limit for sending the RCPT TO command, and for receiving the remote LMTP server response.</p>
<p>Specify a non-zero time value (an integral value plus an optional one-letter suffix that specifies the time unit). Time units: s (seconds), m (minutes), h (hours), d (days), w (weeks). The default time unit is s (seconds).</p> <h2>lmtp_reply_filter (default: empty)</h2>
<p>The LMTP-specific version of the smtp_reply_filter configuration parameter. See there for details.</p>
<p>This feature is available in Postfix 2.7 and later.</p> <h2>lmtp_requiretls_policy (default: opportunistic)</h2>
<p>The LMTP-specific version of the smtp_requiretls_policy configuration parameter. See there for details.</p>
<p>This feature is available in Postfix &gt;= 3.11.</p> <h2>lmtp_rset_timeout (default: 20s)</h2>
<p>The Postfix LMTP client time limit for sending the RSET command, and for receiving the remote LMTP server response. The LMTP client sends RSET in order to finish a recipient address probe, or to verify that a cached connection is still alive.</p>
<p>Specify a non-zero time value (an integral value plus an optional one-letter suffix that specifies the time unit). Time units: s (seconds), m (minutes), h (hours), d (days), w (weeks). The default time unit is s (seconds).</p> <h2>lmtp_sasl_auth_cache_name (default: empty)</h2>
<p>The LMTP-specific version of the smtp_sasl_auth_cache_name configuration parameter. See there for details.</p>
<p>This feature is available in Postfix 2.5 and later.</p> <h2>lmtp_sasl_auth_cache_time (default: 90d)</h2>
<p>The LMTP-specific version of the smtp_sasl_auth_cache_time configuration parameter. See there for details.</p>
<p>This feature is available in Postfix 2.5 and later.</p> <h2>lmtp_sasl_auth_enable (default: no)</h2>
<p>Enable SASL authentication in the Postfix LMTP client.</p> <h2>lmtp_sasl_auth_soft_bounce (default: yes)</h2>
<p>The LMTP-specific version of the smtp_sasl_auth_soft_bounce configuration parameter. See there for details.</p>
<p>This feature is available in Postfix 2.5 and later.</p> <h2>lmtp_sasl_mechanism_filter (default: empty)</h2>
<p>The LMTP-specific version of the smtp_sasl_mechanism_filter configuration parameter. See there for details.</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>lmtp_sasl_password_maps (default: empty)</h2>
<p>Optional Postfix LMTP client lookup tables with one username:password entry per host or domain. If a remote host or domain has no username:password entry, then the Postfix LMTP client will not attempt to authenticate to the remote host.</p> <h2>lmtp_sasl_password_result_delimiter (default: :)</h2>
<p>The LMTP-specific version of the smtp_sasl_password_result_delimiter configuration parameter. See there for details.</p> <h2>lmtp_sasl_path (default: empty)</h2>
<p>Implementation-specific information that is passed through to the SASL plug-in implementation that is selected with <b>lmtp_sasl_type</b>. Typically this specifies the name of a configuration file or rendezvous point.</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>lmtp_sasl_security_options (default: noplaintext, noanonymous)</h2>
<p>SASL security options; as of Postfix 2.3 the list of available features depends on the SASL client implementation that is selected with <b>lmtp_sasl_type</b>.</p>
<p>The following security features are defined for the <b>cyrus</b> client SASL implementation:</p>
<dl> 
<dt><b>noplaintext</b></dt> 
<dd>Disallow authentication methods that use plaintext passwords.</dd> 
<dt><b>noactive</b></dt> 
<dd>Disallow authentication methods that are vulnerable to non-dictionary active attacks.</dd> 
<dt><b>nodictionary</b></dt> 
<dd>Disallow authentication methods that are vulnerable to passive dictionary attacks.</dd> 
<dt><b>noanonymous</b></dt> 
<dd>Disallow anonymous logins.</dd>
</dl>
<p>Example:</p>

<pre>lmtp_sasl_security_options = noplaintext</pre> <h2>lmtp_sasl_tls_security_options (default: $lmtp_sasl_security_options)</h2>
<p>The LMTP-specific version of the smtp_sasl_tls_security_options configuration parameter. See there for details.</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>lmtp_sasl_tls_verified_security_options (default: $lmtp_sasl_tls_security_options)</h2>
<p>The LMTP-specific version of the smtp_sasl_tls_verified_security_options configuration parameter. See there for details.</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>lmtp_sasl_type (default: cyrus)</h2>
<p>The SASL plug-in type that the Postfix LMTP client should use for authentication. The available types are listed with the &quot;<b>postconf -A</b>&quot; command.</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>lmtp_send_dummy_mail_auth (default: no)</h2>
<p>The LMTP-specific version of the smtp_send_dummy_mail_auth configuration parameter. See there for details.</p>
<p>This feature is available in Postfix 2.9 and later.</p> <h2>lmtp_send_xforward_command (default: no)</h2>
<p>Send an XFORWARD command to the remote LMTP server when the LMTP LHLO server response announces XFORWARD support. This allows an <b><a href="/docs/linux/man/8-lmtp/">lmtp</a></b>(8) delivery agent, used for content filter message injection, to forward the name, address, protocol and HELO name of the original client to the content filter and downstream LMTP server. Before you change the value to yes, it is best to make sure that your content filter supports this command.</p>
<p>This feature is available in Postfix 2.1 and later.</p> <h2>lmtp_sender_dependent_authentication (default: no)</h2>
<p>The LMTP-specific version of the smtp_sender_dependent_authentication configuration parameter. See there for details.</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>lmtp_skip_5xx_greeting (default: yes)</h2>
<p>The LMTP-specific version of the smtp_skip_5xx_greeting configuration parameter. See there for details.</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>lmtp_skip_quit_response (default: no)</h2>
<p>Wait for the response to the LMTP QUIT command.</p> <h2>lmtp_starttls_timeout (default: 300s)</h2>
<p>The LMTP-specific version of the smtp_starttls_timeout configuration parameter. See there for details.</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>lmtp_tcp_port (default: 24)</h2>
<p>The default TCP port that the Postfix LMTP client connects to. Specify a symbolic name (see <b><a href="/docs/linux/man/5-services/">services</a></b>(5)) or a numeric port.</p> <h2>lmtp_tls_CAfile (default: empty)</h2>
<p>The LMTP-specific version of the smtp_tls_CAfile configuration parameter. See there for details.</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>lmtp_tls_CApath (default: empty)</h2>
<p>The LMTP-specific version of the smtp_tls_CApath configuration parameter. See there for details.</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>lmtp_tls_block_early_mail_reply (default: empty)</h2>
<p>The LMTP-specific version of the smtp_tls_block_early_mail_reply configuration parameter. See there for details.</p>
<p>This feature is available in Postfix 2.7 and later.</p> <h2>lmtp_tls_cert_file (default: empty)</h2>
<p>The LMTP-specific version of the smtp_tls_cert_file configuration parameter. See there for details.</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>lmtp_tls_chain_files (default: empty)</h2>
<p>The LMTP-specific version of the smtp_tls_chain_files configuration parameter. See there for details.</p>
<p>This feature is available in Postfix 3.4 and later.</p> <h2>lmtp_tls_ciphers (default: medium)</h2>
<p>The LMTP-specific version of the smtp_tls_ciphers configuration parameter. See there for details.</p>
<p>This feature is available in Postfix 2.6 and later.</p> <h2>lmtp_tls_connection_reuse (default: no)</h2>
<p>The LMTP-specific version of the smtp_tls_connection_reuse configuration parameter. See there for details.</p>
<p>This feature is available in Postfix 3.4 and later.</p> <h2>lmtp_tls_dcert_file (default: empty)</h2>
<p>The LMTP-specific version of the smtp_tls_dcert_file configuration parameter. See there for details.</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>lmtp_tls_dkey_file (default: $lmtp_tls_dcert_file)</h2>
<p>The LMTP-specific version of the smtp_tls_dkey_file configuration parameter. See there for details.</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>lmtp_tls_eccert_file (default: empty)</h2>
<p>The LMTP-specific version of the smtp_tls_eccert_file configuration parameter. See there for details.</p>
<p>This feature is available in Postfix 2.6 and later, when Postfix is compiled and linked with OpenSSL 1.0.0 or later.</p> <h2>lmtp_tls_eckey_file (default: empty)</h2>
<p>The LMTP-specific version of the smtp_tls_eckey_file configuration parameter. See there for details.</p>
<p>This feature is available in Postfix 2.6 and later, when Postfix is compiled and linked with OpenSSL 1.0.0 or later.</p> <h2>lmtp_tls_enable_rpk (default: yes)</h2>
<p>The LMTP-specific version of the smtp_tls_enable_rpk configuration parameter. See there for details.</p>
<p>This feature is available in Postfix 3.9 and later.</p> <h2>lmtp_tls_enforce_peername (default: yes)</h2>
<p>The LMTP-specific version of the smtp_tls_enforce_peername configuration parameter. See there for details.</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>lmtp_tls_enforce_sts_mx_patterns (default: yes)</h2>
<p>See smtp_tls_enforce_sts_mx_patterns.</p>
<p>This feature is available in Postfix &gt;= 3.10.5.</p> <h2>lmtp_tls_exclude_ciphers (default: empty)</h2>
<p>The LMTP-specific version of the smtp_tls_exclude_ciphers configuration parameter. See there for details.</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>lmtp_tls_fingerprint_cert_match (default: empty)</h2>
<p>The LMTP-specific version of the smtp_tls_fingerprint_cert_match configuration parameter. See there for details.</p>
<p>This feature is available in Postfix 2.5 and later.</p> <h2>lmtp_tls_fingerprint_digest (default: see postconf -d output)</h2>
<p>The LMTP-specific version of the smtp_tls_fingerprint_digest configuration parameter. See there for details.</p>
<p>This feature is available in Postfix 2.5 and later.</p> <h2>lmtp_tls_force_insecure_host_tlsa_lookup (default: no)</h2>
<p>The LMTP-specific version of the smtp_tls_force_insecure_host_tlsa_lookup configuration parameter. See there for details.</p>
<p>This feature is available in Postfix 2.11 and later.</p> <h2>lmtp_tls_key_file (default: $lmtp_tls_cert_file)</h2>
<p>The LMTP-specific version of the smtp_tls_key_file configuration parameter. See there for details.</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>lmtp_tls_loglevel (default: 0)</h2>
<p>The LMTP-specific version of the smtp_tls_loglevel configuration parameter. See there for details.</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>lmtp_tls_mandatory_ciphers (default: medium)</h2>
<p>The LMTP-specific version of the smtp_tls_mandatory_ciphers configuration parameter. See there for details.</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>lmtp_tls_mandatory_exclude_ciphers (default: empty)</h2>
<p>The LMTP-specific version of the smtp_tls_mandatory_exclude_ciphers configuration parameter. See there for details.</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>lmtp_tls_mandatory_protocols (default: see 'postconf -d' output)</h2>
<p>The LMTP-specific version of the smtp_tls_mandatory_protocols configuration parameter. See there for details.</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>lmtp_tls_note_starttls_offer (default: no)</h2>
<p>The LMTP-specific version of the smtp_tls_note_starttls_offer configuration parameter. See there for details.</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>lmtp_tls_per_site (default: empty)</h2>
<p>The LMTP-specific version of the smtp_tls_per_site configuration parameter. See there for details.</p>
<p>This feature is deprecated as of Postfix 3.9. Specify lmtp_tls_policy_maps instead.</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>lmtp_tls_policy_maps (default: empty)</h2>
<p>The LMTP-specific version of the smtp_tls_policy_maps configuration parameter. See there for details.</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>lmtp_tls_protocols (default: see 'postconf -d' output)</h2>
<p>The LMTP-specific version of the smtp_tls_protocols configuration parameter. See there for details.</p>
<p>This feature is available in Postfix 2.6 and later.</p> <h2>lmtp_tls_scert_verifydepth (default: 9)</h2>
<p>The LMTP-specific version of the smtp_tls_scert_verifydepth configuration parameter. See there for details.</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>lmtp_tls_secure_cert_match (default: nexthop)</h2>
<p>The LMTP-specific version of the smtp_tls_secure_cert_match configuration parameter. See there for details.</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>lmtp_tls_security_level (default: empty)</h2>
<p>The LMTP-specific version of the smtp_tls_security_level configuration parameter. See there for details.</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>lmtp_tls_servername (default: empty)</h2>
<p>The LMTP-specific version of the smtp_tls_servername configuration parameter. See there for details.</p>
<p>This feature is available in Postfix 3.4 and later.</p> <h2>lmtp_tls_session_cache_database (default: empty)</h2>
<p>The LMTP-specific version of the smtp_tls_session_cache_database configuration parameter. See there for details.</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>lmtp_tls_session_cache_timeout (default: 3600s)</h2>
<p>The LMTP-specific version of the smtp_tls_session_cache_timeout configuration parameter. See there for details.</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>lmtp_tls_trust_anchor_file (default: empty)</h2>
<p>The LMTP-specific version of the smtp_tls_trust_anchor_file configuration parameter. See there for details.</p>
<p>This feature is available in Postfix 2.11 and later.</p> <h2>lmtp_tls_verify_cert_match (default: hostname)</h2>
<p>The LMTP-specific version of the smtp_tls_verify_cert_match configuration parameter. See there for details.</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>lmtp_tls_wrappermode (default: no)</h2>
<p>The LMTP-specific version of the smtp_tls_wrappermode configuration parameter. See there for details.</p>
<p>This feature is available in Postfix 3.0 and later.</p> <h2>lmtp_use_tls (default: no)</h2>
<p>The LMTP-specific version of the smtp_use_tls configuration parameter. See there for details.</p>
<p>This feature is deprecated as of Postfix 3.9. Specify lmtp_tls_security_level instead.</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>lmtp_xforward_timeout (default: 300s)</h2>
<p>The Postfix LMTP client time limit for sending the XFORWARD command, and for receiving the remote LMTP server response.</p>
<p>In case of problems the client does NOT try the next address on the mail exchanger list.</p>
<p>Specify a non-zero time value (an integral value plus an optional one-letter suffix that specifies the time unit). Time units: s (seconds), m (minutes), h (hours), d (days), w (weeks). The default time unit is s (seconds).</p>
<p>This feature is available in Postfix 2.1 and later.</p> <h2>local_command_shell (default: empty)</h2>
<p>Optional shell program for <b><a href="/docs/linux/man/8-local/">local</a></b>(8) delivery to non-Postfix commands. By default, non-Postfix commands are executed directly; commands are given to the default shell (typically, /bin/sh) only when they contain shell meta characters or shell built-in commands.</p>
<p>&quot;sendmail's restricted shell&quot; (smrsh) is what most people will use in order to restrict what programs can be run from e.g. .forward files (smrsh is part of the Sendmail distribution).</p>
<p>Note: when a shell program is specified, it is invoked even when the command contains no shell built-in commands or meta characters.</p>
<p>Example:</p>

<pre>local_command_shell = /some/where/smrsh -c
local_command_shell = /bin/bash -c</pre> <h2>local_delivery_status_filter (default: $default_delivery_status_filter)</h2>
<p>Optional filter for the <b><a href="/docs/linux/man/8-local/">local</a></b>(8) delivery agent to change the status code or explanatory text of successful or unsuccessful deliveries. See default_delivery_status_filter for details.</p>
<p>This feature is available in Postfix 3.0 and later.</p> <h2>local_destination_concurrency_limit (default: 2)</h2>
<p>The maximal number of parallel deliveries via the local mail delivery transport to the same recipient (when &quot;local_destination_recipient_limit = 1&quot;) or the maximal number of parallel deliveries to the same local domain (when &quot;local_destination_recipient_limit &gt; 1&quot;). This limit is enforced by the queue manager. The message delivery transport name is the first field in the entry in the master.cf file.</p>
<p>A low limit of 2 is recommended, just in case someone has an expensive shell command in a .forward file or in an alias (e.g., a mailing list manager). You don't want to run lots of those at the same time.</p> <h2>local_destination_recipient_limit (default: 1)</h2>
<p>The maximal number of recipients per message delivery via the local mail delivery transport. This limit is enforced by the queue manager. The message delivery transport name is the first field in the entry in the master.cf file.</p>
<p>Setting this parameter to a value &gt; 1 changes the meaning of local_destination_concurrency_limit from concurrency per recipient into concurrency per domain.</p> <h2>local_header_rewrite_clients (default: permit_inet_interfaces)</h2>
<p>Rewrite or add message headers in mail from these clients, updating incomplete addresses with the domain name in $myorigin or $mydomain, and adding missing headers.</p>
<p>See the append_at_myorigin and append_dot_mydomain parameters for details of how domain names are appended to incomplete addresses.</p>
<p>See remote_header_rewrite_domain to optionally rewrite or add message headers in mail from other clients.</p>
<p>Specify a list of zero or more of the following:</p>
<dl> 
<dt><b>permit_inet_interfaces</b></dt> 
<dd>Append the domain name in $myorigin or $mydomain when the client IP address matches $inet_interfaces. This is enabled by default.</dd> 
<dt><b>permit_mynetworks</b></dt> 
<dd>Append the domain name in $myorigin or $mydomain when the client IP address matches any network or network address listed in $mynetworks. This setting will not prevent remote mail header address rewriting when mail from a remote client is forwarded by a neighboring system.</dd> 
<dt><b>permit_sasl_authenticated </b></dt> 
<dd>Append the domain name in $myorigin or $mydomain when the client is successfully authenticated via the RFC 4954 (AUTH) protocol.</dd> 
<dt><b>permit_tls_clientcerts </b></dt> 
<dd>Append the domain name in $myorigin or $mydomain when the remote SMTP client TLS certificate fingerprint or public key fingerprint (Postfix 2.9 and later) is listed in $relay_clientcerts. The fingerprint digest algorithm is configurable via the smtpd_tls_fingerprint_digest parameter (hard-coded as md5 prior to Postfix version 2.5). <br/> The default algorithm is <b>sha256</b> with Postfix &gt;= 3.6 and the <b>compatibility_level</b> set to 3.6 or higher. With Postfix &lt;= 3.5, the default algorithm is <b>md5</b>. The best-practice algorithm is now <b>sha256</b>. Recent advances in hash function cryptanalysis have led to md5 and sha1 being deprecated in favor of sha256. However, as long as there are no known &quot;second pre-image&quot; attacks against the older algorithms, their use in this context, though not recommended, is still likely safe.</dd> 
<dt><b>permit_tls_all_clientcerts </b></dt> 
<dd>Append the domain name in $myorigin or $mydomain when the remote SMTP client TLS certificate is successfully verified, regardless of whether it is listed on the server, and regardless of the certifying authority.</dd> 
<dt><b>check_address_map </b><i>type:table</i> </dt> 
 
<dt><b></b><i>type:table</i> </dt> 
<dd>Append the domain name in $myorigin or $mydomain when the client IP address matches the specified lookup table. The lookup result is ignored, and no subnet lookup is done. This is suitable for, e.g., pop-before-smtp lookup tables.</dd>
</dl>
<p>Examples:</p>
<p>The Postfix &lt; 2.2 backwards compatible setting: always rewrite message headers, and always append my own domain to incomplete header addresses.</p>

<pre>local_header_rewrite_clients = static:all</pre><p>The purist (and default) setting: rewrite headers only in mail from Postfix sendmail and in SMTP mail from this machine.</p>

<pre>local_header_rewrite_clients = permit_inet_interfaces</pre><p>The intermediate setting: rewrite header addresses and append $myorigin or $mydomain information only with mail from Postfix sendmail, from local clients, or from authorized SMTP clients.</p>
<p>Note: this setting will not prevent remote mail header address rewriting when mail from a remote client is forwarded by a neighboring system.</p>

<pre>local_header_rewrite_clients = permit_mynetworks,
    permit_sasl_authenticated permit_tls_clientcerts
    check_address_map lmdb:/etc/postfix/pop-before-smtp</pre><p>Instead of lmdb:, some systems use cdb:, hash:, or dbm:.</p> <h2>local_login_sender_maps (default: static:*)</h2>
<p>A list of lookup tables that are searched by the UNIX login name, and that return a list of allowed envelope sender patterns separated by space or comma. These sender patterns are enforced by the Postfix <b><a href="/docs/linux/man/1-postdrop/">postdrop</a></b>(1) command. The default is backwards-compatible: every user may specify any sender envelope address.</p>
<p>When no UNIX login name is available, the <b><a href="/docs/linux/man/1-postdrop/">postdrop</a></b>(1) command will prepend &quot;<b>uid:</b>&quot; to the numerical UID and use that instead.</p>
<p>This feature ignores address extensions in the user-specified envelope sender address.</p>
<p>Note: to enforce that the From: header address matches the envelope sender (MAIL FROM) address, specify an external filter such as a Milter, with the non_smtpd_milters parameter. For example: https://github.com/magcks/milterfrom.</p>
<p>The following sender patterns are special; these cannot be used as part of a longer pattern.</p>
<dl> 
<dt><b> * </b></dt> 
<dd>This pattern allows any envelope sender address.</dd> 
<dt><b> &lt;&gt; </b></dt> 
<dd>This pattern allows the empty envelope sender address. See the empty_address_local_login_sender_maps_lookup_key configuration parameter.</dd> 
<dt><b> @</b><i>domain</i></dt> 
<dd>This pattern allows an envelope sender address when the '<b>@</b>' and <i>domain</i> part match.</dd>
</dl>
<p>Examples:</p>

<pre>/etc/postfix/main.cf:
    # Allow root and postfix full control, anyone else can only
    # send mail as themselves. Use &quot;uid:&quot; followed by the numerical
    # UID when the UID has no entry in the UNIX password file.
    local_login_sender_maps =
        inline:{ { root = * }, { postfix = * } },
        pcre:/etc/postfix/login_senders</pre>

<pre>/etc/postfix/login_senders:
   # Allow both the bare username and the user@domain forms.
    /(.+)/ $1 $1@example.com</pre>
<p>This feature is available in Postfix 3.6 and later.</p> <h2>local_recipient_maps (default: proxy:unix:passwd.byname $alias_maps)</h2>
<p>Lookup tables with all names or addresses of valid local recipients. A recipient address is local when its domain matches $mydestination, $inet_interfaces or $proxy_interfaces.</p>
<p>If the local_recipient_maps parameter value is non-empty (the default), then the Postfix SMTP server queries local_recipient_maps as specified in &quot;Local recipient table query format&quot;, and rejects mail for unknown local recipients. Other Postfix interfaces such as the Postfix <b><a href="/docs/linux/man/1-sendmail/">sendmail</a></b>(1) command may still accept an &quot;unknown&quot; recipient.</p>
<p>The default local_recipient_maps setting assumes that local_transport specifies the UNIX-compatible <b><a href="/docs/linux/man/8-local/">local</a></b>(8) delivery agent which queries the UNIX passwd database (typically, /etc.passwd) and the local aliases database (typically, /etc/aliases). The proxy: agent allows the Postfix SMTP server to access the UNIX passwd database from outside a chroot jail.</p>
<p>For other local mail delivery configurations, see &quot;When you need to change the local_recipient_maps setting in main.cf&quot;.</p>
<p>Technically, tables listed with $local_recipient_maps are used as lists: The Postfix SMTP server needs to know only if a lookup string is found or not, but it does not use the result from table lookup.</p>
<p>Specify zero or more &quot;type:name&quot; lookup tables, separated by whitespace or comma. Tables will be searched in the specified order until a match is found.</p>
<p>To turn off local recipient checking in the Postfix SMTP server, specify &quot;local_recipient_maps =&quot; (i.e. empty).</p>
<p>Examples:</p>

<pre>local_recipient_maps =</pre> <h2>local_transport (default: local:$myhostname)</h2>
<p>The default mail delivery transport and next-hop destination for final delivery to domains listed with mydestination, and for [ipaddress] destinations that match $inet_interfaces or $proxy_interfaces. This information can be overruled with the <b><a href="/docs/linux/man/5-transport/">transport</a></b>(5) table.</p>
<p>By default, local mail is delivered to the transport called &quot;local&quot;, which is just the name of a service that is defined the master.cf file.</p>
<p>Specify a string of the form <i>transport:nexthop</i>, where <i>transport</i> is the name of a mail delivery transport defined in master.cf. The <i>:nexthop</i> destination is optional; its syntax is documented in the manual page of the corresponding delivery agent.</p>
<p>Beware: if you override the default local delivery agent then you need to review the LOCAL_RECIPIENT_README document, otherwise the SMTP server may reject mail for local recipients.</p> <h2>luser_relay (default: empty)</h2>
<p>Optional catch-all destination for unknown <b><a href="/docs/linux/man/8-local/">local</a></b>(8) recipients. By default, mail for unknown recipients in domains that match $mydestination, $inet_interfaces or $proxy_interfaces is returned as undeliverable.</p>
<p>The luser_relay value is not subject to Postfix configuration parameter $name expansion. Instead, the following $name expansions are done:</p>
<dl> 
<dt><b>$domain</b></dt> 
<dd>The recipient domain.</dd> 
<dt><b>$extension</b></dt> 
<dd>The recipient address extension.</dd> 
<dt><b>$home</b></dt> 
<dd>The recipient's home directory.</dd> 
<dt><b>$local</b></dt> 
<dd>The entire recipient address localpart.</dd> 
<dt><b>$recipient</b></dt> 
<dd>The full recipient address.</dd> 
<dt><b>$recipient_delimiter</b></dt> 
<dd>The address extension delimiter that was found in the recipient address (Postfix 2.11 and later), or the system-wide recipient address extension delimiter (Postfix 2.10 and earlier).</dd> 
<dt><b>$shell</b></dt> 
<dd>The recipient's login shell.</dd> 
<dt><b>$user</b></dt> 
<dd>The recipient username.</dd> 
<dt><b>${name?value}</b></dt> 
 
<dt><b>${name?{value}}</b> (Postfix &gt;= 3.0)</dt> 
<dd>Expands to <i>value</i> when <i>$name</i> is non-empty.</dd> 
<dt><b>${name:value}</b></dt> 
 
<dt><b>${name:{value}}</b> (Postfix &gt;= 3.0)</dt> 
<dd>Expands to <i>value</i> when <i>$name</i> is empty.</dd> 
<dt><b>${name?{value1}:{value2}}</b> (Postfix &gt;= 3.0)</dt> 
<dd>Expands to <i>value1</i> when <i>$name</i> is non-empty, <i>value2</i> otherwise.</dd>
</dl>
<p>Instead of $name you can also specify ${name} or $(name).</p>
<p>Note: luser_relay works only for the Postfix <b><a href="/docs/linux/man/8-local/">local</a></b>(8) delivery agent.</p>
<p>Note: if you use this feature for accounts not in the UNIX password file, then you must specify &quot;local_recipient_maps =&quot; (i.e. empty) in the main.cf file, otherwise the Postfix SMTP server will reject mail for non-UNIX accounts with &quot;User unknown in local recipient table&quot;.</p>
<p>Examples:</p>

<pre>luser_relay = $user@other.host
luser_relay = $local@other.host
luser_relay = admin+$local</pre> <h2>mail_name (default: Postfix)</h2>
<p>The mail system name that is displayed in Received: headers, in the SMTP greeting banner, and in bounced mail.</p> <h2>mail_owner (default: postfix)</h2>
<p>The UNIX system account that owns the Postfix queue and most Postfix daemon processes. Specify the name of an unprivileged user account that does not share a user or group ID with other accounts, and that owns no other files or processes on the system. In particular, don't specify nobody or daemon. PLEASE USE A DEDICATED USER ID AND GROUP ID.</p>
<p>When this parameter value is changed you need to re-run &quot;<b>postfix</b> <b>set-permissions</b>&quot; (with Postfix version 2.0 and earlier: &quot;<b>/etc/postfix/post-install set-permissions</b>&quot;.</p> <h2>mail_release_date (default: see postconf -d output)</h2>
<p>The Postfix release date, in &quot;YYYYMMDD&quot; format.</p> <h2>mail_spool_directory (default: see postconf -d output)</h2>
<p>The directory where <b><a href="/docs/linux/man/8-local/">local</a></b>(8) UNIX-style mailboxes are kept. The default setting depends on the system type. Specify a name ending in / for maildir-style delivery.</p>
<p>Note: maildir delivery is done with the privileges of the recipient. If you use the mail_spool_directory setting for maildir style delivery, then you must create the top-level maildir directory in advance. Postfix will not create it.</p>
<p>Examples:</p>

<pre>mail_spool_directory = /var/mail
mail_spool_directory = /var/spool/mail</pre> <h2>mail_version (default: see postconf -d output)</h2>
<p>The version of the mail system. Stable releases are named <i>major</i>.<i>minor</i>.<i>patchlevel</i>. Experimental releases also include the release date. The version string can be used in, for example, the SMTP greeting banner.</p> <h2>mailbox_command (default: empty)</h2>
<p>Optional external command that the <b><a href="/docs/linux/man/8-local/">local</a></b>(8) delivery agent should use for mailbox delivery. The command is run with the user ID and the primary group ID privileges of the recipient. Exception: command delivery for root executes with $default_privs privileges. This is not a problem, because 1) mail for root should always be aliased to a real user and 2) don't log in as root, use &quot;su&quot; instead.</p>
<p>The following environment variables are exported to the command:</p>
<dl> 
<dt><b>CLIENT_ADDRESS</b></dt> 
<dd>Remote client network address. Available in Postfix version 2.2 and later.</dd> 
<dt><b>CLIENT_HELO</b></dt> 
<dd>Remote client EHLO command parameter. Available in Postfix version 2.2 and later.</dd> 
<dt><b>CLIENT_HOSTNAME</b></dt> 
<dd>Remote client hostname. Available in Postfix version 2.2 and later.</dd> 
<dt><b>CLIENT_PROTOCOL</b></dt> 
<dd>Remote client protocol. Available in Postfix version 2.2 and later.</dd> 
<dt><b>DOMAIN</b></dt> 
<dd>The domain part of the recipient address.</dd> 
<dt><b>ENVID</b></dt> 
<dd>The optional RFC 3461 envelope ID. Available in Postfix version 3.9 and later</dd> 
<dt><b>EXTENSION</b></dt> 
<dd>The optional address extension.</dd> 
<dt><b>HOME</b></dt> 
<dd>The recipient home directory.</dd> 
<dt><b>LOCAL</b></dt> 
<dd>The recipient address localpart.</dd> 
<dt><b>LOGNAME</b></dt> 
<dd>The recipient's username.</dd> 
<dt><b>ORIGINAL_RECIPIENT</b></dt> 
<dd>The entire recipient address, before any address rewriting or aliasing.</dd> 
<dt><b>RECIPIENT</b></dt> 
<dd>The full recipient address.</dd> 
<dt><b>SASL_METHOD</b></dt> 
<dd>SASL authentication method specified in the remote client AUTH command. Available in Postfix version 2.2 and later.</dd> 
<dt><b>SASL_SENDER</b></dt> 
<dd>SASL sender address specified in the remote client MAIL FROM command. Available in Postfix version 2.2 and later.</dd> 
<dt><b>SASL_USER</b></dt> 
<dd>SASL username specified in the remote client AUTH command. Available in Postfix version 2.2 and later.</dd> 
<dt><b>SENDER</b></dt> 
<dd>The full sender address.</dd> 
<dt><b>SHELL</b></dt> 
<dd>The recipient's login shell.</dd> 
<dt><b>USER</b></dt> 
<dd>The recipient username.</dd>
</dl>
<p>Unlike other Postfix configuration parameters, the mailbox_command parameter is not subjected to $name substitutions. This is to make it easier to specify shell syntax (see example below).</p>
<p>If you can, avoid shell meta characters because they will force Postfix to run an expensive shell process. If you're delivering via &quot;procmail&quot; then running a shell won't make a noticeable difference in the total cost.</p>
<p>Note: if you use the mailbox_command feature to deliver mail system-wide, you must set up an alias that forwards mail for root to a real user.</p>
<p>The precedence of <b><a href="/docs/linux/man/8-local/">local</a></b>(8) delivery features from high to low is: aliases, .forward files, mailbox_transport_maps, mailbox_transport, mailbox_command_maps, mailbox_command, home_mailbox, mail_spool_directory, fallback_transport_maps, fallback_transport and luser_relay.</p>
<p>Examples:</p>

<pre>mailbox_command = /some/where/procmail
mailbox_command = /some/where/procmail -a &quot;$EXTENSION&quot;
mailbox_command = /some/where/maildrop -d &quot;$USER&quot;
        -f &quot;$SENDER&quot; &quot;$EXTENSION&quot;</pre> <h2>mailbox_command_maps (default: empty)</h2>
<p>Optional lookup tables with per-recipient external commands to use for <b><a href="/docs/linux/man/8-local/">local</a></b>(8) mailbox delivery. Behavior is as with mailbox_command.</p>
<p>The precedence of <b><a href="/docs/linux/man/8-local/">local</a></b>(8) delivery features from high to low is: aliases, .forward files, mailbox_transport_maps, mailbox_transport, mailbox_command_maps, mailbox_command, home_mailbox, mail_spool_directory, fallback_transport_maps, fallback_transport and luser_relay.</p>
<p>Specify zero or more &quot;type:name&quot; lookup tables, separated by whitespace or comma. Tables will be searched in the specified order until a match is found.</p> <h2>mailbox_delivery_lock (default: see postconf -d output)</h2>
<p>How to lock a UNIX-style <b><a href="/docs/linux/man/8-local/">local</a></b>(8) mailbox before attempting delivery. For a list of available file locking methods, use the &quot;<b>postconf</b> <b>-l</b>&quot; command.</p>
<p>This setting is ignored with <b>maildir</b> style delivery, because such deliveries are safe without explicit locks.</p>
<p>Note: The <b>dotlock</b> method requires that the recipient UID or GID has write access to the parent directory of the mailbox file.</p>
<p>Note: the default setting of this parameter is system dependent.</p> <h2>mailbox_size_limit (default: 51200000)</h2>
<p>The maximal size of any <b><a href="/docs/linux/man/8-local/">local</a></b>(8) individual mailbox or maildir file, or zero (no limit). In fact, this limits the size of any file that is written to upon local delivery, including files written by external commands that are executed by the <b><a href="/docs/linux/man/8-local/">local</a></b>(8) delivery agent. The value cannot exceed LONG_MAX (typically, a 32-bit or 64-bit signed integer).</p>
<p>This limit must not be smaller than the message size limit.</p> <h2>mailbox_transport (default: empty)</h2>
<p>Optional message delivery transport that the <b><a href="/docs/linux/man/8-local/">local</a></b>(8) delivery agent should use for mailbox delivery to all local recipients, whether or not they are found in the UNIX passwd database.</p>
<p>The precedence of <b><a href="/docs/linux/man/8-local/">local</a></b>(8) delivery features from high to low is: aliases, .forward files, mailbox_transport_maps, mailbox_transport, mailbox_command_maps, mailbox_command, home_mailbox, mail_spool_directory, fallback_transport_maps, fallback_transport and luser_relay.</p> <h2>mailbox_transport_maps (default: empty)</h2>
<p>Optional lookup tables with per-recipient message delivery transports to use for <b><a href="/docs/linux/man/8-local/">local</a></b>(8) mailbox delivery, whether or not the recipients are found in the UNIX passwd database.</p>
<p>The precedence of <b><a href="/docs/linux/man/8-local/">local</a></b>(8) delivery features from high to low is: aliases, .forward files, mailbox_transport_maps, mailbox_transport, mailbox_command_maps, mailbox_command, home_mailbox, mail_spool_directory, fallback_transport_maps, fallback_transport and luser_relay.</p>
<p>Specify zero or more &quot;type:name&quot; lookup tables, separated by whitespace or comma. Tables will be searched in the specified order until a match is found.</p>
<p>For safety reasons, this feature does not allow $number substitutions in regular expression maps.</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>maillog_file (default: empty)</h2>
<p>The name of an optional logfile that is written by the Postfix <b>postlogd</b>(8) service. An empty value selects logging to <b>syslogd</b>(8). Specify &quot;/dev/stdout&quot; to select logging to standard output. Stdout logging requires that Postfix is started with &quot;postfix start-fg&quot;.</p>
<p>Note 1: The maillog_file parameter value must contain a prefix that is specified with the maillog_file_prefixes parameter.</p>
<p>Note 2: Some Postfix non-daemon programs may still log information to <b>syslogd</b>(8), before they have processed their configuration parameters and command-line options.</p>
<p>This feature is available in Postfix 3.4 and later.</p> <h2>maillog_file_compressor (default: gzip)</h2>
<p>The program to run after rotating $maillog_file with &quot;postfix logrotate&quot;. The command is run with the rotated logfile name as its first argument.</p>
<p>This feature is available in Postfix 3.4 and later.</p> <h2>maillog_file_permissions (default: 0600)</h2>
<p>The file access permissions that will be set when the file $maillog_file is created for the first time, or when the file is created after an existing file is rotated. Specify one of: <b>0600</b> (only super-user read/write access), <b>0640</b> (adds 'group' read access), or <b>0644</b> (also adds 'other' read access). The leading '0' is optional.</p>
<p>This feature is available in Postfix 3.9 and later.</p> <h2>maillog_file_prefixes (default: /var, /dev/stdout)</h2>
<p>A list of allowed prefixes for a maillog_file value. This is a safety feature to contain the damage from a single configuration mistake. Specify one or more prefix strings, separated by comma or whitespace.</p>
<p>This feature is available in Postfix 3.4 and later.</p> <h2>maillog_file_rotate_suffix (default: %Y%m%d-%H%M%S)</h2>
<p>The format of the suffix to append to $maillog_file while rotating the file with &quot;postfix logrotate&quot;. See <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3) for syntax. The default suffix, YYYYMMDD-HHMMSS, allows logs to be rotated frequently.</p>
<p>This feature is available in Postfix 3.4 and later.</p> <h2>mailq_path (default: see postconf -d output)</h2>
<p>Sendmail compatibility feature that specifies where the Postfix <b><a href="/docs/linux/man/1-mailq/">mailq</a></b>(1) command is installed. This command can be used to list the Postfix mail queue.</p> <h2>manpage_directory (default: see postconf -d output)</h2>
<p>Where the Postfix manual pages are installed.</p> <h2>maps_rbl_domains (default: empty)</h2>
<p>Obsolete feature: use the reject_rbl_client feature instead.</p> <h2>maps_rbl_reject_code (default: 554)</h2>
<p>The numerical Postfix SMTP server response code when a remote SMTP client request is blocked by the reject_rbl_client, reject_rhsbl_client, reject_rhsbl_reverse_client, reject_rhsbl_sender or reject_rhsbl_recipient restriction.</p>
<p>Do not change this unless you have a complete understanding of RFC 5321.</p> <h2>masquerade_classes (default: envelope_sender, header_sender, header_recipient)</h2>
<p>What addresses are subject to address masquerading.</p>
<p>By default, address masquerading is limited to envelope sender addresses, and to header sender and header recipient addresses. This allows you to use address masquerading on a mail gateway while still being able to forward mail to users on individual machines.</p>
<p>Specify zero or more of: envelope_sender, envelope_recipient, header_sender, header_recipient</p> <h2>masquerade_domains (default: empty)</h2>
<p>Optional list of domains whose subdomain structure will be stripped off in email addresses.</p>
<p>The list is processed left to right, and processing stops at the first match. Thus,</p>

<pre>masquerade_domains = foo.example.com example.com</pre><p>strips &quot;user@any.thing.foo.example.com&quot; to &quot;user@foo.example.com&quot;, but strips &quot;user@any.thing.else.example.com&quot; to &quot;user@example.com&quot;.</p>
<p>A domain name prefixed with ! means do not masquerade this domain or its subdomains. Thus,</p>

<pre>masquerade_domains = !foo.example.com example.com</pre><p>does not change &quot;user@any.thing.foo.example.com&quot; or &quot;user@foo.example.com&quot;, but strips &quot;user@any.thing.else.example.com&quot; to &quot;user@example.com&quot;.</p>
<p>Note: with Postfix version 2.2, message header address masquerading happens only when message header address rewriting is enabled:</p>
<ul> <li>The message is received with the Postfix <b><a href="/docs/linux/man/1-sendmail/">sendmail</a></b>(1) command,</li> <li>The message is received from a network client that matches $local_header_rewrite_clients,</li> <li>The message is received from the network, and the remote_header_rewrite_domain parameter specifies a non-empty value.</li>
</ul>
<p>To get the behavior before Postfix version 2.2, specify &quot;local_header_rewrite_clients = static:all&quot;.</p>
<p>Example:</p>

<pre>masquerade_domains = $mydomain</pre> <h2>masquerade_exceptions (default: empty)</h2>
<p>Optional list of user names that are not subjected to address masquerading, even when their addresses match $masquerade_domains.</p>
<p>By default, address masquerading makes no exceptions.</p>
<p>Specify a list of user names, &quot;/file/name&quot; or &quot;type:table&quot; patterns, separated by commas and/or whitespace. The list is matched left to right, and the search stops on the first match. A &quot;/file/name&quot; pattern is replaced by its contents; a &quot;type:table&quot; lookup table is matched when a name matches a lookup key (the lookup result is ignored). Continue long lines by starting the next line with whitespace. Specify &quot;!pattern&quot; to exclude a name from the list. The form &quot;!/file/name&quot; is supported only in Postfix version 2.4 and later.</p>
<p>Examples:</p>

<pre>masquerade_exceptions = root, mailer-daemon
masquerade_exceptions = root</pre> <h2>master_service_disable (default: empty)</h2>
<p>Selectively disable <b><a href="/docs/linux/man/8-master/">master</a></b>(8) listener ports by service type or by service name and type. Specify a list of service types (&quot;inet&quot;, &quot;unix&quot;, &quot;fifo&quot;, or &quot;pass&quot;) or &quot;name/type&quot; tuples, where &quot;name&quot; is the first field of a master.cf entry and &quot;type&quot; is a service type. As with other Postfix matchlists, a search stops at the first match. Specify &quot;!pattern&quot; to exclude a service from the list. By default, all <b><a href="/docs/linux/man/8-master/">master</a></b>(8) listener ports are enabled.</p>
<p>Note: this feature does not support &quot;/file/name&quot; or &quot;type:table&quot; patterns, nor does it support wildcards such as &quot;*&quot; or &quot;all&quot;. This is intentional.</p>
<p>Examples:</p>

<pre># With Postfix 2.6..2.10 use '.' instead of '/'.
# Turn on all <b>master</b>(8) listener ports (the default).
master_service_disable =
# Turn off only the main SMTP listener port.
master_service_disable = smtp/inet
# Turn off all TCP/IP listener ports.
master_service_disable = inet
# Turn off all TCP/IP listener ports except &quot;foo&quot;.
master_service_disable = !foo/inet, inet</pre>
<p>This feature is available in Postfix 2.6 and later.</p> <h2>max_idle (default: 100s)</h2>
<p>The maximum amount of time that an idle Postfix daemon process waits for an incoming connection before terminating voluntarily. This parameter is ignored by the Postfix queue manager and by other long-lived Postfix daemon processes.</p>
<p>Specify a non-zero time value (an integral value plus an optional one-letter suffix that specifies the time unit). Time units: s (seconds), m (minutes), h (hours), d (days), w (weeks). The default time unit is s (seconds).</p> <h2>max_use (default: 100)</h2>
<p>The maximal number of incoming connections that a Postfix daemon process will service before terminating voluntarily. This parameter is ignored by the Postfix queue manager and by other long-lived Postfix daemon processes.</p> <h2>maximal_backoff_time (default: 4000s)</h2>
<p>The maximal time between attempts to deliver a deferred message.</p>
<p>This parameter should be set to a value greater than or equal to $minimal_backoff_time. See also $queue_run_delay.</p>
<p>Specify a non-zero time value (an integral value plus an optional one-letter suffix that specifies the time unit). Time units: s (seconds), m (minutes), h (hours), d (days), w (weeks). The default time unit is s (seconds).</p> <h2>maximal_queue_lifetime (default: 5d)</h2>
<p>Consider a message as undeliverable, when delivery fails with a temporary error, and the time in the queue has reached the maximal_queue_lifetime limit.</p>
<p>Specify a non-negative time value (an integral value plus an optional one-letter suffix that specifies the time unit). Time units: s (seconds), m (minutes), h (hours), d (days), w (weeks). The default time unit is d (days).</p>
<p>Specify 0 when mail delivery should be tried only once.</p> <h2>message_drop_headers (default: bcc, content-length, resent-bcc, return-path)</h2>
<p>Names of message headers that the <b><a href="/docs/linux/man/8-cleanup/">cleanup</a></b>(8) daemon will remove after applying <b><a href="/docs/linux/man/5-header_checks/">header_checks</a></b>(5) and before invoking Milter applications. The default setting is compatible with Postfix &lt; 3.0.</p>
<p>Specify a list of header names, separated by comma or space. Names are matched in a case-insensitive manner. The list of supported header names is limited only by available memory.</p>
<p>This feature is available in Postfix 3.0 and later.</p> <h2>message_reject_characters (default: empty)</h2>
<p>The set of characters that Postfix will reject in message content. The usual C-like escape sequences are recognized: \a \b \f \n \r \t \v \<i>ddd</i> (up to three octal digits) and \\.</p>
<p>Note 1: this feature does not recognize text that requires MIME decoding. It inspects raw message content, just like header_checks and body_checks.</p>
<p>Note 2: this feature is disabled with &quot;receive_override_options = no_header_body_checks&quot;.</p>
<p>Example:</p>

<pre>message_reject_characters = \0</pre>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>message_size_limit (default: 10240000)</h2>
<p>The maximal size in bytes of a message, including envelope information. The value cannot exceed LONG_MAX (typically, a 32-bit or 64-bit signed integer).</p>
<p>Note: be careful when making changes. Excessively small values will result in the loss of non-delivery notifications, when a bounce message size exceeds the local or remote MTA's message size limit.</p> <h2>message_strip_characters (default: empty)</h2>
<p>The set of characters that Postfix will remove from message content. The usual C-like escape sequences are recognized: \a \b \f \n \r \t \v \<i>ddd</i> (up to three octal digits) and \\.</p>
<p>Note 1: this feature does not recognize text that requires MIME decoding. It inspects raw message content, just like header_checks and body_checks.</p>
<p>Note 2: this feature is disabled with &quot;receive_override_options = no_header_body_checks&quot;.</p>
<p>Example:</p>

<pre>message_strip_characters = \0</pre>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>meta_directory (default: see 'postconf -d' output)</h2>
<p>The location of non-executable files that are shared among multiple Postfix instances, such as postfix-files, dynamicmaps.cf, and the multi-instance template files main.cf.proto and master.cf.proto. This directory should contain only Postfix-related files. Typically, the meta_directory parameter has the same default as the config_directory parameter (/etc/postfix or /usr/local/etc/postfix).</p>
<p>For backwards compatibility with Postfix versions 2.6..2.11, specify &quot;meta_directory = $daemon_directory&quot; in main.cf before installing or upgrading Postfix, or specify &quot;meta_directory = /path/name&quot; on the &quot;make makefiles&quot;, &quot;make install&quot; or &quot;make upgrade&quot; command line.</p>
<p>This feature is available in Postfix 3.0 and later.</p> <h2>milter_command_timeout (default: 30s)</h2>
<p>The time limit for sending an SMTP command to a Milter (mail filter) application, and for receiving the response.</p>
<p>Specify a non-zero time value (an integral value plus an optional one-letter suffix that specifies the time unit). Time units: s (seconds), m (minutes), h (hours), d (days), w (weeks). The default time unit is s (seconds).</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>milter_connect_macros (default: see postconf -d output)</h2>
<p>The macros that are sent to Milter (mail filter) applications after completion of an SMTP connection. See MILTER_README for a list of available macro names and their meanings.</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>milter_connect_timeout (default: 30s)</h2>
<p>The time limit for connecting to a Milter (mail filter) application, and for negotiating protocol options.</p>
<p>Specify a non-zero time value (an integral value plus an optional one-letter suffix that specifies the time unit). Time units: s (seconds), m (minutes), h (hours), d (days), w (weeks). The default time unit is s (seconds).</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>milter_content_timeout (default: 300s)</h2>
<p>The time limit for sending message content to a Milter (mail filter) application, and for receiving the response.</p>
<p>Specify a non-zero time value (an integral value plus an optional one-letter suffix that specifies the time unit). Time units: s (seconds), m (minutes), h (hours), d (days), w (weeks). The default time unit is s (seconds).</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>milter_data_macros (default: see postconf -d output)</h2>
<p>The macros that are sent to version 4 or higher Milter (mail filter) applications after the SMTP DATA command. See MILTER_README for a list of available macro names and their meanings.</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>milter_default_action (default: Postfix &gt;= 3.11: shutdown; Postfix &lt; 3.11: tempfail)</h2>
<p>The default action when a Milter (mail filter) response is unavailable (for example, bad Postfix configuration or Milter failure). Specify one of the following:</p>
<dl> 
<dt>accept</dt> 
<dd>Proceed as if the mail filter was not present.</dd> 
<dt>reject</dt> 
<dd>Reject all further commands in this session with a permanent status code.</dd> 
<dt>tempfail</dt> 
<dd>Reject all further commands in this session with a temporary status code.</dd> 
<dt>shutdown</dt> 
<dd>With smtpd_milters, close the SMTP connection after sending a 421 SMTP reply; with non_smtpd_milters, report a queue file write error. Available in Postfix 3.11 and later.</dd> 
<dt>quarantine</dt> 
<dd>Like &quot;accept&quot;, but freeze the message in the &quot;hold&quot; queue. Available with Postfix 2.6 and later.</dd>
</dl>
<p>The default action was &quot;tempfail&quot; with Postfix 3.10 and earlier.</p>
<p>The default action is &quot;shutdown&quot; with Postfix 3.11 and later, i.e. disconnect the SMTP client. With the old default, Postfix could tempfail all messages that the client sends over a long-lived connection, even if a Milter failure is only temporary.</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>milter_end_of_data_macros (default: see postconf -d output)</h2>
<p>The macros that are sent to Milter (mail filter) applications after the message end-of-data. See MILTER_README for a list of available macro names and their meanings.</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>milter_end_of_header_macros (default: see postconf -d output)</h2>
<p>The macros that are sent to Milter (mail filter) applications after the end of the message header. See MILTER_README for a list of available macro names and their meanings.</p>
<p>This feature is available in Postfix 2.5 and later.</p> <h2>milter_header_checks (default: empty)</h2>
<p>Optional lookup tables for content inspection of message headers that are produced by Milter applications. See the <b><a href="/docs/linux/man/5-header_checks/">header_checks</a></b>(5) manual page available actions. Currently, PREPEND is not implemented.</p>
<p>The following example sends all mail that is marked as SPAM to a spam handling machine. Note that matches are case-insensitive by default.</p>

<pre>/etc/postfix/main.cf:
    milter_header_checks = pcre:/etc/postfix/milter_header_checks</pre>

<pre>/etc/postfix/milter_header_checks:
    /^X-SPAM-FLAG:\s+YES/ FILTER mysmtp:sanitizer.example.com:25</pre>
<p>The milter_header_checks mechanism could also be used for allowlisting. For example it could be used to skip heavy content inspection for DKIM-signed mail from known friendly domains.</p>
<p>This feature is available in Postfix 2.7, and as an optional patch for Postfix 2.6.</p> <h2>milter_helo_macros (default: see postconf -d output)</h2>
<p>The macros that are sent to Milter (mail filter) applications after the SMTP HELO or EHLO command. See MILTER_README for a list of available macro names and their meanings.</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>milter_macro_daemon_name (default: $myhostname)</h2>
<p>The {daemon_name} macro value for Milter (mail filter) applications. See MILTER_README for a list of available macro names and their meanings.</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>milter_macro_defaults (default: empty)</h2>
<p>Optional list of <i>name=value</i> pairs that specify default values for arbitrary macros that Postfix may send to Milter applications. These defaults are used when there is no corresponding information from the message delivery context.</p>
<p>Specify <i>name=value</i> or <i>{name=value}</i> pairs separated by comma or whitespace. Enclose a pair in &quot;{}&quot; when a value contains comma or whitespace (this form ignores whitespace after the enclosing &quot;{&quot;, around the &quot;=&quot;, and before the enclosing &quot;}&quot;).</p>
<p>This feature is available in Postfix 3.1 and later.</p> <h2>milter_macro_v (default: $mail_name $mail_version)</h2>
<p>The {v} macro value for Milter (mail filter) applications. See MILTER_README for a list of available macro names and their meanings.</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>milter_mail_macros (default: see postconf -d output)</h2>
<p>The macros that are sent to Milter (mail filter) applications after the SMTP MAIL FROM command. See MILTER_README for a list of available macro names and their meanings.</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>milter_protocol (default: 6)</h2>
<p>The mail filter protocol version and optional protocol extensions for communication with a Milter application; prior to Postfix 2.6 the default protocol is 2. Postfix sends this version number during the initial protocol handshake. It should match the version number that is expected by the mail filter application (or by its Milter library).</p>
<p>Protocol versions:</p>
<dl> 
<dt>2</dt> 
<dd>Use Sendmail 8 mail filter protocol version 2 (default with Sendmail version 8.11 .. 8.13 and Postfix version 2.3 .. 2.5).</dd> 
<dt>3</dt> 
<dd>Use Sendmail 8 mail filter protocol version 3.</dd> 
<dt>4</dt> 
<dd>Use Sendmail 8 mail filter protocol version 4.</dd> 
<dt>6</dt> 
<dd>Use Sendmail 8 mail filter protocol version 6 (default with Sendmail version 8.14 and Postfix version 2.6).</dd>
</dl>
<p>Protocol extensions:</p>
<dl> 
<dt>no_header_reply</dt> 
<dd>Specify this when the Milter application will not reply for each individual message header.</dd>
</dl>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>milter_rcpt_macros (default: see postconf -d output)</h2>
<p>The macros that are sent to Milter (mail filter) applications after the SMTP RCPT TO command. See MILTER_README for a list of available macro names and their meanings.</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>milter_unknown_command_macros (default: see postconf -d output)</h2>
<p>The macros that are sent to version 3 or higher Milter (mail filter) applications after an unknown SMTP command. See MILTER_README for a list of available macro names and their meanings.</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>mime_boundary_length_limit (default: 2048)</h2>
<p>The maximal length of MIME multipart boundary strings. The MIME processor is unable to distinguish between boundary strings that do not differ in the first $mime_boundary_length_limit characters.</p>
<p>This feature is available in Postfix 2.0 and later.</p> <h2>mime_header_checks (default: $header_checks)</h2>
<p>Optional lookup tables for content inspection of MIME related message headers, as described in the <b><a href="/docs/linux/man/5-header_checks/">header_checks</a></b>(5) manual page.</p>
<p>This feature is available in Postfix 2.0 and later.</p> <h2>mime_nesting_limit (default: 100)</h2>
<p>The maximal recursion level that the MIME processor will handle. Postfix refuses mail that is nested deeper than the specified limit.</p>
<p>This feature is available in Postfix 2.0 and later.</p> <h2>minimal_backoff_time (default: 300s)</h2>
<p>The minimal time between attempts to deliver a deferred message; prior to Postfix 2.4 the default value was 1000s.</p>
<p>This parameter also limits the time an unreachable destination is kept in the short-term, in-memory, destination status cache.</p>
<p>This parameter should be set greater than or equal to $queue_run_delay. See also $maximal_backoff_time.</p>
<p>Specify a non-zero time value (an integral value plus an optional one-letter suffix that specifies the time unit). Time units: s (seconds), m (minutes), h (hours), d (days), w (weeks). The default time unit is s (seconds).</p> <h2>multi_instance_directories (default: empty)</h2>
<p>An optional list of non-default Postfix configuration directories; these directories belong to additional Postfix instances that share the Postfix executable files and documentation with the default Postfix instance, and that are started, stopped, etc., together with the default Postfix instance. Specify a list of pathnames separated by comma or whitespace.</p>
<p>When $multi_instance_directories is empty, the <b><a href="/docs/linux/man/1-postfix/">postfix</a></b>(1) command runs in single-instance mode and operates on a single Postfix instance only. Otherwise, the <b><a href="/docs/linux/man/1-postfix/">postfix</a></b>(1) command runs in multi-instance mode and invokes the multi-instance manager specified with the multi_instance_wrapper parameter. The multi-instance manager in turn executes <b><a href="/docs/linux/man/1-postfix/">postfix</a></b>(1) commands for the default instance and for all Postfix instances in $multi_instance_directories.</p>
<p>Currently, this parameter setting is ignored except for the default main.cf file.</p>
<p>This feature is available in Postfix 2.6 and later.</p> <h2>multi_instance_enable (default: no)</h2>
<p>Allow this Postfix instance to be started, stopped, etc., by a multi-instance manager. By default, new instances are created in a safe state that prevents them from being started inadvertently. This parameter is reserved for the multi-instance manager.</p>
<p>This feature is available in Postfix 2.6 and later.</p> <h2>multi_instance_group (default: empty)</h2>
<p>The optional instance group name of this Postfix instance. A group identifies closely-related Postfix instances that the multi-instance manager can start, stop, etc., as a unit. This parameter is reserved for the multi-instance manager.</p>
<p>This feature is available in Postfix 2.6 and later.</p> <h2>multi_instance_name (default: empty)</h2>
<p>The optional instance name of this Postfix instance. This name becomes also the default value for the syslog_name parameter.</p>
<p>This feature is available in Postfix 2.6 and later.</p> <h2>multi_instance_wrapper (default: empty)</h2>
<p>The pathname of a multi-instance manager command that the <b><a href="/docs/linux/man/1-postfix/">postfix</a></b>(1) command invokes when the multi_instance_directories parameter value is non-empty. The pathname may be followed by initial command arguments separated by whitespace; shell metacharacters such as quotes are not supported in this context.</p>
<p>The <b><a href="/docs/linux/man/1-postfix/">postfix</a></b>(1) command invokes the manager command with the <b><a href="/docs/linux/man/1-postfix/">postfix</a></b>(1) non-option command arguments on the manager command line, and with all installation configuration parameters exported into the manager command process environment. The manager command in turn invokes the <b><a href="/docs/linux/man/1-postfix/">postfix</a></b>(1) command for individual Postfix instances as &quot;postfix -c <i>config_directory</i> <i>command</i>&quot;.</p>
<p>This feature is available in Postfix 2.6 and later.</p> <h2>multi_recipient_bounce_reject_code (default: 550)</h2>
<p>The numerical Postfix SMTP server response code when a remote SMTP client request is blocked by the reject_multi_recipient_bounce restriction.</p>
<p>Do not change this unless you have a complete understanding of RFC 5321.</p>
<p>This feature is available in Postfix 2.1 and later.</p> <h2>mydestination (default: $myhostname, localhost.$mydomain, localhost)</h2>
<p>The list of domains that are delivered via the $local_transport mail delivery transport. By default this is the Postfix <b><a href="/docs/linux/man/8-local/">local</a></b>(8) delivery agent which looks up all recipients in /etc/passwd and /etc/aliases. The SMTP server validates recipient addresses with $local_recipient_maps and rejects non-existent recipients. See also the local domain class in the ADDRESS_CLASS_README file.</p>
<p>The default mydestination value specifies names for the local machine only. On a mail domain gateway, you should also include $mydomain.</p>
<p>The $local_transport delivery method is also selected for mail addressed to user@[the.net.work.address] of the mail system (the IP addresses specified with the inet_interfaces and proxy_interfaces parameters).</p>
<p>Warnings:</p>
<ul> <li>Do not specify the names of virtual domains - those domains are specified elsewhere. See VIRTUAL_README for more information.</li> <li>Do not specify the names of domains that this machine is backup MX host for. See STANDARD_CONFIGURATION_README for how to set up backup MX hosts.</li> <li>By default, the Postfix SMTP server rejects mail for recipients not listed with the local_recipient_maps parameter. See the <b><a href="/docs/linux/man/5-postconf/">postconf</a></b>(5) manual for a description of the local_recipient_maps and unknown_local_recipient_reject_code parameters.</li>
</ul>
<p>Specify a list of host or domain names, &quot;/file/name&quot; or &quot;type:table&quot; patterns, separated by commas and/or whitespace. A &quot;/file/name&quot; pattern is replaced by its contents; a &quot;type:table&quot; lookup table is matched when a name matches a lookup key (the lookup result is ignored). Continue long lines by starting the next line with whitespace.</p>
<p>Examples:</p>

<pre>mydestination = $myhostname, localhost.$mydomain $mydomain
mydestination = $myhostname, localhost.$mydomain www.$mydomain, ftp.$mydomain</pre> <h2>mydomain (default: see postconf -d output)</h2>
<p>The internet domain name of this mail system. The default is to use $myhostname minus the first component, or &quot;localdomain&quot; (Postfix 2.3 and later). $mydomain is used as a default value for many other configuration parameters.</p>
<p>Example:</p>

<pre>mydomain = domain.tld</pre> <h2>myhostname (default: see postconf -d output)</h2>
<p>The internet hostname of this mail system. The default is to use the fully-qualified domain name (FQDN) from gethostname(), or to use the non-FQDN result from gethostname() and append &quot;.$mydomain&quot;. $myhostname is used as a default value for many other configuration parameters.</p>
<p>Example:</p>

<pre>myhostname = host.example.com</pre> <h2>mynetworks (default: see postconf -d output)</h2>
<p>The list of &quot;trusted&quot; remote SMTP clients that have more privileges than &quot;strangers&quot;.</p>
<p>In particular, &quot;trusted&quot; SMTP clients are allowed to relay mail through Postfix. See the smtpd_relay_restrictions parameter description in the <b><a href="/docs/linux/man/5-postconf/">postconf</a></b>(5) manual.</p>
<p>You can specify the list of &quot;trusted&quot; network addresses by hand or you can let Postfix do it for you (which is the default). See the description of the mynetworks_style parameter for more information.</p>
<p>If you specify the mynetworks list by hand, Postfix ignores the mynetworks_style setting.</p>
<p>Specify a list of network addresses or network/netmask patterns, separated by commas and/or whitespace. Continue long lines by starting the next line with whitespace.</p>
<p>The netmask specifies the number of bits in the network part of a host address. You can also specify &quot;/file/name&quot; or &quot;type:table&quot; patterns. A &quot;/file/name&quot; pattern is replaced by its contents; a &quot;type:table&quot; lookup table is matched when a table entry matches a lookup string (the lookup result is ignored).</p>
<p>The list is matched left to right, and the search stops on the first match. Specify &quot;!pattern&quot; to exclude an address or network block from the list. The form &quot;!/file/name&quot; is supported only in Postfix version 2.4 and later.</p>
<p>Note 1: Pattern matching of domain names is controlled by the presence or absence of &quot;mynetworks&quot; in the parent_domain_matches_subdomains parameter value.</p>
<p>Note 2: IP version 6 address information must be specified inside [] in the mynetworks value, and in files specified with &quot;/file/name&quot;. IP version 6 addresses contain the &quot;:&quot; character, and would otherwise be confused with a &quot;type:table&quot; pattern.</p>
<p>Note 3: CIDR ranges cannot be specified in hash tables. Use cidr tables if CIDR ranges are used.</p>
<p>Examples:</p>

<pre>mynetworks = 127.0.0.0/8 168.100.189.0/28
mynetworks = !192.168.0.1, 192.168.0.0/28
mynetworks = 127.0.0.0/8 168.100.189.0/28 [::1]/128 [2001:240:587::]/64
mynetworks = $config_directory/mynetworks
mynetworks = lmdb:/etc/postfix/network_table
mynetworks = cidr:/etc/postfix/network_table.cidr</pre>
<p>Instead of lmdb:, some systems use cdb:, hash:, or dbm:.</p>
<p>Configuration changes will become visible after a minute or so. Use &quot;postfix reload&quot; to eliminate the delay.</p> <h2>mynetworks_style (default: Postfix &gt;= 3.0: host, Postfix &lt; 3.0: subnet)</h2>
<p>The method to generate the default value for the mynetworks parameter. This is the list of trusted networks for relay access control etc.</p>
<ul> <li>Specify &quot;mynetworks_style = host&quot; when Postfix should &quot;trust&quot; only the local machine.</li> <li>Specify &quot;mynetworks_style = subnet&quot; when Postfix should &quot;trust&quot; remote SMTP clients in the same IP subnetworks as the local machine. On Linux, this works correctly only with interfaces specified with the &quot;ifconfig&quot; or &quot;ip&quot; command.</li> <li>Specify &quot;mynetworks_style = class&quot; when Postfix should &quot;trust&quot; remote SMTP clients in the same IP class A/B/C networks as the local machine. Caution: this may cause Postfix to &quot;trust&quot; your entire provider's network. Instead, specify an explicit mynetworks list by hand, as described with the mynetworks configuration parameter.</li>
</ul> <h2>myorigin (default: $myhostname)</h2>
<p>The domain name that locally-posted mail appears to come from, and that locally posted mail is delivered to. The default, $myhostname, is adequate for small sites. If you run a domain with multiple machines, you should (1) change this to $mydomain and (2) set up a domain-wide alias database that aliases each user to user@that.users.mailhost.</p>
<p>Example:</p>

<pre>myorigin = $mydomain</pre> <h2>nested_header_checks (default: $header_checks)</h2>
<p>Optional lookup tables for content inspection of non-MIME message headers in attached messages, as described in the <b><a href="/docs/linux/man/5-header_checks/">header_checks</a></b>(5) manual page.</p>
<p>This feature is available in Postfix 2.0 and later.</p> <h2>newaliases_path (default: see postconf -d output)</h2>
<p>Sendmail compatibility feature that specifies the location of the <b><a href="/docs/linux/man/1-newaliases/">newaliases</a></b>(1) command. This command can be used to rebuild the <b><a href="/docs/linux/man/8-local/">local</a></b>(8) <b><a href="/docs/linux/man/5-aliases/">aliases</a></b>(5) database.</p> <h2>non_bdb_custom_mapping (default: empty)</h2>
<p>When non-Berkeley-DB migration is enabled, an optional mapping from a hash: or btree: type to a non-Berkeley-DB type. This mapping takes precedence over the default mapping from hash: to $default_database_type, and from btree: to $default_cache_db_type.</p>
<ul> <li>Specify a lookup table with a search keys that are a Berkeley DB <i>type</i> (without ':') or <i>type:name</i>.</li> <li>A search key with the form <i>type:name</i> takes precedence over <i>type</i> (without ':').</li> <li>The lookup result must always be a non-Berkeley-DB <i>type</i> (without ':') and must not contain a <i>:name</i>.</li> <li>The mapping table type must not be <b>hash</b> or <b>btree</b>.</li>
</ul>
<p>This feature is available in Postfix &gt;= 3.11.</p> <h2>non_bdb_migration_allow_root_prefixes (default: see 'postconf -d non_bdb_migration_allow_root_prefixes' output)</h2>
<p>A list of trusted pathname prefixes that must be matched when the non-Berkeley-DB migration service (<b>nbdb_reindexd</b>(8)) needs to run <b><a href="/docs/linux/man/1-postmap/">postmap</a></b>(1) or <b><a href="/docs/linux/man/1-postalias/">postalias</a></b>(1) commands with &quot;root&quot; privilege.</p>
<p>This feature is available in Postfix &gt;= 3.11.</p> <h2>non_bdb_migration_allow_user_prefixes (default: see 'postconf -d non_bdb_migration_allow_user_prefixes' output)</h2>
<p>A list of trusted pathname prefixes that must be matched when the non-Berkeley-DB migration service (<b>nbdb_reindexd</b>(8)) needs to run <b><a href="/docs/linux/man/1-postmap/">postmap</a></b>(1) or <b><a href="/docs/linux/man/1-postalias/">postalias</a></b>(1) commands with non-root privilege.</p>
<p>This feature is available in Postfix &gt;= 3.11.</p> <h2>non_bdb_migration_level (default: disable)</h2>
<p>The non-Berkeley-DB migration service level. You are expected to use the command &quot;<b>postfix non-bdb </b><i>name-of-level</i>&quot; to correctly configure the migration service level (see postfix-non-<b>bdb</b>(1).</p>
<dl> 
<dt><b>disable</b></dt> 
<dd>Disable all non-Berkeley-DB migration features. See NON_BERKELEYDB_README#disable for possible negative implications for integration with other software such as mailman.</dd> 
<dt><b>enable-redirect</b> (aliasing)</dt> 
<dd>Enable redirection (aliasing) from Berkeley DB hash to $default_database_type, and from Berkeley DB btree to $default_cache_db_type, but do not automatically create the new cdb or lmdb indexed database files that Postfix programs need. See NON_BERKELEYDB_README#enable-redirect for details and limitations.</dd> 
<dt><b>enable-reindex</b></dt> 
<dd>In addition to enable-redirect, also create a non-Berkeley-DB indexed database file when a daemon program wants to access a file that does not yet exist. This feature uses the <b>nbdb_reindexd</b>(8) daemon to run <b><a href="/docs/linux/man/1-postmap/">postmap</a></b>(1) or <b><a href="/docs/linux/man/1-postalias/">postalias</a></b>(1). See NON_BERKELEYDB_README#enable-reindex for details and limitations.</dd>
</dl>
<p><i> NOTE: </i><b>enable-reindex</b> should be used only temporarily to generate most of the non-Berkeley-DB indexed database files that Postfix programs need. Leaving this level enabled may expose the system to privilege-escalation attacks. There are no security concerns for using <b>enable-redirect</b>. <br/>
</p>
<p>This feature is available in Postfix &gt;= 3.11.</p> <h2>non_bdb_migration_log_redirect (default: yes)</h2>
<p>Log actions that redirect from a legacy Berkeley-DB database type to a non-Berkeley-DB type.</p>
<p>This feature is available in Postfix &gt;= 3.11.</p> <h2>non_bdb_migration_service_name (default: nbdb_reindex)</h2>
<p>The name of a master.cf service that implements the non-Berkeley-DB migration service protocol.</p>
<p>This feature is available in Postfix &gt;= 3.11.</p> <h2>non_empty_end_of_header_action (default: fix_quietly)</h2>
<p>How the <b><a href="/docs/linux/man/8-cleanup/">cleanup</a></b>(8) daemon will process a message when the primary message header is terminated with a non-empty line.</p>
<dl> 
<dt><b> fix_quietly </b></dt> 
<dd>Default behavior: insert an empty line before the erroneous text. This behavior is backwards compatible with Postfix &lt;= 3.10.</dd> 
<dt><b> add_header </b></dt> 
<dd>Insert a MIME-Error: header and an empty line before the erroneous text. <p>Example:</p>  <pre>MIME-Error: message header was not terminated by empty line</pre> </dd> 
<dt><b> reject </b></dt> 
<dd>Log the erroneous text and reject the message content. <p>Example:</p>  <pre><i>queueid</i> reject: mime-error message header was terminated
with non-empty line: <i>erroneous text</i>; from=&lt;<i>sender</i>&gt;
to=&lt;<i>recipient</i>&gt;</pre> </dd>
</dl>
<p>This feature is available in Postfix &gt;= 3.11.</p> <h2>non_fqdn_reject_code (default: 504)</h2>
<p>The numerical Postfix SMTP server reply code when a client request is rejected by the reject_non_fqdn_helo_hostname, reject_non_fqdn_sender or reject_non_fqdn_recipient restriction.</p> <h2>non_smtpd_milters (default: empty)</h2>
<p>A list of Milter (mail filter) applications for new mail that does not arrive via the Postfix <b><a href="/docs/linux/man/8-smtpd/">smtpd</a></b>(8) server. This includes local submission via the <b><a href="/docs/linux/man/1-sendmail/">sendmail</a></b>(1) command line, new mail that arrives via the Postfix <b><a href="/docs/linux/man/8-qmqpd/">qmqpd</a></b>(8) server, and old mail that is re-injected into the queue with &quot;postsuper -r&quot;. Specify space or comma as a separator. See the MILTER_README document for details.</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>notify_classes (default: resource, software)</h2>
<p>The list of error classes that are reported to the postmaster. These postmaster notifications do not replace user notifications. The default is to report only the most serious problems. The paranoid may wish to turn on the policy (UCE and mail relaying) and protocol error (broken mail software) reports.</p>
<p>NOTE: postmaster notifications may contain confidential information such as SASL passwords or message content. It is the system administrator's responsibility to treat such information with care.</p>
<p>The error classes are:</p>
<dl> 
<dt><b>bounce</b> (also implies <b>2bounce</b>)</dt> 
<dd>Send the postmaster copies of the headers of bounced mail, and send transcripts of SMTP sessions when Postfix rejects mail. The notification is sent to the address specified with the bounce_notice_recipient configuration parameter (default: postmaster).</dd> 
<dt><b>2bounce</b></dt> 
<dd>Send undeliverable bounced mail to the postmaster. The notification is sent to the address specified with the 2bounce_notice_recipient configuration parameter (default: postmaster).</dd> 
<dt><b>data</b></dt> 
<dd>Send the postmaster a transcript of the SMTP session with an error because a critical data file was unavailable. The notification is sent to the address specified with the error_notice_recipient configuration parameter (default: postmaster). <br/> This feature is available in Postfix 2.9 and later.</dd> 
<dt><b>delay</b></dt> 
<dd>Send the postmaster copies of the headers of delayed mail (see delay_warning_time). The notification is sent to the address specified with the delay_notice_recipient configuration parameter (default: postmaster).</dd> 
<dt><b>policy</b></dt> 
<dd>Send the postmaster a transcript of the SMTP session when a client request was rejected because of (UCE) policy. The notification is sent to the address specified with the error_notice_recipient configuration parameter (default: postmaster).</dd> 
<dt><b>protocol</b></dt> 
<dd>Send the postmaster a transcript of the SMTP session in case of client or server protocol errors. The notification is sent to the address specified with the error_notice_recipient configuration parameter (default: postmaster).</dd> 
<dt><b>resource</b></dt> 
<dd>Inform the postmaster of mail not delivered due to resource problems. The notification is sent to the address specified with the error_notice_recipient configuration parameter (default: postmaster).</dd> 
<dt><b>software</b></dt> 
<dd>Inform the postmaster of mail not delivered due to software problems. The notification is sent to the address specified with the error_notice_recipient configuration parameter (default: postmaster).</dd>
</dl>
<p>Examples:</p>

<pre>notify_classes = bounce, delay, policy, protocol, resource, software
notify_classes = 2bounce, resource, software</pre> <h2>openssl_path (default: openssl)</h2>
<p>The location of the OpenSSL command line program <b>openssl</b>(1). This is used by the &quot;<b>postfix tls</b>&quot; command to create private keys, certificate signing requests, self-signed certificates, and to compute public key digests for DANE TLSA records. In multi-instance environments, this parameter is always determined from the configuration of the default Postfix instance.</p>
<p>Example:</p>

<pre>/etc/postfix/main.cf:
    # NetBSD pkgsrc:
    openssl_path = /usr/pkg/bin/openssl
    # Local build:
    openssl_path = /usr/local/bin/openssl</pre><p>This feature is available in Postfix 3.1 and later.</p> <h2>owner_request_special (default: yes)</h2>
<p>Enable special treatment for owner-<i>listname</i> entries in the <b><a href="/docs/linux/man/5-aliases/">aliases</a></b>(5) file, and don't split owner-<i>listname</i> and <i>listname</i>-request address localparts when the recipient_delimiter is set to &quot;-&quot;. This feature is useful for mailing lists.</p> <h2>parent_domain_matches_subdomains (default: see postconf -d output)</h2>
<p>A list of Postfix features where the pattern &quot;example.com&quot; also matches subdomains of example.com, instead of requiring an explicit &quot;.example.com&quot; pattern. This is planned backwards compatibility: eventually, all Postfix features are expected to require explicit &quot;.example.com&quot; style patterns when you really want to match subdomains.</p>
<p>The following Postfix feature names are supported.</p>
<dl> 
<dt>Postfix version 1.0 and later</dt> 
<dd>debug_peer_list, fast_flush_domains, mynetworks, permit_mx_backup_networks, relay_domains, transport_maps</dd> 
<dt>Postfix version 1.1 and later</dt> 
<dd>qmqpd_authorized_clients, smtpd_access_maps,</dd> 
<dt>Postfix version 2.8 and later</dt> 
<dd>postscreen_access_list</dd> 
<dt>Postfix version 3.0 and later</dt> 
<dd>smtpd_client_event_limit_exceptions</dd>
</dl> <h2>permit_mx_backup_networks (default: empty)</h2>
<p>Restrict the use of the permit_mx_backup SMTP access feature to only domains whose primary MX hosts match the listed networks. The parameter value syntax is the same as with the mynetworks parameter; note, however, that the default value is empty.</p>
<p>Pattern matching of domain names is controlled by the presence or absence of &quot;permit_mx_backup_networks&quot; in the parent_domain_matches_subdomains parameter value.</p> <h2>pickup_service_name (default: pickup)</h2>
<p>The name of the <b><a href="/docs/linux/man/8-pickup/">pickup</a></b>(8) service. This service picks up local mail submissions from the Postfix maildrop queue.</p>
<p>This feature is available in Postfix 2.0 and later.</p> <h2>pipe_delivery_status_filter (default: $default_delivery_status_filter)</h2>
<p>Optional filter for the <b><a href="/docs/linux/man/8-pipe/">pipe</a></b>(8) delivery agent to change the delivery status code or explanatory text of successful or unsuccessful deliveries. See default_delivery_status_filter for details.</p>
<p>This feature is available in Postfix 3.0 and later.</p> <h2>plaintext_reject_code (default: 450)</h2>
<p>The numerical Postfix SMTP server response code when a request is rejected by the <b>reject_plaintext_session</b> restriction.</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>postlog_service_name (default: postlog)</h2>
<p>The name of the <b>postlogd</b>(8) service entry in master.cf. This service appends logfile records to the file specified with the maillog_file parameter.</p>
<p>This feature is available in Postfix 3.4 and later.</p> <h2>postlogd_watchdog_timeout (default: 10s)</h2>
<p>How much time a <b>postlogd</b>(8) process may take to process a request before it is terminated by a built-in watchdog timer. This is a safety mechanism that prevents <b>postlogd</b>(8) from becoming non-responsive due to a bug in Postfix itself or in system software. This limit cannot be set under 10s.</p>
<p>Specify a non-zero time value (an integral value plus an optional one-letter suffix that specifies the time unit). Time units: s (seconds), m (minutes), h (hours), d (days), w (weeks). The default time unit is s (seconds).</p>
<p>This feature is available in Postfix 3.4 and later.</p> <h2>postmulti_control_commands (default: reload flush)</h2>
<p>The <b><a href="/docs/linux/man/1-postfix/">postfix</a></b>(1) commands that the <b><a href="/docs/linux/man/1-postmulti/">postmulti</a></b>(1) instance manager treats as &quot;control&quot; commands, that operate on running instances. For these commands, disabled instances are skipped.</p>
<p>This feature is available in Postfix 2.6 and later.</p> <h2>postmulti_start_commands (default: start)</h2>
<p>The <b><a href="/docs/linux/man/1-postfix/">postfix</a></b>(1) commands that the <b><a href="/docs/linux/man/1-postmulti/">postmulti</a></b>(1) instance manager treats as &quot;start&quot; commands. For these commands, disabled instances are &quot;checked&quot; rather than &quot;started&quot;, and failure to &quot;start&quot; a member instance of an instance group will abort the start-up of later instances.</p>
<p>This feature is available in Postfix 2.6 and later.</p> <h2>postmulti_stop_commands (default: see postconf -d output)</h2>
<p>The <b><a href="/docs/linux/man/1-postfix/">postfix</a></b>(1) commands that the <b><a href="/docs/linux/man/1-postmulti/">postmulti</a></b>(1) instance manager treats as &quot;stop&quot; commands. For these commands, disabled instances are skipped, and enabled instances are processed in reverse order.</p>
<p>This feature is available in Postfix 2.6 and later.</p> <h2>postscreen_access_list (default: permit_mynetworks)</h2>
<p>Permanent allow/denylist for remote SMTP client IP addresses. <b><a href="/docs/linux/man/8-postscreen/">postscreen</a></b>(8) searches this list immediately after a remote SMTP client connects. Specify a comma- or whitespace-separated list of commands (in upper or lower case) or lookup tables. The search stops upon the first command that fires for the client IP address.</p>
<dl> 
<dt><b> permit_mynetworks </b></dt> 
<dd>Allowlist the client and terminate the search if the client IP address matches $mynetworks. Do not subject the client to any before/after 220 greeting tests. Pass the connection immediately to a Postfix SMTP server process. <br/> Pattern matching of domain names is controlled by the presence or absence of &quot;postscreen_access_list&quot; in the parent_domain_matches_subdomains parameter value.</dd> 
<dt><b> type:table </b></dt> 
<dd>Query the specified lookup table. Each table lookup result is an access list, except that access lists inside a table cannot specify type:table entries. <br/> To discourage the use of hash, btree, etc. tables, there is no support for substring matching like <b><a href="/docs/linux/man/8-smtpd/">smtpd</a></b>(8). Use CIDR tables instead.</dd> 
<dt><b> permit </b></dt> 
<dd>Allowlist the client and terminate the search. Do not subject the client to any before/after 220 greeting tests. Pass the connection immediately to a Postfix SMTP server process.</dd> 
<dt><b> reject </b></dt> 
<dd>Denylist the client and terminate the search. Subject the client to the action configured with the postscreen_denylist_action configuration parameter.</dd> 
<dt><b> dunno </b></dt> 
<dd>All <b><a href="/docs/linux/man/8-postscreen/">postscreen</a></b>(8) access lists implicitly have this command at the end. <br/> When <b> dunno </b> is executed inside a lookup table, return from the lookup table and evaluate the next command. <br/> When <b> dunno </b> is executed outside a lookup table, terminate the search, and subject the client to the configured before/after 220 greeting tests.</dd>
</dl>
<p>Example:</p>

<pre>/etc/postfix/main.cf:
    postscreen_access_list = permit_mynetworks,
        cidr:/etc/postfix/postscreen_access.cidr
    # Postfix &lt; 3.6 use postscreen_blacklist_action.
    postscreen_denylist_action = enforce</pre>

<pre>/etc/postfix/postscreen_access.cidr:
    # Rules are evaluated in the order as specified.
    # Denylist 192.168.* except 192.168.0.1.
    192.168.0.1         dunno
    192.168.0.0/16      reject</pre>
<p>This feature is available in Postfix 2.8.</p> <h2>postscreen_allowlist_interfaces (default: static:all)</h2>
<p>A list of local <b><a href="/docs/linux/man/8-postscreen/">postscreen</a></b>(8) server IP addresses where a non-allowlisted remote SMTP client can obtain <b><a href="/docs/linux/man/8-postscreen/">postscreen</a></b>(8)'s temporary allowlist status. This status is required before the client can talk to a Postfix SMTP server process. By default, a client can obtain <b><a href="/docs/linux/man/8-postscreen/">postscreen</a></b>(8)'s allowlist status on any local <b><a href="/docs/linux/man/8-postscreen/">postscreen</a></b>(8) server IP address.</p>
<p>When <b><a href="/docs/linux/man/8-postscreen/">postscreen</a></b>(8) listens on both primary and backup MX addresses, the postscreen_allowlist_interfaces parameter can be configured to give the temporary allowlist status only when a client connects to a primary MX address. Once a client is allowlisted it can talk to a Postfix SMTP server on any address. Thus, clients that connect only to backup MX addresses will never become allowlisted, and will never be allowed to talk to a Postfix SMTP server process.</p>
<p>Specify a list of network addresses or network/netmask patterns, separated by commas and/or whitespace. The netmask specifies the number of bits in the network part of a host address. Continue long lines by starting the next line with whitespace.</p>
<p>You can also specify &quot;/file/name&quot; or &quot;type:table&quot; patterns. A &quot;/file/name&quot; pattern is replaced by its contents; a &quot;type:table&quot; lookup table is matched when a table entry matches a lookup string (the lookup result is ignored).</p>
<p>The list is matched left to right, and the search stops on the first match. Specify &quot;!pattern&quot; to exclude an address or network block from the list.</p>
<p>Note: IP version 6 address information must be specified inside [] in the postscreen_allowlist_interfaces value, and in files specified with &quot;/file/name&quot;. IP version 6 addresses contain the &quot;:&quot; character, and would otherwise be confused with a &quot;type:table&quot; pattern.</p>
<p>Example:</p>

<pre>/etc/postfix/main.cf:
    # Don't allowlist connections to the backup IP address.
    # Postfix &lt; 3.6 use postscreen_whitelist_interfaces.
    postscreen_allowlist_interfaces = !168.100.189.8, static:all</pre>
<p>This feature is available in Postfix 3.6 and later.</p>
<p>Available as postscreen_whitelist_interfaces in Postfix 2.9 - 3.5.</p> <h2>postscreen_bare_newline_action (default: ignore)</h2>
<p>The action that <b><a href="/docs/linux/man/8-postscreen/">postscreen</a></b>(8) takes when a remote SMTP client sends a bare newline character, that is, a newline not preceded by carriage return. Specify one of the following:</p>
<dl> 
<dt><b>ignore</b></dt> 
<dd>Ignore the failure of this test. Allow other tests to complete. Do <i>not</i> repeat this test before the result from some other test expires. This option is useful for testing and collecting statistics without blocking mail permanently.</dd> 
<dt><b>enforce</b></dt> 
<dd>Allow other tests to complete. Reject attempts to deliver mail with a 550 SMTP reply, and log the helo/sender/recipient information. Repeat this test the next time the client connects.</dd> 
<dt><b>drop</b></dt> 
<dd>Drop the connection immediately with a 521 SMTP reply. Repeat this test the next time the client connects.</dd>
</dl>
<p>This feature is available in Postfix 2.8.</p> <h2>postscreen_bare_newline_enable (default: no)</h2>
<p>Enable &quot;bare newline&quot; SMTP protocol tests in the <b><a href="/docs/linux/man/8-postscreen/">postscreen</a></b>(8) server. These tests are expensive: a remote SMTP client must disconnect after it passes the test, before it can talk to a real Postfix SMTP server.</p>
<p>This feature is available in Postfix 2.8.</p> <h2>postscreen_bare_newline_ttl (default: 30d)</h2>
<p>The amount of time that <b><a href="/docs/linux/man/8-postscreen/">postscreen</a></b>(8) remembers that a client IP address passed a &quot;bare newline&quot; SMTP protocol test, before it address is required to pass that test again. The default is long because a remote SMTP client must disconnect after it passes the test, before it can talk to a real Postfix SMTP server.</p>
<p>Specify a non-zero time value (an integral value plus an optional one-letter suffix that specifies the time unit). Time units: s (seconds), m (minutes), h (hours), d (days), w (weeks). The default time unit is d (days).</p>
<p>This feature is available in Postfix 2.8.</p> <h2>postscreen_blacklist_action (default: ignore)</h2>
<p>Renamed to postscreen_denylist_action in Postfix 3.6.</p>
<p>This feature is available in Postfix 2.8 - 3.5.</p> <h2>postscreen_cache_cleanup_interval (default: 12h)</h2>
<p>The amount of time between <b><a href="/docs/linux/man/8-postscreen/">postscreen</a></b>(8) cache cleanup runs. Cache cleanup increases the load on the cache database and should therefore not be run frequently. This feature requires that the cache database supports the &quot;delete&quot; and &quot;sequence&quot; operators. Specify a zero interval to disable cache cleanup.</p>
<p>After each cache cleanup run, the <b><a href="/docs/linux/man/8-postscreen/">postscreen</a></b>(8) daemon logs the number of entries that were retained and dropped. A cleanup run is logged as &quot;partial&quot; when the daemon terminates early after &quot;<b>postfix</b> <b>reload</b>&quot;, &quot;<b>postfix stop</b>&quot;, or no requests for $max_idle seconds.</p>
<p>Specify a non-negative time value (an integral value plus an optional one-letter suffix that specifies the time unit). Time units: s (seconds), m (minutes), h (hours), d (days), w (weeks). The default time unit is h (hours).</p>
<p>This feature is available in Postfix 2.8.</p> <h2>postscreen_cache_map (default: Postfix &gt;= 3.11: $default_cache_db_type:$data_directory/postscreen_cache; Postfix &lt; 3.11: btree:$data_directory/postscreen_cache)</h2>
<p>Persistent storage for the <b><a href="/docs/linux/man/8-postscreen/">postscreen</a></b>(8) server decisions.</p>
<p>To share a <b><a href="/docs/linux/man/8-postscreen/">postscreen</a></b>(8) cache between multiple <b><a href="/docs/linux/man/8-postscreen/">postscreen</a></b>(8) instances, use &quot;postscreen_cache_map = proxy:lmdb:/path/to/file&quot; or &quot;proxy:btree:/path/to/file&quot;. This requires Postfix version 2.9 or later; earlier <b><a href="/docs/linux/man/8-proxymap/">proxymap</a></b>(8) implementations don't support cache cleanup. For an alternative approach see the <b><a href="/docs/linux/man/5-memcache_table/">memcache_table</a></b>(5) manpage.</p>
<p>This feature is available in Postfix 2.8.</p> <h2>postscreen_cache_retention_time (default: 7d)</h2>
<p>The amount of time that <b><a href="/docs/linux/man/8-postscreen/">postscreen</a></b>(8) will cache an expired temporary allowlist entry before it is removed. This prevents clients from being logged as &quot;NEW&quot; just because their cache entry expired an hour ago. It also prevents the cache from filling up with clients that passed some deep protocol test once and never came back.</p>
<p>Specify a non-zero time value (an integral value plus an optional one-letter suffix that specifies the time unit). Time units: s (seconds), m (minutes), h (hours), d (days), w (weeks). The default time unit is d (days).</p>
<p>This feature is available in Postfix 2.8.</p> <h2>postscreen_client_connection_count_limit (default: $smtpd_client_connection_count_limit)</h2>
<p>How many simultaneous connections any remote SMTP client is allowed to have with the <b><a href="/docs/linux/man/8-postscreen/">postscreen</a></b>(8) daemon. By default, this limit is the same as with the Postfix SMTP server. Note that the triage process can take several seconds, with the time spent in postscreen_greet_wait delay, and with the time spent talking to the <b><a href="/docs/linux/man/8-postscreen/">postscreen</a></b>(8) built-in dummy SMTP protocol engine.</p>
<p>This feature is available in Postfix 2.8.</p> <h2>postscreen_command_count_limit (default: 20)</h2>
<p>The limit on the total number of commands per SMTP session for <b><a href="/docs/linux/man/8-postscreen/">postscreen</a></b>(8)'s built-in SMTP protocol engine. This SMTP engine defers or rejects all attempts to deliver mail, therefore there is no need to enforce separate limits on the number of junk commands and error commands.</p>
<p>This feature is available in Postfix 2.8.</p> <h2>postscreen_command_filter (default: $smtpd_command_filter)</h2>
<p>A mechanism to transform commands from remote SMTP clients. See smtpd_command_filter for further details.</p>
<p>This feature is available in Postfix 2.8 and later.</p> <h2>postscreen_command_time_limit (default: normal: 300s, overload: 10s)</h2>
<p>The time limit to read an entire command line with <b><a href="/docs/linux/man/8-postscreen/">postscreen</a></b>(8)'s built-in SMTP protocol engine.</p>
<p>This feature is available in Postfix 2.8.</p> <h2>postscreen_denylist_action (default: ignore)</h2>
<p>The action that <b><a href="/docs/linux/man/8-postscreen/">postscreen</a></b>(8) takes when a remote SMTP client is permanently denylisted with the postscreen_access_list parameter. Specify one of the following:</p>
<dl> 
<dt><b>ignore</b> (default)</dt> 
<dd>Ignore this result. Allow other tests to complete. Repeat this test the next time the client connects. This option is useful for testing and collecting statistics without blocking mail.</dd> 
<dt><b>enforce</b></dt> 
<dd>Allow other tests to complete. Reject attempts to deliver mail with a 550 SMTP reply, and log the helo/sender/recipient information. Repeat this test the next time the client connects.</dd> 
<dt><b>drop</b></dt> 
<dd>Drop the connection immediately with a 521 SMTP reply. Repeat this test the next time the client connects.</dd>
</dl>
<p>This feature is available in Postfix 3.6 and later.</p>
<p>Available as postscreen_blacklist_action in Postfix 2.8 - 3.5.</p> <h2>postscreen_disable_vrfy_command (default: $disable_vrfy_command)</h2>
<p>Disable the SMTP VRFY command in the <b><a href="/docs/linux/man/8-postscreen/">postscreen</a></b>(8) daemon. See disable_vrfy_command for details.</p>
<p>This feature is available in Postfix 2.8.</p> <h2>postscreen_discard_ehlo_keyword_address_maps (default: $smtpd_discard_ehlo_keyword_address_maps)</h2>
<p>Lookup tables, indexed by the remote SMTP client address, with case insensitive lists of EHLO keywords (pipelining, starttls, auth, etc.) that the <b><a href="/docs/linux/man/8-postscreen/">postscreen</a></b>(8) server will not send in the EHLO response to a remote SMTP client. See smtpd_discard_ehlo_keywords for details. The table is not searched by hostname for robustness reasons.</p>
<p>This feature is available in Postfix 2.8 and later.</p> <h2>postscreen_discard_ehlo_keywords (default: $smtpd_discard_ehlo_keywords)</h2>
<p>A case insensitive list of EHLO keywords (pipelining, starttls, auth, etc.) that the <b><a href="/docs/linux/man/8-postscreen/">postscreen</a></b>(8) server will not send in the EHLO response to a remote SMTP client. See smtpd_discard_ehlo_keywords for details.</p>
<p>This feature is available in Postfix 2.8 and later.</p> <h2>postscreen_dnsbl_action (default: ignore)</h2>
<p>The action that <b><a href="/docs/linux/man/8-postscreen/">postscreen</a></b>(8) takes when a remote SMTP client's combined DNSBL score is equal to or greater than a threshold (as defined with the postscreen_dnsbl_sites and postscreen_dnsbl_threshold parameters). Specify one of the following:</p>
<dl> 
<dt><b>ignore</b> (default)</dt> 
<dd>Ignore the failure of this test. Allow other tests to complete. Repeat this test the next time the client connects. This option is useful for testing and collecting statistics without blocking mail.</dd> 
<dt><b>enforce</b></dt> 
<dd>Allow other tests to complete. Reject attempts to deliver mail with a 550 SMTP reply, and log the helo/sender/recipient information. Repeat this test the next time the client connects.</dd> 
<dt><b>drop</b></dt> 
<dd>Drop the connection immediately with a 521 SMTP reply. Repeat this test the next time the client connects.</dd>
</dl>
<p>This feature is available in Postfix 2.8.</p> <h2>postscreen_dnsbl_allowlist_threshold (default: 0)</h2>
<p>Allow a remote SMTP client to skip &quot;before&quot; and &quot;after 220 greeting&quot; protocol tests, based on its combined DNSBL score as defined with the postscreen_dnsbl_sites parameter.</p>
<p>Specify a negative value to enable this feature. When a client passes the postscreen_dnsbl_allowlist_threshold without having failed other tests, all pending or disabled tests are flagged as completed with an expiration time based on the DNS reply TTL. When a test was already completed, its expiration time is updated if it was less than the value based on the DNS reply TTL. See also postscreen_dnsbl_max_ttl and postscreen_dnsbl_min_ttl.</p>
<p>This feature is available in Postfix 3.6 and later.</p>
<p>Available as postscreen_dnsbl_whitelist_threshold in Postfix 2.11 - 3.5.</p> <h2>postscreen_dnsbl_max_ttl (default: ${postscreen_dnsbl_ttl?{$postscreen_dnsbl_ttl}:{1}}h)</h2>
<p>The maximum amount of time that <b><a href="/docs/linux/man/8-postscreen/">postscreen</a></b>(8) remembers that a client IP address passed a DNS-based reputation test, before it is required to pass that test again. If the DNS reply specifies a shorter TTL value, that value will be used unless it would be smaller than postscreen_dnsbl_min_ttl.</p>
<p>Specify a non-zero time value (an integral value plus an optional one-letter suffix that specifies the time unit). Time units: s (seconds), m (minutes), h (hours), d (days), w (weeks). The default time unit is h (hours).</p>
<p>This feature is available in Postfix 3.1. The default setting is backwards-compatible with older Postfix versions.</p> <h2>postscreen_dnsbl_min_ttl (default: 60s)</h2>
<p>The minimum amount of time that <b><a href="/docs/linux/man/8-postscreen/">postscreen</a></b>(8) remembers that a client IP address passed a DNS-based reputation test, before it is required to pass that test again. If the DNS reply specifies a larger TTL value, that value will be used unless it would be larger than postscreen_dnsbl_max_ttl.</p>
<p>Specify a non-zero time value (an integral value plus an optional one-letter suffix that specifies the time unit). Time units: s (seconds), m (minutes), h (hours), d (days), w (weeks). The default time unit is s (seconds).</p>
<p>This feature is available in Postfix 3.1.</p> <h2>postscreen_dnsbl_reply_map (default: empty)</h2>
<p>A mapping from an actual DNSBL domain name which includes a secret password, to the DNSBL domain name that postscreen will reply with when it rejects mail. When no mapping is found, the actual DNSBL domain will be used.</p>
<p>For maximal stability it is best to use a file that is read into memory such as pcre:, regexp: or texthash: (texthash: is similar to hash:, except a) there is no need to run <b><a href="/docs/linux/man/1-postmap/">postmap</a></b>(1) before the file can be used, and b) texthash: does not detect changes after the file is read).</p>
<p>Example:</p>

<pre>/etc/postfix/main.cf:
    postscreen_dnsbl_reply_map = texthash:/etc/postfix/dnsbl_reply</pre>

<pre>/etc/postfix/dnsbl_reply:
   secret.zen.spamhaus.org      zen.spamhaus.org</pre>
<p>NOTE: This feature differs from the Postfix SMTP server's rbl_reply_maps feature, where 1) the table search key includes the optional &quot;<i>=address-filter</i>&quot;, and where 2) the lookup result contains free text with <i>$name</i> variables.</p>
<p>This feature is available in Postfix 2.8.</p> <h2>postscreen_dnsbl_sites (default: empty)</h2>
<p>Optional list of patterns with DNS allow/denylist domains, filters and weight factors. When the list is non-empty, the <b><a href="/docs/linux/man/8-dnsblog/">dnsblog</a></b>(8) daemon will query these domains with the reversed IP addresses of remote SMTP clients, and <b><a href="/docs/linux/man/8-postscreen/">postscreen</a></b>(8) will update an SMTP client's DNSBL score with each non-error reply as described below.</p>
<p>NOTE: Always respect the usage policies of reputation services. Avoid public or ISP resolvers, unless the queries use your unique API key.</p>
<p>Caution: when postscreen rejects mail, its SMTP response contains the DNSBL domain name. Use the postscreen_dnsbl_reply_map feature to hide &quot;password&quot; information in DNSBL domain names.</p>
<p>When a client's score is equal to or greater than the threshold specified with postscreen_dnsbl_threshold, <b><a href="/docs/linux/man/8-postscreen/">postscreen</a></b>(8) can drop the connection with the remote SMTP client.</p>
<p>Specify a list of domain=filter*weight patterns, separated by comma or whitespace.</p>
<ul> <li>When a pattern specifies no &quot;=filter&quot;, <b><a href="/docs/linux/man/8-postscreen/">postscreen</a></b>(8) will use any non-error DNSBL query result. Otherwise, <b><a href="/docs/linux/man/8-postscreen/">postscreen</a></b>(8) will use only DNSBL query results that match the filter. The filter has the form d.d.d.d, where each d is a number, or a pattern inside [] that contains one or more &quot;;&quot;-separated numbers or number..number ranges.</li> <li>When a pattern specifies no &quot;*weight&quot;, the weight of the pattern is 1. Otherwise, the weight must be an integral number. Specify a negative number for allowlisting.</li> <li>When a pattern matches one or more DNSBL query results, <b><a href="/docs/linux/man/8-postscreen/">postscreen</a></b>(8) adds that pattern's weight once to the remote SMTP client's DNSBL score.</li>
</ul>
<p>Examples:</p>
<p>To use example.com as a high-confidence blocklist, and to block mail with example.net and example.org only when both agree:</p>

<pre>postscreen_dnsbl_threshold = 2
postscreen_dnsbl_sites = example.com*2, example.net, example.org</pre>
<p>To filter only DNSBL replies containing 127.0.0.4:</p>

<pre>postscreen_dnsbl_sites = example.com=127.0.0.4</pre>
<p>This feature is available in Postfix 2.8.</p> <h2>postscreen_dnsbl_threshold (default: 1)</h2>
<p>The inclusive lower bound for blocking a remote SMTP client, based on its combined DNSBL score as defined with the postscreen_dnsbl_sites parameter.</p>
<p>This feature is available in Postfix 2.8.</p> <h2>postscreen_dnsbl_timeout (default: 10s)</h2>
<p>The time limit for DNSBL or DNSWL lookups. This is separate from the timeouts in the <b><a href="/docs/linux/man/8-dnsblog/">dnsblog</a></b>(8) daemon which are defined by system <b><a href="/docs/linux/man/3-resolver/">resolver</a></b>(3) routines.</p>
<p>Specify a non-zero time value (an integral value plus an optional one-letter suffix that specifies the time unit). Time units: s (seconds), m (minutes), h (hours), d (days), w (weeks). The default time unit is s (seconds).</p>
<p>This feature is available in Postfix 3.0.</p> <h2>postscreen_dnsbl_ttl (default: 1h)</h2>
<p>The amount of time that <b><a href="/docs/linux/man/8-postscreen/">postscreen</a></b>(8) remembers that a client IP address passed a DNS-based reputation test, before it is required to pass that test again.</p>
<p>Specify a non-zero time value (an integral value plus an optional one-letter suffix that specifies the time unit). Time units: s (seconds), m (minutes), h (hours), d (days), w (weeks). The default time unit is h (hours).</p>
<p>This feature is available in Postfix 2.8-3.0. It was replaced by postscreen_dnsbl_max_ttl in Postfix 3.1.</p> <h2>postscreen_dnsbl_whitelist_threshold (default: 0)</h2>
<p>Renamed to postscreen_dnsbl_allowlist_threshold in Postfix 3.6.</p>
<p>This feature is available in Postfix 2.11 - 3.5.</p> <h2>postscreen_enforce_tls (default: $smtpd_enforce_tls)</h2>
<p>Mandatory TLS: announce STARTTLS support to remote SMTP clients, and require that clients use TLS encryption. See smtpd_postscreen_enforce_tls for details.</p>
<p>This feature is available in Postfix 2.8 and later. Preferably, use postscreen_tls_security_level instead.</p> <h2>postscreen_expansion_filter (default: see postconf -d output)</h2>
<p>List of characters that are permitted in postscreen_reject_footer attribute expansions. See smtpd_expansion_filter for further details.</p>
<p>This feature is available in Postfix 2.8 and later.</p> <h2>postscreen_forbidden_commands (default: $smtpd_forbidden_commands)</h2>
<p>List of commands that the <b><a href="/docs/linux/man/8-postscreen/">postscreen</a></b>(8) server considers in violation of the SMTP protocol. See smtpd_forbidden_commands for syntax, and postscreen_non_smtp_command_action for possible actions.</p>
<p>This feature is available in Postfix 2.8.</p> <h2>postscreen_greet_action (default: ignore)</h2>
<p>The action that <b><a href="/docs/linux/man/8-postscreen/">postscreen</a></b>(8) takes when a remote SMTP client speaks before its turn within the time specified with the postscreen_greet_wait parameter. Specify one of the following:</p>
<dl> 
<dt><b>ignore</b> (default)</dt> 
<dd>Ignore the failure of this test. Allow other tests to complete. Repeat this test the next time the client connects. This option is useful for testing and collecting statistics without blocking mail.</dd> 
<dt><b>enforce</b></dt> 
<dd>Allow other tests to complete. Reject attempts to deliver mail with a 550 SMTP reply, and log the helo/sender/recipient information. Repeat this test the next time the client connects.</dd> 
<dt><b>drop</b></dt> 
<dd>Drop the connection immediately with a 521 SMTP reply. Repeat this test the next time the client connects.</dd>
</dl>
<p>In either case, <b><a href="/docs/linux/man/8-postscreen/">postscreen</a></b>(8) will not allowlist the remote SMTP client IP address.</p>
<p>This feature is available in Postfix 2.8.</p> <h2>postscreen_greet_banner (default: $smtpd_banner)</h2>
<p>The <i>text</i> in the optional &quot;220-<i>text</i>...&quot; server response that <b><a href="/docs/linux/man/8-postscreen/">postscreen</a></b>(8) sends ahead of the real Postfix SMTP server's &quot;220 text...&quot; response, in an attempt to confuse bad SMTP clients so that they speak before their turn (pre-greet). Specify an empty value to disable this feature.</p>
<p>This feature is available in Postfix 2.8.</p> <h2>postscreen_greet_ttl (default: 1d)</h2>
<p>The amount of time that <b><a href="/docs/linux/man/8-postscreen/">postscreen</a></b>(8) remembers that a client IP address passed a PREGREET test, before it is required to pass that test again. The default is relatively short, because a good client can immediately talk to a real Postfix SMTP server.</p>
<p>Specify a non-zero time value (an integral value plus an optional one-letter suffix that specifies the time unit). Time units: s (seconds), m (minutes), h (hours), d (days), w (weeks). The default time unit is d (days).</p>
<p>This feature is available in Postfix 2.8.</p> <h2>postscreen_greet_wait (default: normal: 6s, overload: 2s)</h2>
<p>The amount of time that <b><a href="/docs/linux/man/8-postscreen/">postscreen</a></b>(8) will wait for an SMTP client to send a command before its turn, and for DNS blocklist lookup results to arrive (default: up to 2 seconds under stress, up to 6 seconds otherwise).</p>
<p>Specify a non-zero time value (an integral value plus an optional one-letter suffix that specifies the time unit). Time units: s (seconds), m (minutes), h (hours), d (days), w (weeks). The default time unit is s (seconds).</p>
<p>This feature is available in Postfix 2.8.</p> <h2>postscreen_helo_required (default: $smtpd_helo_required)</h2>
<p>Require that a remote SMTP client sends HELO or EHLO before commencing a MAIL transaction.</p>
<p>This feature is available in Postfix 2.8.</p> <h2>postscreen_non_smtp_command_action (default: drop)</h2>
<p>The action that <b><a href="/docs/linux/man/8-postscreen/">postscreen</a></b>(8) takes when a remote SMTP client sends non-SMTP commands as specified with the postscreen_forbidden_commands parameter. Specify one of the following:</p>
<dl> 
<dt><b>ignore</b></dt> 
<dd>Ignore the failure of this test. Allow other tests to complete. Do <i>not</i> repeat this test before the result from some other test expires. This option is useful for testing and collecting statistics without blocking mail permanently.</dd> 
<dt><b>enforce</b></dt> 
<dd>Allow other tests to complete. Reject attempts to deliver mail with a 550 SMTP reply, and log the helo/sender/recipient information. Repeat this test the next time the client connects.</dd> 
<dt><b>drop</b></dt> 
<dd>Drop the connection immediately with a 521 SMTP reply. Repeat this test the next time the client connects. This action is the same as with the Postfix SMTP server's smtpd_forbidden_commands feature.</dd>
</dl>
<p>This feature is available in Postfix 2.8.</p> <h2>postscreen_non_smtp_command_enable (default: no)</h2>
<p>Enable &quot;non-SMTP command&quot; tests in the <b><a href="/docs/linux/man/8-postscreen/">postscreen</a></b>(8) server. These tests are expensive: a client must disconnect after it passes the test, before it can talk to a real Postfix SMTP server.</p>
<p>This feature is available in Postfix 2.8.</p> <h2>postscreen_non_smtp_command_ttl (default: 30d)</h2>
<p>The amount of time that <b><a href="/docs/linux/man/8-postscreen/">postscreen</a></b>(8) remembers that a client IP address passed a &quot;non_smtp_command&quot; SMTP protocol test, before it is required to pass that test again. The default is long because a client must disconnect after it passes the test, before it can talk to a real Postfix SMTP server.</p>
<p>Specify a non-zero time value (an integral value plus an optional one-letter suffix that specifies the time unit). Time units: s (seconds), m (minutes), h (hours), d (days), w (weeks). The default time unit is d (days).</p>
<p>This feature is available in Postfix 2.8.</p> <h2>postscreen_pipelining_action (default: enforce)</h2>
<p>The action that <b><a href="/docs/linux/man/8-postscreen/">postscreen</a></b>(8) takes when a remote SMTP client sends multiple commands instead of sending one command and waiting for the server to respond. Specify one of the following:</p>
<dl> 
<dt><b>ignore</b></dt> 
<dd>Ignore the failure of this test. Allow other tests to complete. Do <i>not</i> repeat this test before the result from some other test expires. This option is useful for testing and collecting statistics without blocking mail permanently.</dd> 
<dt><b>enforce</b></dt> 
<dd>Allow other tests to complete. Reject attempts to deliver mail with a 550 SMTP reply, and log the helo/sender/recipient information. Repeat this test the next time the client connects.</dd> 
<dt><b>drop</b></dt> 
<dd>Drop the connection immediately with a 521 SMTP reply. Repeat this test the next time the client connects.</dd>
</dl>
<p>This feature is available in Postfix 2.8.</p> <h2>postscreen_pipelining_enable (default: no)</h2>
<p>Enable &quot;pipelining&quot; SMTP protocol tests in the <b><a href="/docs/linux/man/8-postscreen/">postscreen</a></b>(8) server. These tests are expensive: a good client must disconnect after it passes the test, before it can talk to a real Postfix SMTP server.</p>
<p>This feature is available in Postfix 2.8.</p> <h2>postscreen_pipelining_ttl (default: 30d)</h2>
<p>The amount of time that <b><a href="/docs/linux/man/8-postscreen/">postscreen</a></b>(8) remembers that a client IP address passed a &quot;pipelining&quot; SMTP protocol test, before it is required to pass that test again. The default is long because a good client must disconnect after it passes the test, before it can talk to a real Postfix SMTP server.</p>
<p>Specify a non-zero time value (an integral value plus an optional one-letter suffix that specifies the time unit). Time units: s (seconds), m (minutes), h (hours), d (days), w (weeks). The default time unit is d (days).</p>
<p>This feature is available in Postfix 2.8.</p> <h2>postscreen_post_queue_limit (default: $default_process_limit)</h2>
<p>The number of clients that can be waiting for service from a real Postfix SMTP server process. When this queue is full, all clients will receive a 421 response.</p>
<p>This feature is available in Postfix 2.8.</p> <h2>postscreen_pre_queue_limit (default: $default_process_limit)</h2>
<p>The number of non-allowlisted clients that can be waiting for a decision whether they will receive service from a real Postfix SMTP server process. When this queue is full, all non-allowlisted clients will receive a 421 response.</p>
<p>This feature is available in Postfix 2.8.</p> <h2>postscreen_reject_footer (default: $smtpd_reject_footer)</h2>
<p>Optional information that is appended after a 4XX or 5XX <b><a href="/docs/linux/man/8-postscreen/">postscreen</a></b>(8) server response. See smtpd_reject_footer for further details.</p>
<p>This feature is available in Postfix 2.8 and later.</p> <h2>postscreen_reject_footer_maps (default: $smtpd_reject_footer_maps)</h2>
<p>Optional lookup table for information that is appended after a 4XX or 5XX <b><a href="/docs/linux/man/8-postscreen/">postscreen</a></b>(8) server response. See smtpd_reject_footer_maps for further details.</p>
<p>This feature is available in Postfix 3.4 and later.</p> <h2>postscreen_tls_security_level (default: $smtpd_tls_security_level)</h2>
<p>The SMTP TLS security level for the <b><a href="/docs/linux/man/8-postscreen/">postscreen</a></b>(8) server; when a non-empty value is specified, this overrides the obsolete parameters postscreen_use_tls and postscreen_enforce_tls. See smtpd_tls_security_level for details.</p>
<p>This feature is available in Postfix 2.8 and later.</p> <h2>postscreen_upstream_proxy_protocol (default: empty)</h2>
<p>The name of the proxy protocol used by an optional before-postscreen proxy agent. When a proxy agent is used, this protocol conveys local and remote address and port information. Specify &quot;postscreen_upstream_proxy_protocol = haproxy&quot; to enable the haproxy protocol; version 2 is supported with Postfix 3.5 and later.</p>
<p>This feature is available in Postfix 2.10 and later.</p> <h2>postscreen_upstream_proxy_timeout (default: 5s)</h2>
<p>The time limit for the proxy protocol specified with the postscreen_upstream_proxy_protocol parameter.</p>
<p>This feature is available in Postfix 2.10 and later.</p> <h2>postscreen_use_tls (default: $smtpd_use_tls)</h2>
<p>Opportunistic TLS: announce STARTTLS support to remote SMTP clients, but do not require that clients use TLS encryption.</p>
<p>This feature is available in Postfix 2.8 and later. Preferably, use postscreen_tls_security_level instead.</p> <h2>postscreen_watchdog_timeout (default: 10s)</h2>
<p>How much time a <b><a href="/docs/linux/man/8-postscreen/">postscreen</a></b>(8) process may take to respond to a remote SMTP client command or to perform a cache operation before it is terminated by a built-in watchdog timer. This is a safety mechanism that prevents <b><a href="/docs/linux/man/8-postscreen/">postscreen</a></b>(8) from becoming non-responsive due to a bug in Postfix itself or in system software. To avoid false alarms and unnecessary cache corruption this limit cannot be set under 10s.</p>
<p>Specify a non-zero time value (an integral value plus an optional one-letter suffix that specifies the time unit). Time units: s (seconds), m (minutes), h (hours), d (days), w (weeks). The default time unit is s (seconds).</p>
<p>This feature is available in Postfix 2.8.</p> <h2>postscreen_whitelist_interfaces (default: static:all)</h2>
<p>Renamed to postscreen_allowlist_interfaces in Postfix 3.6.</p>
<p>This feature is available in Postfix 2.9 - 3.5.</p> <h2>prepend_delivered_header (default: command, file, forward)</h2>
<p>The message delivery contexts where the Postfix <b><a href="/docs/linux/man/8-local/">local</a></b>(8) delivery agent prepends a Delivered-To: message header with the address that the mail was delivered to. This information is used for mail delivery loop detection.</p>
<p>By default, the Postfix local delivery agent prepends a Delivered-To: header when forwarding mail and when delivering to file (mailbox) and command. Turning off the Delivered-To: header when forwarding mail is not recommended.</p>
<p>Specify zero or more of <b>forward</b>, <b>file</b>, or <b>command</b>.</p>
<p>Example:</p>

<pre>prepend_delivered_header = forward</pre> <h2>process_id (read-only)</h2>
<p>The process ID of a Postfix command or daemon process.</p> <h2>process_id_directory (default: pid)</h2>
<p>The location of Postfix PID files relative to $queue_directory. This is a read-only parameter.</p> <h2>process_name (read-only)</h2>
<p>The process name of a Postfix command or daemon process.</p> <h2>propagate_unmatched_extensions (default: canonical, virtual)</h2>
<p>What address lookup tables copy an address extension from the lookup key to the lookup result.</p>
<p>For example, with a <b><a href="/docs/linux/man/5-virtual/">virtual</a></b>(5) mapping of &quot;<i>joe@example.com =&gt;</i> <i>joe.user@example.net</i>&quot;, the address &quot;<i>joe+foo@example.com</i>&quot; would rewrite to &quot;<i>joe.user+foo@example.net</i>&quot;.</p>
<p>Specify zero or more of <b>canonical</b>, <b>virtual</b>, <b>alias</b>, <b>forward</b>, <b>include</b> or <b>generic</b>. These cause address extension propagation with <b><a href="/docs/linux/man/5-canonical/">canonical</a></b>(5), <b><a href="/docs/linux/man/5-virtual/">virtual</a></b>(5), and <b><a href="/docs/linux/man/5-aliases/">aliases</a></b>(5) maps, with <b><a href="/docs/linux/man/8-local/">local</a></b>(8) .forward and :include: file lookups, and with <b><a href="/docs/linux/man/8-smtp/">smtp</a></b>(8) generic maps, respectively.</p>
<p>Note: enabling this feature for types other than <b>canonical</b> and <b>virtual</b> is likely to cause problems when mail is forwarded to other sites, especially with mail that is sent to a mailing list exploder address.</p>
<p>Examples:</p>

<pre>propagate_unmatched_extensions = canonical, virtual, alias,
        forward, include
propagate_unmatched_extensions = canonical, virtual</pre> <h2>proxy_interfaces (default: empty)</h2>
<p>The remote network interface addresses that this mail system receives mail on by way of a proxy or network address translation unit.</p>
<p>This feature is available in Postfix 2.0 and later.</p>
<p>You must specify your &quot;outside&quot; proxy/NAT addresses when your system is a backup MX host for other domains, otherwise mail delivery loops will happen when the primary MX host is down.</p>
<p>Example:</p>

<pre>proxy_interfaces = 1.2.3.4</pre> <h2>proxy_read_maps (default: see postconf -d output)</h2>
<p>The lookup tables that the <b><a href="/docs/linux/man/8-proxymap/">proxymap</a></b>(8) server is allowed to access for the read-only service.</p>
<p>Specify zero or more &quot;type:name&quot; lookup tables, separated by whitespace or comma. Table references that don't begin with proxy: are ignored.</p>
<p>This feature is available in Postfix 2.0 and later.</p> <h2>proxy_write_maps (default: see postconf -d output)</h2>
<p>The lookup tables that the <b><a href="/docs/linux/man/8-proxymap/">proxymap</a></b>(8) server is allowed to access for the read-write service. Postfix-owned local database files should be stored under the Postfix-owned data_directory. Table references that don't begin with proxy: are ignored.</p>
<p>This feature is available in Postfix 2.5 and later.</p> <h2>proxymap_service_name (default: proxymap)</h2>
<p>The name of the proxymap read-only table lookup service. This service is normally implemented by the <b><a href="/docs/linux/man/8-proxymap/">proxymap</a></b>(8) daemon.</p>
<p>This feature is available in Postfix 2.6 and later.</p> <h2>proxywrite_service_name (default: proxywrite)</h2>
<p>The name of the proxywrite read-write table lookup service. This service is normally implemented by the <b><a href="/docs/linux/man/8-proxymap/">proxymap</a></b>(8) daemon.</p>
<p>This feature is available in Postfix 2.6 and later.</p> <h2>qmgr_clog_warn_time (default: 300s)</h2>
<p>The minimal delay between warnings that a specific destination is clogging up the Postfix active queue. Specify 0 to disable.</p>
<p>Specify a non-negative time value (an integral value plus an optional one-letter suffix that specifies the time unit). Time units: s (seconds), m (minutes), h (hours), d (days), w (weeks). The default time unit is s (seconds).</p>
<p>This feature is enabled with the helpful_warnings parameter.</p>
<p>This feature is available in Postfix 2.0 and later.</p> <h2>qmgr_daemon_timeout (default: 1000s)</h2>
<p>How much time a Postfix queue manager process may take to handle a request before it is terminated by a built-in watchdog timer.</p>
<p>Specify a non-zero time value (an integral value plus an optional one-letter suffix that specifies the time unit). Time units: s (seconds), m (minutes), h (hours), d (days), w (weeks). The default time unit is s (seconds).</p>
<p>This feature is available in Postfix 2.8 and later.</p> <h2>qmgr_fudge_factor (default: 100)</h2>
<p>Obsolete feature: the percentage of delivery resources that a busy mail system will use up for delivery of a large mailing list message.</p>
<p>This feature exists only in the <b><a href="/docs/linux/man/8-oqmgr/">oqmgr</a></b>(8) old queue manager. The current queue manager solves the problem in a better way.</p> <h2>qmgr_ipc_timeout (default: 60s)</h2>
<p>The time limit for the queue manager to send or receive information over an internal communication channel. The purpose is to break out of deadlock situations. If the time limit is exceeded the software either retries or aborts the operation.</p>
<p>Specify a non-zero time value (an integral value plus an optional one-letter suffix that specifies the time unit). Time units: s (seconds), m (minutes), h (hours), d (days), w (weeks). The default time unit is s (seconds).</p>
<p>This feature is available in Postfix 2.8 and later.</p> <h2>qmgr_message_active_limit (default: 20000)</h2>
<p>The maximal number of messages in the active queue.</p> <h2>qmgr_message_recipient_limit (default: 20000)</h2>
<p>The maximal number of recipients held in memory by the Postfix queue manager, and the maximal size of the short-term, in-memory &quot;dead&quot; destination status cache.</p> <h2>qmgr_message_recipient_minimum (default: 10)</h2>
<p>The minimal number of in-memory recipients for any message. This takes priority over any other in-memory recipient limits (i.e., the global qmgr_message_recipient_limit and the per transport _recipient_limit) if necessary. The minimum value allowed for this parameter is 1.</p> <h2>qmqpd_authorized_clients (default: empty)</h2>
<p>What remote QMQP clients are allowed to connect to the Postfix QMQP server port.</p>
<p>By default, no client is allowed to use the service. This is because the QMQP server will relay mail to any destination.</p>
<p>Specify a list of client patterns. A list pattern specifies a host name, a domain name, an internet address, or a network/mask pattern, where the mask specifies the number of bits in the network part. When a pattern specifies a file name, its contents are substituted for the file name; when a pattern is a &quot;type:table&quot; table specification, table lookup is used instead. An IPv6 address must be enclosed in [].</p>
<p>Patterns are separated by whitespace and/or commas. In order to reverse the result, precede a pattern with an exclamation point (!). The form &quot;!/file/name&quot; is supported only in Postfix version 2.4 and later.</p>
<p>Pattern matching of domain names is controlled by the presence or absence of &quot;qmqpd_authorized_clients&quot; in the parent_domain_matches_subdomains parameter value.</p>
<p>Example:</p>

<pre>qmqpd_authorized_clients = !192.168.0.1, 192.168.0.0/24</pre> <h2>qmqpd_client_port_logging (default: no)</h2>
<p>Enable logging of the remote QMQP client port in addition to the hostname and IP address. The logging format is &quot;host[address]:port&quot;.</p>
<p>This feature is available in Postfix 2.5 and later.</p> <h2>qmqpd_error_delay (default: 1s)</h2>
<p>How long the Postfix QMQP server will pause before sending a negative reply to the remote QMQP client. The purpose is to slow down confused or malicious clients.</p>
<p>Specify a non-negative time value (an integral value plus an optional one-letter suffix that specifies the time unit). Time units: s (seconds), m (minutes), h (hours), d (days), w (weeks). The default time unit is s (seconds).</p> <h2>qmqpd_timeout (default: 300s)</h2>
<p>The time limit for sending or receiving information over the network. If a read or write operation blocks for more than $qmqpd_timeout seconds the Postfix QMQP server gives up and disconnects.</p>
<p>Specify a non-zero time value (an integral value plus an optional one-letter suffix that specifies the time unit). Time units: s (seconds), m (minutes), h (hours), d (days), w (weeks). The default time unit is s (seconds).</p> <h2>queue_directory (default: see postconf -d output)</h2>
<p>The location of the Postfix top-level queue directory. This is the root directory of Postfix daemon processes that run chrooted.</p> <h2>queue_file_attribute_count_limit (default: 100)</h2>
<p>The maximal number of (name=value) attributes that may be stored in a Postfix queue file. The limit is enforced by the <b><a href="/docs/linux/man/8-cleanup/">cleanup</a></b>(8) server.</p>
<p>This feature is available in Postfix 2.0 and later.</p> <h2>queue_minfree (default: 0)</h2>
<p>The minimal amount of free space in bytes in the queue file system that is needed to receive mail. This is currently used by the Postfix SMTP server to decide if it will accept any mail at all.</p>
<p>By default, the Postfix SMTP server rejects MAIL FROM commands when the amount of free space is less than 1.5*$message_size_limit (Postfix version 2.1 and later). To specify a higher minimum free space limit, specify a queue_minfree value that is at least 1.5*$message_size_limit.</p>
<p>With Postfix versions 2.0 and earlier, a queue_minfree value of zero means there is no minimum required amount of free space.</p> <h2>queue_run_delay (default: 300s)</h2>
<p>The time between deferred queue scans by the queue manager; prior to Postfix 2.4 the default value was 1000s.</p>
<p>This parameter should be set less than or equal to $minimal_backoff_time. See also $maximal_backoff_time.</p>
<p>Specify a non-zero time value (an integral value plus an optional one-letter suffix that specifies the time unit). Time units: s (seconds), m (minutes), h (hours), d (days), w (weeks). The default time unit is s (seconds).</p> <h2>queue_service_name (default: qmgr)</h2>
<p>The name of the <b><a href="/docs/linux/man/8-qmgr/">qmgr</a></b>(8) service. This service manages the Postfix queue and schedules delivery requests.</p>
<p>This feature is available in Postfix 2.0 and later.</p> <h2>rbl_reply_maps (default: empty)</h2>
<p>Optional lookup tables with RBL or RHSBL response templates. The table search key is the reject_rbl_* or reject_rhsbl_* argument, including any optional &quot;<i>=address-filter</i>&quot;. With Postfix 3.10 and later, if the result is &quot;not found&quot; and the search key has the form <i>domain=address-filter</i>, then rbl_reply_maps will also search with the <i>domain</i>.</p>
<p>By default, Postfix uses the template as specified with the default_rbl_reply configuration parameter. See there for a discussion of the response template syntax.</p>
<p>Example:</p>

<pre>/etc/postfix/main.cf:
    rbl_reply_maps = lmdb:/etc/postfix/rbl_reply
    smtpd_recipient_restrictions =
        permit_mynetworks,
        reject_rbl_client <i>secret</i>.zen.dq.spamhaus.net=127.0.0.[2..11],
        ...
/etc/postfix/rbl_reply:
    # See https://www.postfix.org/postconf.5.html#default_rbl_reply
    # for the definition of the $client_address and $rbl_class etc.
    # variables.
    <i>secret</i>.zen.dq.spamhaus.net=127.0.0.[2..11]
        554 $rbl_class $rbl_what blocked using ZEN - see https://www.spamhaus.org/query/ip/$client_address for details</pre>

<pre>    # Postfix &gt;= 3.10: if a search key <i>domain=address-filter</i>
    # is not found, then rbl_reply_maps will also search with the
    # <i>domain</i>.
    <i>secret</i>.zen.dq.spamhaus.net
        554 $rbl_class $rbl_what blocked using ZEN - see https://www.spamhaus.org/query/ip/$client_address for details</pre>
<p>Instead of lmdb:, some systems use cdb:, hash:, or dbm:.</p>
<p>NOTE: This feature differs from postscreen_dnsbl_reply_map where the table search key is only a domain name (no &quot;<i>=address-filter</i>&quot;, no &quot;<i>*weight</i>&quot; factor) and where the lookup result should be only a domain name (no free text, no <i>$name</i> variables).</p>
<p>Execute the command &quot;postmap /etc/postfix/rbl_reply&quot; after you change the rbl_reply file, to (re)build a default-type indexed file. Execute &quot;postmap <i>type</i>:/etc/postfix/rbl_reply&quot; to specify an explicit type.</p>
<p>The default indexed file type is configured with the default_database_type parameter. To list available explicit types, execute the command &quot;postconf -m&quot;.</p>
<p>Configuration changes will become visible after a minute or so. Use &quot;postfix reload&quot; to eliminate the delay.</p>
<p>This feature is available in Postfix 2.0 and later. The &quot;=address-filter&quot; feature is available in Postfix 2.8 and later.</p> <h2>readme_directory (default: see postconf -d output)</h2>
<p>The location of Postfix README files that describe how to build, configure or operate a specific Postfix subsystem or feature.</p> <h2>receive_override_options (default: empty)</h2>
<p>Enable or disable recipient validation, built-in content filtering, or address mapping. Typically, these are specified in master.cf as command-line arguments for the <b><a href="/docs/linux/man/8-smtpd/">smtpd</a></b>(8), <b><a href="/docs/linux/man/8-qmqpd/">qmqpd</a></b>(8) or <b><a href="/docs/linux/man/8-pickup/">pickup</a></b>(8) daemons.</p>
<p>Specify zero or more of the following options. The options override main.cf settings and are either implemented by <b><a href="/docs/linux/man/8-smtpd/">smtpd</a></b>(8), <b><a href="/docs/linux/man/8-qmqpd/">qmqpd</a></b>(8), or <b><a href="/docs/linux/man/8-pickup/">pickup</a></b>(8) themselves, or they are forwarded to the cleanup server.</p>
<dl> 
<dt><b>no_unknown_recipient_checks</b></dt> 
<dd>Do not try to reject unknown recipients (SMTP server only). This is typically specified AFTER an external content filter.</dd> 
<dt><b>no_address_mappings</b></dt> 
<dd>Disable canonical address mapping, virtual alias map expansion, address masquerading, and automatic BCC (blind carbon-copy) recipients. This is typically specified BEFORE an external content filter.</dd> 
<dt><b>no_header_body_checks</b></dt> 
<dd>Disable header/body_checks. This is typically specified AFTER an external content filter.</dd> 
<dt><b>no_milters</b></dt> 
<dd>Disable Milter (mail filter) applications. This is typically specified AFTER an external content filter.</dd>
</dl>
<p>Note: when the &quot;BEFORE content filter&quot; receive_override_options setting is specified in the main.cf file, specify the &quot;AFTER content filter&quot; receive_override_options setting in master.cf (and vice versa).</p>
<p>Examples:</p>

<pre>receive_override_options =
    no_unknown_recipient_checks, no_header_body_checks
receive_override_options = no_address_mappings</pre>
<p>This feature is available in Postfix 2.1 and later.</p> <h2>recipient_bcc_maps (default: empty)</h2>
<p>Optional BCC (blind carbon-copy) address lookup tables, indexed by envelope recipient address. The BCC address (multiple results are not supported) is added when mail enters from outside of Postfix.</p>
<p>Specify zero or more &quot;type:name&quot; lookup tables, separated by whitespace or comma. Tables will be searched in the specified order until a match is found.</p>
<p>The table search order is as follows:</p>
<ul> <li>Look up the &quot;user+extension@domain.tld&quot; address including the optional address extension.</li> <li>Look up the &quot;user@domain.tld&quot; address without the optional address extension.</li> <li>Look up the &quot;user+extension&quot; address local part when the recipient domain equals $myorigin, $mydestination, $inet_interfaces or $proxy_interfaces.</li> <li>Look up the &quot;user&quot; address local part when the recipient domain equals $myorigin, $mydestination, $inet_interfaces or $proxy_interfaces.</li> <li>Look up the &quot;@domain.tld&quot; part.</li>
</ul>
<p>Note: with Postfix 2.3 and later the BCC address is added as if it was specified with NOTIFY=NONE. The sender will not be notified when the BCC address is undeliverable, as long as all down-stream software implements RFC 3461.</p>
<p>Note: with Postfix 2.2 and earlier the sender will unconditionally be notified when the BCC address is undeliverable.</p>
<p>Note: automatic BCC recipients are produced only for new mail. To avoid mailer loops, automatic BCC recipients are not generated after Postfix forwards mail internally, or after Postfix generates mail itself.</p>
<p>Note: automatic BCC recipients are subject to address canonicalization (add missing domain), canonical_maps, masquerade_domains, and virtual_alias_maps.</p>
<p>Example:</p>

<pre>recipient_bcc_maps = lmdb:/etc/postfix/recipient_bcc</pre>
<p>Instead of lmdb:, some systems use cdb:, hash:, or dbm:.</p>
<p>Execute the command &quot;postmap /etc/postfix/recipient_bcc&quot; after you change the recipient_bcc file, to (re)build a default-type indexed file. Execute &quot;postmap <i>type</i>:/etc/postfix/recipient_bcc&quot; to specify an explicit type.</p>
<p>The default indexed file type is configured with the default_database_type parameter. To list available explicit types, execute the command &quot;postconf -m&quot;.</p>
<p>Configuration changes will become visible after a minute or so. Use &quot;postfix reload&quot; to eliminate the delay.</p>
<p>This feature is available in Postfix 2.1 and later.</p> <h2>recipient_canonical_classes (default: envelope_recipient, header_recipient)</h2>
<p>What addresses are subject to recipient_canonical_maps address mapping. By default, recipient_canonical_maps address mapping is applied to envelope recipient addresses, and to header recipient addresses.</p>
<p>Specify one or more of: envelope_recipient, header_recipient</p>
<p>This feature is available in Postfix 2.2 and later.</p> <h2>recipient_canonical_maps (default: empty)</h2>
<p>Optional address mapping lookup tables for envelope and header recipient addresses. The table format and lookups are documented in <b><a href="/docs/linux/man/5-canonical/">canonical</a></b>(5).</p>
<p>Note: $recipient_canonical_maps is processed before $canonical_maps.</p>
<p>Example:</p>

<pre>recipient_canonical_maps = lmdb:/etc/postfix/recipient_canonical</pre>
<p>Instead of lmdb:, some systems use cdb:, hash:, or dbm:.</p>
<p>Execute the command &quot;postmap /etc/postfix/recipient_canonical&quot; after you change the recipient_canonical file, to (re)build a default-type indexed file. Execute &quot;postmap <i>type</i>:/etc/postfix/recipient_canonical&quot; to specify an explicit type.</p>
<p>The default indexed file type is configured with the default_database_type parameter. To list available explicit types, execute the command &quot;postconf -m&quot;.</p>
<p>Configuration changes will become visible after a minute or so. Use &quot;postfix reload&quot; to eliminate the delay.</p> <h2>recipient_delimiter (default: empty)</h2>
<p>The set of characters that can separate an email address localpart, user name, or a .forward file name from its extension. For example, with &quot;recipient_delimiter = +&quot;, the software tries user+foo@example.com before trying user@example.com, user+foo before trying user, and .forward+foo before trying .forward.</p>
<p>More formally, an email address localpart or user name is separated from its extension by the first character that matches the recipient_delimiter set. The delimiter character and extension may then be used to generate an extended .forward file name. This implementation recognizes one delimiter character and one extension per email address localpart or email address. With Postfix 2.10 and earlier, the recipient_delimiter specifies a single character.</p>
<p>See <b><a href="/docs/linux/man/5-canonical/">canonical</a></b>(5), <b><a href="/docs/linux/man/8-local/">local</a></b>(8), <b><a href="/docs/linux/man/5-relocated/">relocated</a></b>(5) and <b><a href="/docs/linux/man/5-virtual/">virtual</a></b>(5) for the effects of recipient_delimiter on lookups in aliases, canonical, virtual, and relocated maps, and see the propagate_unmatched_extensions parameter for propagating an extension from one email address to another.</p>
<p>When used in command_execution_directory, forward_path, or luser_relay, ${recipient_delimiter} is replaced with the actual recipient delimiter that was found in the recipient email address (Postfix 2.11 and later), or it is replaced with the main.cf recipient_delimiter parameter value (Postfix 2.10 and earlier).</p>
<p>The recipient_delimiter is not applied to the mailer-daemon address, the postmaster address, or the double-bounce address. With the default &quot;owner_request_special = yes&quot; setting, the recipient_delimiter is also not applied to addresses with the special &quot;owner-&quot; prefix or the special &quot;-request&quot; suffix.</p>
<p>Examples:</p>

<pre># Handle Postfix-style extensions.
recipient_delimiter = +</pre>

<pre># Handle both Postfix and qmail extensions (Postfix 2.11 and later).
recipient_delimiter = +-</pre>

<pre># Use .forward for mail without address extension, and for mail with
# an unrecognized address extension.
forward_path = $home/.forward${recipient_delimiter}${extension},
    $home/.forward</pre> <h2>reject_code (default: 554)</h2>
<p>The numerical Postfix SMTP server response code when a remote SMTP client request is rejected by the &quot;reject&quot; restriction.</p>
<p>Do not change this unless you have a complete understanding of RFC 5321.</p> <h2>reject_tempfail_action (default: defer_if_permit)</h2>
<p>The Postfix SMTP server's action when a reject-type restriction fails due to a temporary error condition. Specify &quot;defer&quot; to defer the remote SMTP client request immediately. With the default &quot;defer_if_permit&quot; action, the Postfix SMTP server continues to look for opportunities to reject mail, and defers the client request only if it would otherwise be accepted.</p>
<p>For finer control, see: unverified_recipient_tempfail_action, unverified_sender_tempfail_action, unknown_address_tempfail_action, and unknown_helo_hostname_tempfail_action.</p>
<p>This feature is available in Postfix 2.6 and later.</p> <h2>relay_clientcerts (default: empty)</h2>
<p>List of tables with remote SMTP client-certificate fingerprints or public key fingerprints (Postfix 2.9 and later) for which the Postfix SMTP server will allow access with the permit_tls_clientcerts feature. The fingerprint digest algorithm is configurable via the smtpd_tls_fingerprint_digest parameter (hard-coded as md5 prior to Postfix version 2.5).</p>
<p>The default algorithm is <b>sha256</b> with Postfix &gt;= 3.6 and the <b>compatibility_level</b> set to 3.6 or higher. With Postfix &lt;= 3.5, the default algorithm is <b>md5</b>. The best-practice algorithm is now <b>sha256</b>. Recent advances in hash function cryptanalysis have led to md5 and sha1 being deprecated in favor of sha256. However, as long as there are no known &quot;second pre-image&quot; attacks against the older algorithms, their use in this context, though not recommended, is still likely safe.</p>
<p>Postfix lookup tables are in the form of (key, value) pairs. Since we only need the key, the value can be chosen freely, e.g. the name of the user or host: D7:04:2F:A7:0B:8C:A5:21:FA:31:77:E1:41:8A:EE:80 lutzpc.at.home</p>
<p>Example:</p>

<pre>relay_clientcerts = lmdb:/etc/postfix/relay_clientcerts</pre>
<p>Instead of lmdb:, some systems use cdb:, hash:, or dbm:.</p>
<p>For more fine-grained control, use check_ccert_access to select an appropriate <b><a href="/docs/linux/man/5-access/">access</a></b>(5) policy for each client. See RESTRICTION_CLASS_README.</p>
<p>Execute the command &quot;postmap /etc/postfix/relay_clientcerts&quot; after you change the relay_clientcerts file, to (re)build a default-type indexed file. Execute &quot;postmap <i>type</i>:/etc/postfix/relay_clientcerts&quot; to specify an explicit type.</p>
<p>The default indexed file type is configured with the default_database_type parameter. To list available explicit types, execute the command &quot;postconf -m&quot;.</p>
<p>Configuration changes will become visible after a minute or so. Use &quot;postfix reload&quot; to eliminate the delay.</p>
<p>This feature is available with Postfix version 2.2.</p> <h2>relay_destination_concurrency_limit (default: $default_destination_concurrency_limit)</h2>
<p>The maximal number of parallel deliveries to the same destination via the relay message delivery transport. This limit is enforced by the queue manager. The message delivery transport name is the first field in the entry in the master.cf file.</p>
<p>This feature is available in Postfix 2.0 and later.</p> <h2>relay_destination_recipient_limit (default: $default_destination_recipient_limit)</h2>
<p>The maximal number of recipients per message for the relay message delivery transport. This limit is enforced by the queue manager. The message delivery transport name is the first field in the entry in the master.cf file.</p>
<p>Setting this parameter to a value of 1 changes the meaning of relay_destination_concurrency_limit from concurrency per domain into concurrency per recipient.</p>
<p>This feature is available in Postfix 2.0 and later.</p> <h2>relay_domains (default: Postfix &gt;= 3.0: empty, Postfix &lt; 3.0: $mydestination)</h2>
<p>What destination domains (and subdomains thereof) this system will relay mail to. For details about how the relay_domains value is used, see the description of the permit_auth_destination and reject_unauth_destination SMTP recipient restrictions.</p>
<p>Domains that match $relay_domains are delivered with the $relay_transport mail delivery transport. The SMTP server validates recipient addresses with $relay_recipient_maps and rejects non-existent recipients. See also the relay domains address class in the ADDRESS_CLASS_README file.</p>
<p>Note: Postfix will not automatically forward mail for domains that list this system as their primary or backup MX host. See the permit_mx_backup restriction in the <b><a href="/docs/linux/man/5-postconf/">postconf</a></b>(5) manual page.</p>
<p>Specify a list of host or domain names, &quot;/file/name&quot; patterns or &quot;type:table&quot; lookup tables, separated by commas and/or whitespace. Continue long lines by starting the next line with whitespace. A &quot;/file/name&quot; pattern is replaced by its contents; a &quot;type:table&quot; lookup table is matched when a (parent) domain appears as lookup key. Specify &quot;!pattern&quot; to exclude a domain from the list. The form &quot;!/file/name&quot; is supported only in Postfix version 2.4 and later.</p>
<p>Pattern matching of domain names is controlled by the presence or absence of &quot;relay_domains&quot; in the parent_domain_matches_subdomains parameter value.</p> <h2>relay_domains_reject_code (default: 554)</h2>
<p>The numerical Postfix SMTP server response code when a client request is rejected by the reject_unauth_destination recipient restriction.</p>
<p>Do not change this unless you have a complete understanding of RFC 5321.</p> <h2>relay_recipient_maps (default: empty)</h2>
<p>Optional lookup tables with all valid addresses in the domains that match $relay_domains. Specify @domain as a wild-card for domains that have no valid recipient list, and become a source of backscatter mail: Postfix accepts spam for non-existent recipients and then floods innocent people with undeliverable mail. Technically, tables listed with $relay_recipient_maps are used as lists: Postfix needs to know only if a lookup string is found or not, but it does not use the result from the table lookup.</p>
<p>Specify zero or more &quot;type:name&quot; lookup tables, separated by whitespace or comma. Tables will be searched in the specified order until a match is found.</p>
<p>If this parameter is non-empty, then the Postfix SMTP server will reject mail to unknown relay users. This feature is off by default.</p>
<p>See also the relay domains address class in the ADDRESS_CLASS_README file.</p>
<p>Example:</p>

<pre>relay_recipient_maps = lmdb:/etc/postfix/relay_recipients</pre>
<p>Instead of lmdb:, some systems use cdb:, hash:, or dbm:.</p>
<p>Execute the command &quot;postmap /etc/postfix/relay_recipients&quot; after you change the relay_recipients file, to (re)build a default-type indexed file. Execute &quot;postmap <i>type</i>:/etc/postfix/relay_recipients&quot; to specify an explicit type.</p>
<p>The default indexed file type is configured with the default_database_type parameter. To list available explicit types, execute the command &quot;postconf -m&quot;.</p>
<p>Configuration changes will become visible after a minute or so. Use &quot;postfix reload&quot; to eliminate the delay.</p>
<p>This feature is available in Postfix 2.0 and later.</p> <h2>relay_transport (default: relay)</h2>
<p>The default mail delivery transport and next-hop destination for the relay domain address class: recipient domains that match $relay_domains.</p>
<p>For recipient domains in the relay domain address class:</p>
<ul> <li>In order of decreasing precedence, the message delivery transport is taken from 1) $transport_maps, 2) $relay_transport.</li> <li>In order of decreasing precedence, the nexthop destination is taken from 1) $transport_maps, 2) $relay_transport, 3) $sender_dependent_relayhost_maps or $relayhost or the recipient domain.</li>
</ul>
<p>Specify a string of the form <i>transport:nexthop</i>, where <i>transport</i> is the name of a mail delivery transport defined in master.cf. The <i>:nexthop</i> destination is optional; its syntax is documented in the manual page of the corresponding delivery agent.</p>
<p>See also the relay domains address class in the ADDRESS_CLASS_README file.</p>
<p>This feature is available in Postfix 2.0 and later.</p> <h2>relayhost (default: empty)</h2>
<p>The next-hop destination(s) for non-local mail; takes precedence over non-local domains in recipient addresses. This information will not be used when the sender matches $sender_dependent_relayhost_maps.</p>
<p>In order of decreasing precedence:</p>
<ul> <li>For recipient domains in the relay domain address class (domains matching $relay_domains), the nexthop destination is taken from 1) $transport_maps, 2) $relay_transport, 3) $sender_dependent_relayhost_maps or $relayhost or the recipient domain.</li> <li>For recipient domains in the default domain address class (domains that do not match $mydestination, $inet_interfaces, $proxy_interfaces, $virtual_alias_domains, $virtual_mailbox_domains, or $relay_domains), the nexthop destination is taken from 1) $transport_maps, 2) $sender_dependent_default_transport_maps or $default_transport, 3) $sender_dependent_relayhost_maps or $relayhost or the recipient domain.</li>
</ul>
<p>On an intranet, specify the organizational domain name. If your internal DNS uses no MX records, specify the name of the intranet gateway host instead.</p>
<p>In the case of SMTP delivery, specify one or more destinations in the form of a domain name, hostname, hostname:service, [hostname]:service, [hostaddress] or [hostaddress]:service, separated by comma or whitespace. The form [hostname] turns off MX or SRV lookups. Multiple destinations are supported in Postfix 3.5 and later. Each destination is tried in the specified order.</p>
<p>If an SMTP destination is a load balancer, and there are no alternative destinations, specify the load balancer multiple times. Without the duplicate info, the Postfix SMTP client would not reconnect immediately to the same load balancer after a remote SMTP server failure.</p>
<p>If you're connected via UUCP, see the UUCP_README file for useful information.</p>
<p>Examples:</p>

<pre>relayhost = $mydomain
relayhost = [gateway.example.com]
relayhost = mail1.example:587, mail2.example:587
relayhost = [an.ip.add.ress]</pre> <h2>relocated_maps (default: empty)</h2>
<p>Optional lookup tables with new contact information for users or domains that no longer exist. The table format and lookups are documented in <b><a href="/docs/linux/man/5-relocated/">relocated</a></b>(5).</p>
<p>Specify zero or more &quot;type:name&quot; lookup tables, separated by whitespace or comma. Tables will be searched in the specified order until a match is found.</p>
<p>Examples:</p>

<pre>relocated_maps = lmdb:/etc/postfix/relocated</pre>
<p>Instead of lmdb:, some systems use cdb:, hash:, or dbm:.</p>
<p>Execute the command &quot;postmap /etc/postfix/relocated&quot; after you change the relocated file, to (re)build a default-type indexed file. Execute &quot;postmap <i>type</i>:/etc/postfix/relocated&quot; to specify an explicit type.</p>
<p>The default indexed file type is configured with the default_database_type parameter. To list available explicit types, execute the command &quot;postconf -m&quot;.</p>
<p>Configuration changes will become visible after a minute or so. Use &quot;postfix reload&quot; to eliminate the delay.</p> <h2>relocated_prefix_enable (default: yes)</h2>
<p>Prepend the prefix &quot;<b>5.1.6 User has moved to </b>&quot; to all relocated_maps lookup results. With &quot;relocated_prefix_enable = no&quot;, all lookup results must contain a valid RFC 3463 compliant enhanced status code and text (format: &quot;[45].number.number text...&quot;).</p>
<p>Example:</p>

<pre>/etc/postfix/main.cf:
    relocated_maps = lmdb:/etc/postfix/relocated
    relocated_prefix_enable = no
/etc/postfix/relocated:
    user@example.com 5.2.1 User account is disabled</pre>
<p>Instead of lmdb:, some systems use cdb:, hash:, or dbm:.</p>
<p>Execute the command &quot;postmap /etc/postfix/relocated&quot; after you change the relocated file, to (re)build a default-type indexed file. Execute &quot;postmap <i>type</i>:/etc/postfix/relocated&quot; to specify an explicit type.</p>
<p>The default indexed file type is configured with the default_database_type parameter. To list available explicit types, execute the command &quot;postconf -m&quot;.</p>
<p>Configuration changes will become visible after a minute or so. Use &quot;postfix reload&quot; to eliminate the delay.</p>
<p>This feature is available in Postfix 3.11 and later.</p> <h2>remote_header_rewrite_domain (default: empty)</h2>
<p>Rewrite or add message headers in mail from remote clients if the remote_header_rewrite_domain parameter value is non-empty, updating incomplete addresses with the domain specified in the remote_header_rewrite_domain parameter, and adding missing headers.</p>
<p>The local_header_rewrite_clients parameter controls what clients Postfix considers local.</p>
<p>Examples:</p>
<p>The safe setting: append &quot;domain.invalid&quot; to incomplete header addresses from remote SMTP clients, so that those addresses cannot be confused with local addresses.</p>

<pre>remote_header_rewrite_domain = domain.invalid</pre><p>The default, purist, setting: don't rewrite headers from remote clients at all.</p>

<pre>remote_header_rewrite_domain =</pre><h2>require_home_directory (default: no)</h2>
<p>Require that a <b><a href="/docs/linux/man/8-local/">local</a></b>(8) recipient's home directory exists before mail delivery is attempted. By default this test is disabled. It can be useful for environments that import home directories to the mail server (IMPORTING HOME DIRECTORIES IS NOT RECOMMENDED).</p> <h2>requiretls_enable (default: yes)</h2>
<p>Enable support for the ESMTP verb &quot;REQUIRETLS&quot; in the &quot;MAIL FROM&quot; command. As defined in RFC 8689, when a message specifies REQUIRETLS:</p>
<ul> <li>deliveries with SMTP or LMTP must use a TLS connection,</li> <li>to a securely looked up MX server (e.g., DNSSEC or MTA-STS),</li> <li>with a matched server certificate (Postfix SMTP or LMTP client TLS security levels &quot;secure&quot;, &quot;verify&quot;, &quot;fingerprint&quot;, dane-only, or opportunistic &quot;dane&quot;),</li> <li>and the server must announce &quot;REQUIRETLS&quot; support after the STARTTLS handshake.</li>
</ul>
<p>When delivering a message that specifies REQUIRETLS, the Postfix SMTP client will try one or more servers, limited by the smtp_mx_address_limit and smtp_mx_session_limit parameters, until it finds an MX server that satisfies the above requirements. If such a server is not found, the Postfix SMTP or LMTP client returns the message as undeliverable.</p>
<p>Notes:</p>
<ul> <li>With the Postfix SMTP or LMTP clients, REQUIRETLS enforcement is controlled with smtp_requiretls_policy or lmtp_requiretls_policy. It is initially not enforced for deliveries to local servers, including LMTP message stores and local content filters.</li> <li>The ESMTP REQUIRETLS option overrides the &quot;TLS-Required: no&quot; message header.</li>
</ul>
<p>This feature is available in Postfix &gt;= 3.11.</p> <h2>requiretls_esmtp_header (default: yes)</h2>
<p>Record the ESMTP REQUIRETLS request in a &quot;Require-TLS-ESMTP: yes&quot; message header. This is needed to propagate the REQUIRETLS request through an external content filter that is configured with smtpd_proxy_filter, with content_filter, or with a FILTER action in an SMTPD <b><a href="/docs/linux/man/5-access/">access</a></b>(5) table, <b><a href="/docs/linux/man/5-header_checks/">header_checks</a></b>(5) or <b><a href="/docs/linux/man/5-body_checks/">body_checks</a></b>(5). The header is not needed with Milter-based content filters.</p>
<p>This header will be visible to remote and local recipients. It can safely be disabled if a configuration does not use any of the above content filters that need the header.</p>
<p>This feature is available in Postfix 3.11 and later.</p> <h2>requiretls_redact_dsn (default: yes)</h2>
<p>When sending a delivery status notification for an original message received with the REQUIRETLS option, do not send the original message body (as if that message was received with &quot;RET=HDRS&quot;) and do not enforce REQUIRETLS (as if that message was received without REQUIRETLS). For a detailed discussion see RFC 8689 section 5.</p>
<p>Note: the 'reverse' path for sending a delivery status notification may differ from the 'forward' path for receiving the original message. Not every hop in the reverse path may support REQUIRETLS, even though every hop in the forward path supported it. The setting &quot;requiretls_redact_dsn = no&quot; may therefore result in the loss of a delivery status notification.</p> <h2>reset_owner_alias (default: no)</h2>
<p>Reset the <b><a href="/docs/linux/man/8-local/">local</a></b>(8) delivery agent's idea of the owner-alias attribute, when delivering mail to a child alias that does not have its own owner alias.</p>
<p>This feature is available in Postfix 2.8 and later. With older Postfix releases, the behavior is as if this parameter is set to &quot;yes&quot;.</p>
<p>As documented in <b><a href="/docs/linux/man/5-aliases/">aliases</a></b>(5), when an alias <i>name</i> has a companion alias named owner-<i>name</i>, this will replace the envelope sender address, so that delivery errors will be reported to the owner alias instead of the sender. This configuration is recommended for mailing lists.</p>
<p>A less known property of the owner alias is that it also forces the <b><a href="/docs/linux/man/8-local/">local</a></b>(8) delivery agent to write local and remote addresses from alias expansion to a new queue file, instead of attempting to deliver mail to local addresses as soon as they come out of alias expansion.</p>
<p>Writing local addresses from alias expansion to a new queue file allows for robust handling of temporary delivery errors: errors with one local member have no effect on deliveries to other members of the list. On the other hand, delivery to local addresses as soon as they come out of alias expansion is fragile: a temporary error with one local address from alias expansion will cause the entire alias to be expanded repeatedly until the error goes away, or until the message expires in the queue. In that case, a problem with one list member results in multiple message deliveries to other list members.</p>
<p>The default behavior of Postfix 2.8 and later is to keep the owner-alias attribute of the parent alias, when delivering mail to a child alias that does not have its own owner alias. Then, local addresses from that child alias will be written to a new queue file, and a temporary error with one local address will not affect delivery to other mailing list members.</p>
<p>Unfortunately, older Postfix releases reset the owner-alias attribute when delivering mail to a child alias that does not have its own owner alias. To be precise, this resets only the decision to create a new queue file, not the decision to override the envelope sender address. The <b><a href="/docs/linux/man/8-local/">local</a></b>(8) delivery agent then attempts to deliver local addresses as soon as they come out of child alias expansion. If delivery to any address from child alias expansion fails with a temporary error condition, the entire mailing list may be expanded repeatedly until the mail expires in the queue, resulting in multiple deliveries of the same message to mailing list members.</p> <h2>resolve_dequoted_address (default: yes)</h2>
<p>Resolve a recipient address safely instead of correctly, by looking inside quotes.</p>
<p>By default, the Postfix address resolver does not quote the address localpart as per RFC 822, so that additional @ or % or ! operators remain visible. This behavior is safe but it is also technically incorrect.</p>
<p>If you specify &quot;resolve_dequoted_address = no&quot;, then the Postfix resolver will not know about additional @ etc. operators in the address localpart. This opens opportunities for obscure mail relay attacks with user@domain@domain addresses when Postfix provides backup MX service for Sendmail systems.</p> <h2>resolve_null_domain (default: no)</h2>
<p>Resolve an address that ends in the &quot;@&quot; null domain as if the local hostname were specified, instead of rejecting the address as invalid.</p>
<p>This feature is available in Postfix 2.1 and later. Earlier versions always resolve the null domain as the local hostname.</p>
<p>The Postfix SMTP server uses this feature to reject mail from or to addresses that end in the &quot;@&quot; null domain, and from addresses that rewrite into a form that ends in the &quot;@&quot; null domain.</p> <h2>resolve_numeric_domain (default: no)</h2>
<p>Resolve &quot;user@ipaddress&quot; as &quot;user@[ipaddress]&quot;, instead of rejecting the address as invalid.</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>respectful_logging (default: see 'postconf -d' output)</h2>
<p>Avoid logging that implies white is better than black. Instead use 'allowlist', 'denylist', and variations of those words.</p>
<p>This feature is available in Postfix 3.6 and later.</p> <h2>rewrite_service_name (default: rewrite)</h2>
<p>The name of the address rewriting service. This service rewrites addresses to standard form and resolves them to a (delivery method, next-hop host, recipient) triple.</p>
<p>This feature is available in Postfix 2.0 and later.</p> <h2>sample_directory (default: /etc/postfix)</h2>
<p>The name of the directory with example Postfix configuration files. Starting with Postfix 2.1, these files have been replaced with the <b><a href="/docs/linux/man/5-postconf/">postconf</a></b>(5) manual page.</p> <h2>send_cyrus_sasl_authzid (default: no)</h2>
<p>When authenticating to a remote SMTP or LMTP server with the default setting &quot;no&quot;, send no SASL authoriZation ID (authzid); send only the SASL authentiCation ID (authcid) plus the authcid's password.</p>
<p>The non-default setting &quot;yes&quot; enables the behavior of older Postfix versions. These always send a SASL authzid that is equal to the SASL authcid, but this causes interoperability problems with some SMTP servers.</p>
<p>This feature is available in Postfix 2.4.4 and later.</p> <h2>sender_based_routing (default: no)</h2>
<p>This parameter should not be used. It was replaced by sender_dependent_relayhost_maps in Postfix version 2.3.</p> <h2>sender_bcc_maps (default: empty)</h2>
<p>Optional BCC (blind carbon-copy) address lookup tables, indexed by envelope sender address. The BCC address (multiple results are not supported) is added when mail enters from outside of Postfix.</p>
<p>Specify zero or more &quot;type:name&quot; lookup tables, separated by whitespace or comma. Tables will be searched in the specified order until a match is found.</p>
<p>The table search order is as follows:</p>
<ul> <li>Look up the &quot;user+extension@domain.tld&quot; address including the optional address extension.</li> <li>Look up the &quot;user@domain.tld&quot; address without the optional address extension.</li> <li>Look up the &quot;user+extension&quot; address local part when the sender domain equals $myorigin, $mydestination, $inet_interfaces or $proxy_interfaces.</li> <li>Look up the &quot;user&quot; address local part when the sender domain equals $myorigin, $mydestination, $inet_interfaces or $proxy_interfaces.</li> <li>Look up the &quot;@domain.tld&quot; part.</li>
</ul>
<p>Note: with Postfix 2.3 and later the BCC address is added as if it was specified with NOTIFY=NONE. The sender will not be notified when the BCC address is undeliverable, as long as all down-stream software implements RFC 3461.</p>
<p>Note: with Postfix 2.2 and earlier the sender will be notified when the BCC address is undeliverable.</p>
<p>Note: automatic BCC recipients are produced only for new mail. To avoid mailer loops, automatic BCC recipients are not generated after Postfix forwards mail internally, or after Postfix generates mail itself.</p>
<p>Note: automatic BCC recipients are subject to address canonicalization (add missing domain), canonical_maps, masquerade_domains, and virtual_alias_maps.</p>
<p>Example:</p>

<pre>sender_bcc_maps = lmdb:/etc/postfix/sender_bcc</pre>
<p>Instead of lmdb:, some systems use cdb:, hash:, or dbm:.</p>
<p>Execute the command &quot;postmap /etc/postfix/sender_bcc&quot; after you change the sender_bcc file, to (re)build a default-type indexed file. Execute &quot;postmap <i>type</i>:/etc/postfix/sender_bcc&quot; to specify an explicit type.</p>
<p>The default indexed file type is configured with the default_database_type parameter. To list available explicit types, execute the command &quot;postconf -m&quot;.</p>
<p>Configuration changes will become visible after a minute or so. Use &quot;postfix reload&quot; to eliminate the delay.</p>
<p>This feature is available in Postfix 2.1 and later.</p> <h2>sender_canonical_classes (default: envelope_sender, header_sender)</h2>
<p>What addresses are subject to sender_canonical_maps address mapping. By default, sender_canonical_maps address mapping is applied to envelope sender addresses, and to header sender addresses.</p>
<p>Specify one or more of: envelope_sender, header_sender</p>
<p>This feature is available in Postfix 2.2 and later.</p> <h2>sender_canonical_maps (default: empty)</h2>
<p>Optional address mapping lookup tables for envelope and header sender addresses. The table format and lookups are documented in <b><a href="/docs/linux/man/5-canonical/">canonical</a></b>(5).</p>
<p>Example: you want to rewrite the SENDER address &quot;user@ugly.example&quot; to &quot;user@pretty.example&quot;, while still being able to send mail to the RECIPIENT address &quot;user@ugly.example&quot;.</p>
<p>Note: $sender_canonical_maps is processed before $canonical_maps.</p>
<p>Example:</p>

<pre>sender_canonical_maps = lmdb:/etc/postfix/sender_canonical</pre>
<p>Instead of lmdb:, some systems use cdb:, hash:, or dbm:.</p>
<p>Execute the command &quot;postmap /etc/postfix/sender_canonical&quot; after you change the sender_canonical file, to (re)build a default-type indexed file. Execute &quot;postmap <i>type</i>:/etc/postfix/sender_canonical&quot; to specify an explicit type.</p>
<p>The default indexed file type is configured with the default_database_type parameter. To list available explicit types, execute the command &quot;postconf -m&quot;.</p>
<p>Configuration changes will become visible after a minute or so. Use &quot;postfix reload&quot; to eliminate the delay.</p> <h2>sender_dependent_default_transport_maps (default: empty)</h2>
<p>A sender-dependent override for the global default_transport parameter setting. The tables are searched by the envelope sender address and @domain. A lookup result of DUNNO terminates the search without overriding the global default_transport parameter setting. This information is overruled with the <b><a href="/docs/linux/man/5-transport/">transport</a></b>(5) table.</p>
<p>This setting affects only the default domain address class (recipient domains that do not match $mydestination, $inet_interfaces, $proxy_interfaces, $virtual_alias_domains, $virtual_mailbox_domains, or $relay_domains):</p>
<ul> <li>In order of decreasing precedence, the delivery transport is taken from 1) $transport_maps, 2) $sender_dependent_default_transport_maps or $default_transport.</li> <li>In order of decreasing precedence, the nexthop destination is taken from 1) $transport_maps, 2) $sender_dependent_default_transport_maps or $default_transport, 3) $sender_dependent_relayhost_maps or $relayhost or the recipient domain.</li>
</ul>
<p>Note: this overrides default_transport, not transport_maps, and therefore the expected syntax is that of default_transport, not the syntax of transport_maps. Specifically, this does not support the transport_maps syntax for null transport, null nexthop, or null email addresses.</p>
<p>Specify zero or more &quot;type:name&quot; lookup tables, separated by whitespace or comma. Tables will be searched in the specified order until a match is found.</p>
<p>For safety reasons, this feature does not allow $number substitutions in regular expression maps.</p>
<p>This feature is available in Postfix 2.7 and later.</p> <h2>sender_dependent_relayhost_maps (default: empty)</h2>
<p>A sender-dependent override for the global relayhost parameter setting. The tables are searched by the envelope sender address and @domain. A lookup result of DUNNO terminates the search without overriding the global relayhost parameter setting (Postfix 2.6 and later).</p>
<p>In order of decreasing precedence:</p>
<ul> <li>For recipient domains in the relay domain address class (domains matching $relay_domains), the nexthop destination is taken from 1) $transport_maps, 2) $relay_transport, 3) $sender_dependent_relayhost_maps or $relayhost or the recipient domain.</li> <li>For recipient domains in the default domain address class (domains that do not match mydestination, $inet_interfaces, $proxy_interfaces, $virtual_alias_domains, $virtual_mailbox_domains, $relay_domains), the nexthop destination is taken from 1) $transport_maps, 2) $sender_dependent_default_transport_maps or $default_transport, 3) $sender_dependent_relayhost_maps or $relayhost or the recipient domain.</li>
</ul>
<p>Specify zero or more &quot;type:name&quot; lookup tables, separated by whitespace or comma. Tables will be searched in the specified order until a match is found.</p>
<p>For safety reasons, this feature does not allow $number substitutions in regular expression maps.</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>sendmail_fix_line_endings (default: always)</h2>
<p>Controls how the Postfix sendmail command converts email message line endings from &lt;CR&gt;&lt;LF&gt; into UNIX format (&lt;LF&gt;).</p>
<dl> 
<dt><b>always</b></dt> 
<dd>Always convert message lines ending in &lt;CR&gt;&lt;LF&gt;. This setting is the default with Postfix 2.9 and later.</dd> 
<dt><b>strict</b></dt> 
<dd>Convert message lines ending in &lt;CR&gt;&lt;LF&gt; only if the first input line ends in &lt;CR&gt;&lt;LF&gt;. This setting is backwards-compatible with Postfix 2.8 and earlier.</dd> 
<dt><b>never</b></dt> 
<dd>Never convert message lines ending in &lt;CR&gt;&lt;LF&gt;. This setting exists for completeness only.</dd>
</dl>
<p>This feature is available in Postfix 2.9 and later.</p> <h2>sendmail_path (default: see postconf -d output)</h2>
<p>A Sendmail compatibility feature that specifies the location of the Postfix <b><a href="/docs/linux/man/1-sendmail/">sendmail</a></b>(1) command. This command can be used to submit mail into the Postfix queue.</p> <h2>service_name (read-only)</h2>
<p>The master.cf service name of a Postfix daemon process. This can be used to distinguish the logging from different services that use the same program name.</p>
<p>Example master.cf entries:</p>

<pre># Distinguish inbound MTA logging from submission and submissions logging.
smtp      inet  n       -       n       -       -       smtpd
submission inet n       -       n       -       -       smtpd
    -o syslog_name=postfix/$service_name
submissions inet n      -       n       -       -       smtpd
    -o syslog_name=postfix/$service_name</pre>

<pre># Distinguish outbound MTA logging from inbound relay logging.
smtp      unix  -       -       n       -       -       smtp
relay     unix  -       -       n       -       -       smtp
    -o syslog_name=postfix/$service_name</pre>
<p>This feature is available in Postfix 3.3 and later.</p> <h2>service_throttle_time (default: 60s)</h2>
<p>How long the Postfix <b><a href="/docs/linux/man/8-master/">master</a></b>(8) waits before forking a server that appears to be malfunctioning.</p>
<p>Specify a non-zero time value (an integral value plus an optional one-letter suffix that specifies the time unit). Time units: s (seconds), m (minutes), h (hours), d (days), w (weeks). The default time unit is s (seconds).</p> <h2>setgid_group (default: postdrop)</h2>
<p>The group ownership of set-gid Postfix commands and of group-writable Postfix directories. When this parameter value is changed you need to re-run &quot;<b>postfix set-permissions</b>&quot; (with Postfix version 2.0 and earlier: &quot;<b>/etc/postfix/post-install set-permissions</b>&quot;.</p> <h2>shlib_directory (default: see 'postconf -d' output)</h2>
<p>The location of Postfix dynamically-linked libraries (libpostfix-*.so), and the default location of Postfix database plugins (postfix-*.so) that have a relative pathname in the dynamicmaps.cf file. The shlib_directory parameter defaults to &quot;no&quot; when Postfix dynamically-linked libraries and database plugins are disabled at compile time, otherwise it typically defaults to /usr/lib/postfix or /usr/local/lib/postfix.</p>
<p>Notes:</p>
<ul> <li>The directory specified with shlib_directory should contain only Postfix-related files. Postfix dynamically-linked libraries and database plugins should not be installed in a &quot;public&quot; system directory such as /usr/lib or /usr/local/lib. Linking Postfix dynamically-linked library files or database plugins into non-Postfix programs is not supported. Postfix dynamically-linked libraries and database plugins implement a Postfix-internal API that changes without maintaining compatibility.</li> <li>You can change the shlib_directory value after Postfix is built. However, you may have to run ldconfig or equivalent to prevent Postfix programs from failing because the libpostfix-*.so files are not found. No ldconfig command is needed if you keep the libpostfix-*.so files in the compiled-in default $shlib_directory location.</li>
</ul>
<p>This feature is available in Postfix 3.0 and later.</p> <h2>show_user_unknown_table_name (default: yes)</h2>
<p>Display the name of the recipient table in the &quot;User unknown&quot; responses. The extra detail makes troubleshooting easier but also reveals information that is nobody else's business.</p>
<p>This feature is available in Postfix 2.0 and later.</p> <h2>showq_service_name (default: showq)</h2>
<p>The name of the <b><a href="/docs/linux/man/8-showq/">showq</a></b>(8) service. This service produces mail queue status reports.</p>
<p>This feature is available in Postfix 2.0 and later.</p> <h2>smtp_address_preference (default: any)</h2>
<p>The address type (&quot;ipv6&quot;, &quot;ipv4&quot; or &quot;any&quot;) that the Postfix SMTP client will try first, when a destination has IPv6 and IPv4 addresses with equal MX preference. This feature has no effect unless the inet_protocols setting enables both IPv4 and IPv6.</p>
<p>Postfix SMTP client address preference has evolved. With Postfix 2.8 the default is &quot;ipv6&quot;; earlier implementations are hard-coded to prefer IPv6 over IPv4.</p>
<p>Notes for mail delivery between sites that have both IPv4 and IPv6 connectivity:</p>
<ul> <li>The setting &quot;smtp_address_preference = ipv6&quot; is unsafe. All deliveries will suffer delays during an IPv6 outage, even while the destination is still reachable over IPv4. Mail may be stuck in the queue with Postfix versions &lt; 3.3 that do not implement &quot;smtp_balance_inet_protocols&quot;. For similar reasons, the setting &quot;smtp_address_preference = ipv4&quot; is also unsafe.</li> <li>The setting &quot;smtp_address_preference = any&quot; is safe. With this, and &quot;smtp_balance_inet_protocols = yes&quot; (the default), only half of deliveries will suffer delays if there is an outage that affects IPv6 or IPv4, as long as it does not affect both.</li> <li>The setting &quot;smtp_address_preference = ipv4&quot; is not a solution for remote servers that flag email received over IPv6 as more 'spammy' (the client IPv6 address has a bad or missing PTR or AAAA record, bad network neighbors, etc.). Instead, configure Postfix to receive mail over both IPv4 and IPv6, and to deliver mail over only IPv4.  <pre>/etc/postfix/main.cf:
    inet_protocols = all</pre>  <pre>/etc/postfix/master.cf
    smtp ...other fields... smtp -o inet_protocols=ipv4</pre></li>
</ul>
<p>This feature is available in Postfix 2.8 and later.</p> <h2>smtp_address_verify_target (default: rcpt)</h2>
<p>In the context of email address verification, the SMTP protocol stage that determines whether an email address is deliverable. Specify one of &quot;rcpt&quot; or &quot;data&quot;. The latter is needed with remote SMTP servers that reject recipients after the DATA command. Use transport_maps to apply this feature selectively:</p>

<pre>/etc/postfix/main.cf:
    transport_maps = lmdb:/etc/postfix/transport</pre>
<pre>/etc/postfix/transport:
    smtp-domain-that-verifies-after-data    smtp-data-target:
    lmtp-domain-that-verifies-after-data    lmtp-data-target:</pre>
<pre>/etc/postfix/master.cf:
    smtp-data-target    unix    -    -    n    -    -    smtp
        -o smtp_address_verify_target=data
    lmtp-data-target    unix    -    -    n    -    -    lmtp
        -o lmtp_address_verify_target=data</pre><p>Instead of lmdb:, some systems use cdb:, hash:, or dbm:.</p>
<p>Unselective use of the &quot;data&quot; target does no harm, but will result in unnecessary &quot;lost connection after DATA&quot; events at remote SMTP/LMTP servers.</p>
<p>Execute the command &quot;postmap /etc/postfix/transport&quot; after you change the transport file, to (re)build a default-type indexed file. Execute &quot;postmap <i>type</i>:/etc/postfix/transport&quot; to specify an explicit type.</p>
<p>The default indexed file type is configured with the default_database_type parameter. To list available explicit types, execute the command &quot;postconf -m&quot;.</p>
<p>Configuration changes will become visible after a minute or so. Use &quot;postfix reload&quot; to eliminate the delay.</p>
<p>This feature is available in Postfix 3.0 and later.</p> <h2>smtp_always_send_ehlo (default: yes)</h2>
<p>Always send EHLO at the start of an SMTP session.</p>
<p>With &quot;smtp_always_send_ehlo = no&quot;, the Postfix SMTP client sends EHLO only when the word &quot;ESMTP&quot; appears in the server greeting banner (example: 220 spike.porcupine.org ESMTP Postfix).</p> <h2>smtp_balance_inet_protocols (default: yes)</h2>
<p>When a remote destination resolves to a combination of IPv4 and IPv6 addresses, ensure that the Postfix SMTP client can try both address types before it runs into the smtp_mx_address_limit.</p>
<p>This avoids an interoperability problem when a destination resolves to primarily IPv6 addresses, the smtp_address_limit feature eliminates most or all IPv4 addresses, and the destination is not reachable over IPv6.</p>
<p>This feature is available in Postfix 3.3 and later.</p> <h2>smtp_bind_address (default: empty)</h2>
<p>An optional numerical network address that the Postfix SMTP client should bind to when making an IPv4 connection.</p>
<p>This can be specified in the main.cf file for all SMTP clients, or it can be specified in the master.cf file for a specific client, for example:</p>

<pre>/etc/postfix/master.cf:
    smtp ... smtp -o smtp_bind_address=11.22.33.44</pre><p>See smtp_bind_address_enforce for how Postfix should handle errors (Postfix 3.7 and later).</p>
<p>Note 1: when inet_interfaces specifies no more than one IPv4 address, and that address is a non-loopback address, it is automatically used as the smtp_bind_address. This supports virtual IP hosting, but can be a problem on multi-homed firewalls. See the inet_interfaces documentation for more detail.</p>
<p>Note 2: address information may be enclosed inside [], but this form is not required here.</p> <h2>smtp_bind_address6 (default: empty)</h2>
<p>An optional numerical network address that the Postfix SMTP client should bind to when making an IPv6 connection.</p>
<p>This feature is available in Postfix 2.2 and later.</p>
<p>This can be specified in the main.cf file for all SMTP clients, or it can be specified in the master.cf file for a specific client, for example:</p>

<pre>/etc/postfix/master.cf:
    smtp ... smtp -o smtp_bind_address6=1:2:3:4:5:6:7:8</pre><p>See smtp_bind_address_enforce for how Postfix should handle errors (Postfix 3.7 and later).</p>
<p>Note 1: when inet_interfaces specifies no more than one IPv6 address, and that address is a non-loopback address, it is automatically used as the smtp_bind_address6. This supports virtual IP hosting, but can be a problem on multi-homed firewalls. See the inet_interfaces documentation for more detail.</p>
<p>Note 2: address information may be enclosed inside [], but this form is not recommended here.</p> <h2>smtp_bind_address_enforce (default: no)</h2>
<p>Defer delivery when the Postfix SMTP client cannot apply the smtp_bind_address or smtp_bind_address6 setting. By default, the Postfix SMTP client will continue delivery after logging a warning.</p>
<p>This feature is available in Postfix 3.7 and later.</p> <h2>smtp_body_checks (default: empty)</h2>
<p>Restricted <b><a href="/docs/linux/man/5-body_checks/">body_checks</a></b>(5) tables for the Postfix SMTP client. These tables are searched while mail is being delivered. Actions that change the delivery time or destination are not available.</p>
<p>This feature is available in Postfix 2.5 and later.</p> <h2>smtp_cname_overrides_servername (default: version dependent)</h2>
<p>When the remote SMTP servername is a DNS CNAME, replace the servername with the result from CNAME expansion for the purpose of logging, SASL password lookup, TLS policy decisions, or TLS certificate verification. The value &quot;no&quot; hardens Postfix smtp_tls_per_site hostname-based policies against false hostname information in DNS CNAME records, and makes SASL password file lookups more predictable. This is the default setting as of Postfix 2.3.</p>
<p>This feature is available in Postfix 2.2.9 and later, deprecated as of Postfix 3.11.</p> <h2>smtp_connect_timeout (default: 30s)</h2>
<p>The Postfix SMTP client time limit for completing a TCP connection, or zero (use the operating system built-in time limit).</p>
<p>When no connection can be made within the deadline, the Postfix SMTP client tries the next address on the mail exchanger list. Specify 0 to disable the time limit (i.e. use whatever timeout is implemented by the operating system).</p>
<p>Specify a non-negative time value (an integral value plus an optional one-letter suffix that specifies the time unit). Time units: s (seconds), m (minutes), h (hours), d (days), w (weeks). The default time unit is s (seconds).</p> <h2>smtp_connection_cache_destinations (default: empty)</h2>
<p>Permanently enable SMTP connection caching for the specified destinations. With SMTP connection caching, a connection is not closed immediately after completion of a mail transaction. Instead, the connection is kept open for up to $smtp_connection_cache_time_limit seconds. This allows connections to be reused for other deliveries, and can improve mail delivery performance.</p>
<p>Specify a comma or white space separated list of destinations or pseudo-destinations:</p>
<ul> <li>if mail is sent without a relay host: a domain name (the right-hand side of an email address, without the [] around a numeric IP address),</li> <li>if mail is sent via a relay host: a relay host name (without [] or non-default TCP port), as specified in main.cf or in the transport map,</li> <li>if mail is sent via a UNIX-domain socket: a pathname (without the unix: prefix),</li> <li>a /file/name with domain names and/or relay host names as defined above,</li> <li>a &quot;type:table&quot; with domain names and/or relay host names on the left-hand side. The right-hand side result from &quot;type:table&quot; lookups is ignored.</li>
</ul>
<p>This feature is available in Postfix 2.2 and later.</p> <h2>smtp_connection_cache_on_demand (default: yes)</h2>
<p>Temporarily enable SMTP connection caching while a destination has a high volume of mail in the active queue. With SMTP connection caching, a connection is not closed immediately after completion of a mail transaction. Instead, the connection is kept open for up to $smtp_connection_cache_time_limit seconds. This allows connections to be reused for other deliveries, and can improve mail delivery performance.</p>
<p>This feature is available in Postfix 2.2 and later.</p> <h2>smtp_connection_cache_time_limit (default: 2s)</h2>
<p>When SMTP connection caching is enabled, the amount of time that an unused SMTP client socket is kept open before it is closed. Do not specify larger values without permission from the remote sites.</p>
<p>This feature is available in Postfix 2.2 and later.</p> <h2>smtp_connection_reuse_count_limit (default: 0)</h2>
<p>When SMTP connection caching is enabled, the number of times that an SMTP session may be reused before it is closed, or zero (no limit). With a reuse count limit of N, a connection is used up to N+1 times.</p>
<p>NOTE: This feature is unsafe. When a high-volume destination has multiple inbound MTAs, then the slowest inbound MTA will attract the most connections to that destination. This limitation does not exist with the smtp_connection_reuse_time_limit feature.</p>
<p>This feature is available in Postfix 2.11.</p> <h2>smtp_connection_reuse_time_limit (default: 300s)</h2>
<p>The amount of time during which Postfix will use an SMTP connection repeatedly. The timer starts when the connection is initiated (i.e. it includes the connect, greeting and helo latency, in addition to the latencies of subsequent mail delivery transactions).</p>
<p>This feature addresses a performance stability problem with remote SMTP servers. This problem is not specific to Postfix: it can happen when any MTA sends large amounts of SMTP email to a site that has multiple MX hosts.</p>
<p>The problem starts when one of a set of MX hosts becomes slower than the rest. Even though SMTP clients connect to fast and slow MX hosts with equal probability, the slow MX host ends up with more simultaneous inbound connections than the faster MX hosts, because the slow MX host needs more time to serve each client request.</p>
<p>The slow MX host becomes a connection attractor. If one MX host becomes N times slower than the rest, it dominates mail delivery latency unless there are more than N fast MX hosts to counter the effect. And if the number of MX hosts is smaller than N, the mail delivery latency becomes effectively that of the slowest MX host divided by the total number of MX hosts.</p>
<p>The solution uses connection caching in a way that differs from Postfix version 2.2. By limiting the amount of time during which a connection can be used repeatedly (instead of limiting the number of deliveries over that connection), Postfix not only restores fairness in the distribution of simultaneous connections across a set of MX hosts, it also favors deliveries over connections that perform well, which is exactly what we want.</p>
<p>The default reuse time limit, 300s, is comparable to the various smtp transaction timeouts which are fair estimates of maximum excess latency for a slow delivery. Note that hosts may accept thousands of messages over a single connection within the default connection reuse time limit. This number is much larger than the default Postfix version 2.2 limit of 10 messages per cached connection. It may prove necessary to lower the limit to avoid interoperability issues with MTAs that exhibit bugs when many messages are delivered via a single connection. A lower reuse time limit risks losing the benefit of connection reuse when the average connection and mail delivery latency exceeds the reuse time limit.</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>smtp_data_done_timeout (default: 600s)</h2>
<p>The Postfix SMTP client time limit for sending the SMTP &quot;.&quot;, and for receiving the remote SMTP server response.</p>
<p>When no response is received within the deadline, a warning is logged that the mail may be delivered multiple times.</p>
<p>Specify a non-zero time value (an integral value plus an optional one-letter suffix that specifies the time unit). Time units: s (seconds), m (minutes), h (hours), d (days), w (weeks). The default time unit is s (seconds).</p> <h2>smtp_data_init_timeout (default: 120s)</h2>
<p>The Postfix SMTP client time limit for sending the SMTP DATA command, and for receiving the remote SMTP server response.</p>
<p>Time units: s (seconds), m (minutes), h (hours), d (days), w (weeks). The default time unit is s (seconds).</p> <h2>smtp_data_xfer_timeout (default: 180s)</h2>
<p>The Postfix SMTP client time limit for sending the SMTP message content. When the connection makes no progress for more than $smtp_data_xfer_timeout seconds the Postfix SMTP client terminates the transfer.</p>
<p>Time units: s (seconds), m (minutes), h (hours), d (days), w (weeks). The default time unit is s (seconds).</p> <h2>smtp_defer_if_no_mx_address_found (default: no)</h2>
<p>Defer mail delivery when no MX record resolves to an IP address.</p>
<p>The default (no) is to return the mail as undeliverable. With older Postfix versions the default was to keep trying to deliver the mail until someone fixed the MX record or until the mail was too old.</p>
<p>Note: the Postfix SMTP client always ignores MX records with equal or worse preference than the local MTA itself.</p>
<p>This feature is available in Postfix 2.1 and later.</p> <h2>smtp_delivery_status_filter (default: $default_delivery_status_filter)</h2>
<p>Optional filter for the <b><a href="/docs/linux/man/8-smtp/">smtp</a></b>(8) delivery agent to change the delivery status code or explanatory text of successful or unsuccessful deliveries. See default_delivery_status_filter for details.</p>
<p>NOTE: This feature modifies Postfix SMTP client error or non-error messages that may or may not be derived from remote SMTP server responses. In contrast, the smtp_reply_filter feature modifies remote SMTP server responses only.</p> <h2>smtp_destination_concurrency_limit (default: $default_destination_concurrency_limit)</h2>
<p>The maximal number of parallel deliveries to the same destination via the smtp message delivery transport. This limit is enforced by the queue manager. The message delivery transport name is the first field in the entry in the master.cf file.</p> <h2>smtp_destination_recipient_limit (default: $default_destination_recipient_limit)</h2>
<p>The maximal number of recipients per message for the smtp message delivery transport. This limit is enforced by the queue manager. The message delivery transport name is the first field in the entry in the master.cf file.</p>
<p>Setting this parameter to a value of 1 changes the meaning of smtp_destination_concurrency_limit from concurrency per domain into concurrency per recipient.</p> <h2>smtp_discard_ehlo_keyword_address_maps (default: empty)</h2>
<p>Lookup tables, indexed by the remote SMTP server address, with case insensitive lists of EHLO keywords (pipelining, starttls, auth, etc.) that the Postfix SMTP client will ignore in the EHLO response from a remote SMTP server. See smtp_discard_ehlo_keywords for details. The table is not indexed by hostname for consistency with smtpd_discard_ehlo_keyword_address_maps.</p>
<p>Specify zero or more &quot;type:name&quot; lookup tables, separated by whitespace or comma. Tables will be searched in the specified order until a match is found.</p>
<p>This feature is available in Postfix 2.2 and later.</p> <h2>smtp_discard_ehlo_keywords (default: empty)</h2>
<p>A case insensitive list of EHLO keywords (pipelining, starttls, auth, etc.) that the Postfix SMTP client will ignore in the EHLO response from a remote SMTP server.</p>
<p>This feature is available in Postfix 2.2 and later.</p>
<p>Notes:</p>
<ul> <li>Specify the <b>silent-discard</b> pseudo keyword to prevent this action from being logged.</li> <li>Use the smtp_discard_ehlo_keyword_address_maps feature to discard EHLO keywords selectively.</li>
</ul> <h2>smtp_dns_reply_filter (default: empty)</h2>
<p>Optional filter for Postfix SMTP client DNS lookup results. Specify zero or more lookup tables. The lookup tables are searched in the given order for a match with the DNS lookup result, converted to the following form:</p>

<pre>    <i>name ttl class type preference value</i></pre>
<p>The <i>class</i> field is always &quot;IN&quot;, the <i>preference</i> field exists only for MX records, the names of hosts, domains, etc. end in &quot;.&quot;, and those names are in ASCII form (xn--mumble form in the case of UTF8 names).</p>
<p>When a match is found, the table lookup result specifies an action. By default, the table query and the action name are case-insensitive. Currently, only the <b>IGNORE</b> action is implemented.</p>
<p>Notes:</p>
<ul> <li>Postfix DNS reply filters have no effect on implicit DNS lookups through nsswitch.conf or equivalent mechanisms.</li> <li>The Postfix SMTP/LMTP client uses smtp_dns_reply_filter and lmtp_dns_reply_filter only to discover a remote SMTP or LMTP service (record types MX, A, AAAA, and TLSA). These lookups are also made to implement the features reject_unverified_sender and reject_unverified_recipient.</li> <li>The Postfix SMTP/LMTP client defers mail delivery when a filter removes all lookup results from a successful query.</li> <li>Postfix SMTP server uses smtpd_dns_reply_filter only to look up MX, A, AAAA, and TXT records to implement the features reject_unknown_helo_hostname, reject_unknown_sender_domain, reject_unknown_recipient_domain, reject_rbl_*, and reject_rhsbl_*.</li> <li>The Postfix SMTP server logs a warning or defers mail delivery when a filter removes all lookup results from a successful query.</li>
</ul>
<p>Example: ignore Google AAAA records in Postfix SMTP client DNS lookups, because Google sometimes hard-rejects mail from IPv6 clients with valid PTR etc. records.</p>

<pre>/etc/postfix/main.cf:
    smtp_dns_reply_filter = pcre:/etc/postfix/smtp_dns_reply_filter</pre>

<pre>/etc/postfix/smtp_dns_reply_filter:
    # /domain ttl IN AAAA address/ action, all case-insensitive.
    # Note: the domain name ends in &quot;.&quot;.
    /^\S+\.google\.com\.\s+\S+\s+\S+\s+AAAA\s+/ IGNORE</pre>
<p>This feature is available in Postfix 3.0 and later.</p> <h2>smtp_dns_resolver_options (default: empty)</h2>
<p>DNS Resolver options for the Postfix SMTP client. Specify zero or more of the following options, separated by comma or whitespace. Option names are case-sensitive. Some options refer to domain names that are specified in the file /etc/resolv.conf or equivalent.</p>
<dl> 
<dt><b>res_defnames</b></dt> 
<dd>Append the current domain name to single-component names (those that do not contain a &quot;.&quot; character). This can produce incorrect results, and is the hard-coded behavior prior to Postfix 2.8.</dd> 
<dt><b>res_dnsrch</b></dt> 
<dd>Search for host names in the current domain and in parent domains. This can produce incorrect results and is therefore not recommended.</dd>
</dl>
<p>This feature is available in Postfix 2.8 and later.</p> <h2>smtp_dns_support_level (default: empty)</h2>
<p>Level of DNS support in the Postfix SMTP client. With &quot;smtp_dns_support_level&quot; left at its empty default value, the legacy &quot;disable_dns_lookups&quot; parameter controls whether DNS is enabled in the Postfix SMTP client, otherwise the legacy parameter is ignored.</p>
<p>Specify one of the following:</p>
<dl> 
<dt><b>disabled</b></dt> 
<dd>Disable DNS lookups. No MX lookups are performed and hostname to address lookups are unconditionally &quot;native&quot;. This setting is not appropriate for hosts that deliver mail to the public Internet. Some obsolete how-to documents recommend disabling DNS lookups in some configurations with content_filters. This is no longer required and strongly discouraged.</dd> 
<dt><b>enabled</b></dt> 
<dd>Enable DNS lookups. Nexthop destination domains not enclosed in &quot;[]&quot; will be subject to MX lookups. If &quot;dns&quot; and &quot;native&quot; are included in the &quot;smtp_host_lookup&quot; parameter value, DNS will be queried first to resolve MX-host A records, followed by &quot;native&quot; lookups if no answer is found in DNS.</dd> 
<dt><b>dnssec</b></dt> 
<dd>Enable DNSSEC lookups. The &quot;dnssec&quot; setting differs from the &quot;enabled&quot; setting above in the following ways:</dd>
</dl>
<ul> <li>Any MX lookups will set RES_USE_DNSSEC and RES_USE_EDNS0 to request DNSSEC-validated responses. If the MX response is DNSSEC-validated the corresponding hostnames are considered validated.</li> <li>The address lookups of validated hostnames are also validated, (provided of course &quot;smtp_host_lookup&quot; includes &quot;dns&quot;, see below).</li> <li>Temporary failures in DNSSEC-enabled hostname-to-address resolution block any &quot;native&quot; lookups. Additional &quot;native&quot; lookups only happen when DNSSEC lookups hard-fail (NODATA or NXDOMAIN).</li>
</ul>
<p>The Postfix SMTP client considers non-MX &quot;[nexthop]&quot; and &quot;[nexthop]:port&quot; destinations equivalent to statically-validated MX records of the form &quot;nexthop. IN MX 0 nexthop.&quot; Therefore, with &quot;dnssec&quot; support turned on, validated hostname-to-address lookups apply to the nexthop domain of any &quot;[nexthop]&quot; or &quot;[nexthop]:port&quot; destination. This is also true for LMTP &quot;inet:host&quot; and &quot;inet:host:port&quot; destinations, as LMTP hostnames are never subject to MX lookups.</p>
<p>The &quot;dnssec&quot; setting is recommended only if you plan to use the dane or dane-only TLS security level, otherwise enabling DNSSEC support in Postfix offers no additional security. Postfix DNSSEC support relies on an upstream recursive nameserver that validates DNSSEC signatures. Such a DNS server will always filter out forged DNS responses, even when Postfix itself is not configured to use DNSSEC.</p>
<p>When using Postfix DANE support the &quot;smtp_host_lookup&quot; parameter should include &quot;dns&quot;, as DANE is not applicable to hosts resolved via &quot;native&quot; lookups.</p>
<p>As mentioned above, Postfix is not a validating stub resolver; it relies on the system's configured DNSSEC-validating recursive nameserver to perform all DNSSEC validation. Since this nameserver's DNSSEC-validated responses will be fully trusted, it is strongly recommended that the MTA host have a local DNSSEC-validating recursive caching nameserver listening on a loopback address, and be configured to use only this nameserver for all lookups. Otherwise, Postfix may remain subject to man-in-the-middle attacks that forge responses from the recursive nameserver</p>
<p>DNSSEC support requires a version of Postfix compiled against a reasonably-modern DNS <b><a href="/docs/linux/man/3-resolver/">resolver</a></b>(3) library that implements the RES_USE_DNSSEC and RES_USE_EDNS0 resolver options.</p>
<p>This feature is available in Postfix 2.11 and later.</p> <h2>smtp_enforce_tls (default: no)</h2>
<p>Enforcement mode: require that remote SMTP servers use TLS encryption, and never send mail in the clear. This also requires that the remote SMTP server hostname matches the information in the remote server certificate, and that the remote SMTP server certificate was issued by a CA that is trusted by the Postfix SMTP client. If the certificate doesn't verify or the hostname doesn't match, delivery is deferred and mail stays in the queue.</p>
<p>The server hostname is matched against all names provided as dNSNames in the SubjectAlternativeName. If no dNSNames are specified, the CommonName is checked. The behavior may be changed with the smtp_tls_enforce_peername option.</p>
<p>This option is useful only if you are definitely sure that you will only connect to servers that support RFC 2487 _and_ that provide valid server certificates. Typical use is for clients that send all their email to a dedicated mailhub.</p>
<p>This feature is available in Postfix 2.2 and later. With Postfix 2.3 and later use smtp_tls_security_level instead.</p> <h2>smtp_fallback_relay (default: $fallback_relay)</h2>
<p>Optional list of relay destinations that will be used when an SMTP destination is not found, or when delivery fails due to a non-permanent error. With Postfix 2.2 and earlier this parameter is called fallback_relay.</p>
<p>By default, smtp_fallback_relay is empty, mail is returned to the sender when a destination is not found, and delivery is deferred after it fails due to a non-permanent error.</p>
<p>With bulk email deliveries, it can be beneficial to run the fallback relay MTA on the same host, so that it can reuse the sender IP address. This speeds up deliveries that are delayed by IP-based reputation systems (greylist, etc.).</p>
<p>The fallback relays must be SMTP destinations. Specify a domain, host, host:port, [host]:port, [address] or [address]:port; the form [host] turns off MX lookups. If you specify multiple SMTP destinations, Postfix will try them in the specified order.</p>
<p>To prevent mailer loops between MX hosts and fall-back hosts, Postfix version 2.2 and later will not use the fallback relays for destinations that it is MX host for (assuming DNS lookup is turned on).</p> <h2>smtp_generic_maps (default: empty)</h2>
<p>Optional lookup tables that perform address rewriting in the Postfix SMTP client, typically to transform a locally valid address into a globally valid address when sending mail across the Internet. This is needed when the local machine does not have its own Internet domain name, but uses something like <i>localdomain.local</i> instead.</p>
<p>Specify zero or more &quot;type:name&quot; lookup tables, separated by whitespace or comma. Tables will be searched in the specified order until a match is found.</p>
<p>The table format and lookups are documented in <b><a href="/docs/linux/man/5-generic/">generic</a></b>(5); examples are shown in the ADDRESS_REWRITING_README and STANDARD_CONFIGURATION_README documents.</p>
<p>This feature is available in Postfix 2.2 and later.</p> <h2>smtp_header_checks (default: empty)</h2>
<p>Restricted <b><a href="/docs/linux/man/5-header_checks/">header_checks</a></b>(5) tables for the Postfix SMTP client. These tables are searched while mail is being delivered. Actions that change the delivery time or destination are not available.</p>
<p>This feature is available in Postfix 2.5 and later.</p> <h2>smtp_helo_name (default: $myhostname)</h2>
<p>The hostname to send in the SMTP HELO or EHLO command.</p>
<p>The default value is the machine hostname. Specify a hostname or [ip.add.re.ss].</p>
<p>This information can be specified in the main.cf file for all SMTP clients, or it can be specified in the master.cf file for a specific client, for example:</p>

<pre>/etc/postfix/master.cf:
    mysmtp ... smtp -o smtp_helo_name=foo.bar.com</pre><p>This feature is available in Postfix 2.0 and later.</p> <h2>smtp_helo_timeout (default: 300s)</h2>
<p>The Postfix SMTP client time limit for sending the HELO or EHLO command, and for receiving the initial remote SMTP server response.</p>
<p>Specify a non-zero time value (an integral value plus an optional one-letter suffix that specifies the time unit). Time units: s (seconds), m (minutes), h (hours), d (days), w (weeks). The default time unit is s (seconds).</p> <h2>smtp_host_lookup (default: dns)</h2>
<p>What mechanisms the Postfix SMTP client uses to look up a host's IP address. This parameter is ignored when DNS lookups are disabled (see: disable_dns_lookups and smtp_dns_support_level). The &quot;dns&quot; mechanism is always tried before &quot;native&quot; if both are listed.</p>
<p>Specify one of the following:</p>
<dl> 
<dt><b>dns</b></dt> 
<dd>Hosts can be found in the DNS (preferred).</dd> 
<dt><b>native</b></dt> 
<dd>Use the native naming service only (nsswitch.conf, or equivalent mechanism).</dd> 
<dt><b>dns, native</b></dt> 
<dd>Use the native service for hosts not found in the DNS.</dd>
</dl>
<p>This feature is available in Postfix 2.1 and later.</p> <h2>smtp_line_length_limit (default: 998)</h2>
<p>The maximal length of message header and body lines that Postfix will send via SMTP. This limit does not include the &lt;CR&gt;&lt;LF&gt; at the end of each line. Longer lines are broken by inserting &quot;&lt;CR&gt;&lt;LF&gt;&lt;SPACE&gt;&quot;, to minimize the damage to MIME formatted mail. Specify zero to disable this limit.</p>
<p>The Postfix limit of 998 characters not including &lt;CR&gt;&lt;LF&gt; is consistent with the SMTP limit of 1000 characters including &lt;CR&gt;&lt;LF&gt;. The Postfix limit was 990 with Postfix 2.8 and earlier.</p> <h2>smtp_log_tls_feature_status (default: yes)</h2>
<p>Enable logging of TLS feature information in delivery status logging. This summarizes how features such as TLS and REQUIRETLS were used. A list of examples is at the end of this text.</p>
<ul> <li>The logging is inserted between the &quot;delays=a/b/c/d&quot; and the &quot;dsn=x.y.z, status=...&quot; information.</li> <li>The general format is &quot;tls=feature/feature/...&quot;. See below for examples.</li> <li>The first feature name is the TLS security level: 'none', 'may', 'encrypt', etc. Other features are shown only if activated. The REQUIRETLS extension's feature name is 'requiretls'.</li> <li>When a ':<i>downgrade-level</i>' is appended to a feature name, the feature was downgraded to the indicated level. A downgrade-level <i>none</i> indicates that the feature was unavailable. The result of a downgrade may violate a strict policy, but may still be compliant with a permissive policy.</li> <li>When &quot;!&quot; is prepended to a feature, the policy for that feature was violated and the connection was not used.</li> <li>When &quot;?&quot; is appended to a feature, the policy for that feature was undecided. This is typically the result of a lost connection or an incorrect configuration.</li>
</ul>
<p>Examples for TLS security levels:</p>
<dl> 
<dt>tls=none</dt> 
<dd>A connection with TLS disabled.</dd> 
<dt>tls=may</dt> 
<dd>Opportunistic TLS. The connection was used after a successful TLS handshake.</dd> 
<dt>tls=may?</dt> 
<dd>Opportunistic TLS. The status was undecided because no connection was made, or no server could be reached.</dd> 
<dt>tls=may:none</dt> 
<dd>Opportunistic TLS. The client was willing to use TLS, but the remote server did not support STARTTLS, and the connection was used in plaintext as permitted by the opportunistic TLS policy.</dd> 
<dt>tls=dane</dt> 
<dd>DANE policy compliant, no downgrade.</dd> 
<dt>tls=dane:halfdane</dt> 
<dd>Opportunistic DANE. The connection security was downgraded to 'halfdane' to indicate that mail server records were not DNSSEC-signed.</dd> 
<dt>tls=dane:encrypt</dt> 
<dd>Opportunistic DANE. The connection security was downgraded to 'encrypt' because none of the TLSA records were usable.</dd> 
<dt>tls=dane?</dt> 
<dd>DANE policy status was undecided, because the connection failed before or in the TLS handshake.</dd>
</dl>
<p>Examples for REQUIRETLS policies (set with smtp_requiretls_policy), where &quot;<i>xxx</i>&quot; is a TLS security level:</p>
<dl> 
<dt>tls=xxx/requiretls</dt> 
<dd>'Enforce' policy compliant. After a successful TLS handshake that required a certificate match, the remote server announced REQUIRETLS support, and the client sent REQUIRETLS.</dd> 
<dt>tls=xxx/!requiretls:nocertmatch</dt> 
<dd>'Enforce' policy violation. The connection was not used because the remote server certificate did not match as required by the TLS security policy, or no connection was made because the TLS security policy disabled server certificate matching.</dd> 
<dt>tls=xxx/requiretls:nocertmatch</dt> 
<dd>'Opportunistic+starttls' or 'opportunistic' policy compliant. After a successful TLS handshake that did not require a server certificate match, the remote server announced REQUIRETLS support, and the client sent REQUIRETLS.</dd> 
<dt>tls=xxx/!requiretls:nostarttls</dt> 
<dd>'Enforce' or 'opportunistic+starttls' policy violation. The connection was not used because the remote server did not support STARTTLS.</dd> 
<dt>tls=xxx/!requiretls:noencryption</dt> 
<dd>'Enforce' or 'opportunistic+starttls' policy violation. No connection was made because the TLS security policy disabled encryption.</dd> 
<dt>tls=xxx/!requiretls:none</dt> 
<dd>'Enforce' policy violation. After a successful TLS handshake, the connection was not used because the remote server did not support REQUIRETLS.</dd> 
<dt>tls=xxx/requiretls:none</dt> 
<dd>'Opportunistic+starttls' policy compliant. After a successful TLS handshake, the remote server did not announce REQUIRETLS support, and the connection was used without sending REQUIRETLS.</dd> 
<dt>tls=xxx/requiretls:none</dt> 
<dd>'Opportunistic' policy compliant. The remote server did not announce support for STARTTLS or REQUIRETLS, and the connection was used without sending REQUIRETLS.</dd> 
<dt>tls=xxx/requiretls?</dt> 
<dd>Policy status was undecided, because the connection failed before or in the TLS handshake, or no connection was made due to a policy configuration error.</dd>
</dl>
<p>This feature is available in Postfix 3.11 and later.</p> <h2>smtp_mail_timeout (default: 300s)</h2>
<p>The Postfix SMTP client time limit for sending the MAIL FROM command, and for receiving the remote SMTP server response.</p>
<p>Specify a non-zero time value (an integral value plus an optional one-letter suffix that specifies the time unit). Time units: s (seconds), m (minutes), h (hours), d (days), w (weeks). The default time unit is s (seconds).</p> <h2>smtp_mime_header_checks (default: empty)</h2>
<p>Restricted <b>mime_header_checks</b>(5) tables for the Postfix SMTP client. These tables are searched while mail is being delivered. Actions that change the delivery time or destination are not available.</p>
<p>This feature is available in Postfix 2.5 and later.</p> <h2>smtp_min_data_rate (default: 500)</h2>
<p>The minimum plaintext data transfer rate in bytes/second for DATA requests, when deadlines are enabled with smtp_per_request_deadline. After a write operation transfers N plaintext message bytes (possibly after TLS encryption), and after the DATA request deadline is decremented by the elapsed time of that write operation, the DATA request deadline is incremented by N/smtp_min_data_rate seconds. However, the deadline will never be incremented beyond the time limit specified with smtp_data_xfer_timeout.</p>
<p>This feature is available in Postfix 3.7 and later.</p> <h2>smtp_mx_address_limit (default: 5)</h2>
<p>The maximal number of MX (mail exchanger) IP addresses that can result from Postfix SMTP client mail exchanger lookups, or zero (no limit). Prior to Postfix version 2.3, this limit was disabled by default.</p>
<p>This feature is available in Postfix 2.1 and later.</p> <h2>smtp_mx_session_limit (default: 2)</h2>
<p>The maximal number of SMTP sessions per delivery request before the Postfix SMTP client gives up or delivers to a fall-back relay host, or zero (no limit). This restriction ignores sessions that fail to complete the SMTP initial handshake (Postfix version 2.2 and earlier) or that fail to complete the EHLO and TLS handshake (Postfix version 2.3 and later).</p>
<p>This feature is available in Postfix 2.1 and later.</p> <h2>smtp_nested_header_checks (default: empty)</h2>
<p>Restricted <b>nested_header_checks</b>(5) tables for the Postfix SMTP client. These tables are searched while mail is being delivered. Actions that change the delivery time or destination are not available.</p>
<p>This feature is available in Postfix 2.5 and later.</p> <h2>smtp_never_send_ehlo (default: no)</h2>
<p>Never send EHLO at the start of an SMTP session. See also the smtp_always_send_ehlo parameter.</p> <h2>smtp_per_record_deadline (default: no)</h2>
<p>Change the behavior of the smtp_*_timeout time limits, from a time limit per read or write system call, to a time limit to send or receive a complete record (an SMTP command line, SMTP response line, SMTP message content line, or TLS protocol message). This limits the impact from hostile peers that trickle data one byte at a time.</p>
<p>Note: when per-record deadlines are enabled, a short timeout may cause problems with TLS over very slow network connections. The reasons are that a TLS protocol message can be up to 16 kbytes long (with TLSv1), and that an entire TLS protocol message must be sent or received within the per-record deadline.</p>
<p>This feature is available in Postfix 2.9-3.6. With older Postfix releases, the behavior is as if this parameter is set to &quot;no&quot;. Postfix 3.7 and later use smtp_per_request_deadline.</p> <h2>smtp_per_request_deadline (default: no)</h2>
<p>Change the behavior of the smtp_*_timeout time limits, from a time limit per plaintext or TLS read or write call, to a combined time limit for sending a complete SMTP request and for receiving a complete SMTP response. The deadline limits only the time spent waiting for plaintext or TLS read or write calls, not time spent elsewhere. The per-request deadline limits the impact from hostile peers that trickle data one byte at a time.</p>
<p>See smtp_min_data_rate for how the per-request deadline is managed during the DATA phase.</p>
<p>Note: when per-request deadlines are enabled, a short time limit may cause problems with TLS over very slow network connections. The reason is that a TLS protocol message can be up to 16 kbytes long (with TLSv1), and that an entire TLS protocol message must be transferred within the per-request deadline.</p>
<p>This feature is available in Postfix 3.7 and later. A weaker feature, called smtp_per_record_deadline, is available with Postfix 2.9-3.6.</p>
<p>This feature is available in Postfix 3.7 and later.</p> <h2>smtp_pix_workaround_delay_time (default: 10s)</h2>
<p>How long the Postfix SMTP client pauses before sending &quot;.&lt;CR&gt;&lt;LF&gt;&quot; in order to work around the PIX firewall &quot;&lt;CR&gt;&lt;LF&gt;.&lt;CR&gt;&lt;LF&gt;&quot; bug.</p>
<p>Choosing too short a time makes this workaround ineffective when sending large messages over slow network connections.</p>
<p>Specify a non-zero time value (an integral value plus an optional one-letter suffix that specifies the time unit). Time units: s (seconds), m (minutes), h (hours), d (days), w (weeks). The default time unit is s (seconds).</p> <h2>smtp_pix_workaround_maps (default: empty)</h2>
<p>Lookup tables, indexed by the remote SMTP server address, with per-destination workarounds for CISCO PIX firewall bugs. The table is not indexed by hostname for consistency with smtp_discard_ehlo_keyword_address_maps.</p>
<p>Specify zero or more &quot;type:name&quot; lookup tables, separated by whitespace or comma. Tables will be searched in the specified order until a match is found.</p>
<p>This feature is available in Postfix 2.4 and later.</p> <h2>smtp_pix_workaround_threshold_time (default: 500s)</h2>
<p>How long a message must be queued before the Postfix SMTP client turns on the PIX firewall &quot;&lt;CR&gt;&lt;LF&gt;.&lt;CR&gt;&lt;LF&gt;&quot; bug workaround for delivery through firewalls with &quot;smtp fixup&quot; mode turned on.</p>
<p>Specify a non-negative time value (an integral value plus an optional one-letter suffix that specifies the time unit). Time units: s (seconds), m (minutes), h (hours), d (days), w (weeks). The default time unit is s (seconds).</p>
<p>By default, the workaround is turned off for mail that is queued for less than 500 seconds. In other words, the workaround is normally turned off for the first delivery attempt.</p>
<p>Specify 0 to enable the PIX firewall &quot;&lt;CR&gt;&lt;LF&gt;.&lt;CR&gt;&lt;LF&gt;&quot; bug workaround upon the first delivery attempt.</p> <h2>smtp_pix_workarounds (default: disable_esmtp, delay_dotcrlf)</h2>
<p>A list that specifies zero or more workarounds for CISCO PIX firewall bugs. These workarounds are implemented by the Postfix SMTP client. Workaround names are separated by comma or space, and are case insensitive. This parameter setting can be overruled with per-destination smtp_pix_workaround_maps settings.</p>
<dl> 
<dt><b>delay_dotcrlf</b></dt> 
<dd>Insert a delay before sending &quot;.&lt;CR&gt;&lt;LF&gt;&quot; after the end of the message content. The delay is subject to the smtp_pix_workaround_delay_time and smtp_pix_workaround_threshold_time parameter settings.</dd> 
<dt><b>disable_esmtp</b></dt> 
<dd>Disable all extended SMTP commands: send HELO instead of EHLO.</dd>
</dl>
<p>This feature is available in Postfix 2.4 and later. The default settings are backwards compatible with earlier Postfix versions.</p> <h2>smtp_quit_timeout (default: 300s)</h2>
<p>The Postfix SMTP client time limit for sending the QUIT command, and for receiving the remote SMTP server response.</p>
<p>Specify a non-zero time value (an integral value plus an optional one-letter suffix that specifies the time unit). Time units: s (seconds), m (minutes), h (hours), d (days), w (weeks). The default time unit is s (seconds).</p> <h2>smtp_quote_rfc821_envelope (default: yes)</h2>
<p>Quote addresses in Postfix SMTP client MAIL FROM and RCPT TO commands as required by RFC 5321. This includes putting quotes around an address localpart that ends in &quot;.&quot;.</p>
<p>The default is to comply with RFC 5321. If you have to send mail to a broken SMTP server, configure a special SMTP client in master.cf:</p>

<pre>/etc/postfix/master.cf:
    broken-smtp . . . smtp -o smtp_quote_rfc821_envelope=no</pre><p>and route mail for the destination in question to the &quot;broken-smtp&quot; message delivery with a <b><a href="/docs/linux/man/5-transport/">transport</a></b>(5) table.</p>
<p>This feature is available in Postfix 2.1 and later.</p> <h2>smtp_randomize_addresses (default: yes)</h2>
<p>Randomize the order of equal-preference MX host addresses. This is a performance feature of the Postfix SMTP client.</p> <h2>smtp_rcpt_timeout (default: 300s)</h2>
<p>The Postfix SMTP client time limit for sending the SMTP RCPT TO command, and for receiving the remote SMTP server response.</p>
<p>Specify a non-zero time value (an integral value plus an optional one-letter suffix that specifies the time unit). Time units: s (seconds), m (minutes), h (hours), d (days), w (weeks). The default time unit is s (seconds).</p> <h2>smtp_reply_filter (default: empty)</h2>
<p>A mechanism to transform replies from remote SMTP servers one line at a time. This is a last-resort tool to work around server replies that break interoperability with the Postfix SMTP client. Other uses involve fault injection to test Postfix's handling of invalid responses.</p>
<p>Notes:</p>
<ul> <li>In the case of a multi-line reply, the Postfix SMTP client uses the final reply line's numerical SMTP reply code and enhanced status code.</li> <li>The numerical SMTP reply code (XYZ) takes precedence over the enhanced status code (X.Y.Z). When the enhanced status code initial digit differs from the SMTP reply code initial digit, or when no enhanced status code is present, the Postfix SMTP client uses a generic enhanced status code (X.0.0) instead.</li>
</ul>
<p>Specify the name of a &quot;type:table&quot; lookup table. The search string is a single SMTP reply line as received from the remote SMTP server, except that the trailing &lt;CR&gt;&lt;LF&gt; are removed. When the lookup succeeds, the result replaces the single SMTP reply line.</p>
<p>Examples:</p>

<pre>/etc/postfix/main.cf:
    smtp_reply_filter = pcre:/etc/postfix/reply_filter</pre>

<pre>/etc/postfix/reply_filter:
    # Some Microsoft servers violate RFC 2554 section 4, causing Postfix
    # to complain with &quot;non-empty initial GSSAPI challenge from server&quot;
    /^334\s+GSSAPI\s+supported/ 334</pre>

<pre>    # Transform garbage into &quot;250-filler...&quot; so that it looks like
    # one line from a multi-line reply. It does not matter what we
    # substitute here as long it has the right syntax.  The Postfix
    # SMTP client will use the final line's numerical SMTP reply
    # code and enhanced status code.
    !/^([2-5][0-9][0-9]($|[- ]))/ 250-filler for garbage</pre>
<p>This feature is available in Postfix 2.7.</p> <h2>smtp_requiretls_policy (default: see 'postconf -d smtp_requiretls_policy' output)</h2>
<p>How the Postfix SMTP and LMTP client will enforce REQUIRETLS for messages received with the REQUIRETLS option. Policy examples for SMTP and LMTP are at the end.</p>
<ul> <li>Specify a list of items, separated with whitespace or comma; continue a long line by starting the next line with whitespace.</li> <li>Each item must be an action (see below), or a type:table lookup table that must return an action (it must not return a type:table).</li> <li>In the text that follows, the TLS next-hop destination for TCP connections is the recipient domain by default, but this can be overruled with destinations specified with transport_maps, relayhost, content_filter, or other routing features. The next-hop destination for LMTP over UNIX-domain connections is always the value of myhostname.</li> <li>A type:table lookup table is searched with the TLS next-hop destination (without any [ ], <i>:service</i>, or <i>:port</i>). A non-ASCII next-hop destination is converted into ASCII form (Punycode) before making a policy query; lookup tables must answer ASCII-form queries.</li> <li>A fixed-string table (such as lmdb:, cdb:, or hash:) is also searched with the next-hop &quot;.parent&quot; domains (in a table key, prepend a '.' to a parent domain name). These &quot;.parent&quot; domain queries are not made with pattern-based lookup tables such as regexp: or pcre: or with socketmap: or tcp: tables.</li>
</ul>
<p>Supported actions, assuming that TLS feature status logging is enabled with &quot;smtp_log_tls_feature_status = yes&quot; (the default):</p>
<dl> 
<dt><b> enforce </b></dt> 
<dd>Skip servers that do not support STARTTLS, skip connections without a server certificate match, and skip servers that don't support REQUIRETLS after STARTTLS. <p>If a suitable server is found, request REQUIRETLS, deliver the message, and log &quot;tls=<i>level</i>/requiretls&quot; in delivery status logging, where <i>level</i> shows the current SMTP client TLS security level.</p> <p>If no suitable server is found, return the message as undeliverable and log a policy violation &quot;tls=<i>level</i>/!requiretls:nocertmatch&quot;, &quot;tls=<i>level</i>/!requiretls:noencryption&quot;, or &quot;tls=<i>level</i>/!requiretls:nostarttls&quot;, as described under smtp_log_tls_feature_status.</p> <p>NOTE: this is also used implicitly when no REQUIRETLS policy match is found.</p> </dd> 
<dt><b> opportunistic+starttls </b></dt> 
<dd>Skip servers that don't announce STARTTLS support, but do not require a server certificate match or remote REQUIRETLS support. <p>If a suitable server is found, send REQUIRETLS if that server supports REQUIRETLS and log &quot;tls=<i>level</i>/requiretls&quot; or &quot;tls=<i>level</i>/requiretls:nomatch&quot; in delivery status logging, or simply deliver the message as if the sender did not request REQUIRETLS and log &quot;tls=<i>level</i>/requiretls:none, where <i>level</i> shows the current SMTP client TLS security level.</p> <p>If no suitable server is found, return the message as undeliverable and log a policy violation &quot;tls=<i>level</i>/!requiretls:noencryption&quot; or &quot;tls=<i>level</i>/!requiretls:nostarttls&quot; as described under smtp_log_tls_feature_status.</p> <p>This relaxed policy can be appropriate for an outbound perimeter MTA, when forwarding messages from internal systems to the Internet, at a time that many domains support TLS but have no DANE or MTA-STS policies.</p> </dd> 
<dt><b> opportunistic </b></dt> 
<dd>Do not require STARTTLS, a server certificate match, or remote REQUIRETLS support. <p>Request REQUIRETLS if the server supports both STARTTLS and REQUIRETLS and log &quot;tls=<i>level</i>/requiretls&quot; or &quot;tls=<i>level</i>/requiretls:nomatch&quot; in delivery status logging, otherwise simply deliver the message as if the sender did not request REQUIRETLS and log &quot;tls=<i>level</i>/requiretls:none, where <i>level</i> shows the current SMTP client TLS security level.</p> <p>This REQUIRETLS policy is non-intrusive, because there can be no REQUIRETLS policy violation.</p> <p>This weak policy can be appropriate for an inbound perimeter MTA, when forwarding messages from the Internet to internal servers or content filters that may not support STARTTLS or REQUIRETLS, using internal connections instead of the public Internet. This setting may also be useful for an outbound MTA to discover what destinations support some form of REQUIRETLS without risking mail delivery problems.</p> </dd> 
<dt><b> disable </b></dt> 
<dd>Disable REQUIRETLS support. Deliver all messages as if the sender did not request REQUIRETLS. This may be used as a last-resort workaround when a server announces REQUIRETLS support, but the support is inoperable.</dd>
</dl>
<p>Notes:</p>
<ul> <li>To match any name below the domain &quot;example.com&quot; specify a table entry with the storage key &quot;.example.com&quot; in type:table lookup tables that need an exact match. This is appropriate, for example, with lmdb:, cdb: or hash:.</li> <li>Do not specify a match pattern for &quot;.domain&quot; with regexp:, pcre:, socketmap:, or tcp:, as smtp_requiretls_policy will not query those tables with that form.</li>
</ul>
<p>SMTP client examples. See REQUIRETLS_README for discussion.</p>
<ul> <li>The simplest policy: when a sender requests REQUIRETLS, request REQUIRETLS when an external or internal server supports both STARTTLS and REQUIRETLS (lines 4, 5), and enforce a TLS certificate match only if the destination publishes a DANE or STS policy (line 3). When the sender requests REQUIRETLS, and an external or internal server does not support both STARTTLS and REQUIRETLS, simply deliver the message as if the sender did not request REQUIRETLS (lines 4, 5).  <pre>1 /etc/postfix/main.cf:
2     smtp_tls_security_level = may
3     smtp_tls_policy_maps = ...dane/sts plugin...
4     smtp_requiretls_policy = opportunistic
5     lmtp_requiretls_policy = opportunistic</pre> </li> <li>The default SMTP client REQUIRETLS policy (lines 4-12): when a sender requests REQUIRETLS, require that an external server supports STARTTLS and REQUIRETLS, and require that its server certificate matches a DANE or STS policy (lines 3, 12); make REQUIRETLS support optional for delivery to internal destinations or content filters specified as a symbolic name (lines 5-8) or as a numeric address (lines 9-11). An internationalized domain name must be specified in ASCII form (lines 6-7); the default policy below uses ${domain_to_ascii{$mydomain}} which returns $mydomain when the domain name contains only ASCII characters, and which returns Punycode (xn--mumble) when $mydomain contains non-ASCII. Note: if you specify a domain list outside main.cf, then the automatic $<i>name</i> expansions and Punycode conversions will not happen, and you will need to enter explicit ASCII domain names.  <pre> 1 /etc/postfix/main.cf:
 2     smtp_tls_security_level = may
 3     smtp_tls_policy_maps = ...dane/sts plugin...
 4     smtp_requiretls_policy =
 5         inline:{
 6             { ${domain_to_ascii{$mydomain}} = opportunistic }
 7             { .${domain_to_ascii{$mydomain}} = opportunistic }
 8             { localhost = opportunistic } }
 9         cidr:{
10             { 0.0.0.0/0 opportunistic },
11             { ::/0 opportunistic } },
12         enforce</pre> </li> <li>An SMTP client REQUIRETLS policy that is relaxed for external destinations (line 12): when a sender requests REQUIRETLS, require that an external server supports STARTTLS but enforce a TLS certificate match only if the receiver publishes a DANE or STS policy (line 3), and do not require that an external server supports REQUIRETLS. Copy the above policy for internal destinations or content filters (lines 5-11). Again, an internationalized domain name must be specified in ASCII form (lines 6-7); the policy uses ${domain_to_ascii{$mydomain}} which returns $mydomain when the domain name contains only ASCII characters, and which returns Punycode (xn--mumble) when $mydomain contains non-ASCII. Note: if you specify a domain list outside main.cf, then the automatic $<i>name</i> expansions and Punycode conversions will not happen, and you will need to enter explicit ASCII domain names.  <pre> 1 /etc/postfix/main.cf:
 2     smtp_tls_security_level = may
 3     smtp_tls_policy_maps = ...dane/sts plugin...
 4     smtp_requiretls_policy =
 5         inline:{
 6             { ${domain_to_ascii{$mydomain}} = opportunistic }
 7             { .${domain_to_ascii{$mydomain}} = opportunistic }
 8             { localhost = opportunistic } }
 9         cidr:{
10             { 0.0.0.0/0 opportunistic },
11             { ::/0 opportunistic } },
12         opportunistic+starttls</pre> </li> <li>As above, with external destinations listed in a separate file for easier maintenance.  <pre>/etc/postfix/main.cf:
    smtp_tls_security_level = may
    smtp_tls_policy_maps = ...dane/sts plugin...
    smtp_requiretls_policy =
        inline:{
            { ${domain_to_ascii{$mydomain}} = opportunistic }
            { .${domain_to_ascii{$mydomain}} = opportunistic }
            { localhost = opportunistic } }
        cidr:{
            { 0.0.0.0/0 opportunistic },
            { ::/0 opportunistic } },
        lmdb:/etc/postfix/requiretls-per-site
        opportunistic+starttls

/etc/postfix/requiretls-per-site:
    one.example         enforce
    two.example         enforce
    three.example       opportunistic
    ...</pre> Instead of lmdb:, some systems use cdb:, hash:, or dbm:.</li>
</ul>
<p>Execute the command &quot;postmap /etc/postfix/requiretls-per-site&quot; after you change the requiretls-per-site file, to (re)build a default-type indexed file. Execute &quot;postmap <i>type</i>:/etc/postfix/requiretls-per-site&quot; to specify an explicit type.</p>
<p>The default indexed file type is configured with the default_database_type parameter. To list available explicit types, execute the command &quot;postconf -m&quot;.</p>
<p>Configuration changes will become visible after a minute or so. Use &quot;postfix reload&quot; to eliminate the delay. <br/>
</p>
<p>LMTP client examples. See REQUIRETLS_README for discussion.</p>
<dl> 
<dt>•</dt> 
<dd>The default LMTP client REQUIRETLS policy: when a sender requests REQUIRETLS, request REQUIRETLS if the server supports REQUIRETLS, otherwise deliver the message as if the sender did not request REQUIRETLS. Note: with deliveries over a UNIX-domain socket, the next-hop destination for lmtp_requiretls_policy lookups will be the myhostname parameter value.  <pre>/etc/postfix/main.cf:
    lmtp_requiretls_policy = opportunistic</pre> </dd>
</dl>
<p>This feature is available in Postfix &gt;= 3.11.</p> <h2>smtp_rset_timeout (default: 20s)</h2>
<p>The Postfix SMTP client time limit for sending the RSET command, and for receiving the remote SMTP server response. The SMTP client sends RSET in order to finish a recipient address probe, or to verify that a cached session is still usable.</p>
<p>Specify a non-zero time value (an integral value plus an optional one-letter suffix that specifies the time unit). Time units: s (seconds), m (minutes), h (hours), d (days), w (weeks). The default time unit is s (seconds).</p>
<p>This feature is available in Postfix 2.1 and later.</p> <h2>smtp_sasl_auth_cache_name (default: empty)</h2>
<p>An optional table to prevent repeated SASL authentication failures with the same remote SMTP server hostname, username and password. Each table (key, value) pair contains a server name, a username and password, and the full server response. This information is stored when a remote SMTP server rejects an authentication attempt with a 535 reply code. As long as the smtp_sasl_password_maps information does not change, and as long as the smtp_sasl_auth_cache_name information does not expire (see smtp_sasl_auth_cache_time) the Postfix SMTP client avoids SASL authentication attempts with the same server, username and password, and instead bounces or defers mail as controlled with the smtp_sasl_auth_soft_bounce configuration parameter.</p>
<p>Use a per-destination delivery concurrency of 1 (for example, &quot;smtp_destination_concurrency_limit = 1&quot;, &quot;relay_destination_concurrency_limit = 1&quot;, etc.), otherwise multiple delivery agents may experience a login failure at the same time.</p>
<p>The table must be accessed via the proxywrite service, i.e. the map name must start with &quot;proxy:&quot;. The table should be stored under the directory specified with the data_directory parameter.</p>
<p>This feature uses cryptographic hashing to protect plain-text passwords, and requires that Postfix is compiled with TLS support.</p>
<p>Examples:</p>

<pre>smtp_sasl_auth_cache_name = proxy:lmdb:/var/lib/postfix/sasl_auth_cache
smtp_sasl_auth_cache_name = proxy:btree:/var/lib/postfix/sasl_auth_cache</pre>
<p>This feature is available in Postfix 2.5 and later.</p> <h2>smtp_sasl_auth_cache_time (default: 90d)</h2>
<p>The maximal age of an smtp_sasl_auth_cache_name entry before it is removed.</p>
<p>Specify a non-negative time value (an integral value plus an optional one-letter suffix that specifies the time unit). Time units: s (seconds), m (minutes), h (hours), d (days), w (weeks). The default time unit is d (days).</p>
<p>This feature is available in Postfix 2.5 and later.</p> <h2>smtp_sasl_auth_enable (default: no)</h2>
<p>Enable SASL authentication in the Postfix SMTP client. By default, the Postfix SMTP client uses no authentication.</p>
<p>Example:</p>

<pre>smtp_sasl_auth_enable = yes</pre> <h2>smtp_sasl_auth_soft_bounce (default: yes)</h2>
<p>When a remote SMTP server rejects a SASL authentication request with a 535 reply code, defer mail delivery instead of returning mail as undeliverable. The latter behavior was hard-coded prior to Postfix version 2.5.</p>
<p>Note: the setting &quot;yes&quot; overrides the global soft_bounce parameter, but the setting &quot;no&quot; does not.</p>
<p>Example:</p>

<pre># Default as of Postfix 2.5
smtp_sasl_auth_soft_bounce = yes
# The old hard-coded default
smtp_sasl_auth_soft_bounce = no</pre>
<p>This feature is available in Postfix 2.5 and later.</p> <h2>smtp_sasl_mechanism_filter (default: empty)</h2>
<p>If non-empty, a Postfix SMTP client filter for the remote SMTP server's list of offered SASL mechanisms. Different client and server implementations may support different mechanism lists; by default, the Postfix SMTP client will use the intersection of the two. smtp_sasl_mechanism_filter specifies an optional third mechanism list to intersect with.</p>
<p>Specify mechanism names, &quot;/file/name&quot; patterns or &quot;type:table&quot; lookup tables. The right-hand side result from &quot;type:table&quot; lookups is ignored. Specify &quot;!pattern&quot; to exclude a mechanism name from the list. The form &quot;!/file/name&quot; is supported only in Postfix version 2.4 and later.</p>
<p>This feature is available in Postfix 2.2 and later.</p>
<p>Examples:</p>

<pre>smtp_sasl_mechanism_filter = plain, login
smtp_sasl_mechanism_filter = /etc/postfix/smtp_mechs
smtp_sasl_mechanism_filter = !gssapi, !login, static:rest</pre> <h2>smtp_sasl_password_maps (default: empty)</h2>
<p>Optional Postfix SMTP client lookup tables with one username:password entry per sender, remote hostname or next-hop domain. Per-sender lookup is done only when sender-dependent authentication is enabled. If no username:password entry is found, then the Postfix SMTP client will not attempt to authenticate to the remote host.</p>
<p>Use smtp_sasl_password_result_delimiter to specify an alternative separator between username and password.</p>
<p>The Postfix SMTP client opens the lookup table before going to chroot jail, so you can leave the password file in /etc/postfix.</p>
<p>Specify zero or more &quot;type:name&quot; lookup tables, separated by whitespace or comma. Tables will be searched in the specified order until a match is found.</p> <h2>smtp_sasl_password_result_delimiter (default: :)</h2>
<p>The delimiter between username and password in sasl_passwd_maps lookup results. Specify one non-whitespace character that does not appear in the username.</p>
<p>This feature is available in Postfix &gt;= 3.9.</p> <h2>smtp_sasl_path (default: empty)</h2>
<p>Implementation-specific information that the Postfix SMTP client passes through to the SASL plug-in implementation that is selected with <b>smtp_sasl_type</b>. Typically this specifies the name of a configuration file or rendezvous point.</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>smtp_sasl_security_options (default: noplaintext, noanonymous)</h2>
<p>Postfix SMTP client SASL security options; as of Postfix 2.3 the list of available features depends on the SASL client implementation that is selected with <b>smtp_sasl_type</b>.</p>
<p>The following security features are defined for the <b>cyrus</b> client SASL implementation:</p>
<p>Specify zero or more of the following:</p>
<dl> 
<dt><b>noplaintext</b></dt> 
<dd>Disallow methods that use plaintext passwords.</dd> 
<dt><b>noactive</b></dt> 
<dd>Disallow methods subject to active (non-dictionary) attack.</dd> 
<dt><b>nodictionary</b></dt> 
<dd>Disallow methods subject to passive (dictionary) attack.</dd> 
<dt><b>noanonymous</b></dt> 
<dd>Disallow methods that allow anonymous authentication.</dd> 
<dt><b>mutual_auth</b></dt> 
<dd>Only allow methods that provide mutual authentication (not available with SASL version 1).</dd>
</dl>
<p>Example:</p>

<pre>smtp_sasl_security_options = noplaintext</pre> <h2>smtp_sasl_tls_security_options (default: $smtp_sasl_security_options)</h2>
<p>The SASL authentication security options that the Postfix SMTP client uses for TLS encrypted SMTP sessions.</p>
<p>This feature is available in Postfix 2.2 and later.</p> <h2>smtp_sasl_tls_verified_security_options (default: $smtp_sasl_tls_security_options)</h2>
<p>The SASL authentication security options that the Postfix SMTP client uses for TLS encrypted SMTP sessions with a verified server certificate.</p>
<p>When mail is sent to the public MX host for the recipient's domain, server certificates are by default optional, and delivery proceeds even if certificate verification fails. For delivery via a submission service that requires SASL authentication, it may be appropriate to send plaintext passwords only when the connection to the server is strongly encrypted <b>and</b> the server identity is verified.</p>
<p>The smtp_sasl_tls_verified_security_options parameter makes it possible to only enable plaintext mechanisms when a secure connection to the server is available. Submission servers subject to this policy must either have verifiable certificates or offer suitable non-plaintext SASL mechanisms.</p>
<p>This feature is available in Postfix 2.6 and later.</p> <h2>smtp_sasl_type (default: cyrus)</h2>
<p>The SASL plug-in type that the Postfix SMTP client should use for authentication. The available types are listed with the &quot;<b>postconf -A</b>&quot; command.</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>smtp_send_dummy_mail_auth (default: no)</h2>
<p>Whether or not to append the &quot;AUTH=&lt;&gt;&quot; option to the MAIL FROM command in SASL-authenticated SMTP sessions. The default is not to send this, to avoid problems with broken remote SMTP servers. Before Postfix 2.9 the behavior is as if &quot;smtp_send_dummy_mail_auth = yes&quot;.</p>
<p>This feature is available in Postfix 2.9 and later.</p> <h2>smtp_send_xforward_command (default: no)</h2>
<p>Send the non-standard XFORWARD command when the Postfix SMTP server EHLO response announces XFORWARD support.</p>
<p>This allows a Postfix SMTP delivery agent, used for injecting mail into a content filter, to forward the name, address, protocol and HELO name of the original client to the content filter and downstream queuing SMTP server. This can produce more useful logging than localhost[127.0.0.1] etc.</p>
<p>This feature is available in Postfix 2.1 and later.</p> <h2>smtp_sender_dependent_authentication (default: no)</h2>
<p>Enable sender-dependent authentication in the Postfix SMTP client; this is available only with SASL authentication, and disables SMTP connection caching to ensure that mail from different senders will use the appropriate credentials.</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>smtp_skip_4xx_greeting (default: yes)</h2>
<p>Skip SMTP servers that greet with a 4XX status code (go away, try again later).</p>
<p>By default, the Postfix SMTP client moves on the next mail exchanger. Specify &quot;smtp_skip_4xx_greeting = no&quot; if Postfix should defer delivery immediately.</p>
<p>This feature is available in Postfix 2.0 and earlier. Later Postfix versions always skip remote SMTP servers that greet with a 4XX status code.</p> <h2>smtp_skip_5xx_greeting (default: yes)</h2>
<p>Skip remote SMTP servers that greet with a 5XX status code.</p>
<p>By default, the Postfix SMTP client moves on the next mail exchanger. Specify &quot;smtp_skip_5xx_greeting = no&quot; if Postfix should bounce the mail immediately. Caution: the latter behavior appears to contradict RFC 2821.</p> <h2>smtp_skip_quit_response (default: yes)</h2>
<p>Do not wait for the response to the SMTP QUIT command.</p> <h2>smtp_starttls_timeout (default: 300s)</h2>
<p>Time limit for Postfix SMTP client write and read operations during TLS startup and shutdown handshake procedures.</p>
<p>Specify a non-zero time value (an integral value plus an optional one-letter suffix that specifies the time unit). Time units: s (seconds), m (minutes), h (hours), d (days), w (weeks). The default time unit is s (seconds).</p>
<p>This feature is available in Postfix 2.2 and later.</p> <h2>smtp_tcp_port (default: smtp)</h2>
<p>The default TCP port that the Postfix SMTP client connects to. Specify a symbolic name (see <b><a href="/docs/linux/man/5-services/">services</a></b>(5)) or a numeric port.</p> <h2>smtp_tls_CAfile (default: empty)</h2>
<p>A file containing CA certificates of root CAs trusted to sign either remote SMTP server certificates or intermediate CA certificates. These are loaded into memory before the <b><a href="/docs/linux/man/8-smtp/">smtp</a></b>(8) client enters the chroot jail. If the number of trusted roots is large, consider using smtp_tls_CApath instead, but note that the latter directory must be present in the chroot jail if the <b><a href="/docs/linux/man/8-smtp/">smtp</a></b>(8) client is chrooted. This file may also be used to augment the client certificate trust chain, but it is best to include all the required certificates directly in $smtp_tls_cert_file (or, Postfix &gt;= 3.4 $smtp_tls_chain_files).</p>
<p>Specify &quot;smtp_tls_CAfile = /path/to/system_CA_file&quot; to use ONLY the system-supplied default Certification Authority certificates.</p>
<p>Specify &quot;tls_append_default_CA = no&quot; to prevent Postfix from appending the system-supplied default CAs and trusting third-party certificates.</p>
<p>Example:</p>

<pre>smtp_tls_CAfile = /etc/postfix/CAcert.pem</pre>
<p>This feature is available in Postfix 2.2 and later.</p> <h2>smtp_tls_CApath (default: empty)</h2>
<p>Directory with PEM format Certification Authority certificates that the Postfix SMTP client uses to verify a remote SMTP server certificate. Don't forget to create the necessary &quot;hash&quot; links with, for example, &quot;$OPENSSL_HOME/bin/c_rehash /etc/postfix/certs&quot;.</p>
<p>To use this option in chroot mode, this directory (or a copy) must be inside the chroot jail.</p>
<p>Specify &quot;smtp_tls_CApath = /path/to/system_CA_directory&quot; to use ONLY the system-supplied default Certification Authority certificates.</p>
<p>Specify &quot;tls_append_default_CA = no&quot; to prevent Postfix from appending the system-supplied default CAs and trusting third-party certificates.</p>
<p>Example:</p>

<pre>smtp_tls_CApath = /etc/postfix/certs</pre>
<p>This feature is available in Postfix 2.2 and later.</p> <h2>smtp_tls_block_early_mail_reply (default: no)</h2>
<p>Try to detect a mail hijacking attack based on a TLS protocol vulnerability (CVE-2009-3555), where an attacker prepends malicious HELO, MAIL, RCPT, DATA commands to a Postfix SMTP client TLS session. The attack would succeed with non-Postfix SMTP servers that reply to the malicious HELO, MAIL, RCPT, DATA commands after negotiating the Postfix SMTP client TLS session.</p>
<p>This feature is available in Postfix 2.7.</p> <h2>smtp_tls_cert_file (default: empty)</h2>
<p>File with the Postfix SMTP client RSA certificate in PEM format. This file may also contain the Postfix SMTP client private RSA key, and these may be the same as the Postfix SMTP server RSA certificate and key file. With Postfix &gt;= 3.4 the preferred way to configure client keys and certificates is via the &quot;smtp_tls_chain_files&quot; parameter.</p>
<p>Do not configure client certificates unless you <b>must</b> present client TLS certificates to one or more servers. Client certificates are not usually needed, and can cause problems in configurations that work well without them. The recommended setting is to let the defaults stand:</p>

<pre>smtp_tls_cert_file =
smtp_tls_key_file =
smtp_tls_eccert_file =
smtp_tls_eckey_file =
# Obsolete DSA parameters
smtp_tls_dcert_file =
smtp_tls_dkey_file =
# Postfix &gt;= 3.4 interface
smtp_tls_chain_files =</pre><p>The best way to use the default settings is to comment out the above parameters in main.cf if present.</p>
<p>To enable remote SMTP servers to verify the Postfix SMTP client certificate, the issuing CA certificates must be made available to the server. You should include the required certificates in the client certificate file, the client certificate first, then the issuing CA(s) (bottom-up order).</p>
<p>Example: the certificate for &quot;client.example.com&quot; was issued by &quot;intermediate CA&quot; which itself has a certificate issued by &quot;root CA&quot;. As the &quot;root&quot; super-user create the client.pem file with:</p>

<pre># <b>umask 077</b>
# <b>cat client_key.pem client_cert.pem intermediate_CA.pem &gt; chain.pem </b></pre><p>If you also want to verify remote SMTP server certificates issued by these CAs, you can add the CA certificates to the smtp_tls_CAfile, in which case it is not necessary to have them in the smtp_tls_cert_file, smtp_tls_dcert_file (obsolete) or smtp_tls_eccert_file.</p>
<p>A certificate supplied here must be usable as an SSL client certificate and hence pass the &quot;openssl verify -purpose sslclient ...&quot; test.</p>
<p>Example:</p>

<pre>smtp_tls_cert_file = /etc/postfix/chain.pem</pre>
<p>This feature is available in Postfix 2.2 and later.</p> <h2>smtp_tls_chain_files (default: empty)</h2>
<p>List of one or more PEM files, each holding one or more private keys directly followed by a corresponding certificate chain. The file names are separated by commas and/or whitespace. This parameter obsoletes the legacy algorithm-specific key and certificate file settings. When this parameter is non-empty, the legacy parameters are ignored, and a warning is logged if any are also non-empty.</p>
<p>With the proliferation of multiple private key algorithms-which, as of OpenSSL 1.1.1, include DSA (obsolete), RSA, ECDSA, Ed25519 and Ed448-it is increasingly impractical to use separate parameters to configure the key and certificate chain for each algorithm. Therefore, Postfix now supports storing multiple keys and corresponding certificate chains in a single file or in a set of files.</p>
<p>Each key must appear <b>immediately before</b> the corresponding certificate, optionally followed by additional issuer certificates that complete the certificate chain for that key. When multiple files are specified, they are equivalent to a single file that is concatenated from those files in the given order. Thus, while a key must always precede its certificate and issuer chain, it can be in a separate file, so long as that file is listed immediately before the file that holds the corresponding certificate chain. Once all the files are concatenated, the sequence of PEM objects must be: <i>key1, cert1,</i> <i>[chain1], key2, cert2, [chain2], ..., keyN, certN, [chainN].</i></p>
<p>Storing the private key in the same file as the corresponding certificate is more reliable. With the key and certificate in separate files, there is a chance that during key rollover a Postfix process might load a private key and certificate from separate files that don't match. Various operational errors may even result in a persistent broken configuration in which the certificate does not match the private key.</p>
<p>The file or files must contain at most one key of each type. If, for example, two or more RSA keys and corresponding chains are listed, depending on the version of OpenSSL either only the last one will be used or a configuration error may be detected. Note that while &quot;Ed25519&quot; and &quot;Ed448&quot; are considered separate algorithms, the various ECDSA curves (typically one of prime256v1, secp384r1 or secp521r1) are considered as different parameters of a single &quot;ECDSA&quot; algorithm, so it is not presently possible to configure keys for more than one ECDSA curve.</p>
<p>Example (separate files for each key and corresponding certificate chain):</p>

<pre>/etc/postfix/main.cf:
    smtp_tls_chain_files =
        ${config_directory}/ed25519.pem,
        ${config_directory}/ed448.pem,
        ${config_directory}/rsa.pem</pre>
<pre>/etc/postfix/ed25519.pem:
    -----BEGIN PRIVATE KEY-----
    MC4CAQAwBQYDK2VwBCIEIEJfbbO4BgBQGBg9NAbIJaDBqZb4bC4cOkjtAH+Efbz3
    -----END PRIVATE KEY-----
    -----BEGIN CERTIFICATE-----
    MIIBKzCB3qADAgECAhQaw+rflRreYuUZBp0HuNn/e5rMZDAFBgMrZXAwFDESMBAG
    ...
    nC0egv51YPDWxEHom4QA
    -----END CERTIFICATE-----</pre>
<pre>/etc/postfix/ed448.pem:
    -----BEGIN PRIVATE KEY-----
    MEcCAQAwBQYDK2VxBDsEOQf+m0P+G0qi+NZ0RolyeiE5zdlPQR8h8y4jByBifpIe
    LNler7nzHQJ1SLcOiXFHXlxp/84VZuh32A==
    -----END PRIVATE KEY-----
    -----BEGIN CERTIFICATE-----
    MIIBdjCB96ADAgECAhQSv4oP972KypOZPNPF4fmsiQoRHzAFBgMrZXEwFDESMBAG
    ...
    pQcWsx+4J29e6YWH3Cy/CdUaexKP4RPCZDrPX7bk5C2BQ+eeYOxyThMA
    -----END CERTIFICATE-----</pre>
<pre>/etc/postfix/rsa.pem:
    -----BEGIN PRIVATE KEY-----
    MIIEvQIBADANBgkqhkiG9w0BAQEFAASCBKcwggSjAgEAAoIBAQDc4QusgkahH9rL
    ...
    ahQkZ3+krcaJvDSMgvu0tDc=
    -----END PRIVATE KEY-----
    -----BEGIN CERTIFICATE-----
    MIIC+DCCAeCgAwIBAgIUIUkrbk1GAemPCT8i9wKsTGDH7HswDQYJKoZIhvcNAQEL
    ...
    Rirz15HGVNTK8wzFd+nulPzwUo6dH2IU8KazmyRi7OGvpyrMlm15TRE2oyE=
    -----END CERTIFICATE-----</pre><p>Example (all keys and certificates in a single file):</p>

<pre>/etc/postfix/main.cf:
    smtp_tls_chain_files = ${config_directory}/chains.pem</pre>
<pre>/etc/postfix/chains.pem:
    -----BEGIN PRIVATE KEY-----
    MC4CAQAwBQYDK2VwBCIEIEJfbbO4BgBQGBg9NAbIJaDBqZb4bC4cOkjtAH+Efbz3
    -----END PRIVATE KEY-----
    -----BEGIN CERTIFICATE-----
    MIIBKzCB3qADAgECAhQaw+rflRreYuUZBp0HuNn/e5rMZDAFBgMrZXAwFDESMBAG
    ...
    nC0egv51YPDWxEHom4QA
    -----END CERTIFICATE-----
    -----BEGIN PRIVATE KEY-----
    MEcCAQAwBQYDK2VxBDsEOQf+m0P+G0qi+NZ0RolyeiE5zdlPQR8h8y4jByBifpIe
    LNler7nzHQJ1SLcOiXFHXlxp/84VZuh32A==
    -----END PRIVATE KEY-----
    -----BEGIN CERTIFICATE-----
    MIIBdjCB96ADAgECAhQSv4oP972KypOZPNPF4fmsiQoRHzAFBgMrZXEwFDESMBAG
    ...
    pQcWsx+4J29e6YWH3Cy/CdUaexKP4RPCZDrPX7bk5C2BQ+eeYOxyThMA
    -----END CERTIFICATE-----
    -----BEGIN PRIVATE KEY-----
    MIIEvQIBADANBgkqhkiG9w0BAQEFAASCBKcwggSjAgEAAoIBAQDc4QusgkahH9rL
    ...
    ahQkZ3+krcaJvDSMgvu0tDc=
    -----END PRIVATE KEY-----
    -----BEGIN CERTIFICATE-----
    MIIC+DCCAeCgAwIBAgIUIUkrbk1GAemPCT8i9wKsTGDH7HswDQYJKoZIhvcNAQEL
    ...
    Rirz15HGVNTK8wzFd+nulPzwUo6dH2IU8KazmyRi7OGvpyrMlm15TRE2oyE=
    -----END CERTIFICATE-----</pre><p>This feature is available in Postfix 3.4 and later.</p> <h2>smtp_tls_cipherlist (default: empty)</h2>
<p>Obsolete Postfix &lt; 2.3 control for the Postfix SMTP client TLS cipher list. As this feature applies to all TLS security levels, it is easy to create interoperability problems by choosing a non-default cipher list. Do not use a non-default TLS cipher list on hosts that deliver email to the public Internet: you will be unable to send email to servers that only support the ciphers you exclude. Using a restricted cipher list may be more appropriate for an internal MTA, where one can exert some control over the TLS software and settings of the peer servers.</p>
<p><b>Note:</b> do not use &quot;&quot; quotes around the parameter value.</p>
<p>This feature is available in Postfix version 2.2. It is not used with Postfix 2.3 and later; use smtp_tls_mandatory_ciphers instead.</p> <h2>smtp_tls_ciphers (default: medium)</h2>
<p>The minimum TLS cipher grade that the Postfix SMTP client will use with opportunistic TLS encryption. Cipher types listed in smtp_tls_exclude_ciphers are excluded from the base definition of the selected cipher grade. The default value is &quot;medium&quot; for Postfix releases after the middle of 2015, &quot;export&quot; for older releases.</p>
<p>When TLS is mandatory the cipher grade is chosen via the smtp_tls_mandatory_ciphers configuration parameter, see there for syntax details. See smtp_tls_policy_maps for information on how to configure ciphers on a per-destination basis.</p>
<p>This feature is available in Postfix 2.6 and later. With earlier Postfix releases only the smtp_tls_mandatory_ciphers parameter is implemented, and opportunistic TLS always uses &quot;export&quot; or better (i.e. all) ciphers.</p> <h2>smtp_tls_connection_reuse (default: no)</h2>
<p>Try to make multiple deliveries per TLS-encrypted connection. This uses the <b><a href="/docs/linux/man/8-tlsproxy/">tlsproxy</a></b>(8) service to encrypt an SMTP connection, uses the <b><a href="/docs/linux/man/8-scache/">scache</a></b>(8) service to save that connection, and relies on hints from the <b><a href="/docs/linux/man/8-qmgr/">qmgr</a></b>(8) daemon.</p>
<p>See &quot;Client-side TLS connection reuse&quot; for background details.</p>
<p>This feature is available in Postfix 3.4 and later.</p> <h2>smtp_tls_dane_insecure_mx_policy (default: dane)</h2>
<p>The TLS policy for MX hosts with &quot;secure&quot; TLSA records when the nexthop destination security level is <b>dane</b>, but the MX record was found via an &quot;insecure&quot; MX lookup. The choices are:</p>
<dl> 
<dt><b>may</b></dt> 
<dd>The TLSA records will be ignored and TLS will be optional. If the MX host does not appear to support STARTTLS, or the STARTTLS handshake fails, mail may be sent in the clear.</dd> 
<dt><b>encrypt</b></dt> 
<dd>The TLSA records will signal a requirement to use TLS. While TLS encryption will be required, authentication will not be performed.</dd> 
<dt><b>dane</b></dt> 
<dd>The TLSA records will be used just as with &quot;secure&quot; MX records. TLS encryption will be required, and, if at least one of the TLSA records is &quot;usable&quot;, authentication will be required. When authentication succeeds, it will be logged only as &quot;Trusted&quot;, not &quot;Verified&quot;, because the MX host name could have been forged. <br/> The default setting is &quot;dane&quot; as of Postfix versions 3.6.17, 3.7.13, 3.8.8, 3.9.2, and 3.10.0. With earlier versions the default was mistakenly dependent on the smtp_tls_security_level setting.</dd>
</dl>
<p>Though with &quot;insecure&quot; MX records an active attacker can compromise SMTP transport security by returning forged MX records, such attacks are &quot;tamper-evident&quot; since any forged MX hostnames will be recorded in the mail logs. Attackers who place a high value on staying hidden may be deterred from forging MX records.</p>
<p>This feature is available in Postfix 3.1 and later. The <b>may</b> policy is backwards-compatible with earlier Postfix versions.</p> <h2>smtp_tls_dcert_file (default: empty)</h2>
<p>File with the Postfix SMTP client DSA certificate in PEM format. This file may also contain the Postfix SMTP client private DSA key. The DSA algorithm is obsolete and should not be used.</p>
<p>See the discussion under smtp_tls_cert_file for more details.</p>
<p>Example:</p>

<pre>smtp_tls_dcert_file = /etc/postfix/client-dsa.pem</pre>
<p>This feature is available in Postfix 2.2 and later.</p> <h2>smtp_tls_dkey_file (default: $smtp_tls_dcert_file)</h2>
<p>File with the Postfix SMTP client DSA private key in PEM format. This file may be combined with the Postfix SMTP client DSA certificate file specified with $smtp_tls_dcert_file. The DSA algorithm is obsolete and should not be used.</p>
<p>The private key must be accessible without a pass-phrase, i.e. it must not be encrypted. File permissions should grant read-only access to the system superuser account (&quot;root&quot;), and no access to anyone else.</p>
<p>This feature is available in Postfix 2.2 and later.</p> <h2>smtp_tls_eccert_file (default: empty)</h2>
<p>File with the Postfix SMTP client ECDSA certificate in PEM format. This file may also contain the Postfix SMTP client ECDSA private key. With Postfix &gt;= 3.4 the preferred way to configure client keys and certificates is via the &quot;smtp_tls_chain_files&quot; parameter.</p>
<p>See the discussion under smtp_tls_cert_file for more details.</p>
<p>Example:</p>

<pre>smtp_tls_eccert_file = /etc/postfix/ecdsa-ccert.pem</pre>
<p>This feature is available in Postfix 2.6 and later, when Postfix is compiled and linked with OpenSSL 1.0.0 or later.</p> <h2>smtp_tls_eckey_file (default: $smtp_tls_eccert_file)</h2>
<p>File with the Postfix SMTP client ECDSA private key in PEM format. This file may be combined with the Postfix SMTP client ECDSA certificate file specified with $smtp_tls_eccert_file. With Postfix &gt;= 3.4 the preferred way to configure client keys and certificates is via the &quot;smtp_tls_chain_files&quot; parameter.</p>
<p>The private key must be accessible without a pass-phrase, i.e. it must not be encrypted. File permissions should grant read-only access to the system superuser account (&quot;root&quot;), and no access to anyone else.</p>
<p>This feature is available in Postfix 2.6 and later, when Postfix is compiled and linked with OpenSSL 1.0.0 or later.</p> <h2>smtp_tls_enable_rpk (default: no)</h2>
<p>Request that remote SMTP servers send an RFC7250 raw public key instead of an X.509 certificate. This feature and the enable_rpk policy attribute are ignored when there is no raw public key support in the local TLS implementation.</p>
<ul> <li>At the &quot;may&quot;, &quot;encrypt&quot; and &quot;fingerprint&quot; security levels, with parameter setting &quot;smtp_tls_enable_rpk = yes&quot; or with &quot;enable_rpk = yes&quot; in a policy entry, the Postfix SMTP client will indicate in the TLS handshake that it prefers to receive a raw server public key, but it will still accept a server public key certificate.</li> <li>At the &quot;fingerprint&quot; security level, with parameter setting &quot;smtp_tls_enable_rpk = yes&quot; or with &quot;enable_rpk = yes&quot; in a policy entry, server authentication based on certificate fingerprints becomes more fragile. Even if the server private key and certificate remain unchanged, the remote SMTP server will fail fingerprint authentication (won't match the configured list of fingerprints) when it starts sending a raw public key instead of a certificate, after its TLS implementation is updated with raw public key support. Therefore, <b>DO NOT</b> enable raw public keys to remote destinations authenticated by server <b>certificate</b> fingerprints. You should enable raw public keys only for servers matched via their public key fingerprint.</li> <li>At the &quot;verify&quot; and &quot;secure&quot; security levels, the Postfix SMTP client always ignores the parameter setting smtp_tls_enable_rpk or the enable_rpk policy attribute.</li> <li>At the opportunistic &quot;dane&quot; security level, the Postfix SMTP client ignores the parameter setting smtp_tls_enable_rpk or the enable_rpk policy attribute (but it will respect them when it falls back to the &quot;may&quot; or &quot;encrypt&quot; level). When all valid TLSA records specify only server public keys (no certificates) and the local TLS implementation supports raw public keys, the client will indicate in the TLS handshake that it prefers to receive a raw public key, but it will still accept a public key certificate.</li> <li>At the mandatory &quot;dane-only&quot; security level, the Postfix SMTP client always ignores the parameter setting smtp_tls_enable_rpk or the enable_rpk policy attribute. When all valid TLSA records specify only server public keys (no certificates) and the local TLS implementation supports raw public keys, the client will indicate in the TLS handshake that it prefers to receive a raw public key, but it will still accept a public key certificate.</li>
</ul>
<p>The Postfix SMTP client is always willing to send raw public keys to servers that solicit them when a client certificate is configured and the local TLS implementation supports raw public keys.</p>
<p>Sample commands to compute certificate and public key SHA256 digests:</p>

<pre># SHA256 digest of the first certificate in &quot;cert.pem&quot;
$ openssl x509 -in cert.pem -outform DER | openssl dgst -sha256 -c</pre>

<pre># SHA256 digest of the SPKI of the first certificate in &quot;cert.pem&quot;
$ openssl x509 -in cert.pem -pubkey -noout |
    openssl pkey -pubin -outform DER | openssl dgst -sha256 -c</pre>

<pre># SHA256 digest of the SPKI of the first private key in &quot;pkey.pem&quot;
$ openssl pkey -in pkey.pem -pubout -outform DER |
    openssl dgst -sha256 -c</pre>
<p>This feature is available in Postfix 3.9 and later.</p> <h2>smtp_tls_enforce_peername (default: yes)</h2>
<p>With mandatory TLS encryption, require that the remote SMTP server hostname matches the information in the remote SMTP server certificate. As of RFC 2487 the requirements for hostname checking for MTA clients are not specified.</p>
<p>This option can be set to &quot;no&quot; to disable strict peer name checking. This setting has no effect on sessions that are controlled via the smtp_tls_per_site table.</p>
<p>Disabling the hostname verification can make sense in a closed environment where special CAs are created. If not used carefully, this option opens the danger of a &quot;man-in-the-middle&quot; attack (the CommonName of this attacker will be logged).</p>
<p>This feature is available in Postfix 2.2 and later. With Postfix 2.3 and later use smtp_tls_security_level instead.</p> <h2>smtp_tls_enforce_sts_mx_patterns (default: yes)</h2>
<p>Transform the TLS policy from an STS policy plugin: connect to an MX host only if its name matches any STS policy MX host pattern, and match the server certificate against the MX hostname. This setting takes effect only when an STS policy plugin has TLSRPT support enabled, so that it forwards STS policy attributes to Postfix. This works even if Postfix TLSRPT support is disabled at build time or at runtime.</p>
<p>Without the above configuration settings for Postfix and STS plugins, the old behavior stays in effect: connect to any MX host listed in DNS, and match a server certificate against any STS policy MX host pattern.</p>
<p>This feature is available in Postfix &gt;= 3.10.5.</p> <h2>smtp_tls_exclude_ciphers (default: empty)</h2>
<p>List of ciphers or cipher types to exclude from the Postfix SMTP client cipher list at all TLS security levels. This is not an OpenSSL cipherlist, it is a simple list separated by whitespace and/or commas. The elements are a single cipher, or one or more &quot;+&quot; separated cipher properties, in which case only ciphers matching <b>all</b> the properties are excluded.</p>
<p>Examples (some of these will cause problems):</p>

<pre>smtp_tls_exclude_ciphers = aNULL
smtp_tls_exclude_ciphers = MD5, DES
smtp_tls_exclude_ciphers = DES+MD5
smtp_tls_exclude_ciphers = AES256-SHA, DES-CBC3-MD5
smtp_tls_exclude_ciphers = kEDH+aRSA</pre><p>The first setting disables anonymous ciphers. The next setting disables ciphers that use the MD5 digest algorithm or the (single) DES encryption algorithm. The next setting disables ciphers that use MD5 and DES together. The next setting disables the two ciphers &quot;AES256-SHA&quot; and &quot;DES-CBC3-MD5&quot;. The last setting disables ciphers that use &quot;EDH&quot; key exchange with RSA authentication.</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>smtp_tls_fingerprint_cert_match (default: empty)</h2>
<p>List of acceptable remote SMTP server certificate fingerprints for the &quot;fingerprint&quot; TLS security level (<b>smtp_tls_security_level</b> = fingerprint). At this security level, Certification Authorities are not used, and certificate expiration times are ignored. Instead, server certificates are verified directly via their certificate fingerprint or public key fingerprint (Postfix 2.9 and later). The fingerprint is a message digest of the server certificate (or public key). The digest algorithm is selected via the <b>smtp_tls_fingerprint_digest</b> parameter.</p>
<p>The colons between each pair of nibbles in the fingerprint value are optional (Postfix &gt;= 3.6). These were required in earlier Postfix releases.</p>
<p>When an <b>smtp_tls_policy_maps</b> table entry specifies the &quot;fingerprint&quot; security level, any &quot;match&quot; attributes in that entry specify the list of valid fingerprints for the corresponding destination. Multiple fingerprints can be combined with a &quot;|&quot; delimiter in a single match attribute, or multiple match attributes can be employed.</p>
<p>Example: Certificate fingerprint verification with internal mailhub. Two matching fingerprints are listed. The relayhost may be multiple physical hosts behind a load-balancer, each with its own private/public key and self-signed certificate. Alternatively, a single relayhost may be in the process of switching from one set of private/public keys to another, and both keys are trusted just prior to the transition.</p>

<pre>relayhost = [mailhub.example.com]
smtp_tls_security_level = fingerprint
smtp_tls_fingerprint_digest = sha256
smtp_tls_fingerprint_cert_match =
    cd:fc:d8:db:f8:c4:82:96:6c:...:28:71:e8:f5:8d:a5:0d:9b:d4:a6
    dd:5c:ef:f5:c3:bc:64:25:36:...:99:36:06:ce:40:ef:de:2e:ad:a4</pre><p>Example: Certificate fingerprint verification with selected destinations. As in the example above, we show two matching fingerprints:</p>

<pre>/etc/postfix/main.cf:
    smtp_tls_policy_maps = lmdb:/etc/postfix/tls_policy
    smtp_tls_fingerprint_digest = sha256</pre>
<pre>/etc/postfix/tls_policy:
    example.com fingerprint
        match=51:e9:af:2e:1e:40:1f:...:64:0a:30:35:2d:09:16:31:5a:eb:82:76
        match=b6:b4:72:34:e2:59:cd:...:c2:ca:63:0d:4d:cc:2c:7d:84:de:e6:2f</pre><p>Instead of lmdb:, some systems use cdb:, hash:, or dbm:.</p>
<p>Execute the command &quot;postmap /etc/postfix/tls_policy&quot; after you change the tls_policy file, to (re)build a default-type indexed file. Execute &quot;postmap <i>type</i>:/etc/postfix/tls_policy&quot; to specify an explicit type.</p>
<p>The default indexed file type is configured with the default_database_type parameter. To list available explicit types, execute the command &quot;postconf -m&quot;.</p>
<p>Configuration changes will become visible after a minute or so. Use &quot;postfix reload&quot; to eliminate the delay.</p>
<p>This feature is available in Postfix 2.5 and later.</p> <h2>smtp_tls_fingerprint_digest (default: see postconf -d output)</h2>
<p>The message digest algorithm used to construct remote SMTP server certificate fingerprints. At the &quot;fingerprint&quot; TLS security level (<b>smtp_tls_security_level</b> = fingerprint), the server certificate is verified by directly matching its certificate fingerprint or its public key fingerprint (Postfix 2.9 and later). The fingerprint is the message digest of the server certificate (or its public key) using the selected algorithm. With a digest algorithm resistant to &quot;second pre-image&quot; attacks, it is not feasible to create a new public key and a matching certificate (or public/private key-pair) that has the same fingerprint.</p>
<p>The default algorithm is <b>sha256</b> with Postfix &gt;= 3.6 and the <b>compatibility_level</b> set to 3.6 or higher. With Postfix &lt;= 3.5, the default algorithm is <b>md5</b>.</p>
<p>The best-practice algorithm is now <b>sha256</b>. Recent advances in hash function cryptanalysis have led to md5 and sha1 being deprecated in favor of sha256. However, as long as there are no known &quot;second pre-image&quot; attacks against the older algorithms, their use in this context, though not recommended, is still likely safe.</p>
<p>While additional digest algorithms are often available with OpenSSL's libcrypto, only those used by libssl in SSL cipher suites are available to Postfix. You'll likely find support for md5, sha1, sha256 and sha512.</p>
<p>To find the fingerprint of a specific certificate file, with a specific digest algorithm, run:</p>

<pre>$ openssl x509 -noout -fingerprint -<i>digest</i> -in <i>certfile</i>.pem</pre><p>The text to the right of the &quot;=&quot; sign is the desired fingerprint. For example:</p>

<pre>$ openssl x509 -noout -fingerprint -sha256 -in cert.pem
SHA256 Fingerprint=D4:6A:AB:19:24:...:BB:A6:CB:66:82:C0:8E:9B:EE:29:A8:1A</pre><p>To extract the public key fingerprint from an X.509 certificate, you need to extract the public key from the certificate and compute the appropriate digest of its DER (ASN.1) encoding. With OpenSSL the &quot;-pubkey&quot; option of the &quot;x509&quot; command extracts the public key always in &quot;PEM&quot; format. We pipe the result to another OpenSSL command that converts the key to DER and then to the &quot;dgst&quot; command to compute the fingerprint.</p>
<p>The actual command to transform the key to DER format depends on the version of OpenSSL used. As of OpenSSL 1.0.0, the &quot;pkey&quot; command supports all key types.</p>

<pre># OpenSSL &gt;= 1.0 with SHA-256 fingerprints.
$ openssl x509 -in cert.pem -noout -pubkey |
    openssl pkey -pubin -outform DER |
    openssl dgst -sha256 -c
(stdin)= 64:3f:1f:f6:e5:1e:d4:2a:56:...:fc:09:1a:61:98:b5:bc:7c:60:58</pre><p>The Postfix SMTP server and client log the peer (leaf) certificate fingerprint and the public key fingerprint when the TLS loglevel is 2 or higher.</p>
<p>This feature is available in Postfix 2.5 and later.</p> <h2>smtp_tls_force_insecure_host_tlsa_lookup (default: no)</h2>
<p>Lookup the associated DANE TLSA RRset even when a hostname is not an alias and its address records lie in an unsigned zone. This is unlikely to ever yield DNSSEC validated results, since child zones of unsigned zones are also unsigned in the absence of DLV or locally configured non-root trust-anchors. We anticipate that such mechanisms will not be used for just the &quot;_tcp&quot; subdomain of a host. Suppressing the TLSA RRset lookup reduces latency and avoids potential interoperability problems with nameservers for unsigned zones that are not prepared to handle the new TLSA RRset.</p>
<p>This feature is available in Postfix 2.11.</p> <h2>smtp_tls_key_file (default: $smtp_tls_cert_file)</h2>
<p>File with the Postfix SMTP client RSA private key in PEM format. This file may be combined with the Postfix SMTP client RSA certificate file specified with $smtp_tls_cert_file. With Postfix &gt;= 3.4 the preferred way to configure client keys and certificates is via the &quot;smtp_tls_chain_files&quot; parameter.</p>
<p>The private key must be accessible without a pass-phrase, i.e. it must not be encrypted. File permissions should grant read-only access to the system superuser account (&quot;root&quot;), and no access to anyone else.</p>
<p>Example:</p>

<pre>smtp_tls_key_file = $smtp_tls_cert_file</pre>
<p>This feature is available in Postfix 2.2 and later.</p> <h2>smtp_tls_loglevel (default: 0)</h2>
<p>Enable additional Postfix SMTP client logging of TLS activity. Each logging level also includes the information that is logged at a lower logging level.</p>
<dl> 
 
<dd>0 Disable logging of TLS activity.</dd> 
 
<dd>1 Log only a summary message on TLS handshake completion - no logging of remote SMTP server certificate trust-chain verification errors if server certificate verification is not required. With Postfix 2.8 and earlier, log the summary message and unconditionally log trust-chain verification errors.</dd> 
 
<dd>2 Also enable verbose logging in the Postfix TLS library, log session cache operations, and enable OpenSSL logging of the progress of the SSL handshake.</dd> 
 
<dd>3 Also log the hexadecimal and ASCII dump of the TLS negotiation process.</dd> 
 
<dd>4 Also log the hexadecimal and ASCII dump of complete transmission after STARTTLS.</dd>
</dl>
<p>Do not use &quot;smtp_tls_loglevel = 2&quot; or higher except in case of problems. Use of loglevel 4 is strongly discouraged.</p>
<p>This feature is available in Postfix 2.2 and later.</p> <h2>smtp_tls_mandatory_ciphers (default: medium)</h2>
<p>The minimum TLS cipher grade that the Postfix SMTP client will use with mandatory TLS encryption. The default value &quot;medium&quot; is suitable for most destinations with which you may want to enforce TLS, and is beyond the reach of today's cryptanalytic methods. See smtp_tls_policy_maps for information on how to configure ciphers on a per-destination basis.</p>
<p>The following cipher grades are supported:</p>
<dl> 
<dt><b>high</b></dt> 
<dd>Enable only &quot;HIGH&quot; grade OpenSSL ciphers. This setting may be appropriate when all mandatory TLS destinations (e.g. when all mail is routed to a suitably capable relayhost) support at least one &quot;HIGH&quot; grade cipher. The underlying cipherlist is specified via the tls_high_cipherlist configuration parameter, which you are strongly encouraged not to change.</dd> 
<dt><b>medium</b></dt> 
<dd>Enable &quot;MEDIUM&quot; grade or better OpenSSL ciphers. The underlying cipherlist is specified via the tls_medium_cipherlist configuration parameter, which you are strongly encouraged not to change.</dd> 
<dt><b>null</b></dt> 
<dd>Enable only the &quot;NULL&quot; OpenSSL ciphers, these provide authentication without encryption. This setting is only appropriate in the rare case that all servers are prepared to use NULL ciphers (not normally enabled in TLS servers). A plausible use-case is an LMTP server listening on a UNIX-domain socket that is configured to support &quot;NULL&quot; ciphers. The underlying cipherlist is specified via the tls_null_cipherlist configuration parameter, which you are strongly encouraged not to change.</dd> 
<dt><b>low</b></dt> 
<dd>Enable &quot;LOW&quot; grade or stronger OpenSSL ciphers. In Postfix &gt;= 3.8 this cipher grade is always identical to &quot;medium&quot;. Recent versions of OpenSSL do not support any &quot;LOW&quot; grade ciphers. In earlier Postfix releases the underlying cipherlist was specified via the tls_low_cipherlist configuration parameter, which you are strongly encouraged not to change. This obsolete cipher grade SHOULD NOT be used.</dd> 
<dt><b>export</b></dt> 
<dd>Enable &quot;EXPORT&quot; grade or stronger OpenSSL ciphers. In Postfix &gt;= 3.8 this cipher grade is always identical to &quot;medium&quot;. Recent versions of OpenSSL do not support any &quot;EXPORT&quot; grade ciphers. In earlier Postfix releases the underlying cipherlist was specified via the tls_export_cipherlist configuration parameter, which you are strongly encouraged not to change. This obsolete cipher grade SHOULD NOT be used.</dd>
</dl>
<p>The underlying cipherlists for grades other than &quot;null&quot; include anonymous ciphers, but these are automatically filtered out if the Postfix SMTP client is configured to verify server certificates. You are very unlikely to need to take any steps to exclude anonymous ciphers, they are excluded automatically as necessary. If you must exclude anonymous ciphers at the &quot;may&quot; or &quot;encrypt&quot; security levels, when the Postfix SMTP client does not need or use peer certificates, set &quot;smtp_tls_exclude_ciphers = aNULL&quot;. To exclude anonymous ciphers only when TLS is enforced, set &quot;smtp_tls_mandatory_exclude_ciphers = aNULL&quot;.</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>smtp_tls_mandatory_exclude_ciphers (default: empty)</h2>
<p>Additional list of ciphers or cipher types to exclude from the Postfix SMTP client cipher list at mandatory TLS security levels. This list works in addition to the exclusions listed with smtp_tls_exclude_ciphers (see there for syntax details).</p>
<p>Starting with Postfix 2.6, the mandatory cipher exclusions can be specified on a per-destination basis via the TLS policy &quot;exclude&quot; attribute. See smtp_tls_policy_maps for notes and examples.</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>smtp_tls_mandatory_protocols (default: see postconf -d output)</h2>
<p>TLS protocols that the Postfix SMTP client will use with mandatory TLS encryption. In main.cf the values are separated by whitespace, commas or colons. In the policy table &quot;protocols&quot; attribute (see smtp_tls_policy_maps) the only valid separator is colon. An empty value means allow all protocols.</p>
<p>The valid protocol names (see <b>SSL_get_version</b>(3)) are &quot;SSLv2&quot;, &quot;SSLv3&quot;, &quot;TLSv1&quot;, &quot;TLSv1.1&quot;, &quot;TLSv1.2&quot; and &quot;TLSv1.3&quot;. Starting with Postfix 3.6, the default value is &quot;&gt;=TLSv1&quot;, which sets TLS 1.0 as the lowest supported TLS protocol version (see below). Older releases use the &quot;!&quot; exclusion syntax, also described below.</p>
<p>As of Postfix 3.6, the preferred way to limit the range of acceptable protocols is to set a lowest acceptable TLS protocol version and/or a highest acceptable TLS protocol version. To set the lower bound include an element of the form: &quot;&gt;=<i>version</i>&quot; where <i>version</i> is a either one of the TLS protocol names listed above, or a hexadecimal number corresponding to the desired TLS protocol version (0301 for TLS 1.0, 0302 for TLS 1.1, etc.). For the upper bound, use &quot;&lt;=<i>version</i>&quot;. There must be no whitespace between the &quot;&gt;=&quot; or &quot;&lt;=&quot; symbols and the protocol name or number.</p>
<p>Hexadecimal protocol numbers make it possible to specify protocol bounds for TLS versions that are known to OpenSSL, but might not be known to Postfix. They cannot be used with the legacy exclusion syntax. Leading &quot;0&quot; or &quot;0x&quot; prefixes are supported, but not required. Therefore, &quot;301&quot;, &quot;0301&quot;, &quot;0x301&quot; and &quot;0x0301&quot; are all equivalent to &quot;TLSv1&quot;. Hexadecimal versions unknown to OpenSSL will fail to set the upper or lower bound, and a warning will be logged. Hexadecimal versions should only be used when Postfix is linked with some future version of OpenSSL that supports TLS 1.4 or later, but Postfix does not yet support a symbolic name for that protocol version.</p>
<p>Hexadecimal example (Postfix &gt;= 3.6):</p>

<pre># Allow only TLS 1.2 through (hypothetical) TLS 1.4, once supported
# in some future version of OpenSSL (presently a warning is logged).
smtp_tls_mandatory_protocols = &gt;=TLSv1.2, &lt;=0305
# Allow only TLS 1.2 and up:
smtp_tls_mandatory_protocols = &gt;=0x0303</pre><p>With Postfix &lt; 3.6 there is no support for a minimum or maximum version, and the protocol range is configured via protocol exclusions. To require at least TLS 1.0, set &quot;smtp_tls_mandatory_protocols = !SSLv2, !SSLv3&quot;. Listing the protocols to include, rather than the protocols to exclude, is supported, but not recommended. The exclusion syntax more accurately matches the underlying OpenSSL interface.</p>
<p>When using the exclusion syntax, take care to ensure that the range of protocols supported by the Postfix SMTP client is contiguous. When a protocol version is enabled, disabling any higher version implicitly disables all versions above that higher version. Thus, for example:</p>

<pre>smtp_tls_mandatory_protocols = !SSLv2, !SSLv3, !TLSv1.1</pre><p>also disables any protocol versions higher than TLSv1.1 leaving only &quot;TLSv1&quot; enabled.</p>
<p>Support for &quot;TLSv1.3&quot; was introduced in OpenSSL 1.1.1. Disabling this protocol via &quot;!TLSv1.3&quot; is supported since Postfix 3.4 (or patch releases &gt;= 3.0.14, 3.1.10, 3.2.7 and 3.3.2).</p>
<p>While the vast majority of SMTP servers with DANE TLSA records now support at least TLS 1.2, a few still only support TLS 1.0. If you use &quot;dane&quot; or &quot;dane-only&quot; it is best not to disable TLSv1, except perhaps via the policy table for destinations which you are sure will support &quot;TLSv1.2&quot;.</p>
<p>See the documentation of the smtp_tls_policy_maps parameter and TLS_README for more information about security levels.</p>
<p>Example:</p>

<pre># Preferred syntax with Postfix &gt;= 3.6:
smtp_tls_mandatory_protocols = &gt;=TLSv1.2, &lt;=TLSv1.3
# Legacy syntax:
smtp_tls_mandatory_protocols = !SSLv2, !SSLv3, !TLSv1, !TLSv1.1</pre>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>smtp_tls_note_starttls_offer (default: no)</h2>
<p>Log the hostname of a remote SMTP server that offers STARTTLS, when TLS is not already enabled for that server.</p>
<p>The logfile record looks like:</p>

<pre>postfix/smtp[pid]:  Host offered STARTTLS: [name.of.host]</pre>
<p>This feature is available in Postfix 2.2 and later.</p> <h2>smtp_tls_per_site (default: empty)</h2>
<p>Optional lookup tables with the Postfix SMTP client TLS usage policy by next-hop destination and by remote SMTP server hostname. When both lookups succeed, the more specific per-site policy (NONE, MUST, etc.) overrides the less specific one (MAY), and the more secure per-site policy (MUST, etc.) overrides the less secure one (NONE). With Postfix 2.3 and later smtp_tls_per_site is strongly discouraged: use smtp_tls_policy_maps instead.</p>
<p>Use of the bare hostname as the per-site table lookup key is discouraged. Always use the full destination nexthop (enclosed in [] with a possible &quot;:port&quot; suffix). A recipient domain or MX-enabled transport next-hop with no port suffix may look like a bare hostname, but is still a suitable <i>destination</i>.</p>
<p>Specify a next-hop destination or server hostname on the left-hand side; no wildcards are allowed. The next-hop destination is either the recipient domain, or the destination specified with a <b><a href="/docs/linux/man/5-transport/">transport</a></b>(5) table, the relayhost parameter, or the relay_transport parameter. On the right hand side specify one of the following keywords:</p>
<dl> 
<dt>NONE</dt> 
<dd>Don't use TLS at all. This overrides a less specific <b>MAY</b> lookup result from the alternate host or next-hop lookup key, and overrides the global smtp_use_tls, smtp_enforce_tls, and smtp_tls_enforce_peername settings.</dd> 
<dt>MAY</dt> 
<dd>Try to use TLS if the server announces support, otherwise use an unencrypted connection; after a failed TLS handshake or TLS session, fall back to plaintext if the message has spent minimal_backoff_time in the mail queue. This level has less precedence than a more specific result (including <b>NONE</b>) from the alternate host or next-hop lookup key, and has less precedence than the more specific global &quot;smtp_enforce_tls = yes&quot; or &quot;smtp_tls_enforce_peername = yes&quot;.</dd> 
<dt>MUST_NOPEERMATCH</dt> 
<dd>Require TLS encryption, but do not require that the remote SMTP server hostname matches the information in the remote SMTP server certificate, or that the server certificate was issued by a trusted CA. This overrides a less secure <b>NONE</b> or a less specific <b>MAY</b> lookup result from the alternate host or next-hop lookup key, and overrides the global smtp_use_tls, smtp_enforce_tls and smtp_tls_enforce_peername settings.</dd> 
<dt>MUST</dt> 
<dd>Require TLS encryption, require that the remote SMTP server hostname matches the information in the remote SMTP server certificate, and require that the remote SMTP server certificate was issued by a trusted CA. This overrides a less secure <b>NONE</b> or <b>MUST_NOPEERMATCH</b> or a less specific <b>MAY</b> lookup result from the alternate host or next-hop lookup key, and overrides the global smtp_use_tls, smtp_enforce_tls and smtp_tls_enforce_peername settings.</dd>
</dl>
<p>The above keywords correspond to the &quot;none&quot;, &quot;may&quot;, &quot;encrypt&quot; and &quot;verify&quot; security levels for the new smtp_tls_security_level parameter introduced in Postfix 2.3. Starting with Postfix 2.3, and independently of how the policy is specified, the smtp_tls_mandatory_ciphers and smtp_tls_mandatory_protocols parameters apply when TLS encryption is mandatory. Connections for which encryption is optional typically enable all &quot;export&quot; grade and better ciphers (see smtp_tls_ciphers and smtp_tls_protocols).</p>
<p>As long as no secure DNS lookup mechanism is available, false hostnames in MX or CNAME responses can change the server hostname that Postfix uses for TLS policy lookup and server certificate verification. Even with a perfect match between the server hostname and the server certificate, there is no guarantee that Postfix is connected to the right server. See TLS_README (Closing a DNS loophole with obsolete per-site TLS policies) for a possible work-around.</p>
<p>This feature is available in Postfix 2.2 and later. With Postfix 2.3 and later use smtp_tls_policy_maps instead.</p> <h2>smtp_tls_policy_maps (default: empty)</h2>
<p>Optional lookup tables with the Postfix SMTP client TLS security policy by next-hop destination; when a non-empty value is specified, this overrides the obsolete smtp_tls_per_site parameter. See TLS_README for a more detailed discussion of TLS security levels, and see TLSRPT_README for additional configuration that may be needed for MTA-STS plugins.</p>
<p>Specify zero or more &quot;type:name&quot; lookup tables, separated by whitespace or comma. Tables will be searched in the specified order until a match is found.</p>
<p>The TLS policy table is indexed by the full next-hop destination, which is either the recipient domain, or the verbatim next-hop specified in the transport table, $local_transport, $virtual_transport, $relay_transport or $default_transport. This includes any enclosing square brackets and any non-default destination server port suffix. The LMTP socket type prefix (inet: or unix:) is not included in the lookup key.</p>
<p>Only the next-hop domain, or $myhostname with LMTP over UNIX-domain sockets, is used as the nexthop name for certificate verification. The port and any enclosing square brackets are used in the table lookup key, but are not used for server name verification.</p>
<p>When the lookup key is a domain name without enclosing square brackets or any <i>:port</i> suffix (typically the recipient domain), and the full domain is not found in the table, just as with the <b><a href="/docs/linux/man/5-transport/">transport</a></b>(5) table, the parent domain starting with a leading &quot;.&quot; is matched recursively. This allows one to specify a security policy for a recipient domain and all its sub-domains.</p>
<p>The lookup result is a security level, followed by an optional list of whitespace and/or comma separated name=value attributes that override related main.cf settings. The TLS security levels in order of increasing security are:</p>
<dl> 
<dt><b>none</b></dt> 
<dd>No TLS. No additional attributes are supported at this level.</dd> 
<dt><b>may</b></dt> 
<dd>Opportunistic TLS. Since sending in the clear is acceptable, demanding stronger than default TLS security merely reduces interoperability. The optional &quot;ciphers&quot;, &quot;exclude&quot;, and &quot;protocols&quot; attributes (available for opportunistic TLS with Postfix &gt;= 2.6) and &quot;connection_reuse&quot; attribute (Postfix &gt;= 3.4) override the &quot;smtp_tls_ciphers&quot;, &quot;smtp_tls_exclude_ciphers&quot;, &quot;smtp_tls_protocols&quot;, and &quot;smtp_tls_connection_reuse&quot; configuration parameters. In the policy table, multiple ciphers, protocols or excluded ciphers must be separated by colons, as attribute values may not contain whitespace or commas. At this level and higher, the optional &quot;servername&quot; attribute (available with Postfix &gt;= 3.4) overrides the global &quot;smtp_tls_servername&quot; parameter, enabling per-destination configuration of the SNI extension sent to the remote SMTP server. The optional &quot;enable_rpk&quot; attribute (Postfix &gt;= 3.9) overrides the main.cf smtp_tls_enable_rpk parameter. When opportunistic TLS handshakes fail, Postfix retries the connection with TLS disabled. This allows mail delivery to sites with non-interoperable TLS implementations.</dd> 
<dt><b>encrypt</b></dt> 
<dd>Mandatory TLS encryption. Mail is delivered only if the remote SMTP server offers STARTTLS and the TLS handshake succeeds. At this level and higher, the optional &quot;protocols&quot; attribute overrides the main.cf smtp_tls_mandatory_protocols parameter, the optional &quot;ciphers&quot; attribute overrides the main.cf smtp_tls_mandatory_ciphers parameter, the optional &quot;exclude&quot; attribute (Postfix &gt;= 2.6) overrides the main.cf smtp_tls_mandatory_exclude_ciphers parameter, and the optional &quot;connection_reuse&quot; attribute (Postfix &gt;= 3.4) overrides the main.cf smtp_tls_connection_reuse parameter. In the policy table, multiple ciphers, protocols or excluded ciphers must be separated by colons, as attribute values may not contain whitespace or commas. The optional &quot;enable_rpk&quot; attribute (Postfix &gt;= 3.9) overrides the main.cf smtp_tls_enable_rpk parameter.</dd> 
<dt><b>dane</b></dt> 
<dd>Opportunistic DANE TLS. The TLS policy for the destination is obtained via TLSA records in DNSSEC. If no TLSA records are found, the effective security level used is may. If TLSA records are found, but none are usable, the effective security level is encrypt. When usable TLSA records are obtained for the remote SMTP server, the server certificate must match the TLSA records. RFC 7672 (DANE) TLS authentication and DNSSEC support is available with Postfix 2.11 and later. The optional &quot;connection_reuse&quot; attribute (Postfix &gt;= 3.4) overrides the main.cf smtp_tls_connection_reuse parameter. When the effective security level used is may, the optional &quot;ciphers&quot;, &quot;exclude&quot;, and &quot;protocols&quot; attributes (Postfix &gt;= 2.6) override the &quot;smtp_tls_ciphers&quot;, &quot;smtp_tls_exclude_ciphers&quot;, and &quot;smtp_tls_protocols&quot; configuration parameters. When the effective security level used is encrypt, the optional &quot;ciphers&quot;, &quot;exclude&quot;, and &quot;protocols&quot; attributes (Postfix &gt;= 2.6) override the &quot;smtp_tls_mandatory_ciphers&quot;, &quot;smtp_tls_mandatory_exclude_ciphers&quot;, and &quot;smtp_tls_mandatory_protocols&quot; configuration parameters.</dd> 
<dt><b>dane-only</b></dt> 
<dd>Mandatory DANE TLS. The TLS policy for the destination is obtained via TLSA records in DNSSEC. If no TLSA records are found, or none are usable, no connection is made to the server. When usable TLSA records are obtained for the remote SMTP server, the server certificate must match the TLSA records. RFC 7672 (DANE) TLS authentication and DNSSEC support is available with Postfix 2.11 and later. The optional &quot;ciphers&quot;, &quot;exclude&quot;, and &quot;protocols&quot; attributes (Postfix &gt;= 2.6) override the &quot;smtp_tls_mandatory_ciphers&quot;, &quot;smtp_tls_mandatory_exclude_ciphers&quot;, and &quot;smtp_tls_mandatory_protocols&quot; configuration parameters. The optional &quot;connection_reuse&quot; attribute (Postfix &gt;= 3.4) overrides the main.cf smtp_tls_connection_reuse parameter.</dd> 
<dt><b>fingerprint</b></dt> 
<dd>Certificate fingerprint verification. Available with Postfix 2.5 and later. At this security level, there are no trusted Certification Authorities. The certificate trust chain, expiration date, ... are not checked. Instead, the optional policy table &quot;match&quot; attribute, or else the main.cf <b>smtp_tls_fingerprint_cert_match</b> parameter, lists the certificate fingerprints or the public key fingerprints (Postfix 2.9 and later) of acceptable server certificates. The digest algorithm used to calculate the fingerprint is selected by the <b>smtp_tls_fingerprint_digest</b> parameter. Multiple fingerprints can be combined with a &quot;|&quot; delimiter in a single match attribute, or multiple match attributes can be employed. The &quot;:&quot; character is not used as a delimiter as it occurs between each pair of fingerprint (hexadecimal) digits. The optional &quot;ciphers&quot;, &quot;exclude&quot;, and &quot;protocols&quot; attributes (Postfix &gt;= 2.6) override the &quot;smtp_tls_mandatory_ciphers&quot;, &quot;smtp_tls_mandatory_exclude_ciphers&quot;, and &quot;smtp_tls_mandatory_protocols&quot; configuration parameters. The optional &quot;connection_reuse&quot; attribute (Postfix &gt;= 3.4) overrides the main.cf smtp_tls_connection_reuse parameter. The optional &quot;enable_rpk&quot; attribute (Postfix &gt;= 3.9) overrides the main.cf smtp_tls_enable_rpk parameter.</dd> 
<dt><b>verify</b></dt> 
<dd>Mandatory TLS verification. Mail is delivered only if the TLS handshake succeeds, the remote SMTP server certificate chain can be validated, and a DNS name in the certificate matches the specified match criteria. At this security level, DNS MX lookups are presumed to be secure enough, and the name verified in the server certificate is potentially obtained via unauthenticated DNS MX lookups. The optional &quot;match&quot; attribute overrides the main.cf smtp_tls_verify_cert_match parameter. In the policy table, multiple match patterns and strategies must be separated by colons. In practice explicit control over matching is more common with the &quot;secure&quot; policy, described below. The optional &quot;ciphers&quot;, &quot;exclude&quot;, and &quot;protocols&quot; attributes (Postfix &gt;= 2.6) override the &quot;smtp_tls_mandatory_ciphers&quot;, &quot;smtp_tls_mandatory_exclude_ciphers&quot;, and &quot;smtp_tls_mandatory_protocols&quot; configuration parameters. With Postfix &gt;= 2.11 the optional &quot;tafile&quot; policy table attribute modifies trust chain verification in the same manner as the &quot;smtp_tls_trust_anchor_file&quot; parameter. The &quot;tafile&quot; attribute may be specified multiple times to load multiple trust-anchor files. The optional &quot;connection_reuse&quot; attribute (Postfix &gt;= 3.4) overrides the main.cf smtp_tls_connection_reuse parameter.</dd> 
<dt><b>secure</b></dt> 
<dd>Secure certificate verification. Mail is delivered only if the TLS handshake succeeds, the remote SMTP server certificate chain can be validated, and a DNS name in the certificate matches the specified match criteria. At this security level, DNS MX lookups, though potentially used to determine the candidate next-hop gateway IP addresses, are <b>not</b> presumed to be secure enough for TLS peername verification. Instead, the default name verified in the server certificate is obtained directly from the next-hop, or is explicitly specified via the optional &quot;match&quot; attribute which overrides the main.cf smtp_tls_secure_cert_match parameter. In the policy table, multiple match patterns and strategies must be separated by colons. The match attribute is most useful when multiple domains are supported by a common server: the policy entries for additional domains specify matching rules for the primary domain certificate. While transport table overrides that route the secondary domains to the primary nexthop also allow secure verification, they risk delivery to the wrong destination when domains change hands or are re-assigned to new gateways. With the &quot;match&quot; attribute approach, routing is not perturbed, and mail is deferred if verification of a new MX host fails. The optional &quot;ciphers&quot;, &quot;exclude&quot;, and &quot;protocols&quot; attributes (Postfix &gt;= 2.6) override the &quot;smtp_tls_mandatory_ciphers&quot;, &quot;smtp_tls_mandatory_exclude_ciphers&quot;, and &quot;smtp_tls_mandatory_protocols&quot; configuration parameters. With Postfix &gt;= 2.11 the &quot;tafile&quot; attribute optionally modifies trust chain verification in the same manner as the &quot;smtp_tls_trust_anchor_file&quot; parameter. The &quot;tafile&quot; attribute may be specified multiple times to load multiple trust-anchor files. The optional &quot;connection_reuse&quot; attribute (Postfix &gt;= 3.4) overrides the main.cf smtp_tls_connection_reuse parameter.</dd>
</dl>
<p>Example:</p>

<pre>/etc/postfix/main.cf:
    smtp_tls_policy_maps = lmdb:/etc/postfix/tls_policy
    # Postfix 2.5 and later.
    #
    # The default digest is sha256 with Postfix &gt;= 3.6 and
    # compatibility level &gt;= 3.
    #
    smtp_tls_fingerprint_digest = sha256</pre>

<pre>/etc/postfix/tls_policy:
    example.edu                 none
    example.mil                 may
    example.gov                 encrypt protocols=TLSv1
    example.com                 verify ciphers=high
    example.net                 secure
    .example.net                secure match=.example.net:example.net
    [mail.example.org]:587      secure match=nexthop
    # Postfix 2.5 and later
    [thumb.example.org]          fingerprint
        match=b6:b4:72:34:e2:59:cd:...:c2:ca:63:0d:4d:cc:2c:7d:84:de:e6:2f
        match=51:e9:af:2e:1e:40:1f:...:64:0a:30:35:2d:09:16:31:5a:eb:82:76</pre>
<p>Instead of lmdb:, some systems use cdb:, hash:, or dbm:.</p>
<p><b>Note:</b> The &quot;hostname&quot; strategy if listed in a non-default setting of smtp_tls_secure_cert_match or in the &quot;match&quot; attribute in the policy table can render the &quot;secure&quot; level vulnerable to DNS forgery. Do not use the &quot;hostname&quot; strategy for secure-channel configurations in environments where DNS security is not assured.</p>
<p>Execute the command &quot;postmap /etc/postfix/tls_policy&quot; after you change the tls_policy file, to (re)build a default-type indexed file. Execute &quot;postmap <i>type</i>:/etc/postfix/tls_policy&quot; to specify an explicit type.</p>
<p>The default indexed file type is configured with the default_database_type parameter. To list available explicit types, execute the command &quot;postconf -m&quot;.</p>
<p>Configuration changes will become visible after a minute or so. Use &quot;postfix reload&quot; to eliminate the delay.</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>smtp_tls_protocols (default: see 'postconf -d' output)</h2>
<p>TLS protocols that the Postfix SMTP client will use with opportunistic TLS encryption. In main.cf the values are separated by whitespace, commas or colons. In the policy table &quot;protocols&quot; attribute (see smtp_tls_policy_maps) the only valid separator is colon. An empty value means allow all protocols.</p>
<p>The valid protocol names (see <b>SSL_get_version</b>(3)) are &quot;SSLv2&quot;, &quot;SSLv3&quot;, &quot;TLSv1&quot;, &quot;TLSv1.1&quot;, &quot;TLSv1.2&quot; and &quot;TLSv1.3&quot;. Starting with Postfix 3.6, the default value is &quot;&gt;=TLSv1&quot;, which sets TLS 1.0 as the lowest supported TLS protocol version (see below). Older releases use the &quot;!&quot; exclusion syntax, also described below.</p>
<p>As of Postfix 3.6, the preferred way to limit the range of acceptable protocols is to set the lowest acceptable TLS protocol version and/or the highest acceptable TLS protocol version. To set the lower bound include an element of the form: &quot;&gt;=<i>version</i>&quot; where <i>version</i> is either one of the TLS protocol names listed above, or a hexadecimal number corresponding to the desired TLS protocol version (0301 for TLS 1.0, 0302 for TLS 1.1, etc.). For the upper bound, use &quot;&lt;=<i>version</i>&quot;. There must be no whitespace between the &quot;&gt;=&quot; or &quot;&lt;=&quot; symbols and the protocol name or number.</p>
<p>Hexadecimal protocol numbers make it possible to specify protocol bounds for TLS versions that are known to OpenSSL, but might not be known to Postfix. They cannot be used with the legacy exclusion syntax. Leading &quot;0&quot; or &quot;0x&quot; prefixes are supported, but not required. Therefore, &quot;301&quot;, &quot;0301&quot;, &quot;0x301&quot; and &quot;0x0301&quot; are all equivalent to &quot;TLSv1&quot;. Hexadecimal versions unknown to OpenSSL will fail to set the upper or lower bound, and a warning will be logged. Hexadecimal versions should only be used when Postfix is linked with some future version of OpenSSL that supports TLS 1.4 or later, but Postfix does not yet support a symbolic name for that protocol version.</p>
<p>Hexadecimal example (Postfix &gt;= 3.6):</p>

<pre># Allow only TLS 1.0 through (hypothetical) TLS 1.4, once supported
# in some future version of OpenSSL (presently a warning is logged).
smtp_tls_protocols = &gt;=TLSv1, &lt;=0305
# Allow only TLS 1.0 and up:
smtp_tls_protocols = &gt;=0x0301</pre><p>With Postfix &lt; 3.6 there is no support for a minimum or maximum version, and the protocol range is configured via protocol exclusions. To require at least TLS 1.0, set &quot;smtp_tls_protocols = !SSLv2, !SSLv3&quot;. Listing the protocols to include, rather than protocols to exclude, is supported, but not recommended. The exclusion form more accurately matches the underlying OpenSSL interface.</p>
<p>When using the exclusion syntax, take care to ensure that the range of protocols advertised by an SSL/TLS client is contiguous. When a protocol version is enabled, disabling any higher version implicitly disables all versions above that higher version. Thus, for example:</p>

<pre>smtp_tls_protocols = !SSLv2, !SSLv3, !TLSv1.1</pre><p><br/>
also disables any protocols version higher than TLSv1.1 leaving only &quot;TLSv1&quot; enabled.</p><p>Support for &quot;TLSv1.3&quot; was introduced in OpenSSL 1.1.1. Disabling this protocol via &quot;!TLSv1.3&quot; is supported since Postfix 3.4 (or patch releases &gt;= 3.0.14, 3.1.10, 3.2.7 and 3.3.2).</p>
<p>Example:</p>

<pre># Preferred syntax with Postfix &gt;= 3.6:
smtp_tls_protocols = &gt;=TLSv1, &lt;=TLSv1.3
# Legacy syntax:
smtp_tls_protocols = !SSLv2, !SSLv3</pre>
<p>This feature is available in Postfix 2.6 and later.</p> <h2>smtp_tls_scert_verifydepth (default: 9)</h2>
<p>The verification depth for remote SMTP server certificates. A depth of 1 is sufficient if the issuing CA is listed in a local CA file.</p>
<p>The default verification depth is 9 (the OpenSSL default) for compatibility with earlier Postfix behavior. Prior to Postfix 2.5, the default value was 5, but the limit was not actually enforced. If you have set this to a lower non-default value, certificates with longer trust chains may now fail to verify. Certificate chains with 1 or 2 CAs are common, deeper chains are more rare and any number between 5 and 9 should suffice in practice. You can choose a lower number if, for example, you trust certificates directly signed by an issuing CA but not any CAs it delegates to.</p>
<p>This feature is available in Postfix 2.2 and later.</p> <h2>smtp_tls_secure_cert_match (default: nexthop, dot-nexthop)</h2>
<p>How the Postfix SMTP client verifies the server certificate peername for the &quot;secure&quot; TLS security level. In a &quot;secure&quot; TLS policy table ($smtp_tls_policy_maps) entry the optional &quot;match&quot; attribute overrides this main.cf setting.</p>
<p>This parameter specifies one or more patterns or strategies separated by commas, whitespace or colons. In the policy table the only valid separator is the colon character.</p>
<p>For a description of the pattern and strategy syntax see the smtp_tls_verify_cert_match parameter. The &quot;hostname&quot; strategy should be avoided in this context, as in the absence of a secure global DNS, using the results of MX lookups in certificate verification is not immune to active (man-in-the-middle) attacks on DNS.</p>
<p>Sample main.cf setting:</p>

<pre>smtp_tls_secure_cert_match = nexthop</pre><p>Sample policy table override:</p>

<pre>example.net     secure match=example.com:.example.com
.example.net    secure match=example.com:.example.com</pre><p>This feature is available in Postfix 2.3 and later.</p> <h2>smtp_tls_security_level (default: Postfix &gt;= 3.11: may; Postfix &lt; 3.11: empty)</h2>
<p>The default SMTP TLS security level for the Postfix SMTP client. When a non-empty value is specified, this overrides the obsolete parameters smtp_use_tls, smtp_enforce_tls, and smtp_tls_enforce_peername; when no value is specified for those obsolete parameters, the default SMTP TLS security level is may (compatibility_level &gt;= 3.11) or none (compatibility_level &lt; 3.11).</p>
<p>Specify one of the following security levels:</p>
<dl> 
<dt><b>none</b></dt> 
<dd>No TLS. TLS will not be used unless enabled for specific destinations via smtp_tls_policy_maps.</dd> 
<dt><b>may</b></dt> 
<dd>Opportunistic TLS. Use TLS if this is supported by the remote SMTP server, otherwise use plaintext; after a failed TLS handshake or TLS session, fall back to plaintext if the message has spent minimal_backoff_time in the mail queue. Since sending in the clear is acceptable, demanding stronger than default TLS security merely reduces interoperability. The &quot;smtp_tls_ciphers&quot; and &quot;smtp_tls_protocols&quot; (Postfix &gt;= 2.6) configuration parameters provide control over the protocols and cipher grade used with opportunistic TLS. With earlier releases the opportunistic TLS cipher grade is always &quot;export&quot; and no protocols are disabled. When TLS handshakes fail, the connection is retried with TLS disabled. This allows mail delivery to sites with non-interoperable TLS implementations.</dd> 
<dt><b>encrypt</b></dt> 
<dd>Mandatory TLS encryption. Since a minimum level of security is intended, it is reasonable to be specific about sufficiently secure protocol versions and ciphers. At this security level and higher, the main.cf parameters smtp_tls_mandatory_protocols and smtp_tls_mandatory_ciphers specify the TLS protocols and minimum cipher grade which the administrator considers secure enough for mandatory encrypted sessions. This security level is not an appropriate default for systems delivering mail to the Internet.</dd> 
<dt><b>dane</b></dt> 
<dd>Opportunistic DANE TLS. At this security level, the TLS policy for the destination is obtained via DNSSEC. For TLSA policy to be in effect, the destination domain's containing DNS zone must be signed and the Postfix SMTP client's operating system must be configured to send its DNS queries to a recursive DNS nameserver that is able to validate the signed records. Each MX host's DNS zone should also be signed, and should publish DANE TLSA (RFC 7672) records that specify how that MX host's TLS certificate is to be verified. TLSA records do not preempt the normal SMTP MX host selection algorithm, if some MX hosts support TLSA and others do not, TLS security will vary from delivery to delivery. It is up to the domain owner to configure their MX hosts and their DNS sensibly. To configure the Postfix SMTP client for DNSSEC lookups see the documentation for the smtp_dns_support_level main.cf parameter. When DNSSEC-validated TLSA records are not found the effective tls security level is &quot;may&quot;. When TLSA records are found, but are all unusable the effective security level is &quot;encrypt&quot;. For purposes of protocol and cipher selection, the &quot;dane&quot; security level is treated like a &quot;mandatory&quot; TLS security level, and weak ciphers and protocols are disabled. Since DANE authenticates server certificates the &quot;aNULL&quot; cipher-suites are transparently excluded at this level, no need to configure this manually. RFC 7672 (DANE) TLS authentication is available with Postfix 2.11 and later.</dd> 
<dt><b>dane-only</b></dt> 
<dd>Mandatory DANE TLS. This is just like &quot;dane&quot; above, but DANE TLSA authentication is required. There is no fallback to &quot;may&quot; or &quot;encrypt&quot; when TLSA records are missing or unusable. RFC 7672 (DANE) TLS authentication is available with Postfix 2.11 and later.</dd> 
<dt><b>fingerprint</b></dt> 
<dd>Certificate fingerprint verification. At this security level, there are no trusted Certification Authorities. The certificate trust chain, expiration date, etc., are not checked. Instead, the <b>smtp_tls_fingerprint_cert_match</b> parameter lists the certificate fingerprint or public key fingerprint (Postfix 2.9 and later) of the valid server certificate. The digest algorithm used to calculate the fingerprint is selected by the <b>smtp_tls_fingerprint_digest</b> parameter. Available with Postfix 2.5 and later.</dd> 
<dt><b>verify</b></dt> 
<dd>Mandatory TLS verification. At this security level, DNS MX lookups are trusted to be secure enough, and the name verified in the server certificate is usually obtained indirectly via unauthenticated DNS MX lookups. The smtp_tls_verify_cert_match parameter controls how the server name is verified. In practice explicit control over matching is more common at the &quot;secure&quot; level, described below. This security level is not an appropriate default for systems delivering mail to the Internet.</dd> 
<dt><b>secure</b></dt> 
<dd>Secure-channel TLS. At this security level, DNS MX lookups, though potentially used to determine the candidate next-hop gateway IP addresses, are <b>not</b> trusted to be secure enough for TLS peername verification. Instead, the default name verified in the server certificate is obtained from the next-hop domain as specified in the smtp_tls_secure_cert_match configuration parameter. The default matching rule is that a server certificate matches when its name is equal to or is a sub-domain of the nexthop domain. This security level is not an appropriate default for systems delivering mail to the Internet.</dd>
</dl>
<p>Examples:</p>

<pre># No TLS. Formerly: smtp_use_tls=no and smtp_enforce_tls=no.
smtp_tls_security_level = none</pre>

<pre># Opportunistic TLS.
smtp_tls_security_level = may
# Do not tweak opportunistic ciphers or protocols unless it is essential
# to do so (if a security vulnerability is found in the SSL library that
# can be mitigated by disabling a particular protocol or raising the
# cipher grade).
smtp_tls_ciphers = medium
smtp_tls_protocols = &gt;=TLSv1
# Legacy (Postfix &lt; 3.6) syntax:
smtp_tls_protocols = !SSLv2, !SSLv3</pre>

<pre># Mandatory (high-grade) TLS encryption.
smtp_tls_security_level = encrypt
smtp_tls_mandatory_ciphers = high</pre>

<pre># Authenticated TLS 1.2 or better matching the nexthop domain or a
# subdomain.
smtp_tls_security_level = secure
smtp_tls_mandatory_ciphers = high
smtp_tls_mandatory_protocols = &gt;=TLSv1.2
smtp_tls_secure_cert_match = nexthop, dot-nexthop</pre>

<pre># Certificate fingerprint verification (Postfix &gt;= 2.5).
# The CA-less &quot;fingerprint&quot; security level only scales to a limited
# number of destinations. As a global default rather than a per-site
# setting, this is practical only when mail for all recipients is sent
# to a central mail hub.
relayhost = [mailhub.example.com]
smtp_tls_security_level = fingerprint
smtp_tls_mandatory_protocols = &gt;=TLSv1.2
smtp_tls_mandatory_ciphers = high
smtp_tls_fingerprint_cert_match =
    3D:95:34:51:...:40:99:C0:C1
    EC:3B:2D:B0:...:A3:9D:72:F6</pre>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>smtp_tls_servername (default: empty)</h2>
<p>Optional name to send to the remote SMTP server in the TLS Server Name Indication (SNI) extension. The SNI extension is always on when DANE is used to authenticate the server, and in that case the SNI name sent is the one required by RFC7672 and this parameter is ignored.</p>
<p>Some SMTP servers use the received SNI name to select an appropriate certificate chain to present to the client. While this may improve interoperability with such servers, it may reduce interoperability with other servers that choose to abort the connection when they don't have a certificate chain configured for the requested name. Such servers should select a default certificate chain and continue the handshake, but some may not. Therefore, absent DANE, no SNI name is sent by default.</p>
<p>The SNI name must be either a valid DNS hostname, or else one of the special values <b>hostname</b> or <b>nexthop</b>, which select either the remote hostname or the nexthop domain respectively. DNS names for SNI must be in A-label (punycode) form. Invalid DNS names log a configuration error warning and mail delivery is deferred.</p>
<p>Except when using a relayhost to forward all email, the only sensible non-empty main.cf setting for this parameter is <b>hostname</b>. Other non-empty values are only practical on a per-destination basis via the <b>servername</b> attribute of the Postfix TLS policy table. When in doubt, leave this parameter empty, and configure per-destination SNI as needed.</p>
<p>This feature is available in Postfix 3.4 and later.</p> <h2>smtp_tls_session_cache_database (default: empty)</h2>
<p>Name of the file containing the optional Postfix SMTP client TLS session cache. Specify a database type that supports enumeration, such as <b>lmdb</b> or <b>btree</b>; there is no need to support concurrent access. The file is created if it does not exist. The <b><a href="/docs/linux/man/8-smtp/">smtp</a></b>(8) daemon does not use this parameter directly, rather the cache is implemented indirectly in the <b><a href="/docs/linux/man/8-tlsmgr/">tlsmgr</a></b>(8) daemon. This means that per-smtp-instance master.cf overrides of this parameter are not effective. Note that each of the cache databases supported by <b><a href="/docs/linux/man/8-tlsmgr/">tlsmgr</a></b>(8) daemon: $smtpd_tls_session_cache_database, $smtp_tls_session_cache_database (and with Postfix 2.3 and later $lmtp_tls_session_cache_database), needs to be stored separately. It is not at this time possible to store multiple caches in a single database.</p>
<p>Note: <b>dbm</b> databases are not suitable. TLS session objects are too large.</p>
<p>As of version 2.5, Postfix no longer uses root privileges when opening this file. The file should now be stored under the Postfix-owned data_directory. As a migration aid, an attempt to open the file under a non-Postfix directory is redirected to the Postfix-owned data_directory, and a warning is logged.</p>
<p>Example:</p>

<pre>smtp_tls_session_cache_database = lmdb:/var/lib/postfix/smtp_scache
smtp_tls_session_cache_database = btree:/var/lib/postfix/smtp_scache</pre>
<p>This feature is available in Postfix 2.2 and later.</p> <h2>smtp_tls_session_cache_timeout (default: 3600s)</h2>
<p>The expiration time of Postfix SMTP client TLS session cache information. A cache cleanup is performed periodically every $smtp_tls_session_cache_timeout seconds. As with $smtp_tls_session_cache_database, this parameter is implemented in the <b><a href="/docs/linux/man/8-tlsmgr/">tlsmgr</a></b>(8) daemon and therefore per-smtp-instance master.cf overrides are not possible.</p>
<p>As of Postfix 2.11 this setting cannot exceed 100 days. If set &lt;= 0, session caching is disabled. If set to a positive value less than 2 minutes, the minimum value of 2 minutes is used instead.</p>
<p>Specify a non-zero time value (an integral value plus an optional one-letter suffix that specifies the time unit). Time units: s (seconds), m (minutes), h (hours), d (days), w (weeks). The default time unit is s (seconds).</p>
<p>This feature is available in Postfix 2.2 and later.</p> <h2>smtp_tls_trust_anchor_file (default: empty)</h2>
<p>Zero or more PEM-format files with trust-anchor certificates and/or public keys. If the parameter is not empty the root CAs in CAfile and CApath are no longer trusted. Rather, the Postfix SMTP client will only trust certificate-chains signed by one of the trust-anchors contained in the chosen files. The specified trust-anchor certificates and public keys are not subject to expiration, and need not be (self-signed) root CAs. They may, if desired, be intermediate certificates. Therefore, these certificates also may be found &quot;in the middle&quot; of the trust chain presented by the remote SMTP server, and any untrusted issuing parent certificates will be ignored. Specify a list of pathnames separated by comma or whitespace.</p>
<p>Whether specified in main.cf, or on a per-destination basis, the trust-anchor PEM file must be accessible to the Postfix SMTP client in the chroot jail if applicable. The trust-anchor file should contain only certificates and public keys, no private key material, and must be readable by the non-privileged $mail_owner user. This allows destinations to be bound to a set of specific CAs or public keys without trusting the same CAs for all destinations.</p>
<p>The main.cf parameter supports single-purpose Postfix installations that send mail to a fixed set of SMTP peers. At most sites, if trust-anchor files are used at all, they will be specified on a per-destination basis via the &quot;tafile&quot; attribute of the &quot;verify&quot; and &quot;secure&quot; levels in smtp_tls_policy_maps.</p>
<p>The underlying mechanism is in support of RFC 7672 (DANE TLSA), which defines mechanisms for an SMTP client MTA to securely determine server TLS certificates via DNS.</p>
<p>If you want your trust anchors to be public keys, with OpenSSL you can extract a single PEM public key from a PEM X.509 file containing a single certificate, as follows:</p>

<pre>$ openssl x509 -in cert.pem -out ta-key.pem -noout -pubkey</pre><p>This feature is available in Postfix 2.11 and later.</p> <h2>smtp_tls_verify_cert_match (default: hostname)</h2>
<p>How the Postfix SMTP client verifies the server certificate peername for the &quot;verify&quot; TLS security level. In a &quot;verify&quot; TLS policy table ($smtp_tls_policy_maps) entry the optional &quot;match&quot; attribute overrides this main.cf setting.</p>
<p>This parameter specifies one or more patterns or strategies separated by commas, whitespace or colons. In the policy table the only valid separator is the colon character.</p>
<p>Patterns specify domain names, or domain name suffixes:</p>
<dl> 
<dt><i>example.com</i></dt> 
<dd>Match the <i>example.com</i> domain, i.e. one of the names in the server certificate must be <i>example.com</i>. Upper and lower case distinctions are ignored.</dd> 
<dt><i>.example.com</i></dt> 
<dd>Match subdomains of the <i>example.com</i> domain, i.e. match a name in the server certificate that consists of a non-zero number of labels followed by a <i>.example.com</i> suffix. Case distinctions are ignored.</dd>
</dl>
<p>Strategies specify a transformation from the next-hop domain to the expected name in the server certificate:</p>
<dl> 
<dt>nexthop</dt> 
<dd>Match against the next-hop domain, which is either the recipient domain, or the transport next-hop configured for the domain stripped of any optional socket type prefix, enclosing square brackets and trailing port. When MX lookups are not suppressed, this is the original nexthop domain prior to the MX lookup, not the result of the MX lookup. For LMTP delivery via UNIX-domain sockets, the verified next-hop name is $myhostname. This strategy is suitable for use with the &quot;secure&quot; policy. Case is ignored.</dd> 
<dt>dot-nexthop</dt> 
<dd>As above, but match server certificate names that are subdomains of the next-hop domain. Case is ignored.</dd> 
<dt>hostname</dt> 
<dd>Match against the hostname of the server, often obtained via an unauthenticated DNS MX lookup. For LMTP delivery via UNIX-domain sockets, the verified name is $myhostname. This matches the verification strategy of the &quot;MUST&quot; keyword in the obsolete smtp_tls_per_site table, and is suitable for use with the &quot;verify&quot; security level. When the next-hop name is enclosed in square brackets to suppress MX lookups, the &quot;hostname&quot; strategy is the same as the &quot;nexthop&quot; strategy. Case is ignored.</dd>
</dl>
<p>Sample main.cf setting:</p>

<pre>smtp_tls_verify_cert_match = hostname, nexthop, dot-nexthop</pre>
<p>Sample policy table override:</p>

<pre>example.com     verify  match=hostname:nexthop
.example.com    verify  match=example.com:.example.com:hostname</pre>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>smtp_tls_wrappermode (default: no)</h2>
<p>Request that the Postfix SMTP client connects using the SUBMISSIONS (formerly called SMTPS) protocol instead of using the STARTTLS command.</p>
<p>This mode requires &quot;smtp_tls_security_level = encrypt&quot; or stronger.</p>
<p>Example: deliver all remote mail via a provider's submissions service at &quot;mail.example.com&quot;.</p>

<pre>/etc/postfix/main.cf:
    # Client-side SUBMISSIONS requires &quot;encrypt&quot; or stronger.
    smtp_tls_security_level = encrypt
    smtp_tls_wrappermode = yes
    # The [] suppress MX lookups.
    relayhost = [mail.example.com]:submissions</pre>
<p>More examples are in TLS_README, including examples for older Postfix versions.</p>
<p>This feature is available in Postfix 3.0 and later.</p> <h2>smtp_tlsrpt_enable (default: no)</h2>
<p>Enable support for RFC 8460 TLSRPT notifications. A mail receiving domain can publish a TLSRPT policy in DNS, to request periodic summaries of successful and failed SMTP over TLS connections to their MX servers. This feature requires that Postfix is built with a TLSRPT supporting library.</p>
<p>See TLSRPT_README for configuration examples and additional requirements for MTA-STS smtp_tls_policy_maps plugins.</p>
<p>This feature is available in Postfix &gt;= 3.10.</p> <h2>smtp_tlsrpt_skip_reused_handshakes (default: Postfix &gt;= 3.11: no, Postfix 3.10: yes)</h2>
<p>When set to &quot;yes&quot;, report the TLSRPT status only for &quot;new&quot; TLS sessions. When set to &quot;no&quot;, also report the TLSRPT status for TLS protocol handshakes that reuse a previously-negotiated TLS session.</p>
<p>Note: if an SMTP over TLS connection is reused, there is no second etc. TLS handshake to report.</p>
<p>This feature is available in Postfix &gt;= 3.10.</p> <h2>smtp_tlsrpt_socket_name (default: empty)</h2>
<p>The pathname of a UNIX-domain datagram socket that is managed by a local TLSRPT reporting service. This parameter must specify a pathname (absolute, or relative to $queue_directory) when &quot;smtp_tlsrpt_enable = yes&quot;.</p>
<p>See TLSRPT_README for configuration examples and additional requirements for MTA-STS smtp_tls_policy_maps plugins.</p>
<p>This feature is available in Postfix &gt;= 3.10.</p> <h2>smtp_use_tls (default: no)</h2>
<p>Opportunistic mode: use TLS when a remote SMTP server announces STARTTLS support, otherwise send the mail in the clear. Beware: some SMTP servers offer STARTTLS even if it is not configured. With Postfix &lt; 2.3, if the TLS handshake fails, and no other server is available, delivery is deferred and mail stays in the queue. If this is a concern for you, use the smtp_tls_per_site feature instead.</p>
<p>This feature is available in Postfix 2.2 and later. With Postfix 2.3 and later use smtp_tls_security_level instead.</p> <h2>smtp_xforward_timeout (default: 300s)</h2>
<p>The Postfix SMTP client time limit for sending the XFORWARD command, and for receiving the remote SMTP server response.</p>
<p>Specify a non-zero time value (an integral value plus an optional one-letter suffix that specifies the time unit). Time units: s (seconds), m (minutes), h (hours), d (days), w (weeks). The default time unit is s (seconds).</p>
<p>This feature is available in Postfix 2.1 and later.</p> <h2>smtpd_authorized_verp_clients (default: $authorized_verp_clients)</h2>
<p>What remote SMTP clients are allowed to specify the XVERP command. This command requests that mail be delivered one recipient at a time with a per recipient return address.</p>
<p>By default, no clients are allowed to specify XVERP.</p>
<p>This parameter was renamed with Postfix version 2.1. The default value is backwards compatible with Postfix version 2.0.</p>
<p>Specify a list of network/netmask patterns, separated by commas and/or whitespace. The mask specifies the number of bits in the network part of a host address. You can also specify hostnames or .domain names (the initial dot causes the domain to match any name below it), &quot;/file/name&quot; or &quot;type:table&quot; patterns. A &quot;/file/name&quot; pattern is replaced by its contents; a &quot;type:table&quot; lookup table is matched when a table entry matches a lookup string (the lookup result is ignored). Continue long lines by starting the next line with whitespace. Specify &quot;!pattern&quot; to exclude an address or network block from the list. The form &quot;!/file/name&quot; is supported only in Postfix version 2.4 and later.</p>
<p>Note: IP version 6 address information must be specified inside [] in the smtpd_authorized_verp_clients value, and in files specified with &quot;/file/name&quot;. IP version 6 addresses contain the &quot;:&quot; character, and would otherwise be confused with a &quot;type:table&quot; pattern.</p> <h2>smtpd_authorized_xclient_hosts (default: empty)</h2>
<p>What remote SMTP clients are allowed to use the XCLIENT feature. This command overrides remote SMTP client information that is used for access control. Typical use is for SMTP-based content filters, fetchmail-like programs, or SMTP server access rule testing. See the XCLIENT_README document for details.</p>
<p>This feature is available in Postfix 2.1 and later.</p>
<p>By default, no clients are allowed to specify XCLIENT.</p>
<p>Specify a list of network/netmask patterns, separated by commas and/or whitespace. The mask specifies the number of bits in the network part of a host address. You can also specify hostnames or .domain names (the initial dot causes the domain to match any name below it), &quot;/file/name&quot; or &quot;type:table&quot; patterns. A &quot;/file/name&quot; pattern is replaced by its contents; a &quot;type:table&quot; lookup table is matched when a table entry matches a lookup string (the lookup result is ignored). Continue long lines by starting the next line with whitespace. Specify &quot;!pattern&quot; to exclude an address or network block from the list. The form &quot;!/file/name&quot; is supported only in Postfix version 2.4 and later.</p>
<p>Note: IP version 6 address information must be specified inside [] in the smtpd_authorized_xclient_hosts value, and in files specified with &quot;/file/name&quot;. IP version 6 addresses contain the &quot;:&quot; character, and would otherwise be confused with a &quot;type:table&quot; pattern.</p> <h2>smtpd_authorized_xforward_hosts (default: empty)</h2>
<p>What remote SMTP clients are allowed to use the XFORWARD feature. This command forwards information that is used to improve logging after SMTP-based content filters. See the XFORWARD_README document for details.</p>
<p>This feature is available in Postfix 2.1 and later.</p>
<p>By default, no clients are allowed to specify XFORWARD.</p>
<p>Specify a list of network/netmask patterns, separated by commas and/or whitespace. The mask specifies the number of bits in the network part of a host address. You can also specify hostnames or .domain names (the initial dot causes the domain to match any name below it), &quot;/file/name&quot; or &quot;type:table&quot; patterns. A &quot;/file/name&quot; pattern is replaced by its contents; a &quot;type:table&quot; lookup table is matched when a table entry matches a lookup string (the lookup result is ignored). Continue long lines by starting the next line with whitespace. Specify &quot;!pattern&quot; to exclude an address or network block from the list. The form &quot;!/file/name&quot; is supported only in Postfix version 2.4 and later.</p>
<p>Note: IP version 6 address information must be specified inside [] in the smtpd_authorized_xforward_hosts value, and in files specified with &quot;/file/name&quot;. IP version 6 addresses contain the &quot;:&quot; character, and would otherwise be confused with a &quot;type:table&quot; pattern.</p> <h2>smtpd_banner (default: $myhostname ESMTP $mail_name)</h2>
<p>The text that follows the 220 status code in the SMTP greeting banner. Some people like to see the mail version advertised. By default, Postfix shows no version.</p>
<p>You MUST specify $myhostname at the start of the text. This is required by the SMTP protocol.</p>
<p>Example:</p>

<pre>smtpd_banner = $myhostname ESMTP $mail_name ($mail_version)</pre> <h2>smtpd_client_auth_rate_limit (default: 0)</h2>
<p>The maximal number of AUTH commands that any client is allowed to send to this service per time unit, regardless of whether or not Postfix actually accepts those commands. The time unit is specified with the anvil_rate_time_unit configuration parameter.</p>
<p>By default, there is no limit on the number of AUTH commands that a client may send.</p>
<p>To disable this feature, specify a limit of 0.</p>
<p>WARNING: The purpose of this feature is to limit abuse. It must not be used to regulate legitimate mail traffic.</p>
<p>This feature is available in Postfix 3.1 and later.</p> <h2>smtpd_client_connection_count_limit (default: 50)</h2>
<p>How many simultaneous connections any client is allowed to make to this service. By default, the limit is set to half the default process limit value.</p>
<p>To disable this feature, specify a limit of 0.</p>
<p>WARNING: The purpose of this feature is to limit abuse. It must not be used to regulate legitimate mail traffic.</p>
<p>This feature is available in Postfix 2.2 and later.</p> <h2>smtpd_client_connection_limit_exceptions (default: $mynetworks)</h2>
<p>Renamed to smtpd_client_event_limit_exceptions in Postfix 2.2.</p> <h2>smtpd_client_connection_rate_limit (default: 0)</h2>
<p>The maximal number of connection attempts any client is allowed to make to this service per time unit. The time unit is specified with the anvil_rate_time_unit configuration parameter.</p>
<p>By default, a client can make as many connections per time unit as Postfix can accept.</p>
<p>To disable this feature, specify a limit of 0.</p>
<p>WARNING: The purpose of this feature is to limit abuse. It must not be used to regulate legitimate mail traffic.</p>
<p>This feature is available in Postfix 2.2 and later.</p>
<p>Example:</p>

<pre>smtpd_client_connection_rate_limit = 1000</pre> <h2>smtpd_client_event_limit_exceptions (default: $mynetworks)</h2>
<p>Clients that are excluded from smtpd_client_*_count/rate_limit restrictions. See the mynetworks parameter description for the parameter value syntax.</p>
<p>By default, clients in trusted networks are excluded. Specify a list of network blocks, hostnames or .domain names (the initial dot causes the domain to match any name below it).</p>
<p>Note: IP version 6 address information must be specified inside [] in the smtpd_client_event_limit_exceptions value, and in files specified with &quot;/file/name&quot;. IP version 6 addresses contain the &quot;:&quot; character, and would otherwise be confused with a &quot;type:table&quot; pattern.</p>
<p>Pattern matching of domain names is controlled by the presence or absence of &quot;smtpd_client_event_limit_exceptions&quot; in the parent_domain_matches_subdomains parameter value (Postfix 3.0 and later).</p>
<p>This feature is available in Postfix 2.2 and later.</p> <h2>smtpd_client_ipv4_prefix_length (default: 32)</h2>
<p>Aggregate smtpd_client_*_count and smtpd_client_*_rate statistics by IPv4 network blocks with the specified network prefix. Aggregation uses fewer <b><a href="/docs/linux/man/8-anvil/">anvil</a></b>(8) resources to maintain counters. By default, aggregation is disabled for IPv4.</p>
<p>This feature is available in Postfix 3.8 and later.</p> <h2>smtpd_client_ipv6_prefix_length (default: 84)</h2>
<p>Aggregate smtpd_client_*_count and smtpd_client_*_rate statistics by IPv6 network blocks with the specified network prefix. Aggregation uses fewer the <b><a href="/docs/linux/man/8-anvil/">anvil</a></b>(8) resources to maintain counters. By default, aggregation is enabled for IPv6.</p>
<p>This feature is available in Postfix 3.8 and later.</p> <h2>smtpd_client_message_rate_limit (default: 0)</h2>
<p>The maximal number of message delivery requests that any client is allowed to make to this service per time unit, regardless of whether or not Postfix actually accepts those messages. The time unit is specified with the anvil_rate_time_unit configuration parameter.</p>
<p>By default, a client can send as many message delivery requests per time unit as Postfix can accept.</p>
<p>To disable this feature, specify a limit of 0.</p>
<p>WARNING: The purpose of this feature is to limit abuse. It must not be used to regulate legitimate mail traffic.</p>
<p>This feature is available in Postfix 2.2 and later.</p>
<p>Example:</p>

<pre>smtpd_client_message_rate_limit = 1000</pre> <h2>smtpd_client_new_tls_session_rate_limit (default: 0)</h2>
<p>The maximal number of new (i.e., uncached) TLS sessions that a remote SMTP client is allowed to negotiate with this service per time unit. The time unit is specified with the anvil_rate_time_unit configuration parameter.</p>
<p>By default, a remote SMTP client can negotiate as many new TLS sessions per time unit as Postfix can accept.</p>
<p>To disable this feature, specify a limit of 0. Otherwise, specify a limit that is at least the per-client concurrent session limit, or else legitimate client sessions may be rejected.</p>
<p>WARNING: The purpose of this feature is to limit abuse. It must not be used to regulate legitimate mail traffic.</p>
<p>This feature is available in Postfix 2.3 and later.</p>
<p>Example:</p>

<pre>smtpd_client_new_tls_session_rate_limit = 100</pre> <h2>smtpd_client_port_logging (default: no)</h2>
<p>Enable logging of the remote SMTP client port in addition to the hostname and IP address. The logging format is &quot;host[address]:port&quot;.</p>
<p>This feature is available in Postfix 2.5 and later.</p> <h2>smtpd_client_recipient_rate_limit (default: 0)</h2>
<p>The maximal number of recipient addresses that any client is allowed to send to this service per time unit, regardless of whether or not Postfix actually accepts those recipients. The time unit is specified with the anvil_rate_time_unit configuration parameter.</p>
<p>By default, a client can send as many recipient addresses per time unit as Postfix can accept.</p>
<p>To disable this feature, specify a limit of 0.</p>
<p>WARNING: The purpose of this feature is to limit abuse. It must not be used to regulate legitimate mail traffic.</p>
<p>This feature is available in Postfix 2.2 and later.</p>
<p>Example:</p>

<pre>smtpd_client_recipient_rate_limit = 1000</pre> <h2>smtpd_client_restrictions (default: empty)</h2>
<p>Optional restrictions that the Postfix SMTP server applies in the context of a client connection request. See SMTPD_ACCESS_README, section &quot;Delayed evaluation of SMTP access restriction lists&quot; for a discussion of evaluation context and time.</p>
<p>The default is to allow all connection requests.</p>
<p>Specify a list of restrictions, separated by commas and/or whitespace. Continue long lines by starting the next line with whitespace. Restrictions are applied in the order as specified; the first restriction that matches wins.</p>
<p>The following restrictions are specific to client hostname or client network address information.</p>
<dl> 
<dt><b>check_ccert_access </b><i>type:table</i></dt> 
<dd>By default use the remote SMTP client certificate fingerprint or the public key fingerprint (Postfix 2.9 and later) as the lookup key for the specified <b><a href="/docs/linux/man/5-access/">access</a></b>(5) database; with Postfix version 2.2, also require that the remote SMTP client certificate is verified successfully. The fingerprint digest algorithm is configurable via the smtpd_tls_fingerprint_digest parameter (hard-coded as md5 prior to Postfix version 2.5). This feature requires &quot;smtpd_tls_ask_ccert = yes&quot; and is available with Postfix version 2.2 and later. <br/> The default algorithm is <b>sha256</b> with Postfix &gt;= 3.6 and the <b>compatibility_level</b> set to 3.6 or higher. With Postfix &lt;= 3.5, the default algorithm is <b>md5</b>. The best-practice algorithm is now <b>sha256</b>. Recent advances in hash function cryptanalysis have led to md5 and sha1 being deprecated in favor of sha256. However, as long as there are no known &quot;second pre-image&quot; attacks against the older algorithms, their use in this context, though not recommended, is still likely safe. <br/> Alternatively, check_ccert_access accepts an explicit search order (Postfix 3.5 and later). The default search order as described above corresponds with: <br/> check_ccert_access { type:table, { search_order = cert_fingerprint, pubkey_fingerprint } } <br/> The commas are optional.</dd> 
<dt><b>check_client_access </b><i>type:table</i></dt> 
<dd>Search the specified access database for the client hostname or IP address. See the <b><a href="/docs/linux/man/5-access/">access</a></b>(5) manual page for details.</dd> 
<dt><b>check_client_a_access </b><i>type:table</i></dt> 
<dd>Search the specified <b><a href="/docs/linux/man/5-access/">access</a></b>(5) database for the IP addresses for the client hostname, and execute the corresponding action. Note: a result of &quot;OK&quot; is not allowed for safety reasons. Instead, use DUNNO in order to exclude specific hosts from denylists. This feature is available in Postfix 3.0 and later.</dd> 
<dt><b>check_client_mx_access </b><i>type:table</i></dt> 
<dd>Search the specified <b><a href="/docs/linux/man/5-access/">access</a></b>(5) database for the MX hosts for the client hostname, and execute the corresponding action. If no MX record is found, look up A or AAAA records, just like the Postfix SMTP client would. Note: a result of &quot;OK&quot; is not allowed for safety reasons. Instead, use DUNNO in order to exclude specific hosts from denylists. This feature is available in Postfix 2.7 and later.</dd> 
<dt><b>check_client_ns_access </b><i>type:table</i></dt> 
<dd>Search the specified <b><a href="/docs/linux/man/5-access/">access</a></b>(5) database for the DNS servers for the client hostname, and execute the corresponding action. Note: a result of &quot;OK&quot; is not allowed for safety reasons. Instead, use DUNNO in order to exclude specific hosts from denylists. This feature is available in Postfix 2.7 and later.</dd> 
<dt><b>check_reverse_client_hostname_access </b><i>type:table</i></dt> 
<dd>Search the specified access database for the unverified reverse client hostname or IP address. See the <b><a href="/docs/linux/man/5-access/">access</a></b>(5) manual page for details. Note: a result of &quot;OK&quot; is not allowed for safety reasons. Instead, use DUNNO in order to exclude specific hosts from denylists. This feature is available in Postfix 2.6 and later.</dd> 
<dt><b>check_reverse_client_hostname_a_access </b><i>type:table</i></dt> 
<dd>Search the specified <b><a href="/docs/linux/man/5-access/">access</a></b>(5) database for the IP addresses for the unverified reverse client hostname, and execute the corresponding action. Note: a result of &quot;OK&quot; is not allowed for safety reasons. Instead, use DUNNO in order to exclude specific hosts from denylists. This feature is available in Postfix 3.0 and later.</dd> 
<dt><b>check_reverse_client_hostname_mx_access </b><i>type:table</i></dt> 
<dd>Search the specified <b><a href="/docs/linux/man/5-access/">access</a></b>(5) database for the MX hosts for the unverified reverse client hostname, and execute the corresponding action. If no MX record is found, look up A or AAAA records, just like the Postfix SMTP client would. Note: a result of &quot;OK&quot; is not allowed for safety reasons. Instead, use DUNNO in order to exclude specific hosts from denylists. This feature is available in Postfix 2.7 and later.</dd> 
<dt><b>check_reverse_client_hostname_ns_access </b><i>type:table</i></dt> 
<dd>Search the specified <b><a href="/docs/linux/man/5-access/">access</a></b>(5) database for the DNS servers for the unverified reverse client hostname, and execute the corresponding action. Note: a result of &quot;OK&quot; is not allowed for safety reasons. Instead, use DUNNO in order to exclude specific hosts from denylists. This feature is available in Postfix 2.7 and later.</dd> 
<dt><b>check_sasl_access </b><i>type:table</i></dt> 
<dd>Use the remote SMTP client SASL user name as the lookup key for the specified <b><a href="/docs/linux/man/5-access/">access</a></b>(5) database. The lookup key has the form &quot;username@domainname&quot; when the smtpd_sasl_local_domain parameter value is non-empty. Unlike the check_client_access feature, check_sasl_access does not perform matches of parent domains or IP subnet ranges. This feature is available with Postfix version 2.11 and later.</dd> 
<dt><b>permit_inet_interfaces</b></dt> 
<dd>Permit the request when the client IP address matches $inet_interfaces.</dd> 
<dt><b>permit_mynetworks</b></dt> 
<dd>Permit the request when the client IP address matches any network or network address listed in $mynetworks.</dd> 
<dt><b>permit_sasl_authenticated</b></dt> 
<dd>Permit the request when the client is successfully authenticated via the RFC 4954 (AUTH) protocol.</dd> 
<dt><b>permit_tls_all_clientcerts</b></dt> 
<dd>Permit the request when the remote SMTP client certificate is verified successfully. This option must be used only if a special CA issues the certificates and only this CA is listed as a trusted CA. Otherwise, clients with a third-party certificate would also be allowed to relay. Specify &quot;tls_append_default_CA = no&quot; when the trusted CA is specified with smtpd_tls_CAfile or smtpd_tls_CApath, to prevent Postfix from appending the system-supplied default CAs. This feature requires &quot;smtpd_tls_ask_ccert = yes&quot; and is available with Postfix version 2.2 and later.</dd> 
<dt><b>permit_tls_clientcerts</b></dt> 
<dd>Permit the request when the remote SMTP client certificate fingerprint or public key fingerprint (Postfix 2.9 and later) is listed in $relay_clientcerts. The fingerprint digest algorithm is configurable via the smtpd_tls_fingerprint_digest parameter (hard-coded as md5 prior to Postfix version 2.5). This feature requires &quot;smtpd_tls_ask_ccert = yes&quot; and is available with Postfix version 2.2 and later. <br/> The default algorithm is <b>sha256</b> with Postfix &gt;= 3.6 and the <b>compatibility_level</b> set to 3.6 or higher. With Postfix &lt;= 3.5, the default algorithm is <b>md5</b>. The best-practice algorithm is now <b>sha256</b>. Recent advances in hash function cryptanalysis have led to md5 and sha1 being deprecated in favor of sha256. However, as long as there are no known &quot;second pre-image&quot; attacks against the older algorithms, their use in this context, though not recommended, is still likely safe.</dd> 
<dt><b>reject_rbl_client </b><i>rbl_domain=d.d.d.d</i></dt> 
<dd>Reject the request when the reversed client network address is listed with the A record &quot;<i>d.d.d.d</i>&quot; under <i>rbl_domain</i> (Postfix version 2.1 and later only). Each &quot;<i>d</i>&quot; is a number, or a pattern inside &quot;[]&quot; that contains one or more &quot;;&quot;-separated numbers or number..number ranges (Postfix version 2.8 and later). If no &quot;<i>=d.d.d.d</i>&quot; is specified, reject the request when the reversed client network address is listed with any A record under <i>rbl_domain</i>. <br/> The maps_rbl_reject_code parameter specifies the response code for rejected requests (default: 554), the default_rbl_reply parameter specifies the default server reply, and the rbl_reply_maps parameter specifies tables with server replies indexed by <i>rbl_domain</i>. <br/> NOTE: Always respect the usage policies of reputation services. Avoid public or ISP resolvers, unless the queries use your unique API key (see rbl_reply_maps for how to avoid leaking the key in SMTP server responses). <br/> This feature is available in Postfix 2.0 and later.</dd> 
<dt><b>permit_dnswl_client </b><i>dnswl_domain=d.d.d.d</i></dt> 
<dd>Accept the request when the reversed client network address is listed with the A record &quot;<i>d.d.d.d</i>&quot; under <i>dnswl_domain</i>. Each &quot;<i>d</i>&quot; is a number, or a pattern inside &quot;[]&quot; that contains one or more &quot;;&quot;-separated numbers or number..number ranges. If no &quot;<i>=d.d.d.d</i>&quot; is specified, accept the request when the reversed client network address is listed with any A record under <i>dnswl_domain</i>. <br/> For safety, permit_dnswl_client is silently ignored when it would override reject_unauth_destination. The result is DEFER_IF_REJECT when allowlist lookup fails. <br/> NOTE: Always respect the usage policies of reputation services. Avoid public or ISP resolvers, unless the queries use your unique API key (see rbl_reply_maps for how to avoid leaking an API key in SMTP server responses). <br/> This feature is available in Postfix 2.8 and later.</dd> 
<dt><b>reject_rhsbl_client </b><i>rbl_domain=d.d.d.d</i></dt> 
<dd>Reject the request when the client hostname is listed with the A record &quot;<i>d.d.d.d</i>&quot; under <i>rbl_domain</i> (Postfix version 2.1 and later only). Each &quot;<i>d</i>&quot; is a number, or a pattern inside &quot;[]&quot; that contains one or more &quot;;&quot;-separated numbers or number..number ranges (Postfix version 2.8 and later). If no &quot;<i>=d.d.d.d</i>&quot; is specified, reject the request when the client hostname is listed with any A record under <i>rbl_domain</i>. See the reject_rbl_client description above for additional RBL related configuration parameters. <br/> NOTE: Always respect the usage policies of reputation services. Avoid public or ISP resolvers, unless the queries use your unique API key (see rbl_reply_maps for how to avoid leaking an API key in SMTP server responses). <br/> This feature is available in Postfix 2.0 and later; with Postfix version 2.8 and later, reject_rhsbl_reverse_client will usually produce better results.</dd> 
<dt><b>permit_rhswl_client </b><i>rhswl_domain=d.d.d.d</i></dt> 
<dd>Accept the request when the client hostname is listed with the A record &quot;<i>d.d.d.d</i>&quot; under <i>rhswl_domain</i>. Each &quot;<i>d</i>&quot; is a number, or a pattern inside &quot;[]&quot; that contains one or more &quot;;&quot;-separated numbers or number..number ranges. If no &quot;<i>=d.d.d.d</i>&quot; is specified, accept the request when the client hostname is listed with any A record under <i>rhswl_domain</i>. <br/> Caution: client name allowlisting is fragile, since the client name lookup can fail due to temporary outages. Client name allowlisting should be used only to reduce false positives in e.g. DNS-based blocklists, and not for making access rule exceptions. <br/> For safety, permit_rhswl_client is silently ignored when it would override reject_unauth_destination. The result is DEFER_IF_REJECT when allowlist lookup fails. <br/> NOTE: Always respect the usage policies of reputation services. Avoid public or ISP resolvers, unless the queries use your unique API key (see rbl_reply_maps for how to avoid leaking an API key in SMTP server responses). <br/> This feature is available in Postfix 2.8 and later.</dd> 
<dt><b>reject_rhsbl_reverse_client </b><i>rbl_domain=d.d.d.d</i></dt> 
<dd>Reject the request when the unverified reverse client hostname is listed with the A record &quot;<i>d.d.d.d</i>&quot; under <i>rbl_domain</i>. Each &quot;<i>d</i>&quot; is a number, or a pattern inside &quot;[]&quot; that contains one or more &quot;;&quot;-separated numbers or number..number ranges. If no &quot;<i>=d.d.d.d</i>&quot; is specified, reject the request when the unverified reverse client hostname is listed with any A record under <i>rbl_domain</i>. See the reject_rbl_client description above for additional RBL related configuration parameters. <br/> NOTE: Always respect the usage policies of reputation services. Avoid public or ISP resolvers, unless the queries use your unique API key (see rbl_reply_maps for how to avoid leaking an API key in SMTP server responses). <br/> This feature is available in Postfix 2.8 and later.</dd> 
<dt><b>reject_unknown_client_hostname</b> (with Postfix &lt; 2.3: reject_unknown_client)</dt> 
<dd>Reject the request when 1) the client IP address-&gt;name mapping fails, or 2) the name-&gt;address mapping fails, or 3) the name-&gt;address mapping does not match the client IP address. <br/> This is a stronger restriction than the reject_unknown_reverse_client_hostname feature, which triggers only under condition 1) above. <br/> The unknown_client_reject_code parameter specifies the response code for rejected requests (default: 450). The reply is always 450 in case the address-&gt;name or name-&gt;address lookup failed due to a temporary problem.</dd> 
<dt><b>reject_unknown_reverse_client_hostname</b></dt> 
<dd>Reject the request when the client IP address has no address-&gt;name mapping. <br/> This is a weaker restriction than the reject_unknown_client_hostname feature, which requires not only that the address-&gt;name and name-&gt;address mappings exist, but also that the two mappings reproduce the client IP address. <br/> The unknown_client_reject_code parameter specifies the response code for rejected requests (default: 450). The reply is always 450 in case the address-&gt;name lookup failed due to a temporary problem. <br/> This feature is available in Postfix 2.3 and later.</dd>
</dl>
<p>In addition, you can use any of the following generic restrictions. These restrictions are applicable in any SMTP command context.</p>
<dl> 
<dt><b>check_policy_service </b><i>servername</i></dt> 
<dd>Query the specified policy server. See the SMTPD_POLICY_README document for details. This feature is available in Postfix 2.1 and later.</dd> 
<dt><b>defer</b></dt> 
<dd>Defer the request. The client is told to try again later. This restriction is useful at the end of a restriction list, to make the default policy explicit. <br/> The defer_code parameter specifies the SMTP server reply code (default: 450).</dd> 
<dt><b>defer_if_permit</b></dt> 
<dd>Defer the request if some later restriction would result in an explicit or implicit PERMIT action. This is useful when a denylisting feature fails due to a temporary problem. This feature is available in Postfix version 2.1 and later.</dd> 
<dt><b>defer_if_reject</b></dt> 
<dd>Defer the request if some later restriction would result in a REJECT action. This is useful when an allowlisting feature fails due to a temporary problem. This feature is available in Postfix version 2.1 and later.</dd> 
<dt><b>permit</b></dt> 
<dd>Permit the request. This restriction is useful at the end of a restriction list, to make the default policy explicit.</dd> 
<dt><b>reject_multi_recipient_bounce</b></dt> 
<dd>Reject the request when the envelope sender is the null address, and the message has multiple envelope recipients. This usage has rare but legitimate applications: under certain conditions, multi-recipient mail that was posted with the DSN option NOTIFY=NEVER may be forwarded with the null sender address. <br/> Note: this restriction can only work reliably when used in smtpd_data_restrictions or smtpd_end_of_data_restrictions, because the total number of recipients is not known at an earlier stage of the SMTP conversation. Use at the RCPT stage will only reject the second etc. recipient. <br/> The multi_recipient_bounce_reject_code parameter specifies the response code for rejected requests (default: 550). This feature is available in Postfix 2.1 and later.</dd> 
<dt><b>reject_plaintext_session</b></dt> 
<dd>Reject the request when the connection is not encrypted. This restriction should not be used before the client has had a chance to negotiate encryption with the AUTH or STARTTLS commands. <br/> The plaintext_reject_code parameter specifies the response code for rejected requests (default: 450). This feature is available in Postfix 2.3 and later.</dd> 
<dt><b>reject_unauth_pipelining</b></dt> 
<dd>Reject the request when the client sends SMTP commands ahead of time where it is not allowed, or when the client sends SMTP commands ahead of time without knowing that Postfix actually supports ESMTP command pipelining. This stops mail from bulk mail software that improperly uses ESMTP command pipelining in order to speed up deliveries. <br/> With Postfix 2.6 and later, the SMTP server sets a per-session flag whenever it detects illegal pipelining, including pipelined HELO or EHLO commands. The reject_unauth_pipelining feature simply tests whether the flag was set at any point in time during the session. <br/> With older Postfix versions, reject_unauth_pipelining checks the current status of the input read queue, and its usage is not recommended in contexts other than smtpd_data_restrictions.</dd> 
<dt><b>reject</b></dt> 
<dd>Reject the request. This restriction is useful at the end of a restriction list, to make the default policy explicit. The reject_code configuration parameter specifies the response code for rejected requests (default: 554).</dd> 
<dt><b>sleep </b><i>seconds</i></dt> 
<dd>Pause for the specified number of seconds and proceed with the next restriction in the list, if any. This may stop zombie mail when used as: <pre>/etc/postfix/main.cf:
    smtpd_client_restrictions =
        sleep 1, reject_unauth_pipelining
    smtpd_delay_reject = no</pre> This feature is available in Postfix 2.3.</dd> 
<dt><b>warn_if_reject</b></dt> 
<dd>A safety net for testing. When &quot;warn_if_reject&quot; is placed before a reject-type restriction, access table query, or check_policy_service query, this logs a &quot;reject_warning&quot; message instead of rejecting a request (when a reject-type restriction fails due to a temporary error, this logs a &quot;reject_warning&quot; message for any implicit &quot;defer_if_permit&quot; actions that would normally prevent mail from being accepted by some later access restriction). This feature has no effect on defer_if_reject restrictions.</dd>
</dl>
<p>Other restrictions that are valid in this context:</p>
<dl> 
<dt>•</dt> 
<dd>SMTP command specific restrictions that are described under the smtpd_helo_restrictions, smtpd_sender_restrictions or smtpd_recipient_restrictions parameters. When helo, sender or recipient restrictions are listed under smtpd_client_restrictions, they have effect only with &quot;smtpd_delay_reject = yes&quot;, so that $smtpd_client_restrictions is evaluated at the time of the RCPT TO command.</dd>
</dl>
<p>Example:</p>

<pre>smtpd_client_restrictions = permit_mynetworks, reject_unknown_client_hostname</pre> <h2>smtpd_command_filter (default: empty)</h2>
<p>A mechanism to transform commands from remote SMTP clients. This is a last-resort tool to work around client commands that break interoperability with the Postfix SMTP server. Other uses involve fault injection to test Postfix's handling of invalid commands.</p>
<p>Specify the name of a &quot;type:table&quot; lookup table. The search string is the SMTP command as received from the remote SMTP client, except that initial whitespace and the trailing &lt;CR&gt;&lt;LF&gt; are removed. The result value is executed by the Postfix SMTP server.</p>
<p>There is no need to use smtpd_command_filter for the following cases:</p>
<ul> <li>Use &quot;resolve_numeric_domain = yes&quot; to accept &quot;<i>user@ipaddress</i>&quot;.</li> <li>Postfix already accepts the correct form &quot;<i>user@[ipaddress]</i>&quot;. Use virtual_alias_maps or canonical_maps to translate these into domain names if necessary.</li> <li>Use &quot;strict_rfc821_envelopes = no&quot; to accept &quot;RCPT TO:&lt;<i>User</i> <i>Name &lt;user@example.com&gt;&gt;</i>&quot;. Postfix will ignore the &quot;<i>User</i> <i>Name</i>&quot; part and deliver to the <i>&lt;user@example.com&gt;</i> address.</li>
</ul>
<p>Examples of problems that can be solved with the smtpd_command_filter feature:</p>

<pre>/etc/postfix/main.cf:
    smtpd_command_filter = pcre:/etc/postfix/command_filter</pre>

<pre>/etc/postfix/command_filter:
    # Work around clients that send malformed HELO commands.
    /^HELO\s*$/ HELO domain.invalid</pre>

<pre>    # Work around clients that send empty lines.
    /^\s*$/     NOOP</pre>

<pre>    # Work around clients that send RCPT TO:&lt;'user@domain'&gt;.
    # WARNING: do not lose the parameters that follow the address.
    /^(RCPT\s+TO:\s*&lt;)'([^[:space:]]+)'(&gt;.*)/     $1$2$3</pre>

<pre>    # Append XVERP to MAIL FROM commands to request VERP-style delivery.
    # See VERP_README for more information on how to use Postfix VERP.
    /^(MAIL\s+FROM:\s*&lt;listname@example\.com&gt;.*)/   $1 XVERP</pre>

<pre>    # Bounce-never mail sink. Use notify_classes=bounce,resource,software
    # to send bounced mail to the postmaster (with message body removed).
    /^(RCPT\s+TO:\s*&lt;.*&gt;.*)\s+NOTIFY=\S+(.*)/     $1 NOTIFY=NEVER$2
    /^(RCPT\s+TO:.*)/                             $1 NOTIFY=NEVER</pre>
<p>This feature is available in Postfix 2.7.</p> <h2>smtpd_data_restrictions (default: empty)</h2>
<p>Optional access restrictions that the Postfix SMTP server applies in the context of the SMTP DATA command. See SMTPD_ACCESS_README, section &quot;Delayed evaluation of SMTP access restriction lists&quot; for a discussion of evaluation context and time.</p>
<p>This feature is available in Postfix 2.0 and later.</p>
<p>Specify a list of restrictions, separated by commas and/or whitespace. Continue long lines by starting the next line with whitespace. Restrictions are applied in the order as specified; the first restriction that matches wins.</p>
<p>The following restrictions are valid in this context:</p>
<ul> <li>Generic restrictions that can be used in any SMTP command context, described under smtpd_client_restrictions.</li> <li>SMTP command specific restrictions described under smtpd_client_restrictions, smtpd_helo_restrictions, smtpd_sender_restrictions or smtpd_recipient_restrictions.</li> <li>However, no recipient information is available in the case of multi-recipient mail. Acting on only one recipient would be misleading, because any decision will affect all recipients equally. Acting on all recipients would require a possibly very large amount of memory, and would also be misleading for the reasons mentioned before.</li>
</ul>
<p>Examples:</p>

<pre>smtpd_data_restrictions = reject_unauth_pipelining
smtpd_data_restrictions = reject_multi_recipient_bounce</pre> <h2>smtpd_delay_open_until_valid_rcpt (default: yes)</h2>
<p>Postpone the start of an SMTP mail transaction until a valid RCPT TO command is received. Specify &quot;no&quot; to create a mail transaction as soon as the Postfix SMTP server receives a valid MAIL FROM command.</p>
<p>With sites that reject lots of mail, the default setting reduces the use of disk, CPU and memory resources. The downside is that rejected recipients are logged with NOQUEUE instead of a mail transaction ID (also known as a queue ID).</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>smtpd_delay_reject (default: yes)</h2>
<p>Wait until the RCPT TO command before evaluating $smtpd_client_restrictions, $smtpd_helo_restrictions and $smtpd_sender_restrictions, or wait until the ETRN command before evaluating $smtpd_client_restrictions and $smtpd_helo_restrictions.</p>
<p>This feature is turned on by default because some clients apparently mis-behave when the Postfix SMTP server rejects commands before RCPT TO.</p>
<p>The default setting has one major benefit: it allows Postfix to log recipient address information when rejecting a client name/address or sender address, so that it is possible to find out whose mail is being rejected.</p> <h2>smtpd_discard_ehlo_keyword_address_maps (default: empty)</h2>
<p>Lookup tables, indexed by the remote SMTP client address, with case insensitive lists of EHLO keywords (pipelining, starttls, auth, etc.) that the Postfix SMTP server will not send in the EHLO response to a remote SMTP client. See smtpd_discard_ehlo_keywords for details. The tables are not searched by hostname for robustness reasons.</p>
<p>Specify zero or more &quot;type:name&quot; lookup tables, separated by whitespace or comma. Tables will be searched in the specified order until a match is found.</p>
<p>This feature is available in Postfix 2.2 and later.</p> <h2>smtpd_discard_ehlo_keywords (default: empty)</h2>
<p>A case insensitive list of EHLO keywords (pipelining, starttls, auth, etc.) that the Postfix SMTP server will not send in the EHLO response to a remote SMTP client.</p>
<p>This feature is available in Postfix 2.2 and later.</p>
<p>Notes:</p>
<ul> <li>Specify the <b>silent-discard</b> pseudo keyword to prevent this action from being logged.</li> <li>Use the smtpd_discard_ehlo_keyword_address_maps feature to discard EHLO keywords selectively.</li>
</ul> <h2>smtpd_dns_reply_filter (default: empty)</h2>
<p>Optional filter for Postfix SMTP server DNS lookup results. See smtp_dns_reply_filter for details including an example.</p>
<p>This feature is available in Postfix 3.0 and later.</p> <h2>smtpd_end_of_data_restrictions (default: empty)</h2>
<p>Optional access restrictions that the Postfix SMTP server applies in the context of the SMTP END-OF-DATA command. See SMTPD_ACCESS_README, section &quot;Delayed evaluation of SMTP access restriction lists&quot; for a discussion of evaluation context and time.</p>
<p>This feature is available in Postfix 2.2 and later.</p>
<p>See smtpd_data_restrictions for details and limitations.</p> <h2>smtpd_enforce_tls (default: no)</h2>
<p>Mandatory TLS: announce STARTTLS support to remote SMTP clients, and reject all plaintext commands except HELO, EHLO, XCLIENT, STARTTLS, NOOP, QUIT, and (Postfix &gt;= 3.9) HELP. According to RFC 2487 this MUST NOT be applied in case of a publicly-referenced SMTP server. Instead, this should be used on dedicated servers, for example submission (port 587). This option is therefore off by default.</p>
<p>Note 1: &quot;smtpd_enforce_tls = yes&quot; implies &quot;smtpd_tls_auth_only = yes&quot;.</p>
<p>Note 2: when invoked via &quot;<b>sendmail -bs</b>&quot;, Postfix will never offer STARTTLS due to insufficient privileges to access the server private key. This is intended behavior.</p>
<p>This feature is deprecated as of Postfix 3.9. Specify smtpd_tls_security_level instead.</p>
<p>This feature is available in Postfix 2.2 and later. With Postfix 2.3 and later use smtpd_tls_security_level instead.</p> <h2>smtpd_error_sleep_time (default: 1s)</h2>
<p>With Postfix version 2.1 and later: the SMTP server response delay after a client has made more than $smtpd_soft_error_limit errors, and fewer than $smtpd_hard_error_limit errors, without delivering mail.</p>
<p>With Postfix version 2.0 and earlier: the SMTP server delay before sending a reject (4xx or 5xx) response, when the client has made fewer than $smtpd_soft_error_limit errors without delivering mail. When the client has made $smtpd_soft_error_limit or more errors, delay all responses with the larger of (number of errors) seconds or $smtpd_error_sleep_time.</p>
<p>Specify a non-negative time value (an integral value plus an optional one-letter suffix that specifies the time unit). Time units: s (seconds), m (minutes), h (hours), d (days), w (weeks). The default time unit is s (seconds).</p> <h2>smtpd_etrn_restrictions (default: empty)</h2>
<p>Optional restrictions that the Postfix SMTP server applies in the context of a client ETRN command. See SMTPD_ACCESS_README, section &quot;Delayed evaluation of SMTP access restriction lists&quot; for a discussion of evaluation context and time.</p>
<p>The Postfix ETRN implementation accepts only destinations that are eligible for the Postfix &quot;fast flush&quot; service. See the ETRN_README file for details.</p>
<p>Specify a list of restrictions, separated by commas and/or whitespace. Continue long lines by starting the next line with whitespace. Restrictions are applied in the order as specified; the first restriction that matches wins.</p>
<p>The following restrictions are specific to the domain name information received with the ETRN command.</p>
<dl> 
<dt><b>check_etrn_access </b><i>type:table</i></dt> 
<dd>Search the specified access database for the ETRN domain name. See the <b><a href="/docs/linux/man/5-access/">access</a></b>(5) manual page for details.</dd>
</dl>
<p>Other restrictions that are valid in this context:</p>
<ul> <li>Generic restrictions that can be used in any SMTP command context, described under smtpd_client_restrictions.</li> <li>SMTP command specific restrictions described under smtpd_client_restrictions and smtpd_helo_restrictions.</li>
</ul>
<p>Example:</p>

<pre>smtpd_etrn_restrictions = permit_mynetworks, reject</pre> <h2>smtpd_expansion_filter (default: see postconf -d output)</h2>
<p>What characters are allowed in $name expansions of RBL reply templates. Characters not in the allowed set are replaced by &quot;_&quot;. Use C like escapes to specify special characters such as whitespace.</p>
<p>The smtpd_expansion_filter value is not subject to Postfix configuration parameter $name expansion.</p>
<p>This feature is available in Postfix 2.0 and later.</p> <h2>smtpd_forbid_bare_newline (default: Postfix &gt;= 3.9: normalize)</h2>
<p>Reject or restrict input lines from an SMTP client that end in &lt;LF&gt; instead of the standard &lt;CR&gt;&lt;LF&gt;. Such line endings are commonly allowed with UNIX-based SMTP servers, but they violate RFC 5321, and allowing such line endings can make a server vulnerable to SMTP smuggling.</p>
<p>Specify one of the following values (case does not matter):</p>
<dl> 
<dt><b>normalize</b> (default for Postfix &gt;= 3.9)</dt> 
<dd>Require the standard End-of-DATA sequence &lt;CR&gt;&lt;LF&gt;.&lt;CR&gt;&lt;LF&gt;. Otherwise, allow command or message content lines ending in the non-standard &lt;LF&gt;, and process them as if the client sent the standard &lt;CR&gt;&lt;LF&gt;. <br/> This maintains compatibility with many legitimate SMTP client applications that send a mix of standard and non-standard line endings, but will fail to receive email from client implementations that do not terminate DATA content with the standard End-of-DATA sequence &lt;CR&gt;&lt;LF&gt;.&lt;CR&gt;&lt;LF&gt;. <br/> Such clients can be excluded with smtpd_forbid_bare_newline_exclusions.</dd> 
<dt><b>note</b></dt> 
<dd>Same as &quot;normalize&quot;, but also notes in the log whether the Postfix SMTP server received any lines with &quot;bare &lt;LF&gt;&quot;. The information is formatted as &quot;disconnect from name[address] ... notes=bare_lf&quot;. The notes value is expected to become a list of comma-separated names. <br/> This feature is available in Postfix 3.9 and later.</dd> 
<dt><b>yes</b></dt> 
<dd>Compatibility alias for <b>normalize</b>.</dd> 
<dt><b>reject</b></dt> 
<dd>Require the standard End-of-DATA sequence &lt;CR&gt;&lt;LF&gt;.&lt;CR&gt;&lt;LF&gt;. Reject a command or message content when a line contains bare &lt;LF&gt;, log a &quot;bare &lt;LF&gt; received&quot; error, and reply with the SMTP status code in $smtpd_forbid_bare_newline_reject_code. <br/> This will reject email from SMTP clients that send any non-standard line endings such as web applications, netcat, or load balancer health checks. <br/> This will also reject email from services that use BDAT to send MIME text containing a bare newline (RFC 3030 Section 3 requires canonical MIME format for text message types, defined in RFC 2045 Sections 2.7 and 2.8). <br/> Such clients can be excluded with smtpd_forbid_bare_newline_exclusions (or, in the case of BDAT violations, BDAT can be selectively disabled with smtpd_discard_ehlo_keyword_address_maps, or globally disabled with smtpd_discard_ehlo_keywords).</dd> 
<dt><b>no</b> (default for Postfix &lt; 3.9)</dt> 
<dd>Do not require the standard End-of-DATA sequence &lt;CR&gt;&lt;LF&gt;.&lt;CR&gt;&lt;LF&gt;. Always process a bare &lt;LF&gt; as if the client sent &lt;CR&gt;&lt;LF&gt;. This option is fully backwards compatible, but is not recommended for an Internet-facing SMTP server, because it is vulnerable to SMTP smuggling.</dd>
</dl>
<p>Recommended settings:</p>

<pre># Require the standard End-of-DATA sequence &lt;CR&gt;&lt;LF&gt;.&lt;CR&gt;&lt;LF&gt;.
# Otherwise, allow bare &lt;LF&gt; and process it as if the client sent
# &lt;CR&gt;&lt;LF&gt;.
#
# This maintains compatibility with many legitimate SMTP client
# applications that send a mix of standard and non-standard line
# endings, but will fail to receive email from client implementations
# that do not terminate DATA content with the standard End-of-DATA
# sequence &lt;CR&gt;&lt;LF&gt;.&lt;CR&gt;&lt;LF&gt;.
#
# Such clients can be allowlisted with smtpd_forbid_bare_newline_exclusions.
# The example below allowlists SMTP clients in trusted networks.
#
smtpd_forbid_bare_newline = normalize
smtpd_forbid_bare_newline_exclusions = $mynetworks</pre><p>Alternative:</p>

<pre># Reject input lines that contain &lt;LF&gt; and log a &quot;bare &lt;LF&gt; received&quot;
# error. Require that input lines end in &lt;CR&gt;&lt;LF&gt;, and require the
# standard End-of-DATA sequence &lt;CR&gt;&lt;LF&gt;.&lt;CR&gt;&lt;LF&gt;.
#
# This will reject email from SMTP clients that send any non-standard
# line endings such as web applications, netcat, or load balancer
# health checks.
#
# This will also reject email from services that use BDAT to send
# MIME text containing a bare newline (RFC 3030 Section 3 requires
# canonical MIME format for text message types, defined in RFC 2045
# Sections 2.7 and 2.8).
#
# Such clients can be allowlisted with smtpd_forbid_bare_newline_exclusions.
# The example below allowlists SMTP clients in trusted networks.
#
smtpd_forbid_bare_newline = reject
smtpd_forbid_bare_newline_exclusions = $mynetworks
#
# Alternatively, in the case of BDAT violations, BDAT can be selectively
# disabled with smtpd_discard_ehlo_keyword_address_maps, or globally
# disabled with smtpd_discard_ehlo_keywords.
#
# smtpd_discard_ehlo_keyword_address_maps = cidr:/path/to/file
# /path/to/file:
#     10.0.0.0/24 chunking, silent-discard
# smtpd_discard_ehlo_keywords = chunking, silent-discard</pre><p>This feature with settings <b>yes</b> and <b>no</b> is available in Postfix 3.8.4, 3.7.9, 3.6.13, and 3.5.23. Additionally, the settings <b>reject</b>, and <b>normalize</b> are available with Postfix &gt;= 3.9, 3.8.5, 3.7.10, 3.6.14, and 3.5.24.</p> <h2>smtpd_forbid_bare_newline_exclusions (default: $mynetworks)</h2>
<p>Exclude the specified clients from smtpd_forbid_bare_newline enforcement. This setting uses the same syntax and parent-domain matching behavior as mynetworks.</p>
<p>This feature is available in Postfix &gt;= 3.9, 3.8.4, 3.7.9, 3.6.13, and 3.5.23.</p> <h2>smtpd_forbid_bare_newline_reject_code (default: 550)</h2>
<p>The numerical Postfix SMTP server response code when rejecting a request with &quot;smtpd_forbid_bare_newline = reject&quot;. Specify a 5XX status code (521 to disconnect).</p>
<p>This feature is available in Postfix &gt;= 3.9, 3.8.5, 3.7.10, 3.6.14, and 3.5.24.</p> <h2>smtpd_forbid_unauth_pipelining (default: Postfix &gt;= 3.9: yes)</h2>
<p>Disconnect remote SMTP clients that violate RFC 2920 (or 5321) command pipelining constraints. The server replies with &quot;554 5.5.0 Error: SMTP protocol synchronization&quot; and logs the unexpected remote SMTP client input. This feature is enabled by default with Postfix &gt;= 3.9. Specify &quot;smtpd_forbid_unauth_pipelining = no&quot; to disable.</p>
<p>This feature is available in Postfix &gt;= 3.9, 3.8.1, 3.7.6, 3.6.10, and 3.5.20.</p> <h2>smtpd_forbidden_commands (default: CONNECT GET POST regexp:{{/^[^A-Z]/ Bogus}})</h2>
<p>List of commands that cause the Postfix SMTP server to immediately terminate the session with a 221 code. This can be used to disconnect clients that obviously attempt to abuse the system. In addition to the commands listed in this parameter, commands that follow the &quot;Label:&quot; format of message headers will also cause a disconnect. With Postfix versions 3.6 and earlier, the default value is &quot;CONNECT GET POST&quot;.</p>
<p>This feature is available in Postfix 2.2 and later.</p>
<p>Support for inline regular expressions was added in Postfix version 3.7. See <b><a href="/docs/linux/man/5-regexp_table/">regexp_table</a></b>(5) for a description of the syntax and features.</p> <h2>smtpd_hard_error_limit (default: normal: 20, overload: 1)</h2>
<p>The maximal number of errors a remote SMTP client is allowed to make without delivering mail. The Postfix SMTP server disconnects when the limit is reached. Normally the default limit is 20, but it changes under overload to just 1. With Postfix 2.5 and earlier, the SMTP server always allows up to 20 errors by default. Valid values are greater than zero.</p> <h2>smtpd_helo_required (default: no)</h2>
<p>Require that a remote SMTP client introduces itself with the HELO or EHLO command before sending the MAIL command or other commands that require EHLO negotiation.</p>
<p>Example:</p>

<pre>smtpd_helo_required = yes</pre> <h2>smtpd_helo_restrictions (default: empty)</h2>
<p>Optional restrictions that the Postfix SMTP server applies in the context of a client HELO command. See SMTPD_ACCESS_README, section &quot;Delayed evaluation of SMTP access restriction lists&quot; for a discussion of evaluation context and time.</p>
<p>The default is to permit everything.</p>
<p>Note: specify &quot;smtpd_helo_required = yes&quot; to fully enforce this restriction (without &quot;smtpd_helo_required = yes&quot;, a client can simply skip smtpd_helo_restrictions by not sending HELO or EHLO).</p>
<p>Specify a list of restrictions, separated by commas and/or whitespace. Continue long lines by starting the next line with whitespace. Restrictions are applied in the order as specified; the first restriction that matches wins.</p>
<p>The following restrictions are specific to the hostname information received with the HELO or EHLO command.</p>
<dl> 
<dt><b>check_helo_access </b><i>type:table</i></dt> 
<dd>Search the specified <b><a href="/docs/linux/man/5-access/">access</a></b>(5) database for the HELO or EHLO hostname, and execute the corresponding action. Note: specify &quot;smtpd_helo_required = yes&quot; to fully enforce this restriction (without &quot;smtpd_helo_required = yes&quot;, a client can simply skip check_helo_access by not sending HELO or EHLO).</dd> 
<dt><b>check_helo_a_access </b><i>type:table</i></dt> 
<dd>Search the specified <b><a href="/docs/linux/man/5-access/">access</a></b>(5) database for the IP addresses for the HELO or EHLO hostname, and execute the corresponding action. Note 1: a result of &quot;OK&quot; is not allowed for safety reasons. Instead, use DUNNO in order to exclude specific hosts from denylists. Note 2: specify &quot;smtpd_helo_required = yes&quot; to fully enforce this restriction (without &quot;smtpd_helo_required = yes&quot;, a client can simply skip check_helo_a_access by not sending HELO or EHLO). This feature is available in Postfix 3.0 and later.</dd> 
<dt><b>check_helo_mx_access </b><i>type:table</i></dt> 
<dd>Search the specified <b><a href="/docs/linux/man/5-access/">access</a></b>(5) database for the MX hosts for the HELO or EHLO hostname, and execute the corresponding action. If no MX record is found, look up A or AAAA records, just like the Postfix SMTP client would. Note 1: a result of &quot;OK&quot; is not allowed for safety reasons. Instead, use DUNNO in order to exclude specific hosts from denylists. Note 2: specify &quot;smtpd_helo_required = yes&quot; to fully enforce this restriction (without &quot;smtpd_helo_required = yes&quot;, a client can simply skip check_helo_mx_access by not sending HELO or EHLO). This feature is available in Postfix 2.1 and later.</dd> 
<dt><b>check_helo_ns_access </b><i>type:table</i></dt> 
<dd>Search the specified <b><a href="/docs/linux/man/5-access/">access</a></b>(5) database for the DNS servers for the HELO or EHLO hostname, and execute the corresponding action. Note 1: a result of &quot;OK&quot; is not allowed for safety reasons. Instead, use DUNNO in order to exclude specific hosts from denylists. Note 2: specify &quot;smtpd_helo_required = yes&quot; to fully enforce this restriction (without &quot;smtpd_helo_required = yes&quot;, a client can simply skip check_helo_ns_access by not sending HELO or EHLO). This feature is available in Postfix 2.1 and later.</dd> 
<dt><b>reject_invalid_helo_hostname</b> (with Postfix &lt; 2.3: reject_invalid_hostname)</dt> 
<dd>Reject the request when the HELO or EHLO hostname is malformed. Note: specify &quot;smtpd_helo_required = yes&quot; to fully enforce this restriction (without &quot;smtpd_helo_required = yes&quot;, a client can simply skip reject_invalid_helo_hostname by not sending HELO or EHLO). <br/> The invalid_hostname_reject_code specifies the response code for rejected requests (default: 501).</dd> 
<dt><b>reject_non_fqdn_helo_hostname</b> (with Postfix &lt; 2.3: reject_non_fqdn_hostname)</dt> 
<dd>Reject the request when the HELO or EHLO hostname is not in fully-qualified domain or address literal form, as required by the RFC. Note: specify &quot;smtpd_helo_required = yes&quot; to fully enforce this restriction (without &quot;smtpd_helo_required = yes&quot;, a client can simply skip reject_non_fqdn_helo_hostname by not sending HELO or EHLO). <br/> The non_fqdn_reject_code parameter specifies the response code for rejected requests (default: 504).</dd> 
<dt><b>reject_rhsbl_helo </b><i>rbl_domain=d.d.d.d</i></dt> 
<dd>Reject the request when the HELO or EHLO hostname is listed with the A record &quot;<i>d.d.d.d</i>&quot; under <i>rbl_domain</i> (Postfix version 2.1 and later only). Each &quot;<i>d</i>&quot; is a number, or a pattern inside &quot;[]&quot; that contains one or more &quot;;&quot;-separated numbers or number..number ranges (Postfix version 2.8 and later). If no &quot;<i>=d.d.d.d</i>&quot; is specified, reject the request when the HELO or EHLO hostname is listed with any A record under <i>rbl_domain</i>. See the reject_rbl_client description for additional RBL related configuration parameters. Note: specify &quot;smtpd_helo_required = yes&quot; to fully enforce this restriction (without &quot;smtpd_helo_required = yes&quot;, a client can simply skip reject_rhsbl_helo by not sending HELO or EHLO). <br/> NOTE: Always respect the usage policies of reputation services. Avoid public or ISP resolvers, unless the queries use your unique API key (see rbl_reply_maps for how to avoid leaking an API key in SMTP server responses). <br/> This feature is available in Postfix 2.0 and later.</dd> 
<dt><b>reject_unknown_helo_hostname</b> (with Postfix &lt; 2.3: reject_unknown_hostname)</dt> 
<dd>Reject the request when the HELO or EHLO hostname has no DNS A or MX record. <br/> The reply is specified with the unknown_hostname_reject_code parameter (default: 450) or unknown_helo_hostname_tempfail_action (default: defer_if_permit). See the respective parameter descriptions for details. <br/> Note: specify &quot;smtpd_helo_required = yes&quot; to fully enforce this restriction (without &quot;smtpd_helo_required = yes&quot;, a client can simply skip reject_unknown_helo_hostname by not sending HELO or EHLO).</dd>
</dl>
<p>Other restrictions that are valid in this context:</p>
<ul> <li>Generic restrictions that can be used in any SMTP command context, described under smtpd_client_restrictions.</li> <li>Client hostname or network address specific restrictions described under smtpd_client_restrictions.</li> <li>SMTP command specific restrictions described under smtpd_sender_restrictions or smtpd_recipient_restrictions. When sender or recipient restrictions are listed under smtpd_helo_restrictions, they have effect only with &quot;smtpd_delay_reject = yes&quot;, so that $smtpd_helo_restrictions is evaluated at the time of the RCPT TO command.</li>
</ul>
<p>Examples:</p>

<pre>smtpd_helo_restrictions = permit_mynetworks, reject_invalid_helo_hostname
smtpd_helo_restrictions = permit_mynetworks, reject_unknown_helo_hostname</pre> <h2>smtpd_hide_client_session (default: no)</h2>
<p>Do not include SMTP client session information in the Postfix SMTP server's Received: message header.</p>
<ul> <li>The default setting, &quot;smtpd_hide_client_session = no&quot;, must be used for the port 25 MTA service. It provides information that is required by RFC 5321 section 4.4.</li> <li>The setting &quot;smtpd_hide_client_session = yes&quot; may be used for the port 587 and 465 MUA services. This hides the SMTP client hostname and IP address, TLS session details, SASL login details, and SMTP protocol details.</li>
</ul>
<p>Depending on the number of recipients, a redacted Received: header has one of the following forms:</p>

<pre>Received: by mail.example.com (Postfix) id postfix-queue-id
        for &lt;user@example.com&gt;; Day, dd Mon yyyy hh:mm:ss tz-offset (zone)
Received: by mail.example.com (Postfix) id postfix-queue-id;
        Day, dd Mon yyyy hh:mm:ss tz-offset (zone)</pre><p>The redacted form hides that a message was received with SMTP, and therefore it does not need to provide the FROM clause according to RFC 5321 section 4.4. The redacted form still meets RFC 5322 requirements.</p>
<p>This feature is available in Postfix &gt;= 3.10.</p> <h2>smtpd_history_flush_threshold (default: 100)</h2>
<p>The maximal number of lines in the Postfix SMTP server command history before it is flushed upon receipt of EHLO, RSET, or end of DATA.</p> <h2>smtpd_junk_command_limit (default: normal: 100, overload: 1)</h2>
<p>The number of junk commands (NOOP, VRFY, ETRN or RSET) that a remote SMTP client can send before the Postfix SMTP server starts to increment the error counter with each junk command. The junk command count is reset after mail is delivered. See also the smtpd_error_sleep_time and smtpd_soft_error_limit configuration parameters. Normally the default limit is 100, but it changes under overload to just 1. With Postfix 2.5 and earlier, the SMTP server always allows up to 100 junk commands by default.</p> <h2>smtpd_log_access_permit_actions (default: empty)</h2>
<p>Enable logging of the named &quot;permit&quot; actions in SMTP server access lists (by default, the SMTP server logs &quot;reject&quot; actions but not &quot;permit&quot; actions). This feature does not affect conditional actions such as &quot;defer_if_permit&quot;.</p>
<p>Specify a list of &quot;permit&quot; action names, &quot;/file/name&quot; or &quot;type:table&quot; patterns, separated by commas and/or whitespace. The list is matched left to right, and the search stops on the first match. A &quot;/file/name&quot; pattern is replaced by its contents; a &quot;type:table&quot; lookup table is matched when a name matches a lookup key (the lookup result is ignored). Continue long lines by starting the next line with whitespace. Specify &quot;!pattern&quot; to exclude a name from the list.</p>
<p>Examples:</p>

<pre>/etc/postfix/main.cf:
    # Log all &quot;permit&quot; actions.
    smtpd_log_access_permit_actions = static:all</pre>

<pre>/etc/postfix/main.cf:
    # Log &quot;permit_dnswl_client&quot; only.
    smtpd_log_access_permit_actions = permit_dnswl_client</pre>
<p>This feature is available in Postfix 2.10 and later.</p> <h2>smtpd_milter_maps (default: empty)</h2>
<p>Lookup tables with Milter settings per remote SMTP client IP address. The lookup result overrides the smtpd_milters setting, and has the same syntax.</p>
<p>Note: lookup tables cannot return empty responses. Specify a lookup result of DISABLE (case does not matter) to indicate that Milter support should be disabled.</p>
<p>Example to disable Milters for local clients:</p>

<pre>/etc/postfix/main.cf:
    smtpd_milter_maps = cidr:/etc/postfix/smtpd_milter_map
    smtpd_milters = inet:host:port, { inet:host:port, ... }, ...</pre>

<pre>/etc/postfix/smtpd_milter_map:
    # Disable Milters for local clients.
    127.0.0.0/8    DISABLE
    192.168.0.0/16 DISABLE
    ::/64          DISABLE
    2001:db8::/32  DISABLE</pre>
<p>This feature is available in Postfix 3.2 and later.</p> <h2>smtpd_milters (default: empty)</h2>
<p>A list of Milter (mail filter) applications for new mail that arrives via the Postfix <b><a href="/docs/linux/man/8-smtpd/">smtpd</a></b>(8) server. Specify space or comma as separator. See the MILTER_README document for details.</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>smtpd_min_data_rate (default: 500)</h2>
<p>The minimum plaintext data transfer rate in bytes/second for DATA and BDAT requests, when deadlines are enabled with smtpd_per_request_deadline. After a read operation transfers N plaintext message bytes (possibly after TLS decryption), and after the DATA or BDAT request deadline is decremented by the elapsed time of that read operation, the DATA or BDAT request deadline is incremented by N/smtpd_min_data_rate seconds. However, the deadline will never be incremented beyond the time limit specified with smtpd_timeout.</p>
<p>This feature is available in Postfix 3.7 and later.</p> <h2>smtpd_noop_commands (default: empty)</h2>
<p>List of commands that the Postfix SMTP server replies to with &quot;250 Ok&quot;, without doing any syntax checks and without changing state. This list overrides any commands built into the Postfix SMTP server.</p> <h2>smtpd_null_access_lookup_key (default: &lt;&gt;)</h2>
<p>The lookup key to be used in SMTP <b><a href="/docs/linux/man/5-access/">access</a></b>(5) tables instead of the null sender address.</p> <h2>smtpd_peername_lookup (default: yes)</h2>
<p>Attempt to look up the remote SMTP client hostname, and verify that the name matches the client IP address. A client name is set to &quot;unknown&quot; when it cannot be looked up or verified, or when name lookup is disabled. Turning off name lookup reduces delays due to DNS lookup and increases the maximal inbound delivery rate.</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>smtpd_per_record_deadline (default: normal: no, overload: yes)</h2>
<p>Change the behavior of the smtpd_timeout and smtpd_starttls_timeout time limits, from a time limit per read or write system call, to a time limit to send or receive a complete record (an SMTP command line, SMTP response line, SMTP message content line, or TLS protocol message). This limits the impact from hostile peers that trickle data one byte at a time.</p>
<p>Note: when per-record deadlines are enabled, a short timeout may cause problems with TLS over very slow network connections. The reasons are that a TLS protocol message can be up to 16 kbytes long (with TLSv1), and that an entire TLS protocol message must be sent or received within the per-record deadline.</p>
<p>This feature is available in Postfix 2.9-3.6. With older Postfix releases, the behavior is as if this parameter is set to &quot;no&quot;. Postfix 3.7 and later use smtpd_per_request_deadline.</p> <h2>smtpd_per_request_deadline (default: normal: no, overload: yes)</h2>
<p>Change the behavior of the smtpd_timeout and smtpd_starttls_timeout time limits, from a time limit per plaintext or TLS read or write call, to a combined time limit for receiving a complete SMTP request and for sending a complete SMTP response. The deadline limits only the time spent waiting for plaintext or TLS read or write calls, not time spent elsewhere. The per-request deadline limits the impact from hostile peers that trickle data one byte at a time.</p>
<p>See smtpd_min_data_rate for how the per-request deadline is managed during the DATA and BDAT phase.</p>
<p>Note: when per-request deadlines are enabled, a short time limit may cause problems with TLS over very slow network connections. The reason is that a TLS protocol message can be up to 16 kbytes long (with TLSv1), and that an entire TLS protocol message must be transferred within the per-request deadline.</p>
<p>This feature is available in Postfix 3.7 and later. A weaker feature, called smtpd_per_record_deadline, is available with Postfix 2.9-3.6. With older Postfix releases, the behavior is as if this parameter is set to &quot;no&quot;.</p>
<p>This feature is available in Postfix 3.7 and later.</p> <h2>smtpd_policy_service_default_action (default: 451 4.3.5 Server configuration problem)</h2>
<p>The default action when an SMTPD policy service request fails. Specify &quot;DUNNO&quot; to behave as if the failed SMTPD policy service request was not sent, and to continue processing other access restrictions, if any.</p>
<p>Limitations:</p>
<ul> <li>This parameter may specify any value that would be a valid SMTPD policy server response (or <b><a href="/docs/linux/man/5-access/">access</a></b>(5) map lookup result). An <b><a href="/docs/linux/man/5-access/">access</a></b>(5) map or policy server in this parameter value may need to be declared in advance with a restriction_class setting.</li> <li>If the specified action invokes another check_policy_service request, that request will have the built-in default action.</li>
</ul>
<p>This feature is available in Postfix 3.0 and later.</p> <h2>smtpd_policy_service_max_idle (default: 300s)</h2>
<p>The time after which an idle SMTPD policy service connection is closed.</p>
<p>Specify a non-zero time value (an integral value plus an optional one-letter suffix that specifies the time unit). Time units: s (seconds), m (minutes), h (hours), d (days), w (weeks). The default time unit is s (seconds).</p>
<p>This feature is available in Postfix 2.1 and later.</p> <h2>smtpd_policy_service_max_ttl (default: 1000s)</h2>
<p>The time after which an active SMTPD policy service connection is closed.</p>
<p>Specify a non-zero time value (an integral value plus an optional one-letter suffix that specifies the time unit). Time units: s (seconds), m (minutes), h (hours), d (days), w (weeks). The default time unit is s (seconds).</p>
<p>This feature is available in Postfix 2.1 and later.</p> <h2>smtpd_policy_service_policy_context (default: empty)</h2>
<p>Optional information that the Postfix SMTP server specifies in the &quot;policy_context&quot; attribute of a policy service request (originally, to share the same service endpoint among multiple check_policy_service clients).</p>
<p>This feature is available in Postfix 3.1 and later.</p> <h2>smtpd_policy_service_request_limit (default: 0)</h2>
<p>The maximal number of requests per SMTPD policy service connection, or zero (no limit). Once a connection reaches this limit, the connection is closed and the next request will be sent over a new connection. This is a workaround to avoid error-recovery delays with policy servers that cannot maintain a persistent connection.</p>
<p>This feature is available in Postfix 3.0 and later.</p> <h2>smtpd_policy_service_retry_delay (default: 1s)</h2>
<p>The delay between attempts to resend a failed SMTPD policy service request. Specify a value greater than zero.</p>
<p>Specify a non-zero time value (an integral value plus an optional one-letter suffix that specifies the time unit). Time units: s (seconds), m (minutes), h (hours), d (days), w (weeks). The default time unit is s (seconds).</p>
<p>This feature is available in Postfix 3.0 and later.</p> <h2>smtpd_policy_service_timeout (default: 100s)</h2>
<p>The time limit for connecting to, writing to, or receiving from a delegated SMTPD policy server.</p>
<p>Specify a non-zero time value (an integral value plus an optional one-letter suffix that specifies the time unit). Time units: s (seconds), m (minutes), h (hours), d (days), w (weeks). The default time unit is s (seconds).</p>
<p>This feature is available in Postfix 2.1 and later.</p> <h2>smtpd_policy_service_try_limit (default: 2)</h2>
<p>The maximal number of attempts to send an SMTPD policy service request before giving up. Specify a value greater than zero.</p>
<p>This feature is available in Postfix 3.0 and later.</p> <h2>smtpd_proxy_ehlo (default: $myhostname)</h2>
<p>How the Postfix SMTP server announces itself to the proxy filter. By default, the Postfix hostname is used.</p>
<p>This feature is available in Postfix 2.1 and later.</p> <h2>smtpd_proxy_filter (default: empty)</h2>
<p>The hostname and TCP port of the mail filtering proxy server. The proxy receives all mail from the Postfix SMTP server, and is supposed to give the result to another Postfix SMTP server process.</p>
<p>Specify &quot;host:port&quot; or &quot;inet:host:port&quot; for a TCP endpoint, or &quot;unix:pathname&quot; for a UNIX-domain endpoint. The host can be specified as an IP address or as a symbolic name; no MX lookups are done. When no &quot;host&quot; or &quot;host:&quot; is specified, the local machine is assumed. Pathname interpretation is relative to the Postfix queue directory.</p>
<p>This feature is available in Postfix 2.1 and later.</p>
<p>The &quot;inet:&quot; and &quot;unix:&quot; prefixes are available in Postfix 2.3 and later.</p> <h2>smtpd_proxy_options (default: empty)</h2>
<p>List of options that control how the Postfix SMTP server communicates with a before-queue content filter. Specify zero or more of the following, separated by comma or whitespace.</p>
<dl> 
<dt><b>speed_adjust</b></dt> 
<dd>Do not connect to a before-queue content filter until an entire message has been received. This reduces the number of simultaneous before-queue content filter processes.</dd>
</dl>
<p>NOTE 1: A filter must not <i>selectively</i> reject recipients of a multi-recipient message. Rejecting all recipients is OK, as is accepting all recipients.</p>
<p>NOTE 2: This feature increases the minimum amount of free queue space by $message_size_limit. The extra space is needed to save the message to a temporary file. <br/>
</p>
<p>This feature is available in Postfix 2.7 and later.</p> <h2>smtpd_proxy_timeout (default: 100s)</h2>
<p>The time limit for connecting to a proxy filter and for sending or receiving information. When a connection fails the client gets a generic error message while more detailed information is logged to the maillog file.</p>
<p>Specify a non-zero time value (an integral value plus an optional one-letter suffix that specifies the time unit). Time units: s (seconds), m (minutes), h (hours), d (days), w (weeks). The default time unit is s (seconds).</p>
<p>This feature is available in Postfix 2.1 and later.</p> <h2>smtpd_recipient_limit (default: 1000)</h2>
<p>The maximal number of recipients that the Postfix SMTP server accepts per message delivery request.</p> <h2>smtpd_recipient_overshoot_limit (default: 1000)</h2>
<p>The number of recipients that a remote SMTP client can send in excess of the limit specified with $smtpd_recipient_limit, before the Postfix SMTP server increments the per-session error count for each excess recipient.</p> <h2>smtpd_recipient_restrictions (default: see postconf -d output)</h2>
<p>Optional restrictions that the Postfix SMTP server applies in the context of a client RCPT TO command, after smtpd_relay_restrictions. See SMTPD_ACCESS_README, section &quot;Delayed evaluation of SMTP access restriction lists&quot; for a discussion of evaluation context and time.</p>
<p>With Postfix versions before 2.10, the rules for relay permission and spam blocking were combined under smtpd_recipient_restrictions, resulting in error-prone configuration. As of Postfix 2.10, relay permission rules are preferably implemented with smtpd_relay_restrictions, so that a permissive spam blocking policy under smtpd_recipient_restrictions will no longer result in a permissive mail relay policy.</p>
<p>For backwards compatibility, sites that migrate from Postfix versions before 2.10 can set smtpd_relay_restrictions to the empty value, and use smtpd_recipient_restrictions exactly as before.</p>
<p>IMPORTANT: Either the smtpd_relay_restrictions or the smtpd_recipient_restrictions parameter must specify at least one of the following restrictions. Otherwise Postfix will refuse to receive mail:</p>

<pre>reject, reject_unauth_destination</pre>
<pre>defer, defer_if_permit, defer_unauth_destination</pre><p>Specify a list of restrictions, separated by commas and/or whitespace. Continue long lines by starting the next line with whitespace. Restrictions are applied in the order as specified; the first restriction that matches wins.</p>
<p>The following restrictions are specific to the recipient address that is received with the RCPT TO command.</p>
<dl> 
<dt><b>check_recipient_access </b><i>type:table</i></dt> 
<dd>Search the specified <b><a href="/docs/linux/man/5-access/">access</a></b>(5) database for the resolved RCPT TO address, and execute the corresponding action.</dd> 
<dt><b>check_recipient_a_access </b><i>type:table</i></dt> 
<dd>Search the specified <b><a href="/docs/linux/man/5-access/">access</a></b>(5) database for the IP addresses for the RCPT TO domain, and execute the corresponding action. Note: a result of &quot;OK&quot; is not allowed for safety reasons. Instead, use DUNNO in order to exclude specific hosts from denylists. This feature is available in Postfix 3.0 and later.</dd> 
<dt><b>check_recipient_mx_access </b><i>type:table</i></dt> 
<dd>Search the specified <b><a href="/docs/linux/man/5-access/">access</a></b>(5) database for the MX hosts for the RCPT TO domain, and execute the corresponding action. If no MX record is found, look up A or AAAA records, just like the Postfix SMTP client would. Note: a result of &quot;OK&quot; is not allowed for safety reasons. Instead, use DUNNO in order to exclude specific hosts from denylists. This feature is available in Postfix 2.1 and later.</dd> 
<dt><b>check_recipient_ns_access </b><i>type:table</i></dt> 
<dd>Search the specified <b><a href="/docs/linux/man/5-access/">access</a></b>(5) database for the DNS servers for the RCPT TO domain, and execute the corresponding action. Note: a result of &quot;OK&quot; is not allowed for safety reasons. Instead, use DUNNO in order to exclude specific hosts from denylists. This feature is available in Postfix 2.1 and later.</dd> 
<dt><b>permit_auth_destination</b></dt> 
<dd>Permit the request when one of the following is true:</dd>
</dl>
<ul> <li>Postfix is a mail forwarder: the resolved RCPT TO domain matches $relay_domains or a subdomain thereof, and the address contains no sender-specified routing (user@elsewhere@domain),</li> <li>Postfix is the final destination: the resolved RCPT TO domain matches $mydestination, $inet_interfaces, $proxy_interfaces, $virtual_alias_domains, or $virtual_mailbox_domains, and the address contains no sender-specified routing (user@elsewhere@domain).</li>
</ul>
<dl> 
<dt><b>permit_mx_backup</b></dt> 
<dd>Permit the request when the local mail system is a backup MX for the RCPT TO domain, or when the domain is an authorized destination (see permit_auth_destination for definition).</dd>
</dl>
<ul> <li>Safety: permit_mx_backup does not accept addresses that have sender-specified routing information (example: user@elsewhere@domain).</li> <li>Safety: permit_mx_backup can be vulnerable to mis-use when access is not restricted with permit_mx_backup_networks.</li> <li>Safety: as of Postfix version 2.3, permit_mx_backup no longer accepts the address when the local mail system is a primary MX for the recipient domain. Exception: permit_mx_backup accepts the address when it specifies an authorized destination (see permit_auth_destination for definition).</li> <li>Limitation: mail may be rejected in case of a temporary DNS lookup problem with Postfix prior to version 2.0.</li>
</ul>
<dl> 
<dt><b>reject_non_fqdn_recipient</b></dt> 
<dd>Reject the request when the RCPT TO address specifies a domain that is not in fully-qualified domain form, as required by the RFC. <br/> The non_fqdn_reject_code parameter specifies the response code for rejected requests (default: 504).</dd> 
<dt><b>reject_rhsbl_recipient </b><i>rbl_domain=d.d.d.d</i></dt> 
<dd>Reject the request when the RCPT TO domain is listed with the A record &quot;<i>d.d.d.d</i>&quot; under <i>rbl_domain</i> (Postfix version 2.1 and later only). Each &quot;<i>d</i>&quot; is a number, or a pattern inside &quot;[]&quot; that contains one or more &quot;;&quot;-separated numbers or number..number ranges (Postfix version 2.8 and later). If no &quot;<i>=d.d.d.d</i>&quot; is specified, reject the request when the RCPT TO domain is listed with any A record under <i>rbl_domain</i>. <br/> The maps_rbl_reject_code parameter specifies the response code for rejected requests (default: 554); the default_rbl_reply parameter specifies the default server reply; and the rbl_reply_maps parameter specifies tables with server replies indexed by <i>rbl_domain</i>. <br/> NOTE: Always respect the usage policies of reputation services. Avoid public or ISP resolvers, unless the queries use your unique API key (see rbl_reply_maps for how to avoid leaking an API key in SMTP server responses). <br/> This feature is available in Postfix version 2.0 and later.</dd> 
<dt><b>reject_unauth_destination</b></dt> 
<dd>Reject the request unless one of the following is true:</dd>
</dl>
<ul> <li>Postfix is a mail forwarder: the resolved RCPT TO domain matches $relay_domains or a subdomain thereof, and contains no sender-specified routing (user@elsewhere@domain),</li> <li>Postfix is the final destination: the resolved RCPT TO domain matches $mydestination, $inet_interfaces, $proxy_interfaces, $virtual_alias_domains, or $virtual_mailbox_domains, and contains no sender-specified routing (user@elsewhere@domain). <br/> The relay_domains_reject_code parameter specifies the response code for rejected requests (default: 554).</li>
</ul>
<dl> 
<dt><b>defer_unauth_destination</b></dt> 
<dd>Reject the same requests as reject_unauth_destination, with a non-permanent error code. This feature is available in Postfix 2.10 and later.</dd> 
<dt><b>reject_unknown_recipient_domain</b></dt> 
<dd>Reject the request when Postfix is not final destination for the recipient domain, and the RCPT TO domain has 1) no DNS MX and no DNS A record or 2) a malformed MX record such as a record with a zero-length MX hostname (Postfix version 2.3 and later). <br/> The reply is specified with the unknown_address_reject_code parameter (default: 450), unknown_address_tempfail_action (default: defer_if_permit), or 556 (nullmx, Postfix 3.0 and later). See the respective parameter descriptions for details.</dd> 
<dt><b>reject_unlisted_recipient</b> (with Postfix version 2.0: check_recipient_maps)</dt> 
<dd>Reject the request when the RCPT TO address is not listed in the list of valid recipients for its domain class. See the smtpd_reject_unlisted_recipient parameter description for details. This feature is available in Postfix 2.1 and later.</dd> 
<dt><b>reject_unverified_recipient</b></dt> 
<dd>Reject the request when mail to the RCPT TO address is known to bounce, or when the recipient address destination is not reachable. Address verification information is managed by the <b><a href="/docs/linux/man/8-verify/">verify</a></b>(8) server; see the ADDRESS_VERIFICATION_README file for details. <br/> The unverified_recipient_reject_code parameter specifies the numerical response code when an address is known to bounce (default: 450, change it to 550 when you are confident that it is safe to do so). <br/> The unverified_recipient_defer_code parameter specifies the numerical response code when an address probe failed due to a temporary problem (default: 450). <br/> The unverified_recipient_tempfail_action parameter specifies the action after address probe failure due to a temporary problem (default: defer_if_permit). <br/> This feature breaks for aliased addresses with &quot;enable_original_recipient = no&quot; (Postfix &lt;= 3.2). <br/> This feature is available in Postfix 2.1 and later.</dd>
</dl>
<p>Other restrictions that are valid in this context:</p>
<ul> <li>Generic restrictions that can be used in any SMTP command context, described under smtpd_client_restrictions.</li> <li>SMTP command specific restrictions described under smtpd_client_restrictions, smtpd_helo_restrictions and smtpd_sender_restrictions.</li>
</ul>
<p>Example:</p>

<pre># The Postfix before 2.10 default mail relay policy. Later Postfix
# versions implement this preferably with smtpd_relay_restrictions.
smtpd_recipient_restrictions = permit_mynetworks, reject_unauth_destination</pre> <h2>smtpd_reject_filter_maps (default: empty)</h2>
<p>An optional filter that can replace a reject response from the Postfix SMTP server itself, or from a program that replies through the Postfix SMTP server. The filter is applied before the optional reject footers are appended. Typically, the filter will be a regexp: or pcre: table, where the left-hand side specifies a pattern, and the right-hand side specifies replacement text.</p>
<p>The input is a server response that starts with a 4XX or 5XX reply code (see RFC 5321), usually followed by an enhanced status code (see RFC 3463) and text. The filter returns replacement text or indicates that there was no match. This feature cannot be used to change a reject reply into a non-reject one or vice versa.</p>
<p>LIMITATION: smtpd_reject_filter_maps will not replace text that was already logged before the Postfix SMTP server replies to the remote SMTP client. To help with logfile analysis, the Postfix SMTP server logs both the unmodified reply (logged below as &quot;reject filter in&quot;) and the replacement reply (logged below as &quot;reject filter out&quot;).</p>
<p>Example:</p>

<pre>/etc/postfix/main.cf:
    smtpd_reject_filter_maps = regexp:/etc/postfix/smtpd_reject_filter</pre>

<pre>/etc/postfix/smtpd_reject_filter:
    # Replace soft reject with hard reject.
    /^451 4(\.6\.0 Alias expansion error)/ 550 5${1}</pre>

<pre>    # Silly rule for demo purposes.
    /^(4.+[^.])\.*$/ $1. See you later.</pre>

<pre>/var/log/maillog:
    NOQUEUE: reject filter in: 451 4.6.0 Alias expansion error
    NOQUEUE: reject filter out: 550 5.6.0 Alias expansion error</pre>
<p>This feature is available in Postfix &gt;= 3.11.</p> <h2>smtpd_reject_footer (default: empty)</h2>
<p>Optional information that is appended after each Postfix SMTP server 4XX or 5XX response.</p>
<p>The following example uses &quot;\c&quot; at the start of the template (supported in Postfix 2.10 and later) to suppress the line break between the reply text and the footer text. With earlier Postfix versions, the footer text always begins on a new line, and the &quot;\c&quot; is output literally.</p>

<pre>/etc/postfix/main.cf:
    smtpd_reject_footer = \c. For assistance, call 800-555-0101.
     Please provide the following information in your problem report:
     time ($localtime), client ($client_address) and server
     ($server_name).</pre>
<p>Server response:</p>

<pre>    550-5.5.1 &lt;user@example&gt; Recipient address rejected: User
    unknown. For assistance, call 800-555-0101. Please provide the
    following information in your problem report: time (Jan 4 15:42:00),
    client (192.168.1.248) and server (mail1.example.com).</pre>
<p>Note: the above text is meant to make it easier to find the Postfix logfile records for a failed SMTP session. The text itself is not logged to the Postfix SMTP server's maillog file.</p>
<p>Be sure to keep the text as short as possible. Long text may be truncated before it is logged to the remote SMTP client's maillog file, or before it is returned to the sender in a delivery status notification.</p>
<p>The template text is not subject to Postfix configuration parameter $name expansion. Instead, this feature supports a limited number of $name attributes in the footer text. These attributes are replaced with their current value for the SMTP session.</p>
<p>Note: specify $$name in footer text that is looked up from regexp: or pcre:-based smtpd_reject_footer_maps, otherwise the Postfix server will not use the footer text and will log a warning instead.</p>
<dl> 
<dt><b>client_address</b></dt> 
<dd>The Client IP address that is logged in the maillog file.</dd> 
<dt><b>client_port</b></dt> 
<dd>The client TCP port that is logged in the maillog file.</dd> 
<dt><b>localtime</b></dt> 
<dd>The server local time (Mmm dd hh:mm:ss) that is logged in the maillog file.</dd> 
<dt><b>server_name</b></dt> 
<dd>The server's myhostname value. This attribute is made available for sites with multiple MTAs (perhaps behind a load-balancer), where the server name can help the server support team to quickly find the right log files.</dd>
</dl>
<p>Notes:</p>
<ul> <li>NOT SUPPORTED are other attributes such as sender, recipient, or main.cf parameters.</li> <li>For safety reasons, text that does not match $smtpd_expansion_filter is censored.</li>
</ul>
<p>This feature supports the two-character sequence \n as a request for a line break in the footer text. Postfix automatically inserts after each line break the three-digit SMTP reply code (and optional enhanced status code) from the original Postfix reject message.</p>
<p>To work around mail software that mis-handles multi-line replies, specify the two-character sequence \c at the start of the template. This suppresses the line break between the reply text and the footer text (Postfix 2.10 and later).</p>
<p>This feature is available in Postfix 2.8 and later.</p> <h2>smtpd_reject_footer_maps (default: empty)</h2>
<p>Lookup tables, indexed by the complete Postfix SMTP server 4xx or 5xx response, with reject footer templates. See smtpd_reject_footer for details.</p>
<p>Specify zero or more &quot;type:name&quot; lookup tables, separated by whitespace or comma. Tables will be searched in the specified order until a match is found.</p>
<p>This feature is available in Postfix 3.4 and later.</p> <h2>smtpd_reject_unlisted_recipient (default: yes)</h2>
<p>Request that the Postfix SMTP server rejects mail for unknown recipient addresses, even when no explicit reject_unlisted_recipient access restriction is specified. This prevents the Postfix queue from filling up with undeliverable MAILER-DAEMON messages.</p>
<p>An address is considered &quot;unknown&quot; when 1) it does not match a <b><a href="/docs/linux/man/5-virtual/">virtual</a></b>(5) alias or <b><a href="/docs/linux/man/5-canonical/">canonical</a></b>(5) mapping, and 2) the address is not valid for its address class. For a definition of class-based address validation, see ADDRESS_CLASS_README.</p>
<p>This feature is available in Postfix 2.1 and later.</p> <h2>smtpd_reject_unlisted_sender (default: no)</h2>
<p>Request that the Postfix SMTP server rejects mail from unknown sender addresses, even when no explicit reject_unlisted_sender access restriction is specified. This can slow down an explosion of forged mail from worms or viruses.</p>
<p>An address is considered &quot;unknown&quot; when 1) it does not match a <b><a href="/docs/linux/man/5-virtual/">virtual</a></b>(5) alias or <b><a href="/docs/linux/man/5-canonical/">canonical</a></b>(5) mapping, and 2) the address is not valid for its address class. For a definition of class-based address validation, see ADDRESS_CLASS_README.</p>
<p>This feature is available in Postfix 2.1 and later.</p> <h2>smtpd_relay_before_recipient_restrictions (default: see postconf -d output)</h2>
<p>Evaluate smtpd_relay_restrictions before smtpd_recipient_restrictions. Historically, smtpd_relay_restrictions was evaluated after smtpd_recipient_restrictions, contradicting documented behavior.</p>
<p>Background: the smtpd_relay_restrictions feature is primarily designed to enforce a mail relaying policy, while smtpd_recipient_restrictions is primarily designed to enforce spam blocking policy. Both are evaluated while replying to the RCPT TO command, and both support the same features.</p>
<p>This feature is available in Postfix 3.6 and later.</p> <h2>smtpd_relay_restrictions (default: permit_mynetworks, permit_sasl_authenticated, defer_unauth_destination)</h2>
<p>Access restrictions for mail relay control that the Postfix SMTP server applies in the context of the RCPT TO command, before smtpd_recipient_restrictions. See SMTPD_ACCESS_README, section &quot;Delayed evaluation of SMTP access restriction lists&quot; for a discussion of evaluation context and time.</p>
<p>With Postfix versions before 2.10, the rules for relay permission and spam blocking were combined under smtpd_recipient_restrictions, resulting in error-prone configuration. As of Postfix 2.10, relay permission rules are preferably implemented with smtpd_relay_restrictions, so that a permissive spam blocking policy under smtpd_recipient_restrictions will no longer result in a permissive mail relay policy.</p>
<p>For backwards compatibility, sites that migrate from Postfix versions before 2.10 can set smtpd_relay_restrictions to the empty value, and use smtpd_recipient_restrictions exactly as before.</p>
<p>By default, the Postfix SMTP server accepts:</p>
<ul> <li>Mail from clients whose IP address matches $mynetworks, or:</li> <li>Mail from clients who are SASL authenticated, or:</li> <li>Mail to remote destinations that match $relay_domains, except for addresses that contain sender-specified routing (user@elsewhere@domain), or:</li> <li>Mail to local destinations that match $inet_interfaces or $proxy_interfaces, $mydestination, $virtual_alias_domains, or $virtual_mailbox_domains.</li>
</ul>
<p>IMPORTANT: Either the smtpd_relay_restrictions or the smtpd_recipient_restrictions parameter must specify at least one of the following restrictions. Otherwise Postfix will refuse to receive mail:</p>

<pre>reject, reject_unauth_destination</pre>
<pre>defer, defer_if_permit, defer_unauth_destination</pre><p>Specify a list of restrictions, separated by commas and/or whitespace. Continue long lines by starting the next line with whitespace. The same restrictions are available as documented under smtpd_recipient_restrictions.</p>
<p>This feature is available in Postfix 2.10 and later.</p> <h2>smtpd_restriction_classes (default: empty)</h2>
<p>User-defined aliases for groups of access restrictions. The aliases can be specified in smtpd_recipient_restrictions etc., and on the right-hand side of a Postfix <b><a href="/docs/linux/man/5-access/">access</a></b>(5) table.</p>
<p>One major application is for implementing per-recipient UCE control. See the RESTRICTION_CLASS_README document for other examples.</p> <h2>smtpd_sasl_application_name (default: smtpd)</h2>
<p>The application name that the Postfix SMTP server uses for SASL server initialization. This controls the name of the SASL configuration file. The default value is <b>smtpd</b>, corresponding to a SASL configuration file named <b>smtpd.conf</b>.</p>
<p>This feature is available in Postfix 2.1 and 2.2. With Postfix 2.3 it was renamed to smtpd_sasl_path.</p> <h2>smtpd_sasl_auth_enable (default: no)</h2>
<p>Enable SASL authentication in the Postfix SMTP server. By default, the Postfix SMTP server does not use authentication.</p>
<p>If a remote SMTP client is authenticated, the permit_sasl_authenticated access restriction can be used to permit relay access, like this:</p>

<pre># With Postfix 2.10 and later, the mail relay policy is
# preferably specified under smtpd_relay_restrictions.
smtpd_relay_restrictions =
    permit_mynetworks, permit_sasl_authenticated, ...</pre>

<pre># With Postfix before 2.10, the relay policy can be
# specified only under smtpd_recipient_restrictions.
smtpd_recipient_restrictions =
    permit_mynetworks, permit_sasl_authenticated, ...</pre><p>To reject all SMTP connections from unauthenticated clients, specify &quot;smtpd_delay_reject = yes&quot; (which is the default) and use:</p>

<pre>smtpd_client_restrictions = permit_sasl_authenticated, reject</pre><p>See the SASL_README file for SASL configuration and operation details.</p> <h2>smtpd_sasl_authenticated_header (default: no)</h2>
<p>Report the SASL authenticated user name in the <b><a href="/docs/linux/man/8-smtpd/">smtpd</a></b>(8) Received message header.</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>smtpd_sasl_exceptions_networks (default: empty)</h2>
<p>What remote SMTP clients the Postfix SMTP server will not offer AUTH support to.</p>
<p>Some clients (Netscape 4 at least) have a bug that causes them to require a login and password whenever AUTH is offered, whether it's necessary or not. To work around this, specify, for example, $mynetworks to prevent Postfix from offering AUTH to local clients.</p>
<p>Specify a list of network/netmask patterns, separated by commas and/or whitespace. The mask specifies the number of bits in the network part of a host address. You can also specify &quot;/file/name&quot; or &quot;type:table&quot; patterns. A &quot;/file/name&quot; pattern is replaced by its contents; a &quot;type:table&quot; lookup table is matched when a table entry matches a lookup string (the lookup result is ignored). Continue long lines by starting the next line with whitespace. Specify &quot;!pattern&quot; to exclude an address or network block from the list. The form &quot;!/file/name&quot; is supported only in Postfix version 2.4 and later.</p>
<p>Note: IP version 6 address information must be specified inside [] in the smtpd_sasl_exceptions_networks value, and in files specified with &quot;/file/name&quot;. IP version 6 addresses contain the &quot;:&quot; character, and would otherwise be confused with a &quot;type:table&quot; pattern.</p>
<p>Example:</p>

<pre>smtpd_sasl_exceptions_networks = $mynetworks</pre>
<p>This feature is available in Postfix 2.1 and later.</p> <h2>smtpd_sasl_local_domain (default: empty)</h2>
<p>The name of the Postfix SMTP server's local SASL authentication realm.</p>
<p>By default, the local authentication realm name is the null string.</p>
<p>Examples:</p>

<pre>smtpd_sasl_local_domain = $mydomain
smtpd_sasl_local_domain = $myhostname</pre> <h2>smtpd_sasl_mechanism_filter (default: !external, static:rest)</h2>
<p>If non-empty, a filter for the SASL mechanism names that the Postfix SMTP server will announce in the EHLO response. By default, the Postfix SMTP server will not announce the EXTERNAL mechanism, because Postfix support for that is not implemented.</p>
<p>Specify mechanism names, &quot;/file/name&quot; patterns, or &quot;type:table&quot; lookup tables, separated by comma or whitespace. The right-hand side result from &quot;type:table&quot; lookups is ignored. Specify &quot;!pattern&quot; to exclude a mechanism name from the list.</p>
<p>Examples:</p>

<pre>smtpd_sasl_mechanism_filter = !external, !gssapi, static:rest
smtpd_sasl_mechanism_filter = login, plain
smtpd_sasl_mechanism_filter = /etc/postfix/smtpd_mechs</pre>
<p>This feature is available in Postfix 3.6 and later.</p> <h2>smtpd_sasl_path (default: smtpd)</h2>
<p>Implementation-specific information that the Postfix SMTP server passes through to the SASL plug-in implementation that is selected with <b>smtpd_sasl_type</b>. Typically this specifies the name of a configuration file or rendezvous point.</p>
<p>This feature is available in Postfix 2.3 and later. In earlier releases it was called <b>smtpd_sasl_application_name</b>.</p> <h2>smtpd_sasl_response_limit (default: 12288)</h2>
<p>The maximum length of a SASL client's response to a server challenge. When the client's &quot;initial response&quot; is longer than the normal limit for SMTP commands, the client must omit its initial response, and wait for an empty server challenge; it can then send what would have been its &quot;initial response&quot; as a response to the empty server challenge. RFC4954 requires the server to accept client responses up to at least 12288 octets of base64-encoded text. The default value is therefore also the minimum value accepted for this parameter.</p>
<p>This feature is available in Postfix 3.4 and later. Prior versions use &quot;line_length_limit&quot;, which may need to be raised to accommodate larger client responses, as may be needed with GSSAPI authentication of Windows AD users who are members of many groups.</p> <h2>smtpd_sasl_security_options (default: noanonymous)</h2>
<p>Postfix SMTP server SASL security options; as of Postfix 2.3 the list of available features depends on the SASL server implementation that is selected with <b>smtpd_sasl_type</b>.</p>
<p>The following security features are defined for the <b>cyrus</b> server SASL implementation:</p>
<p>Restrict what authentication mechanisms the Postfix SMTP server will offer to the client. The list of available authentication mechanisms is system dependent.</p>
<p>Specify zero or more of the following:</p>
<dl> 
<dt><b>noplaintext</b></dt> 
<dd>Disallow methods that use plaintext passwords.</dd> 
<dt><b>noactive</b></dt> 
<dd>Disallow methods subject to active (non-dictionary) attack.</dd> 
<dt><b>nodictionary</b></dt> 
<dd>Disallow methods subject to passive (dictionary) attack.</dd> 
<dt><b>noanonymous</b></dt> 
<dd>Disallow methods that allow anonymous authentication.</dd> 
<dt><b>forward_secrecy</b></dt> 
<dd>Only allow methods that support forward secrecy (Dovecot only).</dd> 
<dt><b>mutual_auth</b></dt> 
<dd>Only allow methods that provide mutual authentication (not available with Cyrus SASL version 1).</dd>
</dl>
<p>By default, the Postfix SMTP server accepts plaintext passwords but not anonymous logins.</p>
<p>Warning: it appears that clients try authentication methods in the order as advertised by the server (e.g., PLAIN ANONYMOUS CRAM-MD5) which means that if you disable plaintext passwords, clients will log in anonymously, even when they should be able to use CRAM-MD5. So, if you disable plaintext logins, disable anonymous logins too. Postfix treats anonymous login as no authentication.</p>
<p>Example:</p>

<pre>smtpd_sasl_security_options = noanonymous, noplaintext</pre> <h2>smtpd_sasl_service (default: smtp)</h2>
<p>The service name that is passed to the SASL plug-in that is selected with <b>smtpd_sasl_type</b> and <b>smtpd_sasl_path</b>.</p>
<p>This feature is available in Postfix 2.11 and later. Prior versions behave as if &quot;<b>smtp</b>&quot; is specified.</p> <h2>smtpd_sasl_tls_security_options (default: $smtpd_sasl_security_options)</h2>
<p>The SASL authentication security options that the Postfix SMTP server uses for TLS encrypted SMTP sessions.</p>
<p>This feature is available in Postfix 2.2 and later.</p> <h2>smtpd_sasl_type (default: cyrus)</h2>
<p>The SASL plug-in type that the Postfix SMTP server should use for authentication. The available types are listed with the &quot;<b>postconf -a</b>&quot; command.</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>smtpd_sender_login_maps (default: empty)</h2>
<p>Optional lookup table with the SASL login names that own the envelope sender (MAIL FROM) addresses.</p>
<p> <br/> Note: to enforce that the From: header address matches the envelope sender (MAIL FROM) address, use an external filter such as a Milter, for the submission or submissions (formerly called smtps ) services. For example: https://github.com/magcks/milterfrom. <br/>
</p>
<p>Specify zero or more &quot;type:name&quot; lookup tables, separated by whitespace or comma. Tables will be searched in the specified order until a match is found. With lookups from indexed files such as DB or DBM, or from networked tables such as NIS, LDAP or SQL, the following search operations are done with a sender address of <i>user@domain</i>:</p>
<dl> 
<dt>1) <i>user@domain</i></dt> 
<dd>This table lookup is always done and has the highest precedence.</dd> 
<dt>2) <i>user</i></dt> 
<dd>This table lookup is done only when the <i>domain</i> part of the sender address matches $myorigin, $mydestination, $inet_interfaces or $proxy_interfaces.</dd> 
<dt>3) <i>@domain</i></dt> 
<dd>This table lookup is done last and has the lowest precedence.</dd>
</dl>
<p>In all cases the result of table lookup must be either &quot;not found&quot; or a list of SASL login names separated by comma and/or whitespace.</p> <h2>smtpd_sender_restrictions (default: empty)</h2>
<p>Optional restrictions that the Postfix SMTP server applies in the context of a client MAIL FROM command. See SMTPD_ACCESS_README, section &quot;Delayed evaluation of SMTP access restriction lists&quot; for a discussion of evaluation context and time.</p>
<p>The default is to permit everything.</p>
<p>Specify a list of restrictions, separated by commas and/or whitespace. Continue long lines by starting the next line with whitespace. Restrictions are applied in the order as specified; the first restriction that matches wins.</p>
<p>The following restrictions are specific to the sender address received with the MAIL FROM command.</p>
<dl> 
<dt><b>check_sender_access </b><i>type:table</i></dt> 
<dd>Search the specified <b><a href="/docs/linux/man/5-access/">access</a></b>(5) database for the MAIL FROM address, and execute the corresponding action.</dd> 
<dt><b>check_sender_a_access </b><i>type:table</i></dt> 
<dd>Search the specified <b><a href="/docs/linux/man/5-access/">access</a></b>(5) database for the IP addresses for the MAIL FROM domain, and execute the corresponding action. Note: a result of &quot;OK&quot; is not allowed for safety reasons. Instead, use DUNNO in order to exclude specific hosts from denylists. This feature is available in Postfix 3.0 and later.</dd> 
<dt><b>check_sender_mx_access </b><i>type:table</i></dt> 
<dd>Search the specified <b><a href="/docs/linux/man/5-access/">access</a></b>(5) database for the MX hosts for the MAIL FROM domain, and execute the corresponding action. If no MX record is found, look up A or AAAA records, just like the Postfix SMTP client would. Note: a result of &quot;OK&quot; is not allowed for safety reasons. Instead, use DUNNO in order to exclude specific hosts from denylists. This feature is available in Postfix 2.1 and later.</dd> 
<dt><b>check_sender_ns_access </b><i>type:table</i></dt> 
<dd>Search the specified <b><a href="/docs/linux/man/5-access/">access</a></b>(5) database for the DNS servers for the MAIL FROM domain, and execute the corresponding action. Note: a result of &quot;OK&quot; is not allowed for safety reasons. Instead, use DUNNO in order to exclude specific hosts from denylists. This feature is available in Postfix 2.1 and later.</dd> 
<dt><b>reject_authenticated_sender_login_mismatch</b></dt> 
<dd>Reject the request when the client is authenticated with SASL, but either the MAIL FROM address is not listed in $smtpd_sender_login_maps, or the SASL login name is not an owner for that address. <br/> This prevents an authenticated client from using a MAIL FROM address that they do not explicitly own. <br/> Note: to enforce that the From: header address matches the envelope sender (MAIL FROM) address, use an external filter such as a Milter, for the submission or submissions (formerly called smtps) services. For example: https://github.com/magcks/milterfrom. <br/> This feature is available in Postfix version 2.1 and later.</dd> 
<dt><b>reject_known_sender_login_mismatch</b></dt> 
<dd>When the client is authenticated with SASL, reject the request when the MAIL FROM address is listed in $smtpd_sender_login_maps, but the SASL login name is not an owner for that address. <br/> When the client is not authenticated with SASL, reject the request when SASL is enabled, and the MAIL FROM address is listed in $smtpd_sender_login_maps. <br/> This protects any MAIL FROM address that is listed in $smtpd_sender_login_maps, while still allowing a client to use any unlisted MAIL FROM address. <br/> Note: to enforce that the From: header address matches the envelope sender (MAIL FROM) address, use an external filter such as a Milter, for the submission or submissions (formerly called smtps) services. For example: https://github.com/magcks/milterfrom. <br/> This feature is available in Postfix version 2.11 and later.</dd> 
<dt><b>reject_non_fqdn_sender</b></dt> 
<dd>Reject the request when the MAIL FROM address specifies a domain that is not in fully-qualified domain form as required by the RFC. <br/> The non_fqdn_reject_code parameter specifies the response code for rejected requests (default: 504).</dd> 
<dt><b>reject_rhsbl_sender </b><i>rbl_domain=d.d.d.d</i></dt> 
<dd>Reject the request when the MAIL FROM domain is listed with the A record &quot;<i>d.d.d.d</i>&quot; under <i>rbl_domain</i> (Postfix version 2.1 and later only). Each &quot;<i>d</i>&quot; is a number, or a pattern inside &quot;[]&quot; that contains one or more &quot;;&quot;-separated numbers or number..number ranges (Postfix version 2.8 and later). If no &quot;<i>=d.d.d.d</i>&quot; is specified, reject the request when the MAIL FROM domain is listed with any A record under <i>rbl_domain</i>. <br/> The maps_rbl_reject_code parameter specifies the response code for rejected requests (default: 554); the default_rbl_reply parameter specifies the default server reply; and the rbl_reply_maps parameter specifies tables with server replies indexed by <i>rbl_domain</i>. <br/> NOTE: Always respect the usage policies of reputation services. Avoid public or ISP resolvers, unless the queries use your unique API key (see rbl_reply_maps for how to avoid leaking an API key in SMTP server responses). <br/> This feature is available in Postfix 2.0 and later.</dd> 
<dt><b>reject_sender_login_mismatch</b></dt> 
<dd>As of Postfix 2.1, this is an alias for &quot;reject_authenticated_sender_login_mismatch, reject_unauthenticated_sender_login_mismatch&quot;.</dd> 
<dt><b>reject_unauthenticated_sender_login_mismatch</b></dt> 
<dd>Reject the request when SASL is enabled, the MAIL FROM address is listed in $smtpd_sender_login_maps, but the client is not authenticated with SASL. <br/> With SASL enabled, this prevents an unauthenticated client from using any MAIL FROM address that is listed in $smtpd_sender_login_maps. <br/> Note: to enforce that the From: header address matches the envelope sender (MAIL FROM) address, use an external filter such as a Milter, for the submission or submissions (formerly called smtps) services. For example: https://github.com/magcks/milterfrom. <br/> This feature is available in Postfix version 2.1 and later.</dd> 
<dt><b>reject_unknown_sender_domain</b></dt> 
<dd>Reject the request when Postfix is not the final destination for the sender address, and the MAIL FROM domain has 1) no DNS MX and no DNS A record, or 2) a malformed MX record such as a record with a zero-length MX hostname (Postfix version 2.3 and later). <br/> The reply is specified with the unknown_address_reject_code parameter (default: 450), unknown_address_tempfail_action (default: defer_if_permit), or 550 (nullmx, Postfix 3.0 and later). See the respective parameter descriptions for details.</dd> 
<dt><b>reject_unlisted_sender</b></dt> 
<dd>Reject the request when the MAIL FROM address is not listed in the list of valid recipients for its domain class. See the smtpd_reject_unlisted_sender parameter description for details. This feature is available in Postfix 2.1 and later.</dd> 
<dt><b>reject_unverified_sender</b></dt> 
<dd>Reject the request when mail to the MAIL FROM address is known to bounce, or when the sender address destination is not reachable. Address verification information is managed by the <b><a href="/docs/linux/man/8-verify/">verify</a></b>(8) server; see the ADDRESS_VERIFICATION_README file for details. <br/> The unverified_sender_reject_code parameter specifies the numerical response code when an address is known to bounce (default: 450, change into 550 when you are confident that it is safe to do so). <br/> The unverified_sender_defer_code specifies the numerical response code when an address probe failed due to a temporary problem (default: 450). <br/> The unverified_sender_tempfail_action parameter specifies the action after address probe failure due to a temporary problem (default: defer_if_permit). <br/> This feature breaks for aliased addresses with &quot;enable_original_recipient = no&quot; (Postfix &lt;= 3.2). <br/> This feature is available in Postfix 2.1 and later.</dd>
</dl>
<p>Other restrictions that are valid in this context:</p>
<ul> <li>Generic restrictions that can be used in any SMTP command context, described under smtpd_client_restrictions.</li> <li>SMTP command specific restrictions described under smtpd_client_restrictions and smtpd_helo_restrictions.</li> <li>SMTP command specific restrictions described under smtpd_recipient_restrictions. When recipient restrictions are listed under smtpd_sender_restrictions, they have effect only with &quot;smtpd_delay_reject = yes&quot;, so that $smtpd_sender_restrictions is evaluated at the time of the RCPT TO command.</li>
</ul>
<p>Examples:</p>

<pre>smtpd_sender_restrictions = reject_unknown_sender_domain
smtpd_sender_restrictions = reject_unknown_sender_domain,
    check_sender_access lmdb:/etc/postfix/access</pre>
<p>Instead of lmdb:, some systems use cdb:, hash:, or dbm:.</p>
<p>Execute the command &quot;postmap /etc/postfix/access&quot; after you change the access file, to (re)build a default-type indexed file. Execute &quot;postmap <i>type</i>:/etc/postfix/access&quot; to specify an explicit type.</p>
<p>The default indexed file type is configured with the default_database_type parameter. To list available explicit types, execute the command &quot;postconf -m&quot;.</p>
<p>Configuration changes will become visible after a minute or so. Use &quot;postfix reload&quot; to eliminate the delay.</p> <h2>smtpd_service_name (default: smtpd)</h2>
<p>The internal service that <b><a href="/docs/linux/man/8-postscreen/">postscreen</a></b>(8) hands off allowed connections to. In a future version there may be different classes of SMTP service.</p>
<p>This feature is available in Postfix 2.8.</p> <h2>smtpd_soft_error_limit (default: 10)</h2>
<p>The number of errors a remote SMTP client is allowed to make without delivering mail before the Postfix SMTP server slows down all its responses.</p>
<ul> <li>With Postfix version 2.1 and later, when the error count is &gt; $smtpd_soft_error_limit, the Postfix SMTP server delays all responses by $smtpd_error_sleep_time.</li> <li>With Postfix versions 2.0 and earlier, when the error count is &gt; $smtpd_soft_error_limit, the Postfix SMTP server delays all responses by the larger of (number of errors) seconds or $smtpd_error_sleep_time.</li> <li>With Postfix versions 2.0 and earlier, when the error count is &lt;= $smtpd_soft_error_limit, the Postfix SMTP server delays 4XX and 5XX responses by $smtpd_error_sleep_time.</li>
</ul> <h2>smtpd_starttls_timeout (default: see postconf -d output)</h2>
<p>The time limit for Postfix SMTP server write and read operations during TLS startup and shutdown handshake procedures. The current default value is stress-dependent. Before Postfix version 2.8, it was fixed at 300s.</p>
<p>Specify a non-zero time value (an integral value plus an optional one-letter suffix that specifies the time unit). Time units: s (seconds), m (minutes), h (hours), d (days), w (weeks). The default time unit is s (seconds).</p>
<p>This feature is available in Postfix 2.2 and later.</p> <h2>smtpd_timeout (default: normal: 300s, overload: 10s)</h2>
<p>When the Postfix SMTP server wants to send an SMTP server response, how long the Postfix SMTP server will wait for an underlying network write operation to complete; and when the Postfix SMTP server Postfix wants to receive an SMTP client request, how long the Postfix SMTP server will wait for an underlying network read operation to complete. See the smtpd_per_request_deadline for how this time limit may be enforced (with Postfix 2.9-3.6 see smtpd_per_record_deadline).</p>
<p>Normally the default limit is 300s, but it changes under overload to just 10s. With Postfix 2.5 and earlier, the SMTP server always uses a time limit of 300s by default.</p>
<p>Note: if you set SMTP time limits to very large values you may have to update the global ipc_timeout parameter.</p>
<p>Specify a non-zero time value (an integral value plus an optional one-letter suffix that specifies the time unit). Time units: s (seconds), m (minutes), h (hours), d (days), w (weeks). The default time unit is s (seconds).</p> <h2>smtpd_tls_CAfile (default: empty)</h2>
<p>A file containing (PEM format) CA certificates of root CAs trusted to sign either remote SMTP client certificates or intermediate CA certificates. These are loaded into memory before the <b><a href="/docs/linux/man/8-smtpd/">smtpd</a></b>(8) server enters the chroot jail. If the number of trusted roots is large, consider using smtpd_tls_CApath instead, but note that the latter directory must be present in the chroot jail if the <b><a href="/docs/linux/man/8-smtpd/">smtpd</a></b>(8) server is chrooted. This file may also be used to augment the server certificate trust chain, but it is best to include all the required certificates directly in the server certificate file.</p>
<p>Specify &quot;smtpd_tls_CAfile = /path/to/system_CA_file&quot; to use ONLY the system-supplied default Certification Authority certificates.</p>
<p>Specify &quot;tls_append_default_CA = no&quot; to prevent Postfix from appending the system-supplied default CAs and trusting third-party certificates.</p>
<p>By default (see smtpd_tls_ask_ccert), client certificates are not requested, and smtpd_tls_CAfile should remain empty. If you do make use of client certificates, the distinguished names (DNs) of the Certification Authorities listed in smtpd_tls_CAfile are sent to the remote SMTP client in the client certificate request message. MUAs with multiple client certificates may use the list of preferred Certification Authorities to select the correct client certificate. You may want to put your &quot;preferred&quot; CA or CAs in this file, and install other trusted CAs in $smtpd_tls_CApath.</p>
<p>Example:</p>

<pre>smtpd_tls_CAfile = /etc/postfix/CAcert.pem</pre>
<p>This feature is available in Postfix 2.2 and later.</p> <h2>smtpd_tls_CApath (default: empty)</h2>
<p>A directory containing (PEM format) CA certificates of root CAs trusted to sign either remote SMTP client certificates or intermediate CA certificates. Do not forget to create the necessary &quot;hash&quot; links with, for example, &quot;$OPENSSL_HOME/bin/c_rehash /etc/postfix/certs&quot;. To use smtpd_tls_CApath in chroot mode, this directory (or a copy) must be inside the chroot jail.</p>
<p>Specify &quot;smtpd_tls_CApath = /path/to/system_CA_directory&quot; to use ONLY the system-supplied default Certification Authority certificates.</p>
<p>Specify &quot;tls_append_default_CA = no&quot; to prevent Postfix from appending the system-supplied default CAs and trusting third-party certificates.</p>
<p>By default (see smtpd_tls_ask_ccert), client certificates are not requested, and smtpd_tls_CApath should remain empty. In contrast to smtpd_tls_CAfile, DNs of Certification Authorities installed in $smtpd_tls_CApath are not included in the client certificate request message. MUAs with multiple client certificates may use the list of preferred Certification Authorities to select the correct client certificate. You may want to put your &quot;preferred&quot; CA or CAs in $smtpd_tls_CAfile, and install the remaining trusted CAs in $smtpd_tls_CApath.</p>
<p>Example:</p>

<pre>smtpd_tls_CApath = /etc/postfix/certs</pre>
<p>This feature is available in Postfix 2.2 and later.</p> <h2>smtpd_tls_always_issue_session_ids (default: yes)</h2>
<p>Force the Postfix SMTP server to issue a TLS session id, even when TLS session caching is turned off (smtpd_tls_session_cache_database is empty). This behavior is compatible with Postfix &lt; 2.3.</p>
<p>With Postfix 2.3 and later the Postfix SMTP server can disable session id generation when TLS session caching is turned off. This keeps remote SMTP clients from caching sessions that almost certainly cannot be re-used.</p>
<p>By default, the Postfix SMTP server always generates TLS session ids. This works around a known defect in mail client applications such as MS Outlook, and may also prevent interoperability issues with other MTAs.</p>
<p>Example:</p>

<pre>smtpd_tls_always_issue_session_ids = no</pre>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>smtpd_tls_ask_ccert (default: no)</h2>
<p>Ask a remote SMTP client for a client certificate. This information is needed for certificate based mail relaying with, for example, the permit_tls_clientcerts feature.</p>
<p>Some clients such as Netscape will either complain if no certificate is available (for the list of CAs in $smtpd_tls_CAfile) or will offer multiple client certificates to choose from. This may be annoying, so this option is &quot;off&quot; by default.</p>
<p>This feature is available in Postfix 2.2 and later.</p> <h2>smtpd_tls_auth_only (default: no)</h2>
<p>When TLS encryption is optional in the Postfix SMTP server, do not announce or accept SASL authentication over unencrypted connections.</p>
<p>This feature is available in Postfix 2.2 and later.</p> <h2>smtpd_tls_ccert_verifydepth (default: 9)</h2>
<p>The verification depth for remote SMTP client certificates. A depth of 1 is sufficient if the issuing CA is listed in a local CA file.</p>
<p>The default verification depth is 9 (the OpenSSL default) for compatibility with earlier Postfix behavior. Prior to Postfix 2.5, the default value was 5, but the limit was not actually enforced. If you have set this to a lower non-default value, certificates with longer trust chains may now fail to verify. Certificate chains with 1 or 2 CAs are common, deeper chains are more rare and any number between 5 and 9 should suffice in practice. You can choose a lower number if, for example, you trust certificates directly signed by an issuing CA but not any CAs it delegates to.</p>
<p>This feature is available in Postfix 2.2 and later.</p> <h2>smtpd_tls_cert_file (default: empty)</h2>
<p>File with the Postfix SMTP server RSA certificate in PEM format. This file may also contain the Postfix SMTP server private RSA key. With Postfix &gt;= 3.4 the preferred way to configure server keys and certificates is via the &quot;smtpd_tls_chain_files&quot; parameter.</p>
<p>Public Internet MX hosts without certificates signed by a &quot;reputable&quot; CA must generate, and be prepared to present to most clients, a self-signed or private-CA signed certificate. The client will not be able to authenticate the server, but unless it is running Postfix 2.3 or similar software, it will still insist on a server certificate.</p>
<p>For servers that are <b>not</b> public Internet MX hosts, Postfix supports configurations with no certificates. This entails the use of just the anonymous TLS ciphers, which are not supported by typical SMTP clients. Since some clients may not fall back to plain text after a TLS handshake failure, a certificate-less Postfix SMTP server will be unable to receive email from some TLS-enabled clients. To avoid accidental configurations with no certificates, Postfix enables certificate-less operation only when the administrator explicitly sets &quot;smtpd_tls_cert_file = none&quot;. This ensures that new Postfix SMTP server configurations will not accidentally enable TLS without certificates.</p>
<p>Note that server certificates are not optional in TLS 1.3. To run without certificates you'd have to disable the TLS 1.3 protocol by including '!TLSv1.3' in &quot;smtpd_tls_protocols&quot; and perhaps also &quot;smtpd_tls_mandatory_protocols&quot;. It is simpler instead to just configure a certificate chain. Certificate-less operation is not recommended.</p>
<p>Both RSA and DSA certificates are supported. When both types are present, the cipher used determines which certificate will be presented to the client. For Netscape and OpenSSL clients without special cipher choices the RSA certificate is preferred.</p>
<p>To enable a remote SMTP client to verify the Postfix SMTP server certificate, the issuing CA certificates must be made available to the client. You should include the required certificates in the server certificate file, the server certificate first, then the issuing CA(s) (bottom-up order).</p>
<p>Example: the certificate for &quot;server.example.com&quot; was issued by &quot;intermediate CA&quot; which itself has a certificate of &quot;root CA&quot;. Create the server.pem file with &quot;cat server_cert.pem intermediate_CA.pem root_CA.pem &gt; server.pem&quot;.</p>
<p>If you also want to verify client certificates issued by these CAs, you can add the CA certificates to the smtpd_tls_CAfile, in which case it is not necessary to have them in the smtpd_tls_cert_file, smtpd_tls_dcert_file (obsolete) or smtpd_tls_eccert_file.</p>
<p>A certificate supplied here must be usable as an SSL server certificate and hence pass the &quot;openssl verify -purpose sslserver ...&quot; test.</p>
<p>Example:</p>

<pre>smtpd_tls_cert_file = /etc/postfix/server.pem</pre>
<p>This feature is available in Postfix 2.2 and later.</p> <h2>smtpd_tls_chain_files (default: empty)</h2>
<p>List of one or more PEM files, each holding one or more private keys directly followed by a corresponding certificate chain. The file names are separated by commas and/or whitespace. This parameter obsoletes the legacy algorithm-specific key and certificate file settings. When this parameter is non-empty, the legacy parameters are ignored, and a warning is logged if any are also non-empty.</p>
<p>With the proliferation of multiple private key algorithms-which, as of OpenSSL 1.1.1, include DSA (obsolete), RSA, ECDSA, Ed25519 and Ed448-it is increasingly impractical to use separate parameters to configure the key and certificate chain for each algorithm. Therefore, Postfix now supports storing multiple keys and corresponding certificate chains in a single file or in a set of files.</p>
<p>Each key must appear <b>immediately before</b> the corresponding certificate, optionally followed by additional issuer certificates that complete the certificate chain for that key. When multiple files are specified, they are equivalent to a single file that is concatenated from those files in the given order. Thus, while a key must always precede its certificate and issuer chain, it can be in a separate file, so long as that file is listed immediately before the file that holds the corresponding certificate chain. Once all the files are concatenated, the sequence of PEM objects must be: <i>key1, cert1,</i> <i>[chain1], key2, cert2, [chain2], ..., keyN, certN, [chainN].</i></p>
<p>Storing the private key in the same file as the corresponding certificate is more reliable. With the key and certificate in separate files, there is a chance that during key rollover a Postfix process might load a private key and certificate from separate files that don't match. Various operational errors may even result in a persistent broken configuration in which the certificate does not match the private key.</p>
<p>The file or files must contain at most one key of each type. If, for example, two or more RSA keys and corresponding chains are listed, depending on the version of OpenSSL either only the last one will be used or a configuration error may be detected. Note that while &quot;Ed25519&quot; and &quot;Ed448&quot; are considered separate algorithms, the various ECDSA curves (typically one of prime256v1, secp384r1 or secp521r1) are considered as different parameters of a single &quot;ECDSA&quot; algorithm, so it is not presently possible to configure keys for more than one ECDSA curve.</p>
<p>RSA is still the most widely supported algorithm. Presently (late 2018), ECDSA support is common, but not yet universal, and Ed25519 and Ed448 support is mostly absent. Therefore, an RSA key should generally be configured, along with any additional keys for the other algorithms when desired.</p>
<p>Example (separate files for each key and corresponding certificate chain):</p>

<pre>/etc/postfix/main.cf:
    smtpd_tls_chain_files =
        ${config_directory}/ed25519.pem,
        ${config_directory}/ed448.pem,
        ${config_directory}/rsa.pem</pre>
<pre>/etc/postfix/ed25519.pem:
    -----BEGIN PRIVATE KEY-----
    MC4CAQAwBQYDK2VwBCIEIEJfbbO4BgBQGBg9NAbIJaDBqZb4bC4cOkjtAH+Efbz3
    -----END PRIVATE KEY-----
    -----BEGIN CERTIFICATE-----
    MIIBKzCB3qADAgECAhQaw+rflRreYuUZBp0HuNn/e5rMZDAFBgMrZXAwFDESMBAG
    ...
    nC0egv51YPDWxEHom4QA
    -----END CERTIFICATE-----</pre>
<pre>/etc/postfix/ed448.pem:
    -----BEGIN PRIVATE KEY-----
    MEcCAQAwBQYDK2VxBDsEOQf+m0P+G0qi+NZ0RolyeiE5zdlPQR8h8y4jByBifpIe
    LNler7nzHQJ1SLcOiXFHXlxp/84VZuh32A==
    -----END PRIVATE KEY-----
    -----BEGIN CERTIFICATE-----
    MIIBdjCB96ADAgECAhQSv4oP972KypOZPNPF4fmsiQoRHzAFBgMrZXEwFDESMBAG
    ...
    pQcWsx+4J29e6YWH3Cy/CdUaexKP4RPCZDrPX7bk5C2BQ+eeYOxyThMA
    -----END CERTIFICATE-----</pre>
<pre>/etc/postfix/rsa.pem:
    -----BEGIN PRIVATE KEY-----
    MIIEvQIBADANBgkqhkiG9w0BAQEFAASCBKcwggSjAgEAAoIBAQDc4QusgkahH9rL
    ...
    ahQkZ3+krcaJvDSMgvu0tDc=
    -----END PRIVATE KEY-----
    -----BEGIN CERTIFICATE-----
    MIIC+DCCAeCgAwIBAgIUIUkrbk1GAemPCT8i9wKsTGDH7HswDQYJKoZIhvcNAQEL
    ...
    Rirz15HGVNTK8wzFd+nulPzwUo6dH2IU8KazmyRi7OGvpyrMlm15TRE2oyE=
    -----END CERTIFICATE-----</pre><p>Example (all keys and certificates in a single file):</p>

<pre>/etc/postfix/main.cf:
    smtpd_tls_chain_files = ${config_directory}/chains.pem</pre>
<pre>/etc/postfix/chains.pem:
    -----BEGIN PRIVATE KEY-----
    MC4CAQAwBQYDK2VwBCIEIEJfbbO4BgBQGBg9NAbIJaDBqZb4bC4cOkjtAH+Efbz3
    -----END PRIVATE KEY-----
    -----BEGIN CERTIFICATE-----
    MIIBKzCB3qADAgECAhQaw+rflRreYuUZBp0HuNn/e5rMZDAFBgMrZXAwFDESMBAG
    ...
    nC0egv51YPDWxEHom4QA
    -----END CERTIFICATE-----
    -----BEGIN PRIVATE KEY-----
    MEcCAQAwBQYDK2VxBDsEOQf+m0P+G0qi+NZ0RolyeiE5zdlPQR8h8y4jByBifpIe
    LNler7nzHQJ1SLcOiXFHXlxp/84VZuh32A==
    -----END PRIVATE KEY-----
    -----BEGIN CERTIFICATE-----
    MIIBdjCB96ADAgECAhQSv4oP972KypOZPNPF4fmsiQoRHzAFBgMrZXEwFDESMBAG
    ...
    pQcWsx+4J29e6YWH3Cy/CdUaexKP4RPCZDrPX7bk5C2BQ+eeYOxyThMA
    -----END CERTIFICATE-----
    -----BEGIN PRIVATE KEY-----
    MIIEvQIBADANBgkqhkiG9w0BAQEFAASCBKcwggSjAgEAAoIBAQDc4QusgkahH9rL
    ...
    ahQkZ3+krcaJvDSMgvu0tDc=
    -----END PRIVATE KEY-----
    -----BEGIN CERTIFICATE-----
    MIIC+DCCAeCgAwIBAgIUIUkrbk1GAemPCT8i9wKsTGDH7HswDQYJKoZIhvcNAQEL
    ...
    Rirz15HGVNTK8wzFd+nulPzwUo6dH2IU8KazmyRi7OGvpyrMlm15TRE2oyE=
    -----END CERTIFICATE-----</pre><p>This feature is available in Postfix 3.4 and later.</p> <h2>smtpd_tls_cipherlist (default: empty)</h2>
<p>Obsolete Postfix &lt; 2.3 control for the Postfix SMTP server TLS cipher list. It is easy to create interoperability problems by choosing a non-default cipher list. Do not use a non-default TLS cipherlist for MX hosts on the public Internet. Clients that begin the TLS handshake, but are unable to agree on a common cipher, may not be able to send any email to the SMTP server. Using a restricted cipher list may be more appropriate for a dedicated MSA or an internal mailhub, where one can exert some control over the TLS software and settings of the connecting clients.</p>
<p><b>Note:</b> do not use &quot;&quot; quotes around the parameter value.</p>
<p>This feature is available with Postfix version 2.2. It is not used with Postfix 2.3 and later; use smtpd_tls_mandatory_ciphers instead.</p> <h2>smtpd_tls_ciphers (default: medium)</h2>
<p>The minimum TLS cipher grade that the Postfix SMTP server will use with opportunistic TLS encryption. Cipher types listed in smtpd_tls_exclude_ciphers are excluded from the base definition of the selected cipher grade. The default value is &quot;medium&quot; for Postfix releases after the middle of 2015, &quot;export&quot; for older releases.</p>
<p>When TLS is mandatory the cipher grade is chosen via the smtpd_tls_mandatory_ciphers configuration parameter, see there for syntax details.</p>
<p>This feature is available in Postfix 2.6 and later. With earlier Postfix releases only the smtpd_tls_mandatory_ciphers parameter is implemented, and opportunistic TLS always uses &quot;export&quot; or better (i.e. all) ciphers.</p> <h2>smtpd_tls_dcert_file (default: empty)</h2>
<p>File with the Postfix SMTP server DSA certificate in PEM format. This file may also contain the Postfix SMTP server private DSA key. The DSA algorithm is obsolete and should not be used.</p>
<p>See the discussion under smtpd_tls_cert_file for more details.</p>
<p>Example:</p>

<pre>smtpd_tls_dcert_file = /etc/postfix/server-dsa.pem</pre>
<p>This feature is available in Postfix 2.2 and later.</p> <h2>smtpd_tls_dh1024_param_file (default: empty)</h2>
<p>File with DH parameters that the Postfix SMTP server should use with non-export EDH ciphers.</p>
<p>With Postfix &gt;= 3.7, built with OpenSSL version is 3.0.0 or later, if the parameter value is either empty or &quot;<b>auto</b>&quot;, then the DH parameter selection is delegated to the OpenSSL library, which selects appropriate parameters based on the TLS handshake. This choice is likely to be the most interoperable with SMTP clients using various TLS libraries, and custom local parameters are no longer recommended when using Postfix &gt;= 3.7 built against OpenSSL 3.0.0.</p>
<p>The best-practice choice of parameters uses a 2048-bit prime. This is fine, despite the historical &quot;1024&quot; in the parameter name. Do not be tempted to use much larger values, performance degrades quickly, and you may also cease to interoperate with some mainstream SMTP clients. As of Postfix 3.1, the compiled-in default prime is 2048-bits, and it is not strictly necessary, though perhaps somewhat beneficial to generate custom DH parameters.</p>
<p>Instead of using the exact same parameter sets as distributed with other TLS packages, it is more secure to generate your own set of parameters with something like the following commands:</p>

<pre>openssl dhparam -out /etc/postfix/dh2048.pem 2048
openssl dhparam -out /etc/postfix/dh1024.pem 1024
# As of Postfix 3.6, export-grade 512-bit DH parameters are no longer
# supported or needed.
openssl dhparam -out /etc/postfix/dh512.pem 512</pre><p>It is safe to share the same DH parameters between multiple Postfix instances. If you prefer, you can generate separate parameters for each instance.</p>
<p>If you want to take maximal advantage of ciphers that offer forward secrecy see the Getting started section of FORWARD_SECRECY_README. The full document conveniently presents all information about Postfix &quot;perfect&quot; forward secrecy support in one place: what forward secrecy is, how to tweak settings, and what you can expect to see when Postfix uses ciphers with forward secrecy.</p>
<p>Example:</p>

<pre>smtpd_tls_dh1024_param_file = /etc/postfix/dh2048.pem</pre>
<p>This feature is available in Postfix 2.2 and later.</p> <h2>smtpd_tls_dh512_param_file (default: empty)</h2>
<p>File with DH parameters that the Postfix SMTP server should use with export-grade EDH ciphers. The default SMTP server cipher grade is &quot;medium&quot; with Postfix releases after the middle of 2015, and as a result export-grade cipher suites are by default not used.</p>
<p>With Postfix &gt;= 3.6 export-grade Diffie-Hellman key exchange is no longer supported, and this parameter is silently ignored.</p>
<p>See also the discussion under the smtpd_tls_dh1024_param_file configuration parameter.</p>
<p>Example:</p>

<pre>smtpd_tls_dh512_param_file = /etc/postfix/dh_512.pem</pre>
<p>This feature is available in Postfix 2.2 and later, but is ignored in Postfix 3.6 and later.</p> <h2>smtpd_tls_dkey_file (default: $smtpd_tls_dcert_file)</h2>
<p>File with the Postfix SMTP server DSA private key in PEM format. This file may be combined with the Postfix SMTP server DSA certificate file specified with $smtpd_tls_dcert_file. The DSA algorithm is obsolete and should not be used.</p>
<p>The private key must be accessible without a pass-phrase, i.e. it must not be encrypted. File permissions should grant read-only access to the system superuser account (&quot;root&quot;), and no access to anyone else.</p>
<p>This feature is available in Postfix 2.2 and later.</p> <h2>smtpd_tls_eccert_file (default: empty)</h2>
<p>File with the Postfix SMTP server ECDSA certificate in PEM format. This file may also contain the Postfix SMTP server private ECDSA key. With Postfix &gt;= 3.4 the preferred way to configure server keys and certificates is via the &quot;smtpd_tls_chain_files&quot; parameter.</p>
<p>See the discussion under smtpd_tls_cert_file for more details.</p>
<p>Example:</p>

<pre>smtpd_tls_eccert_file = /etc/postfix/ecdsa-scert.pem</pre>
<p>This feature is available in Postfix 2.6 and later, when Postfix is compiled and linked with OpenSSL 1.0.0 or later.</p> <h2>smtpd_tls_eckey_file (default: $smtpd_tls_eccert_file)</h2>
<p>File with the Postfix SMTP server ECDSA private key in PEM format. This file may be combined with the Postfix SMTP server ECDSA certificate file specified with $smtpd_tls_eccert_file. With Postfix &gt;= 3.4 the preferred way to configure server keys and certificates is via the &quot;smtpd_tls_chain_files&quot; parameter.</p>
<p>The private key must be accessible without a pass-phrase, i.e. it must not be encrypted. File permissions should grant read-only access to the system superuser account (&quot;root&quot;), and no access to anyone else.</p>
<p>This feature is available in Postfix 2.6 and later, when Postfix is compiled and linked with OpenSSL 1.0.0 or later.</p> <h2>smtpd_tls_eecdh_grade (default: see postconf -d output)</h2>
<p>The Postfix SMTP server security grade for ephemeral elliptic-curve Diffie-Hellman (EECDH) key exchange. As of Postfix 3.6, the value of this parameter is always ignored, and Postfix behaves as though the <b>auto</b> value (described below) was chosen.</p>
<p>This feature is not used as of Postfix 3.6. Do not specify.</p>
<p>The available choices are:</p>
<dl> 
<dt><b>auto</b></dt> 
<dd>Use the most preferred curve that is supported by both the client and the server. This setting requires Postfix &gt;= 3.2 compiled and linked with OpenSSL &gt;= 1.0.2. This is the default setting under the above conditions (and the only setting used with Postfix &gt;= 3.6).</dd> 
<dt><b>none</b></dt> 
<dd>Don't use EECDH. Ciphers based on EECDH key exchange will be disabled. This is the default in Postfix versions 2.6 and 2.7.</dd> 
<dt><b>strong</b></dt> 
<dd>Use EECDH with approximately 128 bits of security at a reasonable computational cost. This is the default in Postfix versions 2.8-3.5.</dd> 
<dt><b>ultra</b></dt> 
<dd>Use EECDH with approximately 192 bits of security at computational cost that is approximately twice as high as 128 bit strength ECC.</dd>
</dl>
<p>If you want to take maximal advantage of ciphers that offer forward secrecy see the Getting started section of FORWARD_SECRECY_README. The full document conveniently presents all information about Postfix &quot;perfect&quot; forward secrecy support in one place: what forward secrecy is, how to tweak settings, and what you can expect to see when Postfix uses ciphers with forward secrecy.</p>
<p>This feature is available in Postfix 2.6 and later, when it is compiled and linked with OpenSSL 1.0.0 or later on platforms where EC algorithms have not been disabled by the vendor.</p> <h2>smtpd_tls_enable_rpk (default: no)</h2>
<p>Request that remote SMTP clients send an RFC7250 raw public key instead of an X.509 certificate, when asking for or requiring client authentication. This feature is ignored when there is no raw public key support in the local TLS implementation.</p>
<p>The Postfix SMTP server will log a warning when &quot;smtpd_tls_enable_rpk = yes&quot;, but the remote SMTP client sends a certificate, the certificate's public key fingerprint does not match a check_ccert_access table, while the certificate fingerprint does match a check_ccert_access table. The remote SMTP client would lose access when it starts sending a raw public key instead of a certificate, after its TLS implementation is updated with raw public key support.</p>
<p>The Postfix SMTP server always sends a raw public key instead of a certificate, if solicited by the remote SMTP client and the local TLS implementation supports raw public keys. If the client sends a server name indication with an SNI TLS extension, and tls_server_sni_maps is configured, the server will extract a raw public key from the indicated certificate.</p>
<p>Sample commands to compute certificate and public key SHA256 digests:</p>

<pre># SHA256 digest of the first certificate in &quot;cert.pem&quot;
$ openssl x509 -in cert.pem -outform DER | openssl dgst -sha256 -c</pre>

<pre># SHA256 digest of the SPKI of the first certificate in &quot;cert.pem&quot;
$ openssl x509 -in cert.pem -pubkey -noout |
    openssl pkey -pubin -outform DER | openssl dgst -sha256 -c</pre>

<pre># SHA256 digest of the SPKI of the first private key in &quot;pkey.pem&quot;
$ openssl pkey -in pkey.pem -pubout -outform DER |
    openssl dgst -sha256 -c</pre>
<p>This feature is available in Postfix 3.9 and later.</p> <h2>smtpd_tls_exclude_ciphers (default: empty)</h2>
<p>List of ciphers or cipher types to exclude from the SMTP server cipher list at all TLS security levels. Excluding valid ciphers can create interoperability problems. DO NOT exclude ciphers unless it is essential to do so. This is not an OpenSSL cipherlist; it is a simple list separated by whitespace and/or commas. The elements are a single cipher, or one or more &quot;+&quot; separated cipher properties, in which case only ciphers matching <b>all</b> the properties are excluded.</p>
<p>Examples (some of these will cause problems):</p>

<pre>smtpd_tls_exclude_ciphers = aNULL
smtpd_tls_exclude_ciphers = MD5, DES
smtpd_tls_exclude_ciphers = DES+MD5
smtpd_tls_exclude_ciphers = AES256-SHA, DES-CBC3-MD5
smtpd_tls_exclude_ciphers = kEDH+aRSA</pre><p>The first setting disables anonymous ciphers. The next setting disables ciphers that use the MD5 digest algorithm or the (single) DES encryption algorithm. The next setting disables ciphers that use MD5 and DES together. The next setting disables the two ciphers &quot;AES256-SHA&quot; and &quot;DES-CBC3-MD5&quot;. The last setting disables ciphers that use &quot;EDH&quot; key exchange with RSA authentication.</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>smtpd_tls_fingerprint_digest (default: see postconf -d output)</h2>
<p>The message digest algorithm to construct remote SMTP client-certificate fingerprints or public key fingerprints (Postfix 2.9 and later) for <b>check_ccert_access</b> and <b>permit_tls_clientcerts</b>.</p>
<p>The default algorithm is <b>sha256</b> with Postfix &gt;= 3.6 and the <b>compatibility_level</b> set to 3.6 or higher. With Postfix &lt;= 3.5, the default algorithm is <b>md5</b>.</p>
<p>The best-practice algorithm is now <b>sha256</b>. Recent advances in hash function cryptanalysis have led to md5 and sha1 being deprecated in favor of sha256. However, as long as there are no known &quot;second pre-image&quot; attacks against the older algorithms, their use in this context, though not recommended, is still likely safe.</p>
<p>While additional digest algorithms are often available with OpenSSL's libcrypto, only those used by libssl in SSL cipher suites are available to Postfix. You'll likely find support for md5, sha1, sha256 and sha512.</p>
<p>To find the fingerprint of a specific certificate file, with a specific digest algorithm, run:</p>

<pre>$ openssl x509 -noout -fingerprint -<i>digest</i> -in <i>certfile</i>.pem</pre><p>The text to the right of &quot;=&quot; sign is the desired fingerprint. For example:</p>

<pre>$ openssl x509 -noout -fingerprint -sha256 -in cert.pem
SHA256 Fingerprint=D4:6A:AB:19:24:...:A6:CB:66:82:C0:8E:9B:EE:29:A8:1A</pre><p>To extract the public key fingerprint from an X.509 certificate, you need to extract the public key from the certificate and compute the appropriate digest of its DER (ASN.1) encoding. With OpenSSL the &quot;-pubkey&quot; option of the &quot;x509&quot; command extracts the public key always in &quot;PEM&quot; format. We pipe the result to another OpenSSL command that converts the key to DER and then to the &quot;dgst&quot; command to compute the fingerprint.</p>
<p>Example:</p>

<pre>$ openssl x509 -in cert.pem -noout -pubkey |
    openssl pkey -pubin -outform DER |
    openssl dgst -sha256 -c
(stdin)= 64:3f:1f:f6:e5:1e:d4:2a:56:8b:fc:09:1a:61:98:b5:bc:7c:60:58</pre><p>The Postfix SMTP server and client log the peer (leaf) certificate fingerprint and public key fingerprint when the TLS loglevel is 2 or higher.</p>
<p>Example: client-certificate access table, with sha256 fingerprints:</p>

<pre>/etc/postfix/main.cf:
    smtpd_tls_fingerprint_digest = sha256
    smtpd_client_restrictions =
        check_ccert_access lmdb:/etc/postfix/access,
        reject

/etc/postfix/access:
    # Action folded to next line...
    AF:88:7C:AD:51:95:6F:36:96:...:01:FB:2E:48:CD:AB:49:25:A2:3B
        OK
    85:16:78:FD:73:6E:CE:70:E0:...:5F:0D:3C:C8:6D:C4:2C:24:59:E1
        permit_auth_destination</pre><p>Instead of lmdb:, some systems use cdb:, hash:, or dbm:.</p>
<p>Execute the command &quot;postmap /etc/postfix/access&quot; after you change the access file, to (re)build a default-type indexed file. Execute &quot;postmap <i>type</i>:/etc/postfix/access&quot; to specify an explicit type.</p>
<p>The default indexed file type is configured with the default_database_type parameter. To list available explicit types, execute the command &quot;postconf -m&quot;.</p>
<p>Configuration changes will become visible after a minute or so. Use &quot;postfix reload&quot; to eliminate the delay.</p>
<p>This feature is available in Postfix 2.5 and later.</p> <h2>smtpd_tls_key_file (default: $smtpd_tls_cert_file)</h2>
<p>File with the Postfix SMTP server RSA private key in PEM format. This file may be combined with the Postfix SMTP server RSA certificate file specified with $smtpd_tls_cert_file. With Postfix &gt;= 3.4 the preferred way to configure server keys and certificates is via the &quot;smtpd_tls_chain_files&quot; parameter.</p>
<p>The private key must be accessible without a pass-phrase, i.e. it must not be encrypted. File permissions should grant read-only access to the system superuser account (&quot;root&quot;), and no access to anyone else.</p> <h2>smtpd_tls_loglevel (default: 0)</h2>
<p>Enable additional Postfix SMTP server logging of TLS activity. Each logging level also includes the information that is logged at a lower logging level.</p>
<dl> 
 
<dd>0 Disable logging of TLS activity.</dd> 
 
<dd>1 Log only a summary message on TLS handshake completion - no logging of client certificate trust-chain verification errors if client certificate verification is not required. With Postfix 2.8 and earlier, log the summary message, peer certificate summary information and unconditionally log trust-chain verification errors.</dd> 
 
<dd>2 Also enable verbose logging in the Postfix TLS library, log session cache operations, and enable OpenSSL logging of the progress of the SSL handshake.</dd> 
 
<dd>3 Also log hexadecimal and ASCII dump of TLS negotiation process.</dd> 
 
<dd>4 Also log hexadecimal and ASCII dump of complete transmission after STARTTLS.</dd>
</dl>
<p>Do not use &quot;smtpd_tls_loglevel = 2&quot; or higher except in case of problems. Use of loglevel 4 is strongly discouraged.</p>
<p>This feature is available in Postfix 2.2 and later.</p> <h2>smtpd_tls_mandatory_ciphers (default: medium)</h2>
<p>The minimum TLS cipher grade that the Postfix SMTP server will use with mandatory TLS encryption. The default grade (&quot;medium&quot;) is sufficiently strong that any benefit from globally restricting TLS sessions to a more stringent grade is likely negligible, especially given the fact that many implementations still do not offer any stronger (&quot;high&quot; grade) ciphers, while those that do, will always use &quot;high&quot; grade ciphers. So insisting on &quot;high&quot; grade ciphers is generally counter-productive. Allowing &quot;export&quot; or &quot;low&quot; ciphers is typically not a good idea, as systems limited to just these are limited to obsolete browsers. No known SMTP clients fail to support at least one &quot;medium&quot; or &quot;high&quot; grade cipher.</p>
<p>The following cipher grades are supported:</p>
<dl> 
<dt><b>high</b></dt> 
<dd>Enable only &quot;HIGH&quot; grade OpenSSL ciphers. The underlying cipherlist is specified via the tls_high_cipherlist configuration parameter, which you are strongly encouraged to not change.</dd> 
<dt><b>medium</b></dt> 
<dd>Enable &quot;MEDIUM&quot; grade or stronger OpenSSL ciphers. These use 128-bit or longer symmetric bulk-encryption keys. This is the default minimum strength for mandatory TLS encryption. The underlying cipherlist is specified via the tls_medium_cipherlist configuration parameter, which you are strongly encouraged not to change.</dd> 
<dt><b>null</b></dt> 
<dd>Enable only the &quot;NULL&quot; OpenSSL ciphers, these provide authentication without encryption. This setting is only appropriate in the rare case that all clients are prepared to use NULL ciphers (not normally enabled in TLS clients). The underlying cipherlist is specified via the tls_null_cipherlist configuration parameter, which you are strongly encouraged not to change.</dd> 
<dt><b>low</b></dt> 
<dd>Enable &quot;LOW&quot; grade or stronger OpenSSL ciphers. In Postfix &gt;= 3.8 this cipher grade is always identical to &quot;medium&quot;. Recent versions of OpenSSL do not support any &quot;LOW&quot; grade ciphers. In earlier Postfix releases the underlying cipherlist was specified via the tls_low_cipherlist configuration parameter, which you are strongly encouraged not to change. This obsolete cipher grade SHOULD NOT be used.</dd> 
<dt><b>export</b></dt> 
<dd>Enable &quot;EXPORT&quot; grade or stronger OpenSSL ciphers. In Postfix &gt;= 3.8 this cipher grade is always identical to &quot;medium&quot;. Recent versions of OpenSSL do not support any &quot;EXPORT&quot; grade ciphers. In earlier Postfix releases the underlying cipherlist was specified via the tls_export_cipherlist configuration parameter, which you are strongly encouraged not to change. This obsolete cipher grade SHOULD NOT be used.</dd>
</dl>
<p>Cipher types listed in smtpd_tls_mandatory_exclude_ciphers or smtpd_tls_exclude_ciphers are excluded from the base definition of the selected cipher grade. See smtpd_tls_ciphers for cipher controls that apply to opportunistic TLS.</p>
<p>The underlying cipherlists for grades other than &quot;null&quot; include anonymous ciphers, but these are automatically filtered out if the server is configured to ask for remote SMTP client certificates. You are very unlikely to need to take any steps to exclude anonymous ciphers, they are excluded automatically as required. If you must exclude anonymous ciphers even when Postfix does not need or use peer certificates, set &quot;smtpd_tls_exclude_ciphers = aNULL&quot;. To exclude anonymous ciphers only when TLS is enforced, set &quot;smtpd_tls_mandatory_exclude_ciphers = aNULL&quot;.</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>smtpd_tls_mandatory_exclude_ciphers (default: empty)</h2>
<p>Additional list of ciphers or cipher types to exclude from the Postfix SMTP server cipher list at mandatory TLS security levels. This list works in addition to the exclusions listed with smtpd_tls_exclude_ciphers (see there for syntax details).</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>smtpd_tls_mandatory_protocols (default: see postconf -d output)</h2>
<p>TLS protocols accepted by the Postfix SMTP server with mandatory TLS encryption. If the list is empty, the server supports all available TLS protocol versions. A non-empty value is a list of protocol names to include or exclude, separated by whitespace, commas or colons.</p>
<p>The valid protocol names (see <b>SSL_get_version</b>(3)) are &quot;SSLv2&quot;, &quot;SSLv3&quot;, &quot;TLSv1&quot;, &quot;TLSv1.1&quot;, &quot;TLSv1.2&quot; and &quot;TLSv1.3&quot;. Starting with Postfix 3.6, the default value is &quot;&gt;=TLSv1&quot;, which sets TLS 1.0 as the lowest supported TLS protocol version (see below). Older releases use the &quot;!&quot; exclusion syntax, also described below.</p>
<p>As of Postfix 3.6, the preferred way to limit the range of acceptable protocols is to set the lowest acceptable TLS protocol version and/or the highest acceptable TLS protocol version. To set the lower bound include an element of the form: &quot;&gt;=<i>version</i>&quot; where <i>version</i> is a either one of the TLS protocol names listed above, or a hexadecimal number corresponding to the desired TLS protocol version (0301 for TLS 1.0, 0302 for TLS 1.1, etc.). For the upper bound, use &quot;&lt;=<i>version</i>&quot;. There must be no whitespace between the &quot;&gt;=&quot; or &quot;&lt;=&quot; symbols and the protocol name or number.</p>
<p>Hexadecimal protocol numbers make it possible to specify protocol bounds for TLS versions that are known to OpenSSL, but might not be known to Postfix. They cannot be used with the legacy exclusion syntax. Leading &quot;0&quot; or &quot;0x&quot; prefixes are supported, but not required. Therefore, &quot;301&quot;, &quot;0301&quot;, &quot;0x301&quot; and &quot;0x0301&quot; are all equivalent to &quot;TLSv1&quot;. Hexadecimal versions unknown to OpenSSL will fail to set the upper or lower bound, and a warning will be logged. Hexadecimal versions should only be used when Postfix is linked with some future version of OpenSSL that supports TLS 1.4 or later, but Postfix does not yet support a symbolic name for that protocol version.</p>
<p>Hexadecimal example (Postfix &gt;= 3.6):</p>

<pre># Allow only TLS 1.2 through (hypothetical) TLS 1.4, once supported
# in some future version of OpenSSL (presently a warning is logged).
smtpd_tls_mandatory_protocols = &gt;=TLSv1.2, &lt;=0305
# Allow only TLS 1.2 and up:
smtpd_tls_mandatory_protocols = &gt;=0x0303</pre><p>With Postfix &lt; 3.6 there is no support for a minimum or maximum version, and the protocol range is configured via protocol exclusions. To require at least TLS 1.0, set &quot;smtpd_tls_mandatory_protocols = !SSLv2, !SSLv3&quot;. Listing the protocols to include, rather than protocols to exclude, is supported, but not recommended. The exclusion form more accurately matches the underlying OpenSSL interface.</p>
<p>Support for &quot;TLSv1.3&quot; was introduced in OpenSSL 1.1.1. Disabling this protocol via &quot;!TLSv1.3&quot; is supported since Postfix 3.4 (or patch releases &gt;= 3.0.14, 3.1.10, 3.2.7 and 3.3.2).</p>
<p>Example:</p>

<pre># Preferred syntax with Postfix &gt;= 3.6:
smtpd_tls_mandatory_protocols = &gt;=TLSv1.2, &lt;=TLSv1.3
# Legacy syntax:
smtpd_tls_mandatory_protocols = !SSLv2, !SSLv3, !TLSv1, !TLSv1.1</pre>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>smtpd_tls_protocols (default: see 'postconf -d' output)</h2>
<p>TLS protocols accepted by the Postfix SMTP server with opportunistic TLS encryption. If the list is empty, the server supports all available TLS protocol versions. A non-empty value is a list of protocol names to include or exclude, separated by whitespace, commas or colons.</p>
<p>The valid protocol names (see <b>SSL_get_version</b>(3)) are &quot;SSLv2&quot;, &quot;SSLv3&quot;, &quot;TLSv1&quot;, &quot;TLSv1.1&quot;, &quot;TLSv1.2&quot; and &quot;TLSv1.3&quot;. Starting with Postfix 3.6, the default value is &quot;&gt;=TLSv1&quot;, which sets TLS 1.0 as the lowest supported TLS protocol version (see below). Older releases use the &quot;!&quot; exclusion syntax, also described below.</p>
<p>As of Postfix 3.6, the preferred way to limit the range of acceptable protocols is to set the lowest acceptable TLS protocol version and/or the highest acceptable TLS protocol version. To set the lower bound include an element of the form: &quot;&gt;=<i>version</i>&quot; where <i>version</i> is a either one of the TLS protocol names listed above, or a hexadecimal number corresponding to the desired TLS protocol version (0301 for TLS 1.0, 0302 for TLS 1.1, etc.). For the upper bound, use &quot;&lt;=<i>version</i>&quot;. There must be no whitespace between the &quot;&gt;=&quot; or &quot;&lt;=&quot; symbols and the protocol name or number.</p>
<p>Hexadecimal protocol numbers make it possible to specify protocol bounds for TLS versions that are known to OpenSSL, but might not be known to Postfix. They cannot be used with the legacy exclusion syntax. Leading &quot;0&quot; or &quot;0x&quot; prefixes are supported, but not required. Therefore, &quot;301&quot;, &quot;0301&quot;, &quot;0x301&quot; and &quot;0x0301&quot; are all equivalent to &quot;TLSv1&quot;. Hexadecimal versions unknown to OpenSSL will fail to set the upper or lower bound, and a warning will be logged. Hexadecimal versions should only be used when Postfix is linked with some future version of OpenSSL that supports TLS 1.4 or later, but Postfix does not yet support a symbolic name for that protocol version.</p>
<p>Hexadecimal example (Postfix &gt;= 3.6):</p>

<pre># Allow only TLS 1.0 through (hypothetical) TLS 1.4, once supported
# in some future version of OpenSSL (presently a warning is logged).
smtpd_tls_protocols = &gt;=TLSv1, &lt;=0305
# Allow only TLS 1.0 and up:
smtpd_tls_protocols = &gt;=0x0301</pre><p>With Postfix &lt; 3.6 there is no support for a minimum or maximum version, and the protocol range is configured via protocol exclusions. To require at least TLS 1.0, set &quot;smtpd_tls_protocols = !SSLv2, !SSLv3&quot;. Listing the protocols to include, rather than protocols to exclude, is supported, but not recommended. The exclusion form more accurately matches the underlying OpenSSL interface.</p>
<p>Support for &quot;TLSv1.3&quot; was introduced in OpenSSL 1.1.1. Disabling this protocol via &quot;!TLSv1.3&quot; is supported since Postfix 3.4 (or patch releases &gt;= 3.0.14, 3.1.10, 3.2.7 and 3.3.2).</p>
<p>Example:</p>

<pre># Preferred syntax with Postfix &gt;= 3.6:
smtpd_tls_protocols = &gt;=TLSv1, &lt;=TLSv1.3
# Legacy syntax:
smtpd_tls_protocols = !SSLv2, !SSLv3</pre>
<p>This feature is available in Postfix 2.6 and later.</p> <h2>smtpd_tls_received_header (default: no)</h2>
<p>Request that the Postfix SMTP server produces Received: message headers that include information about the protocol and cipher used, as well as the remote SMTP client CommonName and client certificate issuer CommonName. This is disabled by default, as the information may be modified in transit through other mail servers. Only information that was recorded by the final destination can be trusted.</p>
<p>This feature is available in Postfix 2.2 and later.</p> <h2>smtpd_tls_req_ccert (default: no)</h2>
<p>With mandatory TLS encryption, require a trusted remote SMTP client certificate in order to allow TLS connections to proceed. This option implies &quot;smtpd_tls_ask_ccert = yes&quot;.</p>
<p>When TLS encryption is optional, this setting is ignored with a warning written to the mail log.</p>
<p>This feature is available in Postfix 2.2 and later.</p> <h2>smtpd_tls_security_level (default: empty)</h2>
<p>The SMTP TLS security level for the Postfix SMTP server; when a non-empty value is specified, this overrides the obsolete parameters smtpd_use_tls and smtpd_enforce_tls. This parameter is ignored with &quot;smtpd_tls_wrappermode = yes&quot;.</p>
<p>Specify one of the following security levels:</p>
<dl> 
<dt><b>none</b></dt> 
<dd>TLS will not be used.</dd> 
<dt><b>may</b></dt> 
<dd>Opportunistic TLS: announce STARTTLS support to remote SMTP clients, but do not require that clients use TLS encryption.</dd> 
<dt><b>encrypt</b></dt> 
<dd>Mandatory TLS encryption: announce STARTTLS support to remote SMTP clients, and reject all plaintext commands except HELO, EHLO, XCLIENT, STARTTLS, NOOP, QUIT, and (Postfix &gt;= 3.9) HELP. According to RFC 2487 this MUST NOT be applied in case of a publicly-referenced SMTP server. Instead, this should be used on dedicated servers, for example submission (port 587).</dd>
</dl>
<p>Note 1: the &quot;fingerprint&quot;, &quot;verify&quot; and &quot;secure&quot; levels are not supported here. The Postfix SMTP server logs a warning and uses &quot;encrypt&quot; instead. To verify remote SMTP client certificates, see TLS_README for a discussion of the smtpd_tls_ask_ccert, smtpd_tls_req_ccert, and permit_tls_clientcerts features.</p>
<p>Note 2: The parameter setting &quot;smtpd_tls_security_level = encrypt&quot; implies &quot;smtpd_tls_auth_only = yes&quot;.</p>
<p>Note 3: when invoked via &quot;sendmail -bs&quot;, Postfix will never offer STARTTLS due to insufficient privileges to access the server private key. This is intended behavior.</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>smtpd_tls_session_cache_database (default: empty)</h2>
<p>Name of the file containing the optional Postfix SMTP server TLS session cache. Specify a database type that supports enumeration, such as <b>btree</b> or <b>sdbm</b>; there is no need to support concurrent access. The file is created if it does not exist. The <b><a href="/docs/linux/man/8-smtpd/">smtpd</a></b>(8) daemon does not use this parameter directly, rather the cache is implemented indirectly in the <b><a href="/docs/linux/man/8-tlsmgr/">tlsmgr</a></b>(8) daemon. This means that per-smtpd-instance master.cf overrides of this parameter are not effective. Note that each of the cache databases supported by <b><a href="/docs/linux/man/8-tlsmgr/">tlsmgr</a></b>(8) daemon: $smtpd_tls_session_cache_database, $smtp_tls_session_cache_database (and with Postfix 2.3 and later $lmtp_tls_session_cache_database), needs to be stored separately. It is not at this time possible to store multiple caches in a single database.</p>
<p>Note: <b>dbm</b> databases are not suitable. TLS session objects are too large.</p>
<p>As of version 2.5, Postfix no longer uses root privileges when opening this file. The file should now be stored under the Postfix-owned data_directory. As a migration aid, an attempt to open the file under a non-Postfix directory is redirected to the Postfix-owned data_directory, and a warning is logged.</p>
<p>As of Postfix 2.11 the preferred mechanism for session resumption is RFC 5077 TLS session tickets, which don't require server-side storage. Consequently, for Postfix &gt;= 2.11 this parameter should generally be left empty. TLS session tickets require an OpenSSL library (at least version 0.9.8h) that provides full support for this TLS extension. See also smtpd_tls_session_cache_timeout.</p>
<p>Examples:</p>

<pre>smtpd_tls_session_cache_database = lmdb:/var/lib/postfix/smtpd_scache
smtpd_tls_session_cache_database = btree:/var/lib/postfix/smtpd_scache</pre>
<p>This feature is available in Postfix 2.2 and later.</p> <h2>smtpd_tls_session_cache_timeout (default: 3600s)</h2>
<p>The expiration time of Postfix SMTP server TLS session cache information. A cache cleanup is performed periodically every $smtpd_tls_session_cache_timeout seconds. As with $smtpd_tls_session_cache_database, this parameter is implemented in the <b><a href="/docs/linux/man/8-tlsmgr/">tlsmgr</a></b>(8) daemon and therefore per-smtpd-instance master.cf overrides are not possible.</p>
<p>As of Postfix 2.11 this setting cannot exceed 100 days. If set &lt;= 0, session caching is disabled, not just via the database, but also via RFC 5077 TLS session tickets, which don't require server-side storage. If set to a positive value less than 2 minutes, the minimum value of 2 minutes is used instead. TLS session tickets require an OpenSSL library (at least version 0.9.8h) that provides full support for this TLS extension.</p>
<p>Specify a non-negative time value (an integral value plus an optional one-letter suffix that specifies the time unit). Time units: s (seconds), m (minutes), h (hours), d (days), w (weeks). The default time unit is s (seconds).</p>
<p>This feature is available in Postfix 2.2 and later, and updated for TLS session ticket support in Postfix 2.11.</p> <h2>smtpd_tls_wrappermode (default: no)</h2>
<p>Run the Postfix SMTP server in TLS &quot;wrapper&quot; mode, instead of using the STARTTLS command.</p>
<p>If you want to support this service, enable a special port in master.cf, and specify &quot;-o smtpd_tls_wrappermode=yes&quot; on the SMTP server's command line. Port 465 (submissions, formerly called smtps) is reserved for this purpose.</p>
<p>This feature is available in Postfix 2.2 and later.</p> <h2>smtpd_upstream_proxy_protocol (default: empty)</h2>
<p>The name of the proxy protocol used by an optional before-smtpd proxy agent. When a proxy agent is used, this protocol conveys local and remote address and port information. Specify &quot;smtpd_upstream_proxy_protocol = haproxy&quot; to enable the haproxy protocol; version 2 is supported with Postfix 3.5 and later.</p>
<p>NOTE: To use the nginx proxy with <b><a href="/docs/linux/man/8-smtpd/">smtpd</a></b>(8), enable the XCLIENT protocol with smtpd_authorized_xclient_hosts. This supports SASL authentication in the proxy agent (Postfix 2.9 and later).</p>
<p>This feature is available in Postfix 2.10 and later.</p> <h2>smtpd_upstream_proxy_timeout (default: 5s)</h2>
<p>The time limit for the proxy protocol specified with the smtpd_upstream_proxy_protocol parameter.</p>
<p>Specify a non-zero time value (an integral value plus an optional one-letter suffix that specifies the time unit). Time units: s (seconds), m (minutes), h (hours), d (days), w (weeks). The default time unit is s (seconds).</p>
<p>This feature is available in Postfix 2.10 and later.</p> <h2>smtpd_use_tls (default: no)</h2>
<p>Opportunistic TLS: announce STARTTLS support to remote SMTP clients, but do not require that clients use TLS encryption.</p>
<p>Note: when invoked via &quot;<b>sendmail -bs</b>&quot;, Postfix will never offer STARTTLS due to insufficient privileges to access the server private key. This is intended behavior.</p>
<p>This feature is deprecated as of Postfix 3.9. Specify smtpd_tls_security_level instead.</p>
<p>This feature is available in Postfix 2.2 and later. With Postfix 2.3 and later use smtpd_tls_security_level instead.</p> <h2>smtputf8_autodetect_classes (default: sendmail, verify)</h2>
<p>Detect that a message requires SMTPUTF8 support for the specified mail origin classes. This is a workaround to avoid chicken-and-egg problems during the initial SMTPUTF8 roll-out in environments with pre-existing mail flows that contain UTF8. Those mail flows should not break because Postfix suddenly refuses to deliver such mail to down-stream MTAs that don't announce SMTPUTF8 support.</p>
<p>The problem is that Postfix cannot rely solely on the sender's declaration that a message requires SMTPUTF8 support, because UTF8 may be introduced during local processing (for example, the client hostname in Postfix's Received: header, adding @$myorigin or .$mydomain to an incomplete address, address rewriting, alias expansion, automatic BCC recipients, local forwarding, and changes made by header checks or Milter applications).</p>
<p>For now, the default is to enable &quot;SMTPUTF8 required&quot; autodetection only for Postfix sendmail command-line submissions and address verification probes. This may change once SMTPUTF8 support achieves world domination. However, sites that add UTF8 content via local processing (see above) should autodetect the need for SMTPUTF8 support for all email.</p>
<p>Specify one or more of the following:</p>
<dl> 
<dt><b> sendmail </b></dt> 
<dd>Submission with the Postfix <b><a href="/docs/linux/man/1-sendmail/">sendmail</a></b>(1) command.</dd> 
<dt><b> smtpd </b></dt> 
<dd>Mail received with the <b><a href="/docs/linux/man/8-smtpd/">smtpd</a></b>(8) daemon.</dd> 
<dt><b> qmqpd </b></dt> 
<dd>Mail received with the <b><a href="/docs/linux/man/8-qmqpd/">qmqpd</a></b>(8) daemon.</dd> 
<dt><b> forward </b></dt> 
<dd>Local forwarding or aliasing. When a message is received with &quot;SMTPUTF8 required&quot;, then the forwarded (aliased) message always has &quot;SMTPUTF8 required&quot;.</dd> 
<dt><b> bounce </b></dt> 
<dd>Submission by the <b><a href="/docs/linux/man/8-bounce/">bounce</a></b>(8) daemon. When a message is received with &quot;SMTPUTF8 required&quot;, then the delivery status notification always has &quot;SMTPUTF8 required&quot;.</dd> 
<dt><b> notify </b></dt> 
<dd>Postmaster notification from the <b><a href="/docs/linux/man/8-smtp/">smtp</a></b>(8) or <b><a href="/docs/linux/man/8-smtpd/">smtpd</a></b>(8) daemon.</dd> 
<dt><b> verify </b></dt> 
<dd>Address verification probe from the <b><a href="/docs/linux/man/8-verify/">verify</a></b>(8) daemon.</dd> 
<dt><b> all </b></dt> 
<dd>Enable SMTPUTF8 autodetection for all mail.</dd>
</dl>
<p>This feature is available in Postfix 3.0 and later.</p> <h2>smtputf8_enable (default: yes)</h2>
<p>Enable preliminary SMTPUTF8 support for the protocols described in RFC 6531, RFC 6532, and RFC 6533. This requires that Postfix is built to support these protocols.</p>
<p>This feature is available in Postfix 3.0 and later.</p> <h2>socketmap_max_reply_size (default: 100000)</h2>
<p>The maximum allowed reply size from a socketmap server, not including the netstring encapsulation.</p>
<p>This feature is available in Postfix &gt;= 3.10.</p> <h2>soft_bounce (default: no)</h2>
<p>Safety net to keep mail queued that would otherwise be returned to the sender. This parameter disables locally-generated bounces, changes the handling of negative responses from remote servers, content filters or plugins, and prevents the Postfix SMTP server from rejecting mail permanently by changing 5xx reply codes into 4xx. However, soft_bounce is no cure for address rewriting mistakes or mail routing mistakes.</p>
<p>Note: &quot;soft_bounce = yes&quot; is in some cases implemented by modifying server responses. Therefore, the response that Postfix logs may differ from the response that Postfix actually sends or receives.</p>
<p>Example:</p>

<pre>soft_bounce = yes</pre> <h2>stale_lock_time (default: 500s)</h2>
<p>The time after which a stale exclusive mailbox lockfile is removed. This is used for delivery to file or mailbox.</p>
<p>Specify a non-zero time value (an integral value plus an optional one-letter suffix that specifies the time unit). Time units: s (seconds), m (minutes), h (hours), d (days), w (weeks). The default time unit is s (seconds).</p> <h2>stress (default: empty)</h2>
<p>This feature is documented in the STRESS_README document.</p>
<p>This feature is available in Postfix 2.5 and later.</p> <h2>strict_7bit_headers (default: no)</h2>
<p>Reject mail with 8-bit text in message headers. This blocks mail from poorly written applications.</p>
<p>This feature should not be enabled on a general purpose mail server, because it is likely to reject legitimate email.</p>
<p>This feature is available in Postfix 2.0 and later.</p> <h2>strict_8bitmime (default: no)</h2>
<p>Enable both strict_7bit_headers and strict_8bitmime_body.</p>
<p>This feature should not be enabled on a general purpose mail server, because it is likely to reject legitimate email.</p>
<p>This feature is available in Postfix 2.0 and later.</p> <h2>strict_8bitmime_body (default: no)</h2>
<p>Reject 8-bit message body text without 8-bit MIME content encoding information. This blocks mail from poorly written applications.</p>
<p>Unfortunately, this also rejects majordomo approval requests when the included request contains valid 8-bit MIME mail, and it rejects bounces from mailers that do not MIME encapsulate 8-bit content (for example, bounces from qmail or from old versions of Postfix).</p>
<p>This feature should not be enabled on a general purpose mail server, because it is likely to reject legitimate email.</p>
<p>This feature is available in Postfix 2.0 and later.</p> <h2>strict_mailbox_ownership (default: yes)</h2>
<p>Defer delivery when a mailbox file is not owned by its recipient. The default setting is not backwards compatible.</p>
<p>This feature is available in Postfix 2.5.3 and later.</p> <h2>strict_mime_encoding_domain (default: no)</h2>
<p>Reject mail with invalid Content-Transfer-Encoding: information for the message/* or multipart/* MIME content types. This blocks mail from poorly written software.</p>
<p>This feature should not be enabled on a general purpose mail server, because it will reject mail after a single violation.</p>
<p>This feature is available in Postfix 2.0 and later.</p> <h2>strict_rfc821_envelopes (default: no)</h2>
<p>Require that addresses received in SMTP MAIL FROM and RCPT TO commands are enclosed with &lt;&gt;, and that those addresses do not contain RFC 822 style comments or phrases. This stops mail from poorly written software.</p>
<p>By default, the Postfix SMTP server accepts RFC 822 syntax in MAIL FROM and RCPT TO addresses.</p> <h2>strict_smtputf8 (default: no)</h2>
<p>Enable stricter enforcement of the SMTPUTF8 protocol. The Postfix SMTP server accepts UTF8 sender or recipient addresses only when the client requests an SMTPUTF8 mail transaction.</p>
<p>This feature is available in Postfix 3.0 and later.</p> <h2>sun_mailtool_compatibility (default: no)</h2>
<p>Obsolete SUN mailtool compatibility feature. Instead, use &quot;mailbox_delivery_lock = dotlock&quot;.</p> <h2>swap_bangpath (default: yes)</h2>
<p>Enable the rewriting of &quot;site!user&quot; into &quot;user@site&quot;. This is necessary if your machine is connected to UUCP networks. It is enabled by default.</p>
<p>Note: with Postfix version 2.2, message header address rewriting happens only when one of the following conditions is true:</p>
<ul> <li>The message is received with the Postfix <b><a href="/docs/linux/man/1-sendmail/">sendmail</a></b>(1) command,</li> <li>The message is received from a network client that matches $local_header_rewrite_clients,</li> <li>The message is received from the network, and the remote_header_rewrite_domain parameter specifies a non-empty value.</li>
</ul>
<p>To get the behavior before Postfix version 2.2, specify &quot;local_header_rewrite_clients = static:all&quot;.</p>
<p>Example:</p>

<pre>swap_bangpath = no</pre> <h2>syslog_facility (default: mail)</h2>
<p>The syslog facility of Postfix logging. Specify a facility as defined in syslog.<b>conf</b>(5). The default facility is &quot;mail&quot;.</p>
<p>Warning: a non-default syslog_facility setting takes effect only after a Postfix process has completed initialization. Errors during process initialization will be logged with the default facility. Examples are errors while parsing the command line arguments, and errors while accessing the Postfix main.cf configuration file.</p> <h2>syslog_name (default: see postconf -d output)</h2>
<p>A prefix that is prepended to the process name in syslog records, so that, for example, &quot;smtpd&quot; becomes &quot;prefix/smtpd&quot;.</p>
<p>Warning: a non-default syslog_name setting takes effect only after a Postfix process has completed initialization. Errors during process initialization will be logged with the default name. Examples are errors while parsing the command line arguments, and errors while accessing the Postfix main.cf configuration file.</p> <h2>tcp_windowsize (default: 0)</h2>
<p>An optional workaround for routers that break TCP window scaling. Specify a value &gt; 0 and &lt; 65536 to enable this feature. With Postfix TCP servers (<b><a href="/docs/linux/man/8-smtpd/">smtpd</a></b>(8), <b><a href="/docs/linux/man/8-qmqpd/">qmqpd</a></b>(8)), this feature is implemented by the Postfix <b><a href="/docs/linux/man/8-master/">master</a></b>(8) daemon.</p>
<p>To change this parameter without stopping Postfix, you need to first terminate all Postfix TCP servers:</p>

<pre># postconf -e master_service_disable=inet
# postfix reload</pre><p>This immediately terminates all processes that accept network connections. Next, you enable Postfix TCP servers with the updated tcp_windowsize setting:</p>

<pre># postconf -e tcp_windowsize=65535 master_service_disable=
# postfix reload</pre><p>If you skip these steps with a running Postfix system, then the tcp_windowsize change will work only for Postfix TCP clients (<b><a href="/docs/linux/man/8-smtp/">smtp</a></b>(8), <b><a href="/docs/linux/man/8-lmtp/">lmtp</a></b>(8)).</p>
<p>This feature is available in Postfix 2.6 and later.</p> <h2>tls_append_default_CA (default: no)</h2>
<p>Append the system-supplied default Certification Authority certificates to the ones specified with *_tls_CApath or *_tls_CAfile. The default is &quot;no&quot;; this prevents Postfix from trusting third-party certificates and giving them relay permission with permit_tls_all_clientcerts.</p>
<p>This feature is available in Postfix 2.4.15, 2.5.11, 2.6.8, 2.7.2 and later versions. Specify &quot;tls_append_default_CA = yes&quot; for backwards compatibility, to avoid breaking certificate verification with sites that don't use permit_tls_all_clientcerts.</p> <h2>tls_config_file (default: default)</h2>
<p>Optional configuration file with baseline OpenSSL settings. OpenSSL loads any SSL settings found in the configuration file for the selected application name (see tls_config_name) or else the built-in application name &quot;openssl_conf&quot; when no application name is specified, or no corresponding configuration section is present.</p>
<p>With OpenSSL releases 1.1.1 and 1.1.1a, applications (including Postfix) can neither specify an alternative configuration file, nor avoid loading the default configuration file.</p>
<p>With OpenSSL 1.1.1b or later, this parameter may be set to one of:</p>
<dl> 
<dt><b>default</b> (default)</dt> 
<dd>Load the system-wide &quot;openssl.cnf&quot; configuration file.</dd> 
<dt><b>none</b> (recommended, OpenSSL 1.1.1b or later only)</dt> 
<dd>This setting disables loading of the system-wide &quot;openssl.cnf&quot; file.</dd> 
<dt><b></b><i>/absolute-path</i> (OpenSSL 1.1.1b or later only)</dt> 
<dd>Load the configuration file specified by <i>/absolute-path</i>. With this setting it is an error for the file to not contain any settings for the selected tls_config_name. There is no fallback to the default &quot;openssl_conf&quot; name.</dd>
</dl>
<p>Failures in processing of the built-in default configuration file, are silently ignored. Any errors in loading a non-default configuration file are detected by Postfix, and cause TLS support to be disabled.</p>
<p>The OpenSSL configuration file format is not documented here, beyond giving two examples.</p>
<p>Example: Default settings for all applications.</p>

<pre># The name 'openssl_conf' is the default application name
# The section name to the right of the '=' sign is arbitrary,
# any name will do, so long as it refers to the desired section.
#
# The name 'system_default' selects the settings applied internally
# by the SSL library as part of SSL object creation.  Applications
# can then apply any additional settings of their choice.
#
# In this example, TLS versions prior to 1.2 are disabled by default.
#
openssl_conf = system_wide_settings
[system_wide_settings]
ssl_conf = ssl_library_settings
[ssl_library_settings]
system_default = initial_ssl_settings
[initial_ssl_settings]
MinProtocol = TLSv1.2</pre><p>Example: Custom settings for an application named &quot;postfix&quot;.</p>

<pre># The mapping from an application name to the corresponding configuration
# section must appear near the top of the file, (in what is sometimes called
# the &quot;default section&quot;) prior to the start of any explicitly named
# &quot;[sections]&quot;.  The named sections can appear in any order and don't nest.
#
postfix = postfix_settings
[postfix_settings]
ssl_conf = postfix_ssl_settings
[postfix_ssl_settings]
system_default = baseline_postfix_settings
[baseline_postfix_settings]
MinProtocol = TLSv1</pre><p>Example: Custom OpenSSL group settings.</p>

<pre>main.cf:
    tls_config_file = ${config_directory}/openssl.cnf
    tls_config_name = postfix
    # Clear Postfix curve/group settings to let custom OpenSSL
    # configuration settings take effect.  For most users, the
    # default Postfix settings are strongly recommended.
    tls_eecdh_auto_curves =
    tls_ffdhe_auto_groups =</pre>

<pre>openssl.cnf:
    postfix = postfix_settings</pre>

<pre>    [postfix_settings]
    ssl_conf = postfix_ssl_settings</pre>

<pre>    [postfix_ssl_settings]
    system_default = baseline_postfix_settings</pre>

<pre>    [baseline_postfix_settings]
    # New OpenSSL 3.5 syntax, for older releases consider
    # the Postfix default:
    #
    # Groups = X25519:X448:prime256v1:secp384r1:secp521r1:ffdhe2048:ffdhe3072
    #
    Groups = ?X25519MLKEM768 / ?*X25519:?secp256r1 / ?X448:?secp384r1:?secp521r1 / ?ffdhe2048:?ffdhe3072</pre>
<p>Caution: It is typically best to just use the compiled-in default OpenSSL group settings, by setting &quot;tls_config_file = none&quot;. Overly strict system-wide TLS settings will conflict with Postfix's opportunistic TLS, where being less restrictive is better than downgrading to cleartext SMTP.</p>
<p>This feature is available in Postfix &gt;= 3.9, 3.8.1, 3.7.6, 3.6.10, and 3.5.20.</p> <h2>tls_config_name (default: empty)</h2>
<p>The application name passed by Postfix to OpenSSL library initialization functions. This name is used to select the desired configuration &quot;section&quot; in the OpenSSL configuration file specified via the tls_config_file parameter. When empty, or when the selected name is not present in the configuration file, the default application name (&quot;openssl_conf&quot;) is used as a fallback.</p>
<p>This feature is available in Postfix &gt;= 3.9.</p> <h2>tls_daemon_random_bytes (default: 32)</h2>
<p>The number of pseudo-random bytes that an <b><a href="/docs/linux/man/8-smtp/">smtp</a></b>(8) or <b><a href="/docs/linux/man/8-smtpd/">smtpd</a></b>(8) process requests from the <b><a href="/docs/linux/man/8-tlsmgr/">tlsmgr</a></b>(8) server in order to seed its internal pseudo random number generator (PRNG). The default of 32 bytes (equivalent to 256 bits) is sufficient to generate a 128bit (or 168bit) session key.</p>
<p>This feature is available in Postfix 2.2 and later.</p> <h2>tls_dane_digest_agility (default: on)</h2>
<p>Configure RFC7671 DANE TLSA digest algorithm agility. Do not change this setting from its default value.</p>
<p>See Section 8 of RFC7671 for correct key rotation procedures.</p>
<p>This feature is available in Postfix 2.11 through 3.1. Postfix 3.2 and later ignore this configuration parameter and behave as though it were set to &quot;on&quot;.</p> <h2>tls_dane_digests (default: sha512 sha256)</h2>
<p>DANE TLSA (RFC 6698, RFC 7671, RFC 7672) resource-record &quot;matching type&quot; digest algorithms in descending preference order. All the specified algorithms must be supported by the underlying OpenSSL library, otherwise the Postfix SMTP client will not support DANE TLSA security.</p>
<p>Specify a list of digest names separated by commas and/or whitespace. Each digest name may be followed by an optional &quot;=&lt;number&gt;&quot; suffix. For example, &quot;sha512&quot; may instead be specified as &quot;sha512=2&quot; and &quot;sha256&quot; may instead be specified as &quot;sha256=1&quot;. The optional number must match the &lt;a href=&quot;https://www.iana.org/assignments/dane-parameters/dane-parameters.xhtml#matching-types&quot; &gt;IANA assigned TLSA matching type number the algorithm in question. Postfix will check this constraint for the algorithms it knows about. Additional matching type algorithms registered with IANA can be added with explicit numbers provided they are supported by OpenSSL.</p>
<p>Invalid list elements are logged with a warning and disable DANE support. TLSA RRs that specify digests not included in the list are ignored with a warning.</p>
<p>Note: It is unwise to omit sha256 from the digest list. This digest algorithm is the only mandatory to implement digest algorithm in RFC 6698, and many servers are expected to publish TLSA records with just sha256 digests. Unless one of the standard digests is seriously compromised and servers have had ample time to update their TLSA records you should not omit any standard digests, just arrange them in order from strongest to weakest.</p>
<p>This feature is available in Postfix 2.11 and later.</p> <h2>tls_dane_trust_anchor_digest_enable (default: yes)</h2>
<p>Enable support for RFC 6698 (DANE TLSA) DNS records that contain digests of trust-anchors with certificate usage &quot;2&quot;. Do not change this setting from its default value.</p>
<p>This feature is available in Postfix 2.11 through 3.1. It has been withdrawn in Postfix 3.2, as trust-anchor TLSA records are now widely used and have proved sufficiently reliable. Postfix 3.2 and later ignore this configuration parameter and behaves as though it were set to &quot;yes&quot;.</p> <h2>tls_disable_workarounds (default: see postconf -d output)</h2>
<p>List or bit-mask of OpenSSL bug work-arounds to disable.</p>
<p>The OpenSSL toolkit includes a set of work-arounds for buggy SSL/TLS implementations. Applications, such as Postfix, that want to maximize interoperability ask the OpenSSL library to enable the full set of recommended work-arounds.</p>
<p>From time to time, it is discovered that a work-around creates a security issue, and should no longer be used. If upgrading OpenSSL to a fixed version is not an option or an upgrade is not available in a timely manner, or in closed environments where no buggy clients or servers exist, it may be appropriate to disable some or all of the OpenSSL interoperability work-arounds. This parameter specifies which bug work-arounds to disable.</p>
<p>If the value of the parameter is a hexadecimal long integer starting with &quot;0x&quot;, the bug work-arounds corresponding to the bits specified in its value are removed from the <b>SSL_OP_ALL</b> work-around bit-mask (see openssl/ssl.h and <b>SSL_CTX_set_options</b>(3)). You can specify more bits than are present in SSL_OP_ALL, excess bits are ignored. Specifying 0xFFFFFFFF disables all bug-workarounds on a 32-bit system. This should also be sufficient on 64-bit systems, until OpenSSL abandons support for 32-bit systems and starts using the high 32 bits of a 64-bit bug-workaround mask.</p>
<p>Otherwise, the parameter is a white-space or comma separated list of specific named bug work-arounds chosen from the list below. It is possible that your OpenSSL version includes new bug work-arounds added after your Postfix source code was last updated, in that case you can only disable one of these via the hexadecimal syntax above.</p>
<dl> 
<dt><b>CRYPTOPRO_TLSEXT_BUG</b></dt> 
<dd>New with GOST support in OpenSSL 1.0.0.</dd> 
<dt><b>DONT_INSERT_EMPTY_FRAGMENTS</b></dt> 
<dd>See <b>SSL_CTX_set_options</b>(3)</dd> 
<dt><b>LEGACY_SERVER_CONNECT</b></dt> 
<dd>See <b>SSL_CTX_set_options</b>(3)</dd> 
<dt><b>MICROSOFT_BIG_SSLV3_BUFFER</b></dt> 
<dd>See <b>SSL_CTX_set_options</b>(3)</dd> 
<dt><b>MICROSOFT_SESS_ID_BUG</b></dt> 
<dd>See <b>SSL_CTX_set_options</b>(3)</dd> 
<dt><b>MSIE_SSLV2_RSA_PADDING</b></dt> 
<dd>also aliased as <b>CVE-2005-2969</b>. Postfix 2.8 disables this work-around by default with OpenSSL versions that may predate the fix. Fixed in OpenSSL 0.9.7h and OpenSSL 0.9.8a.</dd> 
<dt><b>NETSCAPE_CHALLENGE_BUG</b></dt> 
<dd>See <b>SSL_CTX_set_options</b>(3)</dd> 
<dt><b>NETSCAPE_REUSE_CIPHER_CHANGE_BUG</b></dt> 
<dd>also aliased as <b>CVE-2010-4180</b>. Postfix 2.8 disables this work-around by default with OpenSSL versions that may predate the fix. Fixed in OpenSSL 0.9.8q and OpenSSL 1.0.0c.</dd> 
<dt><b>SSLEAY_080_CLIENT_DH_BUG</b></dt> 
<dd>See <b>SSL_CTX_set_options</b>(3)</dd> 
<dt><b>SSLREF2_REUSE_CERT_TYPE_BUG</b></dt> 
<dd>See <b>SSL_CTX_set_options</b>(3)</dd> 
<dt><b>TLS_BLOCK_PADDING_BUG</b></dt> 
<dd>See <b>SSL_CTX_set_options</b>(3)</dd> 
<dt><b>TLS_D5_BUG</b></dt> 
<dd>See <b>SSL_CTX_set_options</b>(3)</dd> 
<dt><b>TLS_ROLLBACK_BUG</b></dt> 
<dd>See <b>SSL_CTX_set_options</b>(3). This is disabled in OpenSSL 0.9.7 and later. Nobody should still be using 0.9.6!</dd> 
<dt><b>TLSEXT_PADDING</b></dt> 
<dd>Postfix &gt;= 3.4. See <b>SSL_CTX_set_options</b>(3).</dd>
</dl>
<p>This feature is available in Postfix 2.8 and later.</p> <h2>tls_eecdh_auto_curves (default: see postconf -d output)</h2>
<p>The prioritized list of elliptic curves, that should be enabled in the Postfix SMTP client and server. The selected curves should be implemented by OpenSSL and be standardized for use in the TLS &quot;supported groups&quot; extension (RFC8422, RFC8446 and RFC8447). Be sure to include at least &quot;x25519&quot; and &quot;prime256v1&quot; (the OpenSSL name for &quot;secp256r1&quot;, a.k.a. &quot;P-256&quot;). The default list is suitable for most users.</p>
<p>On the client side, the first curve listed will be used to construct the client's initial TLS 1.3 &quot;keyshare&quot;. If this is not supported by the server, the TLS handshake may require an additional round-trip after the server issues a HelloRetryRequest (HRR) indicating a suitable mutually supported curve.</p>
<p>Postfix skips curve names that are unknown to OpenSSL, or that are known but not yet implemented. This makes it possible to &quot;anticipate&quot; support for curves that should be used once they become available, or to deploy the same setting on a server &quot;farm&quot; where not all servers support the same curves.</p>
<p>As of Postfix 3.10, when compiled with OpenSSL 3.0 or later, the &quot;curve&quot; names can be more general key encapsulation mechanisms (KEMs), and/or may be loaded from an external &quot;provider&quot; (via a suitable tls_config_file).</p>
<p>See also the &quot;tls_ffdhe_auto_groups&quot; parameter, which supports customizing the list of FFDHE groups enabled with TLS 1.3. That setting is introduced with Postfix 3.8, when built against OpenSSL 3.0 or later.</p>
<p>Post-quantum cryptography support: OpenSSL 3.5 introduces new configuration syntax that Postfix will not attempt to emulate. That said, when compiled against OpenSSL 3.5 or later, the Postfix default setting is a minor adjustment of the OpenSSL compiled-in default setting, it just delays generation of the hybrid post-quantum <b>X25519MLKEM768</b> key-share until it is explicitly requested by the server. This avoids interoperability issues with some SMTP servers that are unable to handle the resulting large TLS Client Hello.</p>
<p>If, despite the strongly recommended defaults, you need fine-grained control over the supported groups, with Postfix 3.6.17, 3.7.13, 3.8.8, 3.9.2, and later, set both tls_eecdh_auto_curves and if available tls_ffdhe_auto_groups to the empty value, to enable algorithm selection through OpenSSL configuration. See tls_config_file for a configuration example.</p>
<p>This feature is available in Postfix 3.2 and later, when it is compiled and linked with OpenSSL 1.0.2 or later on platforms where EC algorithms have not been disabled by the vendor.</p> <h2>tls_eecdh_strong_curve (default: prime256v1)</h2>
<p>The elliptic curve used by the Postfix SMTP server for sensibly strong ephemeral ECDH key exchange. This curve is used by the Postfix SMTP server when &quot;smtpd_tls_eecdh_grade = strong&quot;. The phrase &quot;sensibly strong&quot; means approximately 128-bit security based on best known attacks. The selected curve must be implemented by OpenSSL (as reported by <b>ecparam</b>(1) with the &quot;-list_curves&quot; option) and be one of the curves listed in Section 5.1.1 of RFC 8422. You should not generally change this setting. Remote SMTP client implementations must support this curve for EECDH key exchange to take place. It is unwise to choose only &quot;bleeding-edge&quot; curves supported by only a small subset of clients.</p>
<p>This feature is not used as of Postfix 3.6. Do not specify.</p>
<p>The default &quot;strong&quot; curve is rated in NSA Suite B for information classified up to SECRET.</p>
<p>Note: elliptic curve names are poorly standardized; different standards groups are assigning different names to the same underlying curves. The curve with the X9.62 name &quot;prime256v1&quot; is also known under the SECG name &quot;secp256r1&quot;, but OpenSSL does not recognize the latter name.</p>
<p>If you want to take maximal advantage of ciphers that offer forward secrecy see the Getting started section of FORWARD_SECRECY_README. The full document conveniently presents all information about Postfix &quot;perfect&quot; forward secrecy support in one place: what forward secrecy is, how to tweak settings, and what you can expect to see when Postfix uses ciphers with forward secrecy.</p>
<p>This feature is available in Postfix 2.6 and later, when it is compiled and linked with OpenSSL 1.0.0 or later on platforms where EC algorithms have not been disabled by the vendor.</p> <h2>tls_eecdh_ultra_curve (default: secp384r1)</h2>
<p>The elliptic curve used by the Postfix SMTP server for maximally strong ephemeral ECDH key exchange. This curve is used by the Postfix SMTP server when &quot;smtpd_tls_eecdh_grade = ultra&quot;. The phrase &quot;maximally strong&quot; means approximately 192-bit security based on best known attacks. This additional strength comes at a significant computational cost, most users should instead set &quot;smtpd_tls_eecdh_grade = strong&quot;. The selected curve must be implemented by OpenSSL (as reported by <b>ecparam</b>(1) with the &quot;-list_curves&quot; option) and be one of the curves listed in Section 5.1.1 of RFC 8422. You should not generally change this setting. Remote SMTP client implementations must support this curve for EECDH key exchange to take place. It is unwise to choose only &quot;bleeding-edge&quot; curves supported by only a small subset of clients.</p>
<p>This feature is not used as of Postfix 3.6. Do not specify.</p>
<p>This default &quot;ultra&quot; curve is rated in NSA Suite B for information classified up to TOP SECRET.</p>
<p>If you want to take maximal advantage of ciphers that offer forward secrecy see the Getting started section of FORWARD_SECRECY_README. The full document conveniently presents all information about Postfix &quot;perfect&quot; forward secrecy support in one place: what forward secrecy is, how to tweak settings, and what you can expect to see when Postfix uses ciphers with forward secrecy.</p>
<p>This feature is available in Postfix 2.6 and later, when it is compiled and linked with OpenSSL 1.0.0 or later on platforms where EC algorithms have not been disabled by the vendor.</p> <h2>tls_export_cipherlist (default: see postconf -d output)</h2>
<p>The OpenSSL cipherlist for &quot;export&quot; or higher grade ciphers. Ignored as of Postfix 3.8. In earlier Postfix releases this defined the meaning of the &quot;export&quot; setting in smtpd_tls_ciphers, smtpd_tls_mandatory_ciphers, smtp_tls_ciphers, smtp_tls_mandatory_ciphers, lmtp_tls_ciphers, and lmtp_tls_mandatory_ciphers. You are strongly encouraged not to change this setting.</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>tls_fast_shutdown_enable (default: yes)</h2>
<p>A workaround for implementations that hang Postfix while shutting down a TLS session, until Postfix times out. With this enabled, Postfix will not wait for the remote TLS peer to respond to a TLS 'close' notification. This behavior is recommended for TLSv1.0 and later.</p> <h2>tls_ffdhe_auto_groups (default: see postconf -d output)</h2>
<p>The prioritized list of finite-field Diffie-Hellman ephemeral (FFDHE) key exchange groups supported by the Postfix SMTP client and server. OpenSSL 3.0 adds support for FFDHE key agreement in TLS 1.3. In OpenSSL 1.1.1, TLS 1.3 was only supported with elliptic-curve based key agreement. The &quot;tls_ffdhe_auto_groups&quot; parameter makes it possible to configure the list of FFDHE groups that the Postfix client or server will enable in OpenSSL 3.0 and up. This parameter has no effect when Postfix is built against earlier OpenSSL versions.</p>
<p>The default list of FFDHE groups that Postfix enables in OpenSSL 3.0 and up includes just the 2048 and 3072-bit groups. Stronger FFDHE groups perform poorly and EC groups are a much better choice for the same security level. Postfix ignores group names that are unknown to OpenSSL, or that are known but not yet implemented. The FFDHE groups are largely a backup, in case some peer does not support EC key exchange, or EC key exchange needs to be disabled for some pressing reason.</p>
<p>Setting this parameter empty disables FFDHE support in TLS 1.3, unless FFDHE groups are included in the &quot;tls_eecdh_auto_curves&quot; setting, perhaps indirectly, as with the &quot;DEFAULT&quot; keyword available with OpenSSL 3.5 or later. In that case, prefixing each group name with a &quot;-&quot; has the effect of removing it from the list. Whether FFDHE key agreement is enabled in TLS 1.2 and earlier depends on whether any of the &quot;kDHE&quot; ciphers are included in the cipherlist.</p>
<p>Conversely, setting &quot;tls_eecdh_auto_curves&quot; empty disables TLS 1.3 EC key agreement in OpenSSL 3.0 and later. If both are set empty, Postfix will fall back to OpenSSL preferences as described in the documentation of &quot;tls_eecdh_auto_curves&quot;.</p>
<p>The default list includes &quot;ffdhe2048&quot; and &quot;ffdhe3072&quot;. While it should not be necessary in most cases, you can add &quot;ffdhe4096&quot; to the list if you run into an exotic server that does not support ECDHE and insists on much stronger than sensible DHE parameters.</p>
<p>This feature is available in Postfix 3.8 and later, when it is compiled and linked with OpenSSL 3.0 or later.</p> <h2>tls_high_cipherlist (default: see postconf -d output)</h2>
<p>The OpenSSL cipherlist for &quot;high&quot; grade ciphers. This defines the meaning of the &quot;high&quot; setting in smtpd_tls_ciphers, smtpd_tls_mandatory_ciphers, smtp_tls_ciphers, smtp_tls_mandatory_ciphers, lmtp_tls_ciphers, and lmtp_tls_mandatory_ciphers. You are strongly encouraged not to change this setting.</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>tls_legacy_public_key_fingerprints (default: no)</h2>
<p>A temporary migration aid for sites that use certificate <i>public-key</i> fingerprints with Postfix 2.9.0..2.9.5, which use an incorrect algorithm. This parameter has no effect on the certificate fingerprint support that is available since Postfix 2.2.</p>
<p>Specify &quot;tls_legacy_public_key_fingerprints = yes&quot; temporarily, pending a migration from configuration files with incorrect Postfix 2.9.0..2.9.5 certificate public-key finger prints, to the correct fingerprints used by Postfix 2.9.6 and later. To compute the correct certificate public-key fingerprints, see TLS_README.</p>
<p>This feature is available in Postfix 2.9.6 through 3.10. This parameter has had no effect since Postfix 3.9.0, and has been removed as of postfix 3.11.0.</p> <h2>tls_low_cipherlist (default: see postconf -d output)</h2>
<p>The OpenSSL cipherlist for &quot;low&quot; or higher grade ciphers. Ignored as of Postfix 3.8. In earlier Postfix releases this defined the meaning of the &quot;low&quot; setting in smtpd_tls_ciphers, smtpd_tls_mandatory_ciphers, smtp_tls_ciphers, smtp_tls_mandatory_ciphers, lmtp_tls_ciphers, and lmtp_tls_mandatory_ciphers. You are strongly encouraged not to change this setting.</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>tls_medium_cipherlist (default: see postconf -d output)</h2>
<p>The OpenSSL cipherlist for &quot;medium&quot; or higher grade ciphers. This defines the meaning of the &quot;medium&quot; setting in smtpd_tls_ciphers, smtpd_tls_mandatory_ciphers, smtp_tls_ciphers, smtp_tls_mandatory_ciphers, lmtp_tls_ciphers, and lmtp_tls_mandatory_ciphers. This is the default cipherlist for mandatory TLS encryption in the TLS client (with anonymous ciphers disabled when verifying server certificates). This is the default cipherlist for opportunistic TLS with Postfix releases after the middle of 2015. You are strongly encouraged not to change this setting.</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>tls_null_cipherlist (default: eNULL:!aNULL)</h2>
<p>The OpenSSL cipherlist for &quot;NULL&quot; grade ciphers that provide authentication without encryption. This defines the meaning of the &quot;null&quot; setting in smtpd_tls_mandatory_ciphers, smtp_tls_mandatory_ciphers and lmtp_tls_mandatory_ciphers. You are strongly encouraged not to change this setting.</p>
<p>This feature is available in Postfix 2.3 and later.</p> <h2>tls_preempt_cipherlist (default: no)</h2>
<p>With SSLv3 and later, use the Postfix SMTP server's cipher preference order instead of the remote client's cipher preference order.</p>
<p>By default, the OpenSSL server selects the client's most preferred cipher that the server supports. With SSLv3 and later, the server may choose its own most preferred cipher that is supported (offered) by the client. Setting &quot;tls_preempt_cipherlist = yes&quot; enables server cipher preferences.</p>
<p>While server cipher selection may in some cases lead to a more secure or performant cipher choice, there is some risk of interoperability issues. In the past, some SSL clients have listed lower priority ciphers that they did not implement correctly. If the server chooses a cipher that the client prefers less, it may select a cipher whose client implementation is flawed. Most notably Windows 2003 Microsoft Exchange servers have flawed implementations of DES-CBC3-SHA, which OpenSSL considers stronger than RC4-SHA. Enabling server cipher-suite selection may create interoperability issues with Windows 2003 Microsoft Exchange clients.</p>
<p>This feature is available in Postfix 2.8 and later, in combination with OpenSSL 0.9.7 and later.</p> <h2>tls_random_bytes (default: 32)</h2>
<p>The number of bytes that <b><a href="/docs/linux/man/8-tlsmgr/">tlsmgr</a></b>(8) reads from $tls_random_source when (re)seeding the in-memory pseudo random number generator (PRNG) pool. The default of 32 bytes (256 bits) is good enough for 128bit symmetric keys. If using EGD or a device file, a maximum of 255 bytes is read.</p>
<p>This feature is available in Postfix 2.2 and later.</p> <h2>tls_random_exchange_name (default: see postconf -d output)</h2>
<p>Name of the pseudo random number generator (PRNG) state file that is maintained by <b><a href="/docs/linux/man/8-tlsmgr/">tlsmgr</a></b>(8). The file is created when it does not exist, and its length is fixed at 1024 bytes.</p>
<p>As of version 2.5, Postfix no longer uses root privileges when opening this file, and the default file location was changed from ${config_directory}/prng_exch to ${data_directory}/prng_exch. As a migration aid, an attempt to open the file under a non-Postfix directory is redirected to the Postfix-owned data_directory, and a warning is logged.</p>
<p>This feature is available in Postfix 2.2 and later.</p> <h2>tls_random_prng_update_period (default: 3600s)</h2>
<p>The time between attempts by <b><a href="/docs/linux/man/8-tlsmgr/">tlsmgr</a></b>(8) to save the state of the pseudo random number generator (PRNG) to the file specified with $tls_random_exchange_name.</p>
<p>Specify a non-zero time value (an integral value plus an optional one-letter suffix that specifies the time unit). Time units: s (seconds), m (minutes), h (hours), d (days), w (weeks). The default time unit is s (seconds).</p>
<p>This feature is available in Postfix 2.2 and later.</p> <h2>tls_random_reseed_period (default: 3600s)</h2>
<p>The maximal time between attempts by <b><a href="/docs/linux/man/8-tlsmgr/">tlsmgr</a></b>(8) to re-seed the in-memory pseudo random number generator (PRNG) pool from external sources. The actual time between re-seeding attempts is calculated using the PRNG, and is between 0 and the time specified.</p>
<p>Specify a non-zero time value (an integral value plus an optional one-letter suffix that specifies the time unit). Time units: s (seconds), m (minutes), h (hours), d (days), w (weeks). The default time unit is s (seconds).</p>
<p>This feature is available in Postfix 2.2 and later.</p> <h2>tls_random_source (default: see postconf -d output)</h2>
<p>The external entropy source for the in-memory <b><a href="/docs/linux/man/8-tlsmgr/">tlsmgr</a></b>(8) pseudo random number generator (PRNG) pool. Be sure to specify a non-blocking source. If this source is not a regular file, the entropy source type must be prepended: egd:/path/to/egd_socket for a source with EGD compatible socket interface, or dev:/path/to/device for a device file.</p>
<p>Note: on OpenBSD systems specify dev:/dev/arandom when dev:/dev/urandom gives timeout errors.</p>
<p>This feature is available in Postfix 2.2 and later.</p> <h2>tls_required_enable (default: yes)</h2>
<p>Enable support for the &quot;TLS-Required: no&quot; message header, defined in RFC 8689. By adding this header to a message, a sender requests no enforcement of TLS policy. This disables TLS policy lookup, and limits the Postfix SMTP client TLS security level to &quot;may&quot;, that is, do not verify remote SMTP server certificates, and fall back to plaintext if TLS is unavailable. If a message contains a &quot;TLS-Required: no&quot; header, then Postfix will add that header to a delivery status notification for that message.</p>
<p>Note: the ESMTP REQUIRETLS option overrides the &quot;TLS-Required: no&quot; message header.</p>
<p>This feature is available in Postfix &gt;= 3.10.</p> <h2>tls_server_sni_maps (default: empty)</h2>
<p>Optional lookup tables that map names received from remote SMTP clients via the TLS Server Name Indication (SNI) extension to the appropriate keys and certificate chains. This parameter is implemented in the Postfix TLS library, and applies to both <b><a href="/docs/linux/man/8-smtpd/">smtpd</a></b>(8) and the SMTP server mode of <b><a href="/docs/linux/man/8-tlsproxy/">tlsproxy</a></b>(8).</p>
<p>When this parameter is non-empty, the Postfix SMTP server enables SNI extension processing, and logs SNI values that are invalid or don't match an entry in the specified tables. When an entry does match, the SNI name is logged as part of the connection summary at log levels 1 and higher.</p>
<p>The lookup key is either the verbatim SNI domain name or an ancestor domain prefixed with a leading dot. For internationalized domains, the lookup key must be in IDNA 2008 A-label form (as required in the TLS SNI extension).</p>
<p>The syntax of the lookup value is the same as with the smtp_tls_chain_files parameter (see there for additional details), but here scoped to just TLS connections in which the client sends a matching SNI domain name.</p>
<p>Example:</p>

<pre>/etc/postfix/main.cf:
    #
    # The indexed SNI table must be created with &quot;postmap -F&quot;
    #
    indexed = ${default_database_type}:${config_directory}/
    tls_server_sni_maps = ${indexed}sni</pre>
<pre>/etc/postfix/sni:
    #
    # The example.com domain has both an RSA and ECDSA certificate
    # chain.  The chain files MUST start with the private key,
    # with the certificate chain next, starting with the leaf
    # (server) certificate, and then the issuer certificates.
    #
    example.com /etc/postfix/sni-chains/rsa2048.example.com.pem,
                /etc/postfix/sni-chains/ecdsa-p256.example.com.pem
    #
    # The example.net domain has a wildcard certificate, and two
    # additional DNS names.  So its certificate chain is also used
    # with any subdomain, plus the additional names.
    #
    example.net /etc/postfix/sni-chains/example.net.pem
    .example.net /etc/postfix/sni-chains/example.net.pem
    example.info /etc/postfix/sni-chains/example.net.pem
    example.org /etc/postfix/sni-chains/example.net.pem</pre><p>Note that the SNI lookup tables should also have entries for the domains that correspond to the Postfix SMTP server's default certificate(s). This ensures that the remote SMTP client's TLS SNI extension gets a positive response when it specifies one of the Postfix SMTP server's default domains, and ensures that the Postfix SMTP server will not log an SNI name mismatch for such a domain. The Postfix SMTP server's default certificates are then only used when the client sends no SNI or when it sends SNI with a domain that the server knows no certificate(s) for.</p>
<p>The mapping from an SNI domain name to a certificate chain is indirect. In the input source files for &quot;cdb&quot;, &quot;hash&quot;, &quot;btree&quot; or other tables that are converted to on-disk indexed files via <b><a href="/docs/linux/man/1-postmap/">postmap</a></b>(1), the value specified for each key is a list of filenames. When <b><a href="/docs/linux/man/1-postmap/">postmap</a></b>(1) is used with the <b>-F</b> option, the generated table stores for each lookup key the base64-encoded contents of the associated files. When querying tables via <b>postmap -Fq</b>, the table value is decoded from base64, yielding the original file content, plus a new line.</p>
<p>With &quot;regexp&quot;, &quot;pcre&quot;, &quot;inline&quot;, &quot;texthash&quot;, &quot;static&quot; and similar tables that are interpreted at run-time, and don't have a separate source format, the table value is again a list files, that are loaded into memory when the table is opened.</p>
<p>With tables whose content is managed outside of Postfix, such as LDAP, MySQL, PostgreSQL, socketmap and tcp, the value must be a concatenation of the desired PEM keys and certificate chains, that is then further encoded to yield a single-line base64 string. Creation of such tables and secure storage (the value includes private key material) are outside the responsibility of Postfix.</p>
<p>With &quot;socketmap&quot; and &quot;tcp&quot; the data will be transmitted in the clear, and there is no query access control, so these are generally unsuitable for storing SNI chains. With LDAP and SQL, you should restrict read access and use TLS to protect the sensitive data in transit.</p>
<p>Typically there is only one private key and its chain of certificates starting with the &quot;leaf&quot; certificate corresponding to that key, and continuing with the appropriate intermediate issuer CA certificates, with each certificate ideally followed by its issuer. Servers that have keys and certificates for more than one algorithm (e.g. both an RSA key and an ECDSA key, or even RSA, ECDSA and Ed25519) can use multiple chains concatenated together, with the key always listed before the corresponding certificates.</p>
<p>This feature is available in Postfix 3.4 and later.</p> <h2>tls_session_ticket_cipher (default: Postfix &gt;= 3.0: aes-256-cbc, Postfix &lt; 3.0: aes-128-cbc)</h2>
<p>Algorithm used to encrypt RFC5077 TLS session tickets. This algorithm must use CBC mode, have a 128-bit block size, and must have a key length between 128 and 256 bits. The default is aes-256-cbc. Overriding the default to choose a different algorithm is discouraged.</p>
<p>Setting this parameter empty disables session ticket support in the Postfix SMTP server. Another way to disable session ticket support is via the tls_ssl_options parameter.</p>
<p>This feature is available in Postfix 3.0 and later.</p> <h2>tls_ssl_options (default: empty)</h2>
<p>List or bit-mask of OpenSSL options to enable.</p>
<p>The OpenSSL toolkit provides a set of options that applications can enable to tune the OpenSSL behavior. Some of these work around bugs in other implementations and are on by default. You can use the tls_disable_workarounds parameter to selectively disable some or all of the bug work-arounds, making OpenSSL more strict at the cost of non-interoperability with SSL clients or servers that exhibit the bugs.</p>
<p>Other options are off by default, and typically enable or disable features rather than bug work-arounds. These may be turned on (with care) via the tls_ssl_options parameter. The value is a white-space or comma separated list of named options chosen from the list below. The names are not case-sensitive, you can use lower-case if you prefer. The upper case values below match the corresponding macro name in the ssl.h header file with the SSL_OP_ prefix removed. It is possible that your OpenSSL version includes new options added after your Postfix source code was last updated, in that case you can only enable one of these via the hexadecimal syntax below.</p>
<p>You should only enable features via the hexadecimal mask when the need to control the feature is critical (to deal with a new vulnerability or a serious interoperability problem). Postfix DOES NOT promise backwards compatible behavior with respect to the mask bits. A feature enabled via the mask in one release may be enabled by other means in a later release, and the mask bit will then be ignored. Therefore, use of the hexadecimal mask is only a temporary measure until a new Postfix or OpenSSL release provides a better solution.</p>
<p>If the value of the parameter is a hexadecimal long integer starting with &quot;0x&quot;, the options corresponding to the bits specified in its value are enabled (see openssl/ssl.h and <b>SSL_CTX_set_options</b>(3)). You can only enable options not already controlled by other Postfix settings. For example, you cannot disable protocols or enable server cipher preference. Do not attempt to enable all features by specifying 0xFFFFFFFF, this is unlikely to be a good idea. Some bug work-arounds are also valid here, allowing them to be re-enabled if/when they're no longer enabled by default. The supported values include:</p>
<dl> 
<dt><b>ENABLE_MIDDLEBOX_COMPAT</b></dt> 
<dd>Postfix &gt;= 3.4. See <b>SSL_CTX_set_options</b>(3).</dd> 
<dt><b>LEGACY_SERVER_CONNECT</b></dt> 
<dd>See <b>SSL_CTX_set_options</b>(3).</dd> 
<dt><b>NO_TICKET</b></dt> 
<dd>Enabled by default when needed in fully-patched Postfix &gt;= 2.7. Not needed at all for Postfix &gt;= 2.11, unless for some reason you do not want to support TLS session resumption. Best not set explicitly. See <b>SSL_CTX_set_options</b>(3).</dd> 
<dt><b>NO_COMPRESSION</b></dt> 
<dd>Disable SSL compression even if supported by the OpenSSL library. Compression is CPU-intensive, and compression before encryption does not always improve security.</dd> 
<dt><b>NO_RENEGOTIATION</b></dt> 
<dd>Postfix &gt;= 3.4. This can reduce opportunities for a potential CPU exhaustion attack. See <b>SSL_CTX_set_options</b>(3).</dd> 
<dt><b>NO_SESSION_RESUMPTION_ON_RENEGOTIATION</b></dt> 
<dd>Postfix &gt;= 3.4. See <b>SSL_CTX_set_options</b>(3).</dd> 
<dt><b>PRIORITIZE_CHACHA</b></dt> 
<dd>Postfix &gt;= 3.4. See <b>SSL_CTX_set_options</b>(3).</dd>
</dl>
<p>This feature is available in Postfix 2.11 and later.</p> <h2>tls_wildcard_matches_multiple_labels (default: yes)</h2>
<p>Match multiple DNS labels with &quot;*&quot; in wildcard certificates.</p>
<p>Some mail service providers prepend the customer domain name to a base domain for which they have a wildcard TLS certificate. For example, the MX records for example.com hosted by example.net may be:</p>

<pre>example.com. IN MX 0 example.com.mx1.example.net.
example.com. IN MX 0 example.com.mx2.example.net.</pre><p>and the TLS certificate may be for &quot;*.example.net&quot;. The &quot;*&quot; then corresponds with multiple labels in the mail server domain name. While multi-label wildcards are not widely supported, and are not blessed by any standard, there is little to be gained by disallowing their use in this context.</p>
<p>Notes:</p>
<ul> <li>In a certificate name, the &quot;*&quot; is special only when it is used as the first label.</li> <li>While Postfix (2.11 or later) can match &quot;*&quot; with multiple domain name labels, other implementations likely will not.</li> <li>Earlier Postfix implementations behave as if &quot;tls_wildcard_matches_multiple_labels = no&quot;.</li>
</ul>
<p>This feature is available in Postfix 2.11 and later.</p> <h2>tlsmgr_service_name (default: tlsmgr)</h2>
<p>The name of the <b><a href="/docs/linux/man/8-tlsmgr/">tlsmgr</a></b>(8) service entry in master.cf. This service maintains TLS session caches and other information in support of TLS.</p>
<p>This feature is available in Postfix 2.11 and later.</p> <h2>tlsproxy_client_CAfile (default: $smtp_tls_CAfile)</h2>
<p>A file containing CA certificates of root CAs trusted to sign either remote TLS server certificates or intermediate CA certificates. See smtp_tls_CAfile for further details.</p>
<p>This feature is available in Postfix 3.4 and later.</p> <h2>tlsproxy_client_CApath (default: $smtp_tls_CApath)</h2>
<p>Directory with PEM format Certification Authority certificates that the Postfix <b><a href="/docs/linux/man/8-tlsproxy/">tlsproxy</a></b>(8) client uses to verify a remote TLS server certificate. See smtp_tls_CApath for further details.</p>
<p>This feature is available in Postfix 3.4 and later.</p> <h2>tlsproxy_client_cert_file (default: $smtp_tls_cert_file)</h2>
<p>File with the Postfix <b><a href="/docs/linux/man/8-tlsproxy/">tlsproxy</a></b>(8) client RSA certificate in PEM format. See smtp_tls_cert_file for further details. The preferred way to configure tlsproxy client keys and certificates is via the &quot;tlsproxy_client_chain_files&quot; parameter.</p>
<p>This feature is available in Postfix 3.4 and later.</p> <h2>tlsproxy_client_chain_files (default: $smtp_tls_chain_files)</h2>
<p>Files with the Postfix <b><a href="/docs/linux/man/8-tlsproxy/">tlsproxy</a></b>(8) client keys and certificate chains in PEM format. See smtp_tls_chain_files for further details.</p>
<p>This feature is available in Postfix 3.4 and later.</p> <h2>tlsproxy_client_dcert_file (default: $smtp_tls_dcert_file)</h2>
<p>File with the Postfix <b><a href="/docs/linux/man/8-tlsproxy/">tlsproxy</a></b>(8) client DSA certificate in PEM format. See smtp_tls_dcert_file for further details. DSA is obsolete and should not be used.</p>
<p>This feature is available in Postfix 3.4 and later.</p> <h2>tlsproxy_client_dkey_file (default: $smtp_tls_dkey_file)</h2>
<p>File with the Postfix <b><a href="/docs/linux/man/8-tlsproxy/">tlsproxy</a></b>(8) client DSA private key in PEM format. See smtp_tls_dkey_file for further details. DSA is obsolete and should not be used.</p>
<p>This feature is available in Postfix 3.4 and later.</p> <h2>tlsproxy_client_eccert_file (default: $smtp_tls_eccert_file)</h2>
<p>File with the Postfix <b><a href="/docs/linux/man/8-tlsproxy/">tlsproxy</a></b>(8) client ECDSA certificate in PEM format. See smtp_tls_eccert_file for further details. The preferred way to configure tlsproxy client keys and certificates is via the &quot;tlsproxy_client_chain_files&quot; parameter.</p>
<p>This feature is available in Postfix 3.4 and later.</p> <h2>tlsproxy_client_eckey_file (default: $smtp_tls_eckey_file)</h2>
<p>File with the Postfix <b><a href="/docs/linux/man/8-tlsproxy/">tlsproxy</a></b>(8) client ECDSA private key in PEM format. See smtp_tls_eckey_file for further details. The preferred way to configure tlsproxy client keys and certificates is via the &quot;tlsproxy_client_chain_files&quot; parameter.</p>
<p>This feature is available in Postfix 3.4 and later.</p> <h2>tlsproxy_client_enforce_tls (default: $smtp_enforce_tls)</h2>
<p>Enforcement mode: require that SMTP servers use TLS encryption. See smtp_enforce_tls for further details. Use tlsproxy_client_security_level instead.</p>
<p>This feature is deprecated as of Postfix 3.9. Specify tlsproxy_client_security_level instead.</p>
<p>This feature is available in Postfix 3.4 and later.</p> <h2>tlsproxy_client_fingerprint_digest (default: $smtp_tls_fingerprint_digest)</h2>
<p>The message digest algorithm used to construct remote TLS server certificate fingerprints. See smtp_tls_fingerprint_digest for further details.</p>
<p>This feature is available in Postfix 3.4 and later.</p> <h2>tlsproxy_client_key_file (default: $smtp_tls_key_file)</h2>
<p>File with the Postfix <b><a href="/docs/linux/man/8-tlsproxy/">tlsproxy</a></b>(8) client RSA private key in PEM format. See smtp_tls_key_file for further details. The preferred way to configure tlsproxy client keys and certificates is via the &quot;tlsproxy_client_chain_files&quot; parameter.</p>
<p>This feature is available in Postfix 3.4 and later.</p> <h2>tlsproxy_client_level (default: $smtp_tls_security_level)</h2>
<p>The default TLS security level for the Postfix <b><a href="/docs/linux/man/8-tlsproxy/">tlsproxy</a></b>(8) client. See smtp_tls_security_level for further details.</p>
<p>This feature is available in Postfix 3.4 - 3.6. It was renamed to tlsproxy_client_security_level in Postfix 3.7.</p> <h2>tlsproxy_client_loglevel (default: $smtp_tls_loglevel)</h2>
<p>Enable additional Postfix <b><a href="/docs/linux/man/8-tlsproxy/">tlsproxy</a></b>(8) client logging of TLS activity. See smtp_tls_loglevel for further details.</p>
<p>This feature is available in Postfix 3.4 and later.</p> <h2>tlsproxy_client_loglevel_parameter (default: smtp_tls_loglevel)</h2>
<p>The name of the parameter that provides the tlsproxy_client_loglevel value.</p>
<p>This feature is available in Postfix 3.4 and later.</p> <h2>tlsproxy_client_per_site (default: $smtp_tls_per_site)</h2>
<p>Optional lookup tables with the Postfix <b><a href="/docs/linux/man/8-tlsproxy/">tlsproxy</a></b>(8) client TLS usage policy by next-hop destination and by remote TLS server hostname. See smtp_tls_per_site for further details.</p>
<p>This feature is deprecated as of Postfix 3.9. Specify tlsproxy_client_policy_maps instead.</p>
<p>This feature is available in Postfix 3.4 and later.</p> <h2>tlsproxy_client_policy (default: $smtp_tls_policy_maps)</h2>
<p>Optional lookup tables with the Postfix <b><a href="/docs/linux/man/8-tlsproxy/">tlsproxy</a></b>(8) client TLS security policy by next-hop destination. See smtp_tls_policy_maps for further details.</p>
<p>This feature is available in Postfix 3.4 - 3.6. It was renamed to tlsproxy_client_policy_maps in Postfix 3.7.</p> <h2>tlsproxy_client_policy_maps (default: $smtp_tls_policy_maps)</h2>
<p>Optional lookup tables with the Postfix <b><a href="/docs/linux/man/8-tlsproxy/">tlsproxy</a></b>(8) client TLS security policy by next-hop destination. See smtp_tls_policy_maps for further details.</p>
<p>This feature is available in Postfix 3.7 and later. It was previously called tlsproxy_client_policy.</p> <h2>tlsproxy_client_scert_verifydepth (default: $smtp_tls_scert_verifydepth)</h2>
<p>The verification depth for remote TLS server certificates. See smtp_tls_scert_verifydepth for further details.</p>
<p>This feature is available in Postfix 3.4 and later.</p> <h2>tlsproxy_client_security_level (default: $smtp_tls_security_level)</h2>
<p>The default TLS security level for the Postfix <b><a href="/docs/linux/man/8-tlsproxy/">tlsproxy</a></b>(8) client. See smtp_tls_security_level for further details.</p>
<p>This feature is available in Postfix 3.7 and later. It was previously called tlsproxy_client_level.</p> <h2>tlsproxy_client_use_tls (default: $smtp_use_tls)</h2>
<p>Opportunistic mode: use TLS when a remote server announces TLS support. See smtp_use_tls for further details. Use tlsproxy_client_security_level instead.</p>
<p>This feature is deprecated as of Postfix 3.9. Specify tlsproxy_client_security_level instead.</p>
<p>This feature is available in Postfix 3.4 and later.</p> <h2>tlsproxy_enforce_tls (default: $smtpd_enforce_tls)</h2>
<p>Mandatory TLS: announce STARTTLS support to remote SMTP clients, and require that clients use TLS encryption. See smtpd_enforce_tls for further details. Use tlsproxy_tls_security_level instead.</p>
<p>This feature is deprecated as of Postfix 3.9. Specify tlsproxy_tls_security_level instead.</p>
<p>This feature is available in Postfix 2.8 and later.</p> <h2>tlsproxy_service_name (default: tlsproxy)</h2>
<p>The name of the <b><a href="/docs/linux/man/8-tlsproxy/">tlsproxy</a></b>(8) service entry in master.cf. This service performs plaintext &lt;=&gt; TLS ciphertext conversion.</p>
<p>This feature is available in Postfix 2.8 and later.</p> <h2>tlsproxy_tls_CAfile (default: $smtpd_tls_CAfile)</h2>
<p>A file containing (PEM format) CA certificates of root CAs trusted to sign either remote SMTP client certificates or intermediate CA certificates. See smtpd_tls_CAfile for further details.</p>
<p>This feature is available in Postfix 2.8 and later.</p> <h2>tlsproxy_tls_CApath (default: $smtpd_tls_CApath)</h2>
<p>A directory containing (PEM format) CA certificates of root CAs trusted to sign either remote SMTP client certificates or intermediate CA certificates. See smtpd_tls_CApath for further details.</p>
<p>This feature is available in Postfix 2.8 and later.</p> <h2>tlsproxy_tls_always_issue_session_ids (default: $smtpd_tls_always_issue_session_ids)</h2>
<p>Force the Postfix <b><a href="/docs/linux/man/8-tlsproxy/">tlsproxy</a></b>(8) server to issue a TLS session id, even when TLS session caching is turned off. See smtpd_tls_always_issue_session_ids for further details.</p>
<p>This feature is available in Postfix 2.8 and later.</p> <h2>tlsproxy_tls_ask_ccert (default: $smtpd_tls_ask_ccert)</h2>
<p>Ask a remote SMTP client for a client certificate. See smtpd_tls_ask_ccert for further details.</p>
<p>This feature is available in Postfix 2.8 and later.</p> <h2>tlsproxy_tls_ccert_verifydepth (default: $smtpd_tls_ccert_verifydepth)</h2>
<p>The verification depth for remote SMTP client certificates. A depth of 1 is sufficient if the issuing CA is listed in a local CA file. See smtpd_tls_ccert_verifydepth for further details.</p>
<p>This feature is available in Postfix 2.8 and later.</p> <h2>tlsproxy_tls_cert_file (default: $smtpd_tls_cert_file)</h2>
<p>File with the Postfix <b><a href="/docs/linux/man/8-tlsproxy/">tlsproxy</a></b>(8) server RSA certificate in PEM format. This file may also contain the Postfix <b><a href="/docs/linux/man/8-tlsproxy/">tlsproxy</a></b>(8) server private RSA key. See smtpd_tls_cert_file for further details. With Postfix &gt;= 3.4 the preferred way to configure tlsproxy server keys and certificates is via the &quot;tlsproxy_tls_chain_files&quot; parameter.</p>
<p>This feature is available in Postfix 2.8 and later.</p> <h2>tlsproxy_tls_chain_files (default: $smtpd_tls_chain_files)</h2>
<p>Files with the Postfix <b><a href="/docs/linux/man/8-tlsproxy/">tlsproxy</a></b>(8) server keys and certificate chains in PEM format. See smtpd_tls_chain_files for further details.</p>
<p>This feature is available in Postfix 3.4 and later.</p> <h2>tlsproxy_tls_ciphers (default: $smtpd_tls_ciphers)</h2>
<p>The minimum TLS cipher grade that the Postfix <b><a href="/docs/linux/man/8-tlsproxy/">tlsproxy</a></b>(8) server will use with opportunistic TLS encryption. See smtpd_tls_ciphers for further details.</p>
<p>This feature is available in Postfix 2.8 and later.</p> <h2>tlsproxy_tls_dcert_file (default: $smtpd_tls_dcert_file)</h2>
<p>File with the Postfix <b><a href="/docs/linux/man/8-tlsproxy/">tlsproxy</a></b>(8) server DSA certificate in PEM format. This file may also contain the Postfix <b><a href="/docs/linux/man/8-tlsproxy/">tlsproxy</a></b>(8) server private DSA key. DSA is obsolete and should not be used. See smtpd_tls_dcert_file for further details.</p>
<p>This feature is available in Postfix 2.8 and later.</p> <h2>tlsproxy_tls_dh1024_param_file (default: $smtpd_tls_dh1024_param_file)</h2>
<p>File with DH parameters that the Postfix <b><a href="/docs/linux/man/8-tlsproxy/">tlsproxy</a></b>(8) server should use with non-export EDH ciphers. See smtpd_tls_dh1024_param_file for further details.</p>
<p>This feature is deprecated as of Postfix 3.9. Do not specify.</p>
<p>This feature is available in Postfix 2.8 and later.</p> <h2>tlsproxy_tls_dh512_param_file (default: $smtpd_tls_dh512_param_file)</h2>
<p>File with DH parameters that the Postfix <b><a href="/docs/linux/man/8-tlsproxy/">tlsproxy</a></b>(8) server should use with export-grade EDH ciphers. See smtpd_tls_dh512_param_file for further details. The default SMTP server cipher grade is &quot;medium&quot; with Postfix releases after the middle of 2015, and as a result export-grade cipher suites are by default not used.</p>
<p>With Postfix &gt;= 3.6 export-grade Diffie-Hellman key exchange is no longer supported, and this parameter is silently ignored.</p>
<p>This feature is available in Postfix 2.8 and later.</p> <h2>tlsproxy_tls_dkey_file (default: $smtpd_tls_dkey_file)</h2>
<p>File with the Postfix <b><a href="/docs/linux/man/8-tlsproxy/">tlsproxy</a></b>(8) server DSA private key in PEM format. This file may be combined with the Postfix <b><a href="/docs/linux/man/8-tlsproxy/">tlsproxy</a></b>(8) server DSA certificate file specified with $smtpd_tls_dcert_file. DSA is obsolete and should not be used. See smtpd_tls_dkey_file for further details.</p>
<p>This feature is available in Postfix 2.8 and later.</p> <h2>tlsproxy_tls_eccert_file (default: $smtpd_tls_eccert_file)</h2>
<p>File with the Postfix <b><a href="/docs/linux/man/8-tlsproxy/">tlsproxy</a></b>(8) server ECDSA certificate in PEM format. This file may also contain the Postfix <b><a href="/docs/linux/man/8-tlsproxy/">tlsproxy</a></b>(8) server private ECDSA key. See smtpd_tls_eccert_file for further details. With Postfix &gt;= 3.4 the preferred way to configure tlsproxy server keys and certificates is via the &quot;tlsproxy_tls_chain_files&quot; parameter.</p>
<p>This feature is available in Postfix 2.8 and later.</p> <h2>tlsproxy_tls_eckey_file (default: $smtpd_tls_eckey_file)</h2>
<p>File with the Postfix <b><a href="/docs/linux/man/8-tlsproxy/">tlsproxy</a></b>(8) server ECDSA private key in PEM format. This file may be combined with the Postfix <b><a href="/docs/linux/man/8-tlsproxy/">tlsproxy</a></b>(8) server ECDSA certificate file specified with $smtpd_tls_eccert_file. See smtpd_tls_eckey_file for further details. With Postfix &gt;= 3.4 the preferred way to configure tlsproxy server keys and certificates is via the &quot;tlsproxy_tls_chain_files&quot; parameter.</p>
<p>This feature is available in Postfix 2.8 and later.</p> <h2>tlsproxy_tls_eecdh_grade (default: $smtpd_tls_eecdh_grade)</h2>
<p>The Postfix <b><a href="/docs/linux/man/8-tlsproxy/">tlsproxy</a></b>(8) server security grade for ephemeral elliptic-curve Diffie-Hellman (EECDH) key exchange. See smtpd_tls_eecdh_grade for further details.</p>
<p>This feature is not used as of Postfix 3.6. Do not specify.</p>
<p>This feature is available in Postfix 2.8 and later.</p> <h2>tlsproxy_tls_enable_rpk (default: $smtpd_tls_enable_rpk)</h2>
<p>Request that remote SMTP clients send an RFC7250 raw public key instead of an X.509 certificate, when asking or requiring client authentication. See $smtpd_tls_enable_rpk for details.</p>
<p>This feature is available in Postfix 3.9 and later.</p> <h2>tlsproxy_tls_exclude_ciphers (default: $smtpd_tls_exclude_ciphers)</h2>
<p>List of ciphers or cipher types to exclude from the <b><a href="/docs/linux/man/8-tlsproxy/">tlsproxy</a></b>(8) server cipher list at all TLS security levels. See smtpd_tls_exclude_ciphers for further details.</p>
<p>This feature is available in Postfix 2.8 and later.</p> <h2>tlsproxy_tls_fingerprint_digest (default: $smtpd_tls_fingerprint_digest)</h2>
<p>The message digest algorithm to construct remote SMTP client-certificate fingerprints. See smtpd_tls_fingerprint_digest for further details.</p>
<p>This feature is available in Postfix 2.8 and later.</p> <h2>tlsproxy_tls_key_file (default: $smtpd_tls_key_file)</h2>
<p>File with the Postfix <b><a href="/docs/linux/man/8-tlsproxy/">tlsproxy</a></b>(8) server RSA private key in PEM format. This file may be combined with the Postfix <b><a href="/docs/linux/man/8-tlsproxy/">tlsproxy</a></b>(8) server RSA certificate file specified with $smtpd_tls_cert_file. See smtpd_tls_key_file for further details. With Postfix &gt;= 3.4 the preferred way to configure tlsproxy server keys and certificates is via the &quot;tlsproxy_tls_chain_files&quot; parameter.</p>
<p>This feature is available in Postfix 2.8 and later.</p> <h2>tlsproxy_tls_loglevel (default: $smtpd_tls_loglevel)</h2>
<p>Enable additional Postfix <b><a href="/docs/linux/man/8-tlsproxy/">tlsproxy</a></b>(8) server logging of TLS activity. Each logging level also includes the information that is logged at a lower logging level. See smtpd_tls_loglevel for further details.</p>
<p>This feature is available in Postfix 2.8 and later.</p> <h2>tlsproxy_tls_mandatory_ciphers (default: $smtpd_tls_mandatory_ciphers)</h2>
<p>The minimum TLS cipher grade that the Postfix <b><a href="/docs/linux/man/8-tlsproxy/">tlsproxy</a></b>(8) server will use with mandatory TLS encryption. See smtpd_tls_mandatory_ciphers for further details.</p>
<p>This feature is available in Postfix 2.8 and later.</p> <h2>tlsproxy_tls_mandatory_exclude_ciphers (default: $smtpd_tls_mandatory_exclude_ciphers)</h2>
<p>Additional list of ciphers or cipher types to exclude from the <b><a href="/docs/linux/man/8-tlsproxy/">tlsproxy</a></b>(8) server cipher list at mandatory TLS security levels. See smtpd_tls_mandatory_exclude_ciphers for further details.</p>
<p>This feature is available in Postfix 2.8 and later.</p> <h2>tlsproxy_tls_mandatory_protocols (default: $smtpd_tls_mandatory_protocols)</h2>
<p>The SSL/TLS protocols accepted by the Postfix <b><a href="/docs/linux/man/8-tlsproxy/">tlsproxy</a></b>(8) server with mandatory TLS encryption. If the list is empty, the server supports all available SSL/TLS protocol versions. See smtpd_tls_mandatory_protocols for further details.</p>
<p>This feature is available in Postfix 2.8 and later.</p> <h2>tlsproxy_tls_protocols (default: $smtpd_tls_protocols)</h2>
<p>List of TLS protocols that the Postfix <b><a href="/docs/linux/man/8-tlsproxy/">tlsproxy</a></b>(8) server will exclude or include with opportunistic TLS encryption. See smtpd_tls_protocols for further details.</p>
<p>This feature is available in Postfix 2.8 and later.</p> <h2>tlsproxy_tls_req_ccert (default: $smtpd_tls_req_ccert)</h2>
<p>With mandatory TLS encryption, require a trusted remote SMTP client certificate in order to allow TLS connections to proceed. See smtpd_tls_req_ccert for further details.</p>
<p>This feature is available in Postfix 2.8 and later.</p> <h2>tlsproxy_tls_security_level (default: $smtpd_tls_security_level)</h2>
<p>The SMTP TLS security level for the Postfix <b><a href="/docs/linux/man/8-tlsproxy/">tlsproxy</a></b>(8) server; when a non-empty value is specified, this overrides the obsolete parameters smtpd_use_tls and smtpd_enforce_tls. See smtpd_tls_security_level for further details.</p>
<p>This feature is available in Postfix 2.8 and later.</p> <h2>tlsproxy_tls_session_cache_timeout (default: $smtpd_tls_session_cache_timeout)</h2>
<p>Obsolete expiration time of Postfix <b><a href="/docs/linux/man/8-tlsproxy/">tlsproxy</a></b>(8) server TLS session cache information. Since the cache is shared with <b><a href="/docs/linux/man/8-smtpd/">smtpd</a></b>(8) and managed by <b><a href="/docs/linux/man/8-tlsmgr/">tlsmgr</a></b>(8), there is only one expiration time for the SMTP server cache shared by all three services, namely smtpd_tls_session_cache_timeout.</p>
<p>This feature is available in Postfix 2.8-2.10.</p> <h2>tlsproxy_use_tls (default: $smtpd_use_tls)</h2>
<p>Opportunistic TLS: announce STARTTLS support to remote SMTP clients, but do not require that clients use TLS encryption. See smtpd_use_tls for further details. Use tlsproxy_tls_security_level instead.</p>
<p>This feature is deprecated as of Postfix 3.9. Specify tlsproxy_tls_security_level instead.</p>
<p>This feature is available in Postfix 2.8 and later.</p> <h2>tlsproxy_watchdog_timeout (default: 10s)</h2>
<p>How much time a <b><a href="/docs/linux/man/8-tlsproxy/">tlsproxy</a></b>(8) process may take to process local or remote I/O before it is terminated by a built-in watchdog timer. This is a safety mechanism that prevents <b><a href="/docs/linux/man/8-tlsproxy/">tlsproxy</a></b>(8) from becoming non-responsive due to a bug in Postfix itself or in system software. To avoid false alarms and unnecessary cache corruption this limit cannot be set under 10s.</p>
<p>Specify a non-zero time value (an integral value plus an optional one-letter suffix that specifies the time unit). Time units: s (seconds), m (minutes), h (hours), d (days), w (weeks). The default time unit is s (seconds).</p>
<p>This feature is available in Postfix 2.8 and later</p> <h2>trace_service_name (default: trace)</h2>
<p>The name of the trace service. This service is implemented by the <b><a href="/docs/linux/man/8-bounce/">bounce</a></b>(8) daemon and maintains a record of mail deliveries and produces a mail delivery report when verbose delivery is requested with &quot;<b>sendmail -v</b>&quot;.</p>
<p>This feature is available in Postfix 2.1 and later.</p> <h2>transport_delivery_slot_cost (default: $default_delivery_slot_cost)</h2>
<p>A transport-specific override for the default_delivery_slot_cost parameter value, where <i>transport</i> is the master.cf name of the message delivery transport.</p>
<p>Note: <i>transport</i>_delivery_slot_cost parameters will not show up in &quot;postconf&quot; command output before Postfix version 2.9. This limitation applies to many parameters whose name is a combination of a master.cf service name and a built-in suffix (in this case: &quot;_delivery_slot_cost&quot;).</p> <h2>transport_delivery_slot_discount (default: $default_delivery_slot_discount)</h2>
<p>A transport-specific override for the default_delivery_slot_discount parameter value, where <i>transport</i> is the master.cf name of the message delivery transport.</p>
<p>Note: <i>transport</i>_delivery_slot_discount parameters will not show up in &quot;postconf&quot; command output before Postfix version 2.9. This limitation applies to many parameters whose name is a combination of a master.cf service name and a built-in suffix (in this case: &quot;_delivery_slot_discount&quot;).</p> <h2>transport_delivery_slot_loan (default: $default_delivery_slot_loan)</h2>
<p>A transport-specific override for the default_delivery_slot_loan parameter value, where <i>transport</i> is the master.cf name of the message delivery transport.</p>
<p>Note: <i>transport</i>_delivery_slot_loan parameters will not show up in &quot;postconf&quot; command output before Postfix version 2.9. This limitation applies to many parameters whose name is a combination of a master.cf service name and a built-in suffix (in this case: &quot;_delivery_slot_loan&quot;).</p> <h2>transport_destination_concurrency_failed_cohort_limit (default: $default_destination_concurrency_failed_cohort_limit)</h2>
<p>A transport-specific override for the default_destination_concurrency_failed_cohort_limit parameter value, where <i>transport</i> is the master.cf name of the message delivery transport.</p>
<p>Note: some <i>transport</i>_destination_concurrency_failed_cohort_limit parameters will not show up in &quot;postconf&quot; command output before Postfix version 2.9. This limitation applies to many parameters whose name is a combination of a master.cf service name and a built-in suffix (in this case: &quot;_destination_concurrency_failed_cohort_limit&quot;).</p>
<p>This feature is available in Postfix 2.5 and later.</p> <h2>transport_destination_concurrency_limit (default: $default_destination_concurrency_limit)</h2>
<p>A transport-specific override for the default_destination_concurrency_limit parameter value, where <i>transport</i> is the master.cf name of the message delivery transport.</p>
<p>Note: some <i>transport</i>_destination_concurrency_limit parameters will not show up in &quot;postconf&quot; command output before Postfix version 2.9. This limitation applies to many parameters whose name is a combination of a master.cf service name and a built-in suffix (in this case: &quot;_destination_concurrency_limit&quot;).</p> <h2>transport_destination_concurrency_negative_feedback (default: $default_destination_concurrency_negative_feedback)</h2>
<p>A transport-specific override for the default_destination_concurrency_negative_feedback parameter value, where <i>transport</i> is the master.cf name of the message delivery transport.</p>
<p>Note: some <i>transport</i>_destination_concurrency_negative_feedback parameters will not show up in &quot;postconf&quot; command output before Postfix version 2.9. This limitation applies to many parameters whose name is a combination of a master.cf service name and a built-in suffix (in this case: &quot;_destination_concurrency_negative_feedback&quot;).</p>
<p>This feature is available in Postfix 2.5 and later.</p> <h2>transport_destination_concurrency_positive_feedback (default: $default_destination_concurrency_positive_feedback)</h2>
<p>A transport-specific override for the default_destination_concurrency_positive_feedback parameter value, where <i>transport</i> is the master.cf name of the message delivery transport.</p>
<p>Note: some <i>transport</i>_destination_concurrency_positive_feedback parameters will not show up in &quot;postconf&quot; command output before Postfix version 2.9. This limitation applies to many parameters whose name is a combination of a master.cf service name and a built-in suffix (in this case: &quot;_destination_concurrency_positive_feedback&quot;).</p>
<p>This feature is available in Postfix 2.5 and later.</p> <h2>transport_destination_rate_delay (default: $default_destination_rate_delay)</h2>
<p>A transport-specific override for the default_destination_rate_delay parameter value, where <i>transport</i> is the master.cf name of the message delivery transport.</p>
<p>Note: some <i>transport</i>_destination_rate_delay parameters will not show up in &quot;postconf&quot; command output before Postfix version 2.9. This limitation applies to many parameters whose name is a combination of a master.cf service name and a built-in suffix (in this case: &quot;_destination_rate_delay&quot;).</p>
<p>This feature is available in Postfix 2.5 and later.</p> <h2>transport_destination_recipient_limit (default: $default_destination_recipient_limit)</h2>
<p>A transport-specific override for the default_destination_recipient_limit parameter value, where <i>transport</i> is the master.cf name of the message delivery transport.</p>
<p>Note: some <i>transport</i>_destination_recipient_limit parameters will not show up in &quot;postconf&quot; command output before Postfix version 2.9. This limitation applies to many parameters whose name is a combination of a master.cf service name and a built-in suffix (in this case: &quot;_destination_recipient_limit&quot;).</p> <h2>transport_extra_recipient_limit (default: $default_extra_recipient_limit)</h2>
<p>A transport-specific override for the default_extra_recipient_limit parameter value, where <i>transport</i> is the master.cf name of the message delivery transport.</p>
<p>Note: <i>transport</i>_extra_recipient_limit parameters will not show up in &quot;postconf&quot; command output before Postfix version 2.9. This limitation applies to many parameters whose name is a combination of a master.cf service name and a built-in suffix (in this case: &quot;_extra_recipient_limit&quot;).</p> <h2>transport_initial_destination_concurrency (default: $initial_destination_concurrency)</h2>
<p>A transport-specific override for the initial_destination_concurrency parameter value, where <i>transport</i> is the master.cf name of the message delivery transport.</p>
<p>Note: some <i>transport</i>_initial_destination_concurrency parameters will not show up in &quot;postconf&quot; command output before Postfix version 2.9. This limitation applies to many parameters whose name is a combination of a master.cf service name and a built-in suffix (in this case: &quot;_initial_destination_concurrency&quot;).</p>
<p>This feature is available in Postfix 2.5 and later.</p> <h2>transport_maps (default: empty)</h2>
<p>Optional lookup tables with mappings from recipient address to (message delivery transport, next-hop destination). See <b><a href="/docs/linux/man/5-transport/">transport</a></b>(5) for syntax details.</p>
<p>This information may override the message delivery transport and/or next-hop destination that are specified with $local_transport, $virtual_transport, $relay_transport, $default_transport, $sender_dependent_relayhost_maps, $relayhost, $sender_dependent_default_transport_maps, or the recipient domain.</p>
<p>Specify zero or more &quot;type:table&quot; lookup tables, separated by whitespace or comma. Tables will be searched in the specified order until a match is found.</p>
<p>Pattern matching of domain names is controlled by the presence or absence of &quot;transport_maps&quot; in the parent_domain_matches_subdomains parameter value.</p>
<p>For safety reasons, as of Postfix 2.3 this feature does not allow $number substitutions in regular expression maps.</p>
<p>Examples:</p>

<pre>transport_maps = lmdb:/etc/postfix/transport</pre>
<p>Instead of lmdb:, some systems use cdb:, hash:, or dbm:.</p>
<p>Execute the command &quot;postmap /etc/postfix/transport&quot; after you change the transport file, to (re)build a default-type indexed file. Execute &quot;postmap <i>type</i>:/etc/postfix/transport&quot; to specify an explicit type.</p>
<p>The default indexed file type is configured with the default_database_type parameter. To list available explicit types, execute the command &quot;postconf -m&quot;.</p>
<p>Configuration changes will become visible after a minute or so. Use &quot;postfix reload&quot; to eliminate the delay.</p> <h2>transport_minimum_delivery_slots (default: $default_minimum_delivery_slots)</h2>
<p>A transport-specific override for the default_minimum_delivery_slots parameter value, where <i>transport</i> is the master.cf name of the message delivery transport.</p>
<p>Note: <i>transport</i>_minimum_delivery_slots parameters will not show up in &quot;postconf&quot; command output before Postfix version 2.9. This limitation applies to many parameters whose name is a combination of a master.cf service name and a built-in suffix (in this case: &quot;_minimum_delivery_slots&quot;).</p> <h2>transport_recipient_limit (default: $default_recipient_limit)</h2>
<p>A transport-specific override for the default_recipient_limit parameter value, where <i>transport</i> is the master.cf name of the message delivery transport.</p>
<p>Note: some <i>transport</i>_recipient_limit parameters will not show up in &quot;postconf&quot; command output before Postfix version 2.9. This limitation applies to many parameters whose name is a combination of a master.cf service name and a built-in suffix (in this case: &quot;_recipient_limit&quot;).</p> <h2>transport_recipient_refill_delay (default: $default_recipient_refill_delay)</h2>
<p>A transport-specific override for the default_recipient_refill_delay parameter value, where <i>transport</i> is the master.cf name of the message delivery transport.</p>
<p>Note: <i>transport</i>_recipient_refill_delay parameters will not show up in &quot;postconf&quot; command output before Postfix version 2.9. This limitation applies to many parameters whose name is a combination of a master.cf service name and a built-in suffix (in this case: &quot;_recipient_refill_delay&quot;).</p>
<p>This feature is available in Postfix 2.4 and later.</p> <h2>transport_recipient_refill_limit (default: $default_recipient_refill_limit)</h2>
<p>A transport-specific override for the default_recipient_refill_limit parameter value, where <i>transport</i> is the master.cf name of the message delivery transport.</p>
<p>Note: <i>transport</i>_recipient_refill_limit parameters will not show up in &quot;postconf&quot; command output before Postfix version 2.9. This limitation applies to many parameters whose name is a combination of a master.cf service name and a built-in suffix (in this case: &quot;_recipient_refill_limit&quot;).</p>
<p>This feature is available in Postfix 2.4 and later.</p> <h2>transport_retry_time (default: 60s)</h2>
<p>The time between attempts by the Postfix queue manager to contact a malfunctioning message delivery transport.</p>
<p>Specify a non-zero time value (an integral value plus an optional one-letter suffix that specifies the time unit). Time units: s (seconds), m (minutes), h (hours), d (days), w (weeks). The default time unit is s (seconds).</p> <h2>transport_time_limit (default: $command_time_limit)</h2>
<p>A transport-specific override for the command_time_limit parameter value, where <i>transport</i> is the master.cf name of the message delivery transport.</p>
<p>Specify a non-zero time value (an integral value plus an optional one-letter suffix that specifies the time unit). Time units: s (seconds), m (minutes), h (hours), d (days), w (weeks). The default time unit is s (seconds).</p>
<p>Note: <i>transport</i>_time_limit parameters will not show up in &quot;postconf&quot; command output before Postfix version 2.9. This limitation applies to many parameters whose name is a combination of a master.cf service name and a built-in suffix (in this case: &quot;_time_limit&quot;).</p> <h2>transport_transport_rate_delay (default: $default_transport_rate_delay)</h2>
<p>A transport-specific override for the default_transport_rate_delay parameter value, where the initial <i>transport</i> in the parameter name is the master.cf name of the message delivery transport.</p>
<p>Specify a non-negative time value (an integral value plus an optional one-letter suffix that specifies the time unit). Time units: s (seconds), m (minutes), h (hours), d (days), w (weeks). The default time unit is s (seconds).</p>
<p>Note: <i>transport</i>_transport_rate_delay parameters will not show up in &quot;postconf&quot; command output before Postfix version 2.9. This limitation applies to many parameters whose name is a combination of a master.cf service name and a built-in suffix (in this case: &quot;_transport_rate_delay&quot;).</p> <h2>trigger_timeout (default: 10s)</h2>
<p>The time limit for sending a trigger to a Postfix daemon (for example, the <b><a href="/docs/linux/man/8-pickup/">pickup</a></b>(8) or <b><a href="/docs/linux/man/8-qmgr/">qmgr</a></b>(8) daemon). This time limit prevents programs from getting stuck when the mail system is under heavy load.</p>
<p>Specify a non-zero time value (an integral value plus an optional one-letter suffix that specifies the time unit). Time units: s (seconds), m (minutes), h (hours), d (days), w (weeks). The default time unit is s (seconds).</p> <h2>undisclosed_recipients_header (default: see postconf -d output)</h2>
<p>Message header that the Postfix <b><a href="/docs/linux/man/8-cleanup/">cleanup</a></b>(8) server inserts when a message contains no To: or Cc: message header. With Postfix 2.8 and later, the default value is empty. With Postfix 2.4-2.7, specify an empty value to disable this feature.</p>
<p>Example:</p>

<pre># Default value before Postfix 2.8.
# Note: the &quot;:&quot; and &quot;;&quot; are both required.
undisclosed_recipients_header = To: undisclosed-recipients:;</pre> <h2>unknown_address_reject_code (default: 450)</h2>
<p>The numerical response code when the Postfix SMTP server rejects a sender or recipient address because its domain is unknown. This is one of the possible replies from the restrictions reject_unknown_sender_domain and reject_unknown_recipient_domain.</p>
<p>Do not change this unless you have a complete understanding of RFC 5321.</p> <h2>unknown_address_tempfail_action (default: $reject_tempfail_action)</h2>
<p>The Postfix SMTP server's action when reject_unknown_sender_domain or reject_unknown_recipient_domain fail due to a temporary error condition. Specify &quot;defer&quot; to defer the remote SMTP client request immediately. With the default &quot;defer_if_permit&quot; action, the Postfix SMTP server continues to look for opportunities to reject mail, and defers the client request only if it would otherwise be accepted.</p>
<p>This feature is available in Postfix 2.6 and later.</p> <h2>unknown_client_reject_code (default: 450)</h2>
<p>The numerical Postfix SMTP server response code when a client without valid address &lt;=&gt; name mapping is rejected by the reject_unknown_client_hostname restriction. The SMTP server always replies with 450 when the mapping failed due to a temporary error condition.</p>
<p>Do not change this unless you have a complete understanding of RFC 5321.</p> <h2>unknown_helo_hostname_tempfail_action (default: $reject_tempfail_action)</h2>
<p>The Postfix SMTP server's action when reject_unknown_helo_hostname fails due to a temporary error condition. Specify &quot;defer&quot; to defer the remote SMTP client request immediately. With the default &quot;defer_if_permit&quot; action, the Postfix SMTP server continues to look for opportunities to reject mail, and defers the client request only if it would otherwise be accepted.</p>
<p>This feature is available in Postfix 2.6 and later.</p> <h2>unknown_hostname_reject_code (default: 450)</h2>
<p>The numerical Postfix SMTP server response code when the hostname specified with the HELO or EHLO command is rejected by the reject_unknown_helo_hostname restriction.</p>
<p>Do not change this unless you have a complete understanding of RFC 5321.</p> <h2>unknown_local_recipient_reject_code (default: 550)</h2>
<p>The numerical Postfix SMTP server response code when a recipient address is local, and $local_recipient_maps specifies a list of lookup tables that does not match the recipient. A recipient address is local when its domain matches $mydestination, $proxy_interfaces or $inet_interfaces.</p>
<p>The default setting is 550 (reject mail) but it is safer to initially use 450 (try again later) so you have time to find out if your local_recipient_maps settings are OK.</p>
<p>Example:</p>

<pre>unknown_local_recipient_reject_code = 450</pre>
<p>This feature is available in Postfix 2.0 and later.</p> <h2>unknown_relay_recipient_reject_code (default: 550)</h2>
<p>The numerical Postfix SMTP server reply code when a recipient address matches $relay_domains, and relay_recipient_maps specifies a list of lookup tables that does not match the recipient address.</p>
<p>This feature is available in Postfix 2.0 and later.</p> <h2>unknown_virtual_alias_reject_code (default: 550)</h2>
<p>The Postfix SMTP server reply code when a recipient address matches $virtual_alias_domains, and $virtual_alias_maps specifies a list of lookup tables that does not match the recipient address.</p>
<p>This feature is available in Postfix 2.0 and later.</p> <h2>unknown_virtual_mailbox_reject_code (default: 550)</h2>
<p>The Postfix SMTP server reply code when a recipient address matches $virtual_mailbox_domains, and $virtual_mailbox_maps specifies a list of lookup tables that does not match the recipient address.</p>
<p>This feature is available in Postfix 2.0 and later.</p> <h2>unverified_recipient_defer_code (default: 450)</h2>
<p>The numerical Postfix SMTP server response when a recipient address probe fails due to a temporary error condition.</p>
<p>Unlike elsewhere in Postfix, you can specify 250 in order to accept the address anyway.</p>
<p>Do not change this unless you have a complete understanding of RFC 5321.</p>
<p>This feature is available in Postfix 2.6 and later.</p> <h2>unverified_recipient_reject_code (default: 450)</h2>
<p>The numerical Postfix SMTP server response when a recipient address is rejected by the reject_unverified_recipient restriction.</p>
<p>Unlike elsewhere in Postfix, you can specify 250 in order to accept the address anyway.</p>
<p>Do not change this unless you have a complete understanding of RFC 5321.</p>
<p>This feature is available in Postfix 2.1 and later.</p> <h2>unverified_recipient_reject_reason (default: empty)</h2>
<p>The Postfix SMTP server's reply when rejecting mail with reject_unverified_recipient. Do not include the numeric SMTP reply code or the enhanced status code. By default, the response includes actual address verification details.</p>
<p>Example:</p>

<pre>unverified_recipient_reject_reason = Recipient address lookup failed</pre>
<p>This feature is available in Postfix 2.6 and later.</p> <h2>unverified_recipient_tempfail_action (default: $reject_tempfail_action)</h2>
<p>The Postfix SMTP server's action when reject_unverified_recipient fails due to a temporary error condition. Specify &quot;defer&quot; to defer the remote SMTP client request immediately. With the default &quot;defer_if_permit&quot; action, the Postfix SMTP server continues to look for opportunities to reject mail, and defers the client request only if it would otherwise be accepted.</p>
<p>This feature is available in Postfix 2.6 and later.</p> <h2>unverified_sender_defer_code (default: 450)</h2>
<p>The numerical Postfix SMTP server response code when a sender address probe fails due to a temporary error condition.</p>
<p>Unlike elsewhere in Postfix, you can specify 250 in order to accept the address anyway.</p>
<p>Do not change this unless you have a complete understanding of RFC 5321.</p>
<p>This feature is available in Postfix 2.6 and later.</p> <h2>unverified_sender_reject_code (default: 450)</h2>
<p>The numerical Postfix SMTP server response code when a recipient address is rejected by the reject_unverified_sender restriction.</p>
<p>Unlike elsewhere in Postfix, you can specify 250 in order to accept the address anyway.</p>
<p>Do not change this unless you have a complete understanding of RFC 5321.</p>
<p>This feature is available in Postfix 2.1 and later.</p> <h2>unverified_sender_reject_reason (default: empty)</h2>
<p>The Postfix SMTP server's reply when rejecting mail with reject_unverified_sender. Do not include the numeric SMTP reply code or the enhanced status code. By default, the response includes actual address verification details.</p>
<p>Example:</p>

<pre>unverified_sender_reject_reason = Sender address lookup failed</pre>
<p>This feature is available in Postfix 2.6 and later.</p> <h2>unverified_sender_tempfail_action (default: $reject_tempfail_action)</h2>
<p>The Postfix SMTP server's action when reject_unverified_sender fails due to a temporary error condition. Specify &quot;defer&quot; to defer the remote SMTP client request immediately. With the default &quot;defer_if_permit&quot; action, the Postfix SMTP server continues to look for opportunities to reject mail, and defers the client request only if it would otherwise be accepted.</p>
<p>This feature is available in Postfix 2.6 and later.</p> <h2>use_srv_lookup (default: empty)</h2>
<p>Enables discovery for the specified service(s) using DNS SRV records. For example, with &quot;use_srv_lookup = submission&quot; and &quot;relayhost = example.com:submission&quot;, the Postfix SMTP client will look up DNS SRV records for _submission._tcp.example.com, and will relay email through the hosts and ports that are specified with those records. See RFC 2782 for details of the host selection process.</p>
<p>Specify zero or more service names separated by comma and/or whitespace. Any name in the <b><a href="/docs/linux/man/5-services/">services</a></b>(5) database may be specified, though in practice only submission or submissions (formerly called smtp) make sense.</p>
<p>When SRV record lookup is enabled with use_srv_lookup, you can enclose a domain name in &quot;[]&quot; to force IP address lookup instead of SRV record lookup.</p>
<p>Example 1: MUA-to-MTA submission using SRV record lookup for the &quot;submission&quot; service for domain &quot;example.com&quot;. This uses the default SMTP delivery agent with STARTTLS, and looks up SRV records for &quot;_submission._tcp.example.com&quot;.</p>

<pre>/etc/postfix/main.cf:
    use_srv_lookup = submission
    relayhost = example.com:submission
    smtp_tls_security_level = may
    ...see SASL_README for sasl configuration...</pre>
<p>Example 2: MUA-to-MTA submission using SRV record lookup for the &quot;submissions&quot; service for domain &quot;example.org&quot;. This uses a dedicated SMTP delivery agent (smtp-wraptls) with tls_wrappermode turned on, and looks up SRV records for &quot;_submissions._tcp.example.org&quot;.</p>
<p>Note: specify the older name &quot;smtps&quot; instead of &quot;submissions&quot; when a provider has DNS SRV records like &quot;_smtps._tcp.example.org&quot; instead of &quot;_submissions._tcp.example.org&quot;.</p>

<pre>/etc/postfix/main.cf:
    use_srv_lookup = submissions
    default_transport = smtp-wraptls:example.org:submissions
    ...see SASL_README for sasl configuration...</pre>

<pre>/etc/postfix/master.cf:
    smtp-wraptls   unix   ...   ...   ...   ...   ...   smtp
        -o { smtp_tls_wrappermode = yes }
        -o { smtp_tls_security_level = encrypt }</pre>
<p>Example 3: Sender-dependent selection for a combination of MUA-to-MTA submission services. This combines examples 1 and 2 with examples of how to disable SRV and look up IP address records for &quot;smtp-relay.example.net&quot; and &quot;smtp-relay.other.example&quot;. Again, specify the older name &quot;smtps&quot; instead of &quot;submissions&quot; when a provider has DNS SRV records like &quot;_smtps._tcp.example.org&quot; instead of &quot;_submissions._tcp.example.org&quot;.</p>

<pre>/etc/postfix/main.cf:
    use_srv_lookup = submission, submissions
    sender_dependent_default_transport_maps = inline:{
        # Destinations that support SRV record lookup.
        { user1@example.com = smtp:example.com:submission }
        { user2@example.org = smtp-wraptls:example.org:submissions }
        # Use [destination] to force IP address lookups.
        { user3@example.net = smtp:[smtp-relay.example.net]:submission }
        { user4@other.example =
              smtp-wraptls:[smtp-relay.other.example]:submissions } }
    ...see SASL_README for sasl configuration...</pre>
<p>Example 4: MTA-to-MTA traffic, using SRV record lookup for the SMTP service. This is useful for Postfix tests, and may be useful in environments where ports are dynamically assigned to servers.</p>

<pre>/etc/postfix/main.cf:
    use_srv_lookup = smtp
    # Fall back to MX record lookup when SRV records are unavailable.
    #allow_srv_lookup_fallback = yes
    #ignore_srv_lookup_error = yes</pre>
<p>This feature is available in Postfix 3.8 and later.</p> <h2>verp_delimiter_filter (default: -=+)</h2>
<p>The characters Postfix accepts as VERP delimiter characters on the Postfix <b><a href="/docs/linux/man/1-sendmail/">sendmail</a></b>(1) command line and in SMTP commands.</p>
<p>This feature is available in Postfix 1.1 and later.</p> <h2>virtual_alias_address_length_limit (default: 1000)</h2>
<p>The maximal length of an email address after virtual alias expansion. This stops virtual aliasing loops that increase the address length exponentially.</p>
<p>This feature is available in Postfix 3.0 and later.</p> <h2>virtual_alias_domains (default: $virtual_alias_maps)</h2>
<p>Postfix is the final destination for the specified list of virtual alias domains, that is, domains for which all addresses are aliased to addresses in other local or remote domains. The SMTP server validates recipient addresses with $virtual_alias_maps and rejects non-existent recipients. See also the virtual alias domain class in the ADDRESS_CLASS_README file</p>
<p>This feature is available in Postfix 2.0 and later. The default value is backwards compatible with Postfix version 1.1.</p>
<p>The default value is $virtual_alias_maps so that you can keep all information about virtual alias domains in one place. If you have many users, it is better to separate information that changes more frequently (virtual address -&gt; local or remote address mapping) from information that changes less frequently (the list of virtual domain names).</p>
<p>Specify a list of host or domain names, &quot;/file/name&quot; or &quot;type:table&quot; patterns, separated by commas and/or whitespace. A &quot;/file/name&quot; pattern is replaced by its contents; a &quot;type:table&quot; lookup table is matched when a table entry matches a host or domain name (the lookup result is ignored). Continue long lines by starting the next line with whitespace. Specify &quot;!pattern&quot; to exclude a host or domain name from the list. The form &quot;!/file/name&quot; is supported only in Postfix version 2.4 and later.</p>
<p>See also the VIRTUAL_README and ADDRESS_CLASS_README documents for further information.</p>
<p>Example:</p>

<pre>virtual_alias_domains = virtual1.tld virtual2.tld</pre> <h2>virtual_alias_expansion_limit (default: 1000)</h2>
<p>The maximal number of addresses that virtual alias expansion produces from each original recipient.</p>
<p>This feature is available in Postfix 2.1 and later.</p> <h2>virtual_alias_maps (default: $virtual_maps)</h2>
<p>Optional lookup tables that are often searched with a full email address (including domain) and that apply to all recipients: <b><a href="/docs/linux/man/8-local/">local</a></b>(8), virtual, and remote; this is unlike alias_maps that are only searched with an email address localpart (no domain) and that apply only to <b><a href="/docs/linux/man/8-local/">local</a></b>(8) recipients. The virtual_alias_maps table format and lookups are documented in <b><a href="/docs/linux/man/5-virtual/">virtual</a></b>(5). For an overview of Postfix address manipulations see the ADDRESS_REWRITING_README document.</p>
<p>This feature is available in Postfix 2.0 and later. The default value is backwards compatible with Postfix version 1.1.</p>
<p>Specify zero or more &quot;type:name&quot; lookup tables, separated by whitespace or comma. Tables will be searched in the specified order until a match is found. Note: these lookups are recursive.</p>
<p>Examples:</p>

<pre>virtual_alias_maps = lmdb:/etc/postfix/virtual</pre>
<p>Instead of lmdb:, some systems use cdb:, hash:, or dbm:.</p>
<p>Execute the command &quot;postmap /etc/postfix/virtual&quot; after you change the virtual file, to (re)build a default-type indexed file. Execute &quot;postmap <i>type</i>:/etc/postfix/virtual&quot; to specify an explicit type.</p>
<p>The default indexed file type is configured with the default_database_type parameter. To list available explicit types, execute the command &quot;postconf -m&quot;.</p>
<p>Configuration changes will become visible after a minute or so. Use &quot;postfix reload&quot; to eliminate the delay.</p> <h2>virtual_alias_recursion_limit (default: 1000)</h2>
<p>The maximal nesting depth of virtual alias expansion. Currently the recursion limit is applied only to the left branch of the expansion graph, so the depth of the tree can in the worst case reach the sum of the expansion and recursion limits. This may change in the future.</p>
<p>This feature is available in Postfix 2.1 and later.</p> <h2>virtual_delivery_status_filter (default: $default_delivery_status_filter)</h2>
<p>Optional filter for the <b><a href="/docs/linux/man/8-virtual/">virtual</a></b>(8) delivery agent to change the delivery status code or explanatory text of successful or unsuccessful deliveries. See default_delivery_status_filter for details.</p>
<p>This feature is available in Postfix 3.0 and later.</p> <h2>virtual_destination_concurrency_limit (default: $default_destination_concurrency_limit)</h2>
<p>The maximal number of parallel deliveries to the same destination via the virtual message delivery transport. This limit is enforced by the queue manager. The message delivery transport name is the first field in the entry in the master.cf file.</p> <h2>virtual_destination_recipient_limit (default: $default_destination_recipient_limit)</h2>
<p>The maximal number of recipients per message for the virtual message delivery transport. This limit is enforced by the queue manager. The message delivery transport name is the first field in the entry in the master.cf file.</p>
<p>Setting this parameter to a value of 1 changes the meaning of virtual_destination_concurrency_limit from concurrency per domain into concurrency per recipient.</p> <h2>virtual_gid_maps (default: empty)</h2>
<p>Lookup tables with the per-recipient group ID for <b><a href="/docs/linux/man/8-virtual/">virtual</a></b>(8) mailbox delivery.</p>
<p>This parameter is specific to the <b><a href="/docs/linux/man/8-virtual/">virtual</a></b>(8) delivery agent. It does not apply when mail is delivered with a different mail delivery program.</p>
<p>Specify zero or more &quot;type:name&quot; lookup tables, separated by whitespace or comma. Tables will be searched in the specified order until a match is found.</p>
<p>In a lookup table, specify a left-hand side of &quot;@domain.tld&quot; to match any user in the specified domain that does not have a specific &quot;user@domain.tld&quot; entry.</p>
<p>When a recipient address has an optional address extension (user+foo@domain.tld), the <b><a href="/docs/linux/man/8-virtual/">virtual</a></b>(8) delivery agent looks up the full address first, and when the lookup fails, it looks up the unextended address (user@domain.tld).</p>
<p>Note 1: for security reasons, the <b><a href="/docs/linux/man/8-virtual/">virtual</a></b>(8) delivery agent disallows regular expression substitution of $1 etc. in regular expression lookup tables, because that would open a security hole.</p>
<p>Note 2: for security reasons, the <b><a href="/docs/linux/man/8-virtual/">virtual</a></b>(8) delivery agent will silently ignore requests to use the <b><a href="/docs/linux/man/8-proxymap/">proxymap</a></b>(8) server. Instead it will open the table directly. Before Postfix version 2.2, the <b><a href="/docs/linux/man/8-virtual/">virtual</a></b>(8) delivery agent will terminate with a fatal error.</p> <h2>virtual_mailbox_base (default: empty)</h2>
<p>A prefix that the <b><a href="/docs/linux/man/8-virtual/">virtual</a></b>(8) delivery agent prepends to all pathname results from $virtual_mailbox_maps table lookups. This is a safety measure to ensure that an out of control map doesn't litter the file system with mailboxes. While virtual_mailbox_base could be set to &quot;/&quot;, this setting isn't recommended.</p>
<p>This parameter is specific to the <b><a href="/docs/linux/man/8-virtual/">virtual</a></b>(8) delivery agent. It does not apply when mail is delivered with a different mail delivery program.</p>
<p>Example:</p>

<pre>virtual_mailbox_base = /var/mail</pre> <h2>virtual_mailbox_domains (default: $virtual_mailbox_maps)</h2>
<p>Postfix is the final destination for the specified list of domains; mail is delivered via the $virtual_transport mail delivery transport. By default this is the Postfix <b><a href="/docs/linux/man/8-virtual/">virtual</a></b>(8) delivery agent. The SMTP server validates recipient addresses with $virtual_mailbox_maps and rejects mail for non-existent recipients. See also the virtual mailbox domain class in the ADDRESS_CLASS_README file.</p>
<p>This parameter expects the same syntax as the mydestination configuration parameter.</p>
<p>This feature is available in Postfix 2.0 and later. The default value is backwards compatible with Postfix version 1.1.</p> <h2>virtual_mailbox_limit (default: 51200000)</h2>
<p>The maximal size in bytes of an individual <b><a href="/docs/linux/man/8-virtual/">virtual</a></b>(8) mailbox or maildir file, or zero (no limit).</p>
<p>This parameter is specific to the <b><a href="/docs/linux/man/8-virtual/">virtual</a></b>(8) delivery agent. It does not apply when mail is delivered with a different mail delivery program.</p> <h2>virtual_mailbox_lock (default: see postconf -d output)</h2>
<p>How to lock a UNIX-style <b><a href="/docs/linux/man/8-virtual/">virtual</a></b>(8) mailbox before attempting delivery. For a list of available file locking methods, use the &quot;<b>postconf -l</b>&quot; command.</p>
<p>This parameter is specific to the <b><a href="/docs/linux/man/8-virtual/">virtual</a></b>(8) delivery agent. It does not apply when mail is delivered with a different mail delivery program.</p>
<p>This setting is ignored with <b>maildir</b> style delivery, because such deliveries are safe without application-level locks.</p>
<p>Note 1: the <b>dotlock</b> method requires that the recipient UID or GID has write access to the parent directory of the recipient's mailbox file.</p>
<p>Note 2: the default setting of this parameter is system dependent.</p> <h2>virtual_mailbox_maps (default: empty)</h2>
<p>Optional lookup tables with all valid addresses in the domains that match $virtual_mailbox_domains.</p>
<p>Specify zero or more &quot;type:name&quot; lookup tables, separated by whitespace or comma. Tables will be searched in the specified order until a match is found.</p>
<p>In a lookup table, specify a left-hand side of &quot;@domain.tld&quot; to match any user in the specified domain that does not have a specific &quot;user@domain.tld&quot; entry.</p>
<p>With the default &quot;virtual_mailbox_domains = $virtual_mailbox_maps&quot;, lookup tables also need entries with a left-hand side of &quot;domain.tld&quot; to satisfy virtual_mailbox_domain lookups (the right-hand side is required but will not be used).</p>
<p>The remainder of this text is specific to the <b><a href="/docs/linux/man/8-virtual/">virtual</a></b>(8) delivery agent. It does not apply when mail is delivered with a different mail delivery program.</p>
<p>The <b><a href="/docs/linux/man/8-virtual/">virtual</a></b>(8) delivery agent uses this table to look up the per-recipient mailbox or maildir pathname. If the lookup result ends in a slash (&quot;/&quot;), maildir-style delivery is carried out, otherwise the path is assumed to specify a UNIX-style mailbox file. Note that $virtual_mailbox_base is unconditionally prepended to this path.</p>
<p>When a recipient address has an optional address extension (user+foo@domain.tld), the <b><a href="/docs/linux/man/8-virtual/">virtual</a></b>(8) delivery agent looks up the full address first, and when the lookup fails, it looks up the unextended address (user@domain.tld).</p>
<p>Note 1: for security reasons, the <b><a href="/docs/linux/man/8-virtual/">virtual</a></b>(8) delivery agent disallows regular expression substitution of $1 etc. in regular expression lookup tables, because that would open a security hole.</p>
<p>Note 2: for security reasons, the <b><a href="/docs/linux/man/8-virtual/">virtual</a></b>(8) delivery agent will silently ignore requests to use the <b><a href="/docs/linux/man/8-proxymap/">proxymap</a></b>(8) server. Instead it will open the table directly. Before Postfix version 2.2, the <b><a href="/docs/linux/man/8-virtual/">virtual</a></b>(8) delivery agent will terminate with a fatal error.</p> <h2>virtual_maps (default: empty)</h2>
<p>Optional lookup tables with a) names of domains for which all addresses are aliased to addresses in other local or remote domains, and b) addresses that are aliased to addresses in other local or remote domains. Available before Postfix version 2.0. With Postfix version 2.0 and later, this is replaced by separate controls: virtual_alias_domains and virtual_alias_maps.</p> <h2>virtual_minimum_uid (default: 100)</h2>
<p>The minimum user ID value that the <b><a href="/docs/linux/man/8-virtual/">virtual</a></b>(8) delivery agent accepts as a result from $virtual_uid_maps table lookup. Returned values less than this will be rejected, and the message will be deferred.</p>
<p>This parameter is specific to the <b><a href="/docs/linux/man/8-virtual/">virtual</a></b>(8) delivery agent. It does not apply when mail is delivered with a different mail delivery program.</p> <h2>virtual_transport (default: virtual)</h2>
<p>The default mail delivery transport and next-hop destination for final delivery to domains listed with $virtual_mailbox_domains. This information can be overruled with the <b><a href="/docs/linux/man/5-transport/">transport</a></b>(5) table.</p>
<p>Specify a string of the form <i>transport:nexthop</i>, where <i>transport</i> is the name of a mail delivery transport defined in master.cf. The <i>:nexthop</i> destination is optional; its syntax is documented in the manual page of the corresponding delivery agent.</p>
<p>This feature is available in Postfix 2.0 and later.</p> <h2>virtual_uid_maps (default: empty)</h2>
<p>Lookup tables with the per-recipient user ID that the <b><a href="/docs/linux/man/8-virtual/">virtual</a></b>(8) delivery agent uses while writing to the recipient's mailbox.</p>
<p>This parameter is specific to the <b><a href="/docs/linux/man/8-virtual/">virtual</a></b>(8) delivery agent. It does not apply when mail is delivered with a different mail delivery program.</p>
<p>Specify zero or more &quot;type:name&quot; lookup tables, separated by whitespace or comma. Tables will be searched in the specified order until a match is found.</p>
<p>In a lookup table, specify a left-hand side of &quot;@domain.tld&quot; to match any user in the specified domain that does not have a specific &quot;user@domain.tld&quot; entry.</p>
<p>When a recipient address has an optional address extension (user+foo@domain.tld), the <b><a href="/docs/linux/man/8-virtual/">virtual</a></b>(8) delivery agent looks up the full address first, and when the lookup fails, it looks up the unextended address (user@domain.tld).</p>
<p>Note 1: for security reasons, the <b><a href="/docs/linux/man/8-virtual/">virtual</a></b>(8) delivery agent disallows regular expression substitution of $1 etc. in regular expression lookup tables, because that would open a security hole.</p>
<p>Note 2: for security reasons, the <b><a href="/docs/linux/man/8-virtual/">virtual</a></b>(8) delivery agent will silently ignore requests to use the <b><a href="/docs/linux/man/8-proxymap/">proxymap</a></b>(8) server. Instead it will open the table directly. Before Postfix version 2.2, the <b><a href="/docs/linux/man/8-virtual/">virtual</a></b>(8) delivery agent will terminate with a fatal error.</p> <h2>SEE ALSO</h2>
<pre>postconf(1), Postfix configuration parameter maintenance
master(5), Postfix daemon configuration maintenance</pre> <h2>LICENSE</h2><p>The Secure Mailer license must be distributed with this software.</p> <h2>AUTHOR(S)</h2>
<pre>Wietse Venema
IBM T.J. Watson Research
P.O. Box 704
Yorktown Heights, NY 10598, USA

Wietse Venema
Google, Inc.
111 8th Avenue
New York, NY 10011, USA

Viktor Dukhovni</pre>
