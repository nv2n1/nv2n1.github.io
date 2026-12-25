---
title: "canonical(5)"
name: "canonical"
section: "5"
letter: "c"
url: "/docs/linux/man/5-canonical/"
description: "canonical – Postfix canonical table format"
---

<p>canonical – Postfix canonical table format</p> <h2>SYNOPSIS</h2>
<pre><code>postmap /etc/postfix/canonical
postmap -q "string" /etc/postfix/canonical
postmap -q - /etc/postfix/canonical &lt;inputfile</code></pre><h2>DESCRIPTION</h2><p>The optional <b><a href="/docs/linux/man/5-canonical/">canonical</a></b>(5) table specifies an address mapping for local and non-local addresses. The mapping is used by the <b><a href="/docs/linux/man/8-cleanup/">cleanup</a></b>(8) daemon, before mail is stored into the queue. The address mapping is recursive.</p>
<p>Normally, the <b><a href="/docs/linux/man/5-canonical/">canonical</a></b>(5) table is specified as a text file that serves as input to the <b><a href="/docs/linux/man/1-postmap/">postmap</a></b>(1) command to create an indexed file for fast lookup.</p>
<p>Execute the command &quot;<b>postmap /etc/postfix/canonical</b>&quot; to rebuild a default-type indexed file after changing the text file, or execute &quot;<b>postmap </b><i>type</i><b>:/etc/postfix/canonical</b>&quot; to specify an explicit type.</p>
<p>The default indexed file type is configured with the default_database_type parameter. Depending on the platform this may be one of lmdb:, cdb:, hash:, or dbm: (without the trailing ':').</p>
<p>When the table is provided via other means such as NIS, LDAP or SQL, the same lookups are done as for ordinary indexed files. Managing such databases is outside the scope of Postfix.</p>
<p>Alternatively, the table can be provided as a regular-expression map where patterns are given as regular expressions, or lookups can be directed to a TCP-based server. In those cases, the lookups are done in a slightly different way as described below under &quot;REGULAR EXPRESSION TABLES&quot; or &quot;TCP-BASED TABLES&quot;.</p>
<p>By default the <b><a href="/docs/linux/man/5-canonical/">canonical</a></b>(5) mapping affects both message header addresses (i.e. addresses that appear inside messages) and message envelope addresses (for example, the addresses that are used in SMTP protocol commands). This is controlled with the <b>canonical_classes</b> parameter.</p>
<p>NOTE: Postfix versions 2.2 and later rewrite message headers from remote SMTP clients only if the client matches the local_header_rewrite_clients parameter, or if the remote_header_rewrite_domain configuration parameter specifies a non-empty value. To get the behavior before Postfix 2.2, specify &quot;local_header_rewrite_clients = static:all&quot;.</p>
<p>Typically, one would use the <b><a href="/docs/linux/man/5-canonical/">canonical</a></b>(5) table to replace login names by <i>Firstname.Lastname</i>, or to clean up addresses produced by legacy mail systems.</p>
<p>The <b><a href="/docs/linux/man/5-canonical/">canonical</a></b>(5) mapping is not to be confused with <i>virtual</i> <i>alias</i> support or with local aliasing. To change the destination but not the headers, use the <b><a href="/docs/linux/man/5-virtual/">virtual</a></b>(5) or <b><a href="/docs/linux/man/5-aliases/">aliases</a></b>(5) map instead.</p> <h2>CASE FOLDING</h2>
<pre></pre>
<p>The search string is folded to lowercase before database lookup. As of Postfix 2.3, the search string is not case folded with database types such as regexp: or pcre: whose lookup fields can match both upper and lower case.</p> <h2>TABLE FORMAT</h2>
<pre></pre>
<p>The input format for the <b><a href="/docs/linux/man/1-postmap/">postmap</a></b>(1) command is as follows:</p>
<dl> 
<dt><i>pattern address</i></dt> 
<dd>When <i>pattern</i> matches a mail address, replace it by the corresponding <i>address</i>.</dd> 
<dt>blank lines and comments</dt> 
<dd>Empty lines and whitespace-only lines are ignored, as are lines whose first non-whitespace character is a `#'.</dd> 
<dt>multi-line text</dt> 
<dd>A logical line starts with non-whitespace text. A line that starts with whitespace continues a logical line.</dd>
</dl> <h2>TABLE SEARCH ORDER</h2>
<pre></pre>
<p>With lookups from indexed files such as DB or DBM, or from networked tables such as NIS, LDAP or SQL, each <i>user</i>@<i>domain</i> query produces a sequence of query patterns as described below.</p>
<p>Each query pattern is sent to each specified lookup table before trying the next query pattern, until a match is found.</p>
<dl> 
<dt><i>user</i>@<i>domain address</i></dt> 
<dd>Replace <i>user</i>@<i>domain</i> by <i>address</i>. This form has the highest precedence. <p>This is useful to clean up addresses produced by legacy mail systems. It can also be used to produce <i>Firstname.Lastname</i> style addresses, but see below for a simpler solution.</p> </dd> 
<dt><i>user address</i></dt> 
<dd>Replace <i>user</i>@<i>site</i> by <i>address</i> when <i>site</i> is equal to $<b>myorigin</b>, when <i>site</i> is listed in $<b>mydestination</b>, or when it is listed in $<b>inet_interfaces</b> or $<b>proxy_interfaces</b>. <p>This form is useful for replacing login names by <i>Firstname.Lastname</i>.</p> </dd> 
<dt>@<i>domain address</i></dt> 
<dd>Replace other addresses in <i>domain</i> by <i>address</i>. This form has the lowest precedence. <p>Note: @<i>domain</i> is a wild-card. When this form is applied to recipient addresses, the Postfix SMTP server accepts mail for any recipient in <i>domain</i>, regardless of whether that recipient exists. This may turn your mail system into a backscatter source: Postfix first accepts mail for non-existent recipients and then tries to return that mail as &quot;undeliverable&quot; to the often forged sender address.</p> <p>To avoid backscatter with mail for a wild-card domain, replace the wild-card mapping with explicit 1:1 mappings, or add a reject_unverified_recipient restriction for that domain:</p>  <pre>    smtpd_recipient_restrictions =
        ...
        reject_unauth_destination
        check_recipient_access
            inline:{example.com=reject_unverified_recipient}
    unverified_recipient_reject_code = 550</pre> <p>In the above example, Postfix may contact a remote server if the recipient is rewritten to a remote address.</p> </dd>
</dl> <h2>RESULT ADDRESS REWRITING</h2>
<pre></pre>
<p>The lookup result is subject to address rewriting:</p>
<ul> <li>When the result has the form @<i>otherdomain</i>, the result becomes the same <i>user</i> in <i>otherdomain</i>.</li> <li>When &quot;<b>append_at_myorigin=yes</b>&quot;, append &quot;<b>@$myorigin</b>&quot; to addresses without &quot;@domain&quot;.</li> <li>When &quot;<b>append_dot_mydomain=yes</b>&quot;, append &quot;<b>.$mydomain</b>&quot; to addresses without &quot;.domain&quot;.</li>
</ul> <h2>ADDRESS EXTENSION</h2>
<pre></pre>
<p>When a mail address localpart contains the optional recipient delimiter (e.g., <i>user+foo</i>@<i>domain</i>), the lookup order becomes: <i>user+foo</i>@<i>domain</i>, <i>user</i>@<i>domain</i>, <i>user+foo</i>, <i>user</i>, and @<i>domain</i>.</p>
<p>The <b>propagate_unmatched_extensions</b> parameter controls whether an unmatched address extension (<i>+foo</i>) is propagated to the result of table lookup.</p> <h2>REGULAR EXPRESSION TABLES</h2>
<pre></pre>
<p>This section describes how the table lookups change when the table is given in the form of regular expressions. For a description of regular expression lookup table syntax, see <b><a href="/docs/linux/man/5-regexp_table/">regexp_table</a></b>(5) or <b><a href="/docs/linux/man/5-pcre_table/">pcre_table</a></b>(5).</p>
<p>Each pattern is a regular expression that is applied to the entire address being looked up. Thus, <i>user@domain</i> mail addresses are not broken up into their <i>user</i> and <i>@domain</i> constituent parts, nor is <i>user+foo</i> broken up into <i>user</i> and <i>foo</i>.</p>
<p>Patterns are applied in the order as specified in the table, until a pattern is found that matches the search string.</p>
<p>Results are the same as with indexed file lookups, with the additional feature that parenthesized substrings from the pattern can be interpolated as <b>$1</b>, <b>$2</b> and so on.</p> <h2>TCP-BASED TABLES</h2>
<pre></pre>
<p>This section describes how the table lookups change when lookups are directed to a TCP-based server. For a description of the TCP client/server lookup protocol, see <b><a href="/docs/linux/man/5-tcp_table/">tcp_table</a></b>(5). This feature is not available up to and including Postfix version 2.4.</p>
<p>Each lookup operation uses the entire address once. Thus, <i>user@domain</i> mail addresses are not broken up into their <i>user</i> and <i>@domain</i> constituent parts, nor is <i>user+foo</i> broken up into <i>user</i> and <i>foo</i>.</p>
<p>Results are the same as with indexed file lookups.</p> <h2>BUGS</h2><p>The table format does not understand quoting conventions.</p> <h2>CONFIGURATION PARAMETERS</h2>
<pre></pre>
<p>The following <b>main.cf</b> parameters are especially relevant. The text below provides only a parameter summary. See <b><a href="/docs/linux/man/5-postconf/">postconf</a></b>(5) for more details including examples.</p>
<dl> 
<dt><b>canonical_classes (envelope_sender, envelope_recipient, header_sender, header_recipient)</b></dt> 
<dd>What addresses are subject to canonical_maps address mapping.</dd> 
<dt><b>canonical_maps (empty)</b></dt> 
<dd>Optional address mapping lookup tables for message headers and envelopes.</dd> 
<dt><b>recipient_canonical_maps (empty)</b></dt> 
<dd>Optional address mapping lookup tables for envelope and header recipient addresses.</dd> 
<dt><b>sender_canonical_maps (empty)</b></dt> 
<dd>Optional address mapping lookup tables for envelope and header sender addresses.</dd> 
<dt><b>propagate_unmatched_extensions (canonical, virtual)</b></dt> 
<dd>What address lookup tables copy an address extension from the lookup key to the lookup result.</dd>
</dl>
<p>Other parameters of interest:</p>
<dl> 
<dt><b>inet_interfaces (all)</b></dt> 
<dd>The local network interface addresses that this mail system receives mail on.</dd> 
<dt><b>local_header_rewrite_clients (permit_inet_interfaces)</b></dt> 
<dd>Rewrite or add message headers in mail from these clients, updating incomplete addresses with the domain name in $myorigin or $mydomain, and adding missing headers.</dd> 
<dt><b>proxy_interfaces (empty)</b></dt> 
<dd>The remote network interface addresses that this mail system receives mail on by way of a proxy or network address translation unit.</dd> 
<dt><b>masquerade_classes (envelope_sender, header_sender, header_recipient)</b></dt> 
<dd>What addresses are subject to address masquerading.</dd> 
<dt><b>masquerade_domains (empty)</b></dt> 
<dd>Optional list of domains whose subdomain structure will be stripped off in email addresses.</dd> 
<dt><b>masquerade_exceptions (empty)</b></dt> 
<dd>Optional list of user names that are not subjected to address masquerading, even when their addresses match $masquerade_domains.</dd> 
<dt><b>mydestination ($myhostname, localhost.$mydomain, localhost)</b></dt> 
<dd>The list of domains that are delivered via the $local_transport mail delivery transport.</dd> 
<dt><b>myorigin ($myhostname)</b></dt> 
<dd>The domain name that locally-posted mail appears to come from, and that locally posted mail is delivered to.</dd> 
<dt><b>owner_request_special (yes)</b></dt> 
<dd>Enable special treatment for owner-<i>listname</i> entries in the <b><a href="/docs/linux/man/5-aliases/">aliases</a></b>(5) file, and don't split owner-<i>listname</i> and <i>listname</i>-request address localparts when the recipient_delimiter is set to &quot;-&quot;.</dd> 
<dt><b>remote_header_rewrite_domain (empty)</b></dt> 
<dd>Rewrite or add message headers in mail from remote clients if the remote_header_rewrite_domain parameter value is non-empty, updating incomplete addresses with the domain specified in the remote_header_rewrite_domain parameter, and adding missing headers.</dd>
</dl> <h2>SEE ALSO</h2>
<pre>cleanup(8), canonicalize and enqueue mail
postmap(1), Postfix lookup table manager
postconf(5), configuration parameters
virtual(5), virtual aliasing</pre> <h2>README FILES</h2>
<pre></pre>
<p>Use &quot;<b>postconf readme_directory</b>&quot; or &quot;<b>postconf html_directory</b>&quot; to locate this information.</p>
<pre>DATABASE_README, Postfix lookup table overview
ADDRESS_REWRITING_README, address rewriting guide</pre> <h2>LICENSE</h2>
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
