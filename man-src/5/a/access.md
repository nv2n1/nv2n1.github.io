---
title: "access(5)"
name: "access"
section: "5"
letter: "a"
url: "/docs/linux/man/5-access/"
description: "access – Postfix SMTP server access table"
---

<p>access – Postfix SMTP server access table</p> <h2>SYNOPSIS</h2>
<pre><code>postmap /etc/postfix/access
postmap -q "string" /etc/postfix/access
postmap -q - /etc/postfix/access &lt;inputfile</code></pre><h2>DESCRIPTION</h2><p>This document describes access control on remote SMTP client information: host names, network addresses, and envelope sender or recipient addresses; it is implemented by the Postfix SMTP server. See <b><a href="/docs/linux/man/5-header_checks/">header_checks</a></b>(5) or <b><a href="/docs/linux/man/5-body_checks/">body_checks</a></b>(5) for access control on the content of email messages.</p>
<p>Normally, the <b><a href="/docs/linux/man/5-access/">access</a></b>(5) table is specified as a text file that serves as input to the <b><a href="/docs/linux/man/1-postmap/">postmap</a></b>(1) command to create an indexed file for fast lookup.</p>
<p>Execute the command &quot;<b>postmap /etc/postfix/access</b>&quot; to rebuild a default-type indexed file after changing the text file, or execute &quot;<b>postmap </b><i>type</i><b>:/etc/postfix/access</b>&quot; to specify an explicit type.</p>
<p>The default indexed file type is configured with the default_database_type parameter. Depending on the platform this may be one of lmdb:, cdb:, hash:, or dbm: (without the trailing ':').</p>
<p>When the table is provided via other means such as NIS, LDAP or SQL, the same lookups are done as for ordinary indexed files. Managing such databases is outside the scope of Postfix.</p>
<p>Alternatively, the table can be provided as a regular-expression map where patterns are given as regular expressions, or lookups can be directed to a TCP-based server. In those cases, the lookups are done in a slightly different way as described below under &quot;REGULAR EXPRESSION TABLES&quot; or &quot;TCP-BASED TABLES&quot;.</p> <h2>CASE FOLDING</h2>
<pre></pre>
<p>The search string is folded to lowercase before database lookup. As of Postfix 2.3, the search string is not case folded with database types such as regexp: or pcre: whose lookup fields can match both upper and lower case.</p> <h2>TABLE FORMAT</h2>
<pre></pre>
<p>The input format for the <b><a href="/docs/linux/man/1-postmap/">postmap</a></b>(1) command is as follows:</p>
<dl> 
<dt><i>pattern action</i></dt> 
<dd>When <i>pattern</i> matches a mail address, domain or host address, perform the corresponding <i>action</i>.</dd> 
<dt>blank lines and comments</dt> 
<dd>Empty lines and whitespace-only lines are ignored, as are lines whose first non-whitespace character is a `#'.</dd> 
<dt>multi-line text</dt> 
<dd>A logical line starts with non-whitespace text. A line that starts with whitespace continues a logical line.</dd>
</dl> <h2>EMAIL ADDRESS PATTERNS IN INDEXED TABLES</h2>
<pre></pre>
<p>With lookups from indexed files such as DB or DBM, or from networked tables such as NIS, LDAP or SQL, patterns are tried in the order as listed below:</p>
<dl> 
<dt><i>user</i>@<i>domain</i></dt> 
<dd>Matches the specified mail address.</dd> 
<dt><i>domain.tld</i></dt> 
<dd>Matches <i>domain.tld</i> as the domain part of an email address. <p>The pattern <i>domain.tld</i> also matches subdomains, but only when the string <b>smtpd_access_maps</b> is listed in the Postfix <b>parent_domain_matches_subdomains</b> configuration setting.</p> </dd> 
<dt><i>.domain.tld</i></dt> 
<dd>Matches subdomains of <i>domain.tld</i>, but only when the string <b>smtpd_access_maps</b> is not listed in the Postfix <b>parent_domain_matches_subdomains</b> configuration setting.</dd> 
<dt><i>user</i>@</dt> 
<dd>Matches all mail addresses with the specified user part.</dd>
</dl>
<p>Note: lookup of the null sender address is not possible with some types of lookup table. By default, Postfix uses <b>&lt;&gt;</b> as the lookup key for such addresses. The value is specified with the <b>smtpd_null_access_lookup_key</b> parameter in the Postfix <b>main.cf</b> file.</p> <h2>EMAIL ADDRESS EXTENSION</h2>
<pre></pre>
<p>When a mail address localpart contains the optional recipient delimiter (e.g., <i>user+foo</i>@<i>domain</i>), the lookup order becomes: <i>user+foo</i>@<i>domain</i>, <i>user</i>@<i>domain</i>, <i>domain</i>, <i>user+foo</i>@, and <i>user</i>@.</p> <h2>HOST NAME/ADDRESS PATTERNS IN INDEXED TABLES</h2>
<pre></pre>
<p>With lookups from indexed files such as DB or DBM, or from networked tables such as NIS, LDAP or SQL, the following lookup patterns are examined in the order as listed:</p>
<dl> 
<dt><i>domain.tld</i></dt> 
<dd>Matches <i>domain.tld</i>. <p>The pattern <i>domain.tld</i> also matches subdomains, but only when the string <b>smtpd_access_maps</b> is listed in the Postfix <b>parent_domain_matches_subdomains</b> configuration setting.</p> </dd> 
<dt><i>.domain.tld</i></dt> 
<dd>Matches subdomains of <i>domain.tld</i>, but only when the string <b>smtpd_access_maps</b> is not listed in the Postfix <b>parent_domain_matches_subdomains</b> configuration setting.</dd> 
<dt><i>net.work.addr.ess</i></dt> 
 
<dt><i>net.work.addr</i></dt> 
 
<dt><i>net.work</i></dt> 
 
<dt><i>net</i></dt> 
<dd>Matches a remote IPv4 host address or network address range. Specify one to four decimal octets separated by &quot;.&quot;. Do not specify &quot;[]&quot; , &quot;/&quot;, leading zeros, or hexadecimal forms. <p>Network ranges are matched by repeatedly truncating the last &quot;.octet&quot; from a remote IPv4 host address string, until a match is found in the access table, or until further truncation is not possible.</p> <p>NOTE: use the <b>cidr</b> lookup table type to specify network/netmask patterns. See <b><a href="/docs/linux/man/5-cidr_table/">cidr_table</a></b>(5) for details.</p> </dd> 
<dt><i>net:work:addr:ess</i></dt> 
 
<dt><i>net:work:addr</i></dt> 
 
<dt><i>net:work</i></dt> 
 
<dt><i>net</i></dt> 
<dd>Matches a remote IPv6 host address or network address range. Specify three to eight hexadecimal octet pairs separated by &quot;:&quot;, using the compressed form &quot;::&quot; for a sequence of zero-valued octet pairs. Do not specify &quot;[]&quot;, &quot;/&quot;, leading zeros, or non-compressed forms. <p>A network range is matched by repeatedly truncating the last &quot;:octetpair&quot; from the compressed-form remote IPv6 host address string, until a match is found in the access table, or until further truncation is not possible.</p> <p>NOTE: use the <b>cidr</b> lookup table type to specify network/netmask patterns. See <b><a href="/docs/linux/man/5-cidr_table/">cidr_table</a></b>(5) for details.</p> <p>IPv6 support is available in Postfix 2.2 and later.</p> </dd>
</dl> <h2>ACCEPT ACTIONS</h2>
<pre></pre>
<dl> 
<dt><b>OK</b></dt> 
<dd>Accept the address etc. that matches the pattern.</dd> 
<dt><i>all-numerical</i></dt> 
<dd>An all-numerical result is treated as OK. This format is generated by address-based relay authorization schemes such as pop-before-smtp.</dd>
</dl>
<p>For other accept actions, see &quot;OTHER ACTIONS&quot; below.</p> <h2>REJECT ACTIONS</h2>
<pre></pre>
<p>Postfix version 2.3 and later support enhanced status codes as defined in RFC 3463. When no code is specified at the beginning of the <i>text</i> below, Postfix inserts a default enhanced status code of &quot;5.7.1&quot; in the case of reject actions, and &quot;4.7.1&quot; in the case of defer actions. See &quot;ENHANCED STATUS CODES&quot; below.</p>
<dl> 
<dt><b>4</b><i>NN text</i></dt> 
 
<dt><b>5</b><i>NN text</i></dt> 
<dd>Reject the address etc. that matches the pattern, and respond with the numerical three-digit code and text. <b>4</b><i>NN</i> means &quot;try again later&quot;, while <b>5</b><i>NN</i> means &quot;do not try again&quot;. <p>The following responses have special meaning for the Postfix SMTP server:</p> </dd>
</dl> <dl> 
<dt><b>421 </b><i>text</i> (Postfix 2.3 and later)</dt> 
 
<dt><b>521 </b><i>text</i> (Postfix 2.6 and later)</dt> 
<dd>After responding with the numerical three-digit code and text, disconnect immediately from the SMTP client. This frees up SMTP server resources so that they can be made available to another SMTP client.</dd> 
 
<dd>Note: The &quot;521&quot; response should be used only with botnets and other malware where interoperability is of no concern. The &quot;send 521 and disconnect&quot; behavior is NOT defined in the SMTP standard.</dd>
</dl> <dl> 
<dt><b>REJECT </b><i>optional text...</i></dt> 
<dd>Reject the address etc. that matches the pattern. Reply with &quot;<b>$access_map_reject_code </b><i>optional text...</i>&quot; when the optional text is specified, otherwise reply with a generic error response message.</dd> 
<dt><b>DEFER </b><i>optional text...</i></dt> 
<dd>Reject the address etc. that matches the pattern. Reply with &quot;<b>$access_map_defer_code </b><i>optional text...</i>&quot; when the optional text is specified, otherwise reply with a generic error response message. <p>This feature is available in Postfix 2.6 and later.</p> </dd> 
<dt><b>DEFER_IF_REJECT </b><i>optional text...</i></dt> 
<dd>Defer the request if some later restriction would result in a REJECT action. Reply with &quot;<b>$access_map_defer_code 4.7.1</b> <b></b><i>optional text...</i>&quot; when the optional text is specified, otherwise reply with a generic error response message. <p>Prior to Postfix 2.6, the SMTP reply code is 450.</p> <p>This feature is available in Postfix 2.1 and later.</p> </dd> 
<dt><b>DEFER_IF_PERMIT </b><i>optional text...</i></dt> 
<dd>Defer the request if some later restriction would result in an explicit or implicit PERMIT action. Reply with &quot;<b>$access_map_defer_code 4.7.1 </b><i> optional</i> <i>text...</i>&quot; when the optional text is specified, otherwise reply with a generic error response message. <p>Prior to Postfix 2.6, the SMTP reply code is 450.</p> <p>This feature is available in Postfix 2.1 and later.</p> </dd>
</dl>
<p>For other reject actions, see &quot;OTHER ACTIONS&quot; below.</p> <h2>OTHER ACTIONS</h2>
<pre></pre>
<dl> 
<dt><i>restriction...</i></dt> 
<dd>Apply the named UCE restriction(s) (<b>permit</b>, <b>reject</b>, <b>reject_unauth_destination</b>, and so on).</dd> 
<dt><b>BCC </b><i>user@domain</i></dt> 
<dd>Send one copy of the message to the specified recipient. <p>If multiple BCC actions are specified within the same SMTP MAIL transaction, with Postfix 3.0 only the last action will be used.</p> <p>This feature is available in Postfix 3.0 and later.</p> </dd> 
<dt><b>DISCARD </b><i>optional text...</i></dt> 
<dd>Claim successful delivery and silently discard the message. Log the optional text if specified, otherwise log a generic message. <p>Note: this action currently affects all recipients of the message. To discard only one recipient without discarding the entire message, use the <a href="/docs/linux/man/5-transport/">transport</a>(5) table to direct mail to the <a href="/docs/linux/man/8-discard/">discard</a>(8) service.</p> <p>This feature is available in Postfix 2.0 and later.</p> </dd> 
<dt><b>DUNNO</b></dt> 
<dd>Pretend that the lookup key was not found. This prevents Postfix from trying substrings of the lookup key (such as a subdomain name, or a network address subnetwork). <p>This feature is available in Postfix 2.0 and later.</p> </dd> 
<dt><b>FILTER </b><i>transport:destination</i></dt> 
<dd>After the message is queued, send the entire message through the specified external content filter. The <i>transport</i> name specifies the first field of a mail delivery agent definition in master.cf; the syntax of the next-hop <i>destination</i> is described in the manual page of the corresponding delivery agent. More information about external content filters is in the Postfix FILTER_README file. <p>Note 1: do not use $<i>number</i> regular expression substitutions for <i>transport</i> or <i>destination</i> unless you know that the information has a trusted origin.</p> <p>Note 2: this action overrides the main.cf <b>content_filter</b> setting, and affects all recipients of the message. In the case that multiple <b>FILTER</b> actions fire, only the last one is executed.</p> <p>Note 3: the purpose of the FILTER command is to override message routing. To override the recipient's <i>transport</i> but not the next-hop <i>destination</i>, specify an empty filter <i>destination</i> (Postfix 2.7 and later), or specify a <i>transport:destination</i> that delivers through a different Postfix instance (Postfix 2.6 and earlier). Other options are using the recipient-dependent <b>transport_maps</b> or the sender-dependent <b>sender_dependent_default_transport_maps</b> features.</p> <p>This feature is available in Postfix 2.0 and later.</p> </dd> 
<dt><b>HOLD </b><i>optional text...</i></dt> 
<dd>Place the message on the <b>hold</b> queue, where it will sit until someone either deletes it or releases it for delivery. Log the optional text if specified, otherwise log a generic message. <p>Mail that is placed on hold can be examined with the <b><a href="/docs/linux/man/1-postcat/">postcat</a></b>(1) command, and can be destroyed or released with the <b><a href="/docs/linux/man/1-postsuper/">postsuper</a></b>(1) command.</p> <p>Note: use &quot;<b>postsuper -r</b>&quot; to release mail that was kept on hold for a significant fraction of <b>$maximal_queue_lifetime</b> or <b>$bounce_queue_lifetime</b>, or longer. Use &quot;<b>postsuper -H</b>&quot; only for mail that will not expire within a few delivery attempts.</p> <p>Note: this action currently affects all recipients of the message.</p> <p>This feature is available in Postfix 2.0 and later.</p> </dd> 
<dt><b>PREPEND </b><i>headername: headervalue</i></dt> 
<dd>Prepend the specified message header to the message. When more than one PREPEND action executes, the first prepended header appears before the second etc. prepended header. <p>Note: this action must execute before the message content is received; it cannot execute in the context of <b>smtpd_end_of_data_restrictions</b>.</p> <p>This feature is available in Postfix 2.1 and later.</p> </dd> 
<dt><b>REDIRECT </b><i>user@domain</i></dt> 
<dd>After the message is queued, send the message to the specified address instead of the intended recipient(s). When multiple <b>REDIRECT</b> actions fire, only the last one takes effect. <p>Note 1: this action overrides the FILTER action, and currently overrides all recipients of the message.</p> <p>Note 2: a REDIRECT address is subject to canonicalization (add missing domain) but NOT subject to canonical, masquerade, bcc, or virtual alias mapping.</p> <p>This feature is available in Postfix 2.1 and later.</p> </dd> 
<dt><b>INFO </b><i>optional text...</i></dt> 
<dd>Log an informational record with the optional text, together with client information and if available, with helo, sender, recipient and protocol information. <p>This feature is available in Postfix 3.0 and later.</p> </dd> 
<dt><b>WARN </b><i>optional text...</i></dt> 
<dd>Log a warning with the optional text, together with client information and if available, with helo, sender, recipient and protocol information. <p>This feature is available in Postfix 2.1 and later.</p> </dd>
</dl> <h2>ENHANCED STATUS CODES</h2>
<pre></pre>
<p>Postfix version 2.3 and later support enhanced status codes as defined in RFC 3463. When an enhanced status code is specified in an access table, it is subject to modification. The following transformations are needed when the same access table is used for client, helo, sender, or recipient access restrictions; they happen regardless of whether Postfix replies to a MAIL FROM, RCPT TO or other SMTP command.</p>
<ul> <li>When a sender address matches a REJECT action, the Postfix SMTP server will transform a recipient DSN status (e.g., 4.1.1-4.1.6) into the corresponding sender DSN status, and vice versa.</li> <li>When non-address information matches a REJECT action (such as the HELO command argument or the client hostname/address), the Postfix SMTP server will transform a sender or recipient DSN status into a generic non-address DSN status (e.g., 4.0.0).</li>
</ul> <h2>REGULAR EXPRESSION TABLES</h2>
<pre></pre>
<p>This section describes how the table lookups change when the table is given in the form of regular expressions. For a description of regular expression lookup table syntax, see <b><a href="/docs/linux/man/5-regexp_table/">regexp_table</a></b>(5) or <b><a href="/docs/linux/man/5-pcre_table/">pcre_table</a></b>(5).</p>
<p>Each pattern is a regular expression that is applied to the entire string being looked up. Depending on the application, that string is an entire client hostname, an entire client IP address, or an entire mail address. Thus, no parent domain or parent network search is done, <i>user@domain</i> mail addresses are not broken up into their <i>user@</i> and <i>domain</i> constituent parts, nor is <i>user+foo</i> broken up into <i>user</i> and <i>foo</i>.</p>
<p>Patterns are applied in the order as specified in the table, until a pattern is found that matches the search string.</p>
<p>Actions are the same as with indexed file lookups, with the additional feature that parenthesized substrings from the pattern can be interpolated as <b>$1</b>, <b>$2</b> and so on.</p> <h2>TCP-BASED TABLES</h2>
<pre></pre>
<p>This section describes how the table lookups change when lookups are directed to a TCP-based server. For a description of the TCP client/server lookup protocol, see <b><a href="/docs/linux/man/5-tcp_table/">tcp_table</a></b>(5). This feature is not available up to and including Postfix version 2.4.</p>
<p>Each lookup operation uses the entire query string once. Depending on the application, that string is an entire client hostname, an entire client IP address, or an entire mail address. Thus, no parent domain or parent network search is done, <i>user@domain</i> mail addresses are not broken up into their <i>user@</i> and <i>domain</i> constituent parts, nor is <i>user+foo</i> broken up into <i>user</i> and <i>foo</i>.</p>
<p>Actions are the same as with indexed file lookups.</p> <h2>EXAMPLE</h2>
<pre></pre>
<p>The following example uses an indexed file, so that the order of table entries does not matter. The example permits access by the client at address 1.2.3.4 but rejects all other clients in 1.2.3.0/24. Instead of <b>hash</b> lookup tables, some systems use <b>dbm</b>. Use the command &quot;<b>postconf -m</b>&quot; to find out what lookup tables Postfix supports on your system.</p>

<pre>/etc/postfix/main.cf:
    smtpd_client_restrictions =
        check_client_access hash:/etc/postfix/access
/etc/postfix/access:
    1.2.3   REJECT
    1.2.3.4 OK</pre>
<p>Execute the command &quot;<b>postmap /etc/postfix/access</b>&quot; after editing the file.</p> <h2>BUGS</h2><p>The table format does not understand quoting conventions.</p> <h2>SEE ALSO</h2>
<pre>postmap(1), Postfix lookup table manager
smtpd(8), SMTP server
postconf(5), configuration parameters
transport(5), transport:nexthop syntax</pre> <h2>README FILES</h2>
<pre></pre>
<p>Use &quot;<b>postconf readme_directory</b>&quot; or &quot;<b>postconf html_directory</b>&quot; to locate this information.</p>
<pre>SMTPD_ACCESS_README, built-in SMTP server access control
DATABASE_README, Postfix lookup table overview</pre> <h2>LICENSE</h2>
<pre></pre>
<p>The Secure Mailer license must be distributed with this software.</p> <h2>AUTHOR(S)</h2>
<pre>Wietse Venema
IBM T.J. Watson Research
P.O. Box 704
Yorktown Heights, NY 10598, USA
Wietse Venema
Google, Inc.
111 8th Avenue
New York, NY 10011, USA</pre>
