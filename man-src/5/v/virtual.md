---
title: "virtual(5)"
name: "virtual"
section: "5"
letter: "v"
url: "/docs/linux/man/5-virtual/"
description: "virtual – Postfix virtual alias table format"
---

<p>virtual – Postfix virtual alias table format</p> <h2>SYNOPSIS</h2>
<pre><code>postmap /etc/postfix/virtual
postmap -q "string" /etc/postfix/virtual
postmap -q - /etc/postfix/virtual &lt;inputfile</code></pre><h2>DESCRIPTION</h2><p>The optional <b><a href="/docs/linux/man/5-virtual/">virtual</a></b>(5) alias table (virtual_alias_maps) applies to all recipients: <a href="/docs/linux/man/8-local/">local</a>(8), virtual, and remote. This feature is implemented in the Postfix <b><a href="/docs/linux/man/8-cleanup/">cleanup</a></b>(8) daemon before mail is queued. These tables are often queried with a full email address (including domain).</p>
<p>This is unlike the <b><a href="/docs/linux/man/5-aliases/">aliases</a></b>(5) table (alias_maps) which applies only to <b><a href="/docs/linux/man/8-local/">local</a></b>(8) recipients. That table is only queried with the email address localpart (no domain).</p>
<p>Virtual aliasing is recursive; to terminate recursion for a specific address, alias that address to itself.</p>
<p>The main applications of virtual aliasing are:</p>
<ul> <li>To redirect mail for one address to one or more addresses.</li> <li>To implement virtual alias domains where all addresses are aliased to addresses in other domains. <p>Virtual alias domains are not to be confused with the virtual mailbox domains that are implemented with the Postfix <b><a href="/docs/linux/man/8-virtual/">virtual</a></b>(8) mail delivery agent. With virtual mailbox domains, each recipient address can have its own mailbox.</p> </li>
</ul>
<p>Virtual aliasing is applied only to recipient envelope addresses, and does not affect message headers. Use <b><a href="/docs/linux/man/5-canonical/">canonical</a></b>(5) mapping to rewrite header and envelope addresses in general.</p>
<p>Normally, the <b><a href="/docs/linux/man/5-virtual/">virtual</a></b>(5) alias table is specified as a text file that serves as input to the <b><a href="/docs/linux/man/1-postmap/">postmap</a></b>(1) command to create an indexed file for fast lookup.</p>
<p>Execute the command &quot;<b>postmap /etc/postfix/virtual</b>&quot; to rebuild a default-type indexed file after changing the text file, or execute &quot;<b>postmap </b><i>type</i><b>:/etc/postfix/virtual</b>&quot; to specify an explicit type.</p>
<p>The default indexed file type is configured with the default_database_type parameter. Depending on the platform this may be one of lmdb:, cdb:, hash:, or dbm: (without the trailing ':').</p>
<p>When the table is provided via other means such as NIS, LDAP or SQL, the same lookups are done as for ordinary indexed files. Managing such databases is outside the scope of Postfix.</p>
<p>Alternatively, the table can be provided as a regular-expression map where patterns are given as regular expressions, or lookups can be directed to a TCP-based server. In those case, the lookups are done in a slightly different way as described below under &quot;REGULAR EXPRESSION TABLES&quot; or &quot;TCP-BASED TABLES&quot;.</p> <h2>CASE FOLDING</h2>
<pre></pre>
<p>The search string is folded to lowercase before database lookup. As of Postfix 2.3, the search string is not case folded with database types such as regexp: or pcre: whose lookup fields can match both upper and lower case.</p> <h2>TABLE FORMAT</h2>
<pre></pre>
<p>The input format for the <b><a href="/docs/linux/man/1-postmap/">postmap</a></b>(1) command is as follows:</p>
<dl> 
<dt><i>pattern address, address, ...</i></dt> 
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
<dt><i>user</i>@<i>domain address, address, ...</i></dt> 
<dd>Redirect mail for <i>user</i>@<i>domain</i> to <i>address</i>. This form has the highest precedence.</dd> 
<dt><i>user address, address, ...</i></dt> 
<dd>Redirect mail for <i>user</i>@<i>site</i> to <i>address</i> when <i>site</i> is equal to $<b>myorigin</b>, when <i>site</i> is listed in $<b>mydestination</b>, or when it is listed in $<b>inet_interfaces</b> or $<b>proxy_interfaces</b>. <p>This functionality overlaps with the functionality of the local <i><a href="/docs/linux/man/5-aliases/">aliases</a></i>(5) database. The difference is that <b><a href="/docs/linux/man/5-virtual/">virtual</a></b>(5) mapping can be applied to non-local addresses.</p> </dd> 
<dt>@<i>domain address, address, ...</i></dt> 
<dd>Redirect mail for other users in <i>domain</i> to <i>address</i>. This form has the lowest precedence. <p>Note: @<i>domain</i> is a wild-card. With this form, the Postfix SMTP server accepts mail for any recipient in <i>domain</i>, regardless of whether that recipient exists. This may turn your mail system into a backscatter source: Postfix first accepts mail for non-existent recipients and then tries to return that mail as &quot;undeliverable&quot; to the often forged sender address.</p> <p>To avoid backscatter with mail for a wild-card domain, replace the wild-card mapping with explicit 1:1 mappings, or add a reject_unverified_recipient restriction for that domain:</p>  <pre>    smtpd_recipient_restrictions =
        ...
        reject_unauth_destination
        check_recipient_access
            inline:{example.com=reject_unverified_recipient}
    unverified_recipient_reject_code = 550</pre> <p>In the above example, Postfix may contact a remote server if the recipient is aliased to a remote address.</p> </dd>
</dl> <h2>RESULT ADDRESS REWRITING</h2>
<pre></pre>
<p>The lookup result is subject to address rewriting:</p>
<ul> <li>When the result has the form @<i>otherdomain</i>, the result becomes the same <i>user</i> in <i>otherdomain</i>. This works only for the first address in a multi-address lookup result.</li> <li>When &quot;<b>append_at_myorigin=yes</b>&quot;, append &quot;<b>@$myorigin</b>&quot; to addresses without &quot;@domain&quot;.</li> <li>When &quot;<b>append_dot_mydomain=yes</b>&quot;, append &quot;<b>.$mydomain</b>&quot; to addresses without &quot;.domain&quot;.</li>
</ul> <h2>ADDRESS EXTENSION</h2>
<pre></pre>
<p>When a mail address localpart contains the optional recipient delimiter (e.g., <i>user+foo</i>@<i>domain</i>), the lookup order becomes: <i>user+foo</i>@<i>domain</i>, <i>user</i>@<i>domain</i>, <i>user+foo</i>, <i>user</i>, and @<i>domain</i>.</p>
<p>The <b>propagate_unmatched_extensions</b> parameter controls whether an unmatched address extension (<i>+foo</i>) is propagated to the result of a table lookup.</p> <h2>VIRTUAL ALIAS DOMAINS</h2>
<pre></pre>
<p>Besides virtual aliases, the virtual alias table can also be used to implement virtual alias domains. With a virtual alias domain, all recipient addresses are aliased to addresses in other domains.</p>
<p>Virtual alias domains are not to be confused with the virtual mailbox domains that are implemented with the Postfix <b><a href="/docs/linux/man/8-virtual/">virtual</a></b>(8) mail delivery agent. With virtual mailbox domains, each recipient address can have its own mailbox.</p>
<p>With a virtual alias domain, the virtual domain has its own user name space. Local (i.e. non-virtual) usernames are not visible in a virtual alias domain. In particular, local <b><a href="/docs/linux/man/5-aliases/">aliases</a></b>(5) and local mailing lists are not visible as <i>localname@virtual-alias.domain</i>.</p>
<p>Support for a virtual alias domain looks like:</p>

<pre>/etc/postfix/main.cf:
    virtual_alias_maps = hash:/etc/postfix/virtual</pre>
<p>Note: some systems use <b>dbm</b> databases instead of <b>hash</b>. See the output from &quot;<b>postconf -m</b>&quot; for available database types.</p>

<pre>/etc/postfix/virtual:
    <i>virtual-alias.domain    anything</i> (right-hand content does not matter)
    <i>postmaster@virtual-alias.domain postmaster</i>
    <i>user1@virtual-alias.domain      address1</i>
    <i>user2@virtual-alias.domain      address2, address3</i></pre>
<p>The <i>virtual-alias.domain anything</i> entry is required for a virtual alias domain. <b>Without this entry, mail is rejected</b> <b>with &quot;relay access denied&quot;, or bounces with</b> <b>&quot;mail loops back to myself&quot;.</b></p>
<p>Do not specify virtual alias domain names in the <b>main.cf</b> <b>mydestination</b> or <b>relay_domains</b> configuration parameters.</p>
<p>With a virtual alias domain, the Postfix SMTP server accepts mail for <i>known-user@virtual-alias.domain</i>, and rejects mail for <i>unknown-user</i>@<i>virtual-alias.domain</i> as undeliverable.</p>
<p>Instead of specifying the virtual alias domain name via the <b>virtual_alias_maps</b> table, you may also specify it via the <b>main.cf virtual_alias_domains</b> configuration parameter. This latter parameter uses the same syntax as the <b>main.cf</b> <b>mydestination</b> configuration parameter.</p> <h2>REGULAR EXPRESSION TABLES</h2>
<pre></pre>
<p>This section describes how the table lookups change when the table is given in the form of regular expressions. For a description of regular expression lookup table syntax, see <b><a href="/docs/linux/man/5-regexp_table/">regexp_table</a></b>(5) or <b><a href="/docs/linux/man/5-pcre_table/">pcre_table</a></b>(5).</p>
<p>Each pattern is a regular expression that is applied to the entire address being looked up. Thus, <i>user@domain</i> mail addresses are not broken up into their <i>user</i> and <i>@domain</i> constituent parts, nor is <i>user+foo</i> broken up into <i>user</i> and <i>foo</i>.</p>
<p>Patterns are applied in the order as specified in the table, until a pattern is found that matches the search string.</p>
<p>Results are the same as with indexed file lookups, with the additional feature that parenthesized substrings from the pattern can be interpolated as <b>$1</b>, <b>$2</b> and so on.</p> <h2>TCP-BASED TABLES</h2>
<pre></pre>
<p>This section describes how the table lookups change when lookups are directed to a TCP-based server. For a description of the TCP client/server lookup protocol, see <b><a href="/docs/linux/man/5-tcp_table/">tcp_table</a></b>(5). This feature is available in Postfix 2.5 and later.</p>
<p>Each lookup operation uses the entire address once. Thus, <i>user@domain</i> mail addresses are not broken up into their <i>user</i> and <i>@domain</i> constituent parts, nor is <i>user+foo</i> broken up into <i>user</i> and <i>foo</i>.</p>
<p>Results are the same as with indexed file lookups.</p> <h2>BUGS</h2><p>The table format does not understand quoting conventions.</p> <h2>CONFIGURATION PARAMETERS</h2>
<pre></pre>
<p>The following <b>main.cf</b> parameters are especially relevant to this topic. See the Postfix <b>main.cf</b> file for syntax details and for default values. Use the &quot;<b>postfix reload</b>&quot; command after a configuration change.</p>
<dl> 
<dt><b>virtual_alias_maps ($virtual_maps)</b></dt> 
<dd>Optional lookup tables that are often searched with a full email address (including domain) and that apply to all recipients: <b><a href="/docs/linux/man/8-local/">local</a></b>(8), virtual, and remote; this is unlike alias_maps that are only searched with an email address localpart (no domain) and that apply only to <b><a href="/docs/linux/man/8-local/">local</a></b>(8) recipients.</dd> 
<dt><b>virtual_alias_domains ($virtual_alias_maps)</b></dt> 
<dd>Postfix is the final destination for the specified list of virtual alias domains, that is, domains for which all addresses are aliased to addresses in other local or remote domains.</dd> 
<dt><b>propagate_unmatched_extensions (canonical, virtual)</b></dt> 
<dd>What address lookup tables copy an address extension from the lookup key to the lookup result.</dd>
</dl>
<p>Other parameters of interest:</p>
<dl> 
<dt><b>inet_interfaces (all)</b></dt> 
<dd>The local network interface addresses that this mail system receives mail on.</dd> 
<dt><b>mydestination ($myhostname, localhost.$mydomain, localhost)</b></dt> 
<dd>The list of domains that are delivered via the $local_transport mail delivery transport.</dd> 
<dt><b>myorigin ($myhostname)</b></dt> 
<dd>The domain name that locally-posted mail appears to come from, and that locally posted mail is delivered to.</dd> 
<dt><b>owner_request_special (yes)</b></dt> 
<dd>Enable special treatment for owner-<i>listname</i> entries in the <b><a href="/docs/linux/man/5-aliases/">aliases</a></b>(5) file, and don't split owner-<i>listname</i> and <i>listname</i>-request address localparts when the recipient_delimiter is set to &quot;-&quot;.</dd> 
<dt><b>proxy_interfaces (empty)</b></dt> 
<dd>The remote network interface addresses that this mail system receives mail on by way of a proxy or network address translation unit.</dd>
</dl> <h2>SEE ALSO</h2>
<pre>cleanup(8), canonicalize and enqueue mail
postmap(1), Postfix lookup table manager
postconf(5), configuration parameters
canonical(5), canonical address mapping</pre> <h2>README FILES</h2>
<pre></pre>
<p>Use &quot;<b>postconf readme_directory</b>&quot; or &quot;<b>postconf html_directory</b>&quot; to locate this information.</p>
<pre>ADDRESS_REWRITING_README, address rewriting guide
DATABASE_README, Postfix lookup table overview
VIRTUAL_README, domain hosting guide</pre> <h2>LICENSE</h2>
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
