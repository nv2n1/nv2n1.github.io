---
title: "transport(5)"
name: "transport"
section: "5"
letter: "t"
url: "/docs/linux/man/5-transport/"
description: "transport – Postfix transport table format"
---

<p>transport – Postfix transport table format</p> <h2>SYNOPSIS</h2>
<pre><code>postmap /etc/postfix/transport
postmap -q "string" /etc/postfix/transport
postmap -q - /etc/postfix/transport &lt;inputfile</code></pre><h2>DESCRIPTION</h2><p>The optional <b><a href="/docs/linux/man/5-transport/">transport</a></b>(5) table specifies a mapping from email addresses to message delivery transports and next-hop destinations. Message delivery transports such as <b>local</b> or <b>smtp</b> are defined in the <b>master.cf</b> file, and next-hop destinations are typically hosts or domain names. The table is searched by the <b><a href="/docs/linux/man/8-trivial-rewrite/">trivial-rewrite</a></b>(8) daemon.</p>
<p>This mapping overrides the default <i>transport</i>:<i>nexthop</i> selection that is built into Postfix:</p>
<dl> 
<dt><b>local_transport (default: local:$myhostname)</b></dt> 
<dd>This is the default for final delivery to domains listed with <b>mydestination</b>, and for [<i>ipaddress</i>] destinations that match <b>$inet_interfaces</b> or <b>$proxy_interfaces</b>. <p>In order of decreasing precedence, the <i>nexthop</i> destination is taken from <b>transport_maps</b>, <b>local_transport</b>, or from the recipient domain.</p> </dd> 
<dt><b>virtual_transport (default: virtual:)</b></dt> 
<dd>This is the default for final delivery to domains listed with <b>virtual_mailbox_domains</b>. <p>In order of decreasing precedence, the <i>nexthop</i> destination is taken from <b>transport_maps</b>, <b>virtual_transport</b>, or from the recipient domain.</p> </dd> 
<dt><b>relay_transport (default: relay:)</b></dt> 
<dd>This is the default for remote delivery to domains listed with <b>relay_domains</b>. <p>In order of decreasing precedence, the <i>nexthop</i> destination is taken from <b>transport_maps</b>, <b>relay_transport</b>, <b>sender_dependent_relayhost_maps</b>, <b>relayhost</b>, or from the recipient domain.</p> </dd> 
<dt><b>default_transport (default: smtp:)</b></dt> 
<dd>This is the default for remote delivery to other destinations. <p>In order of decreasing precedence, the <i>nexthop</i> destination is taken from <b>transport_maps</b>, <b>sender_dependent_default_transport_maps,</b> <b></b><b>default_transport</b>, <b>sender_dependent_relayhost_maps</b>, <b>relayhost</b>, or from the recipient domain.</p> </dd>
</dl>
<p>Normally, the <b><a href="/docs/linux/man/5-transport/">transport</a></b>(5) table is specified as a text file that serves as input to the <b><a href="/docs/linux/man/1-postmap/">postmap</a></b>(1) command to create an indexed file for fast lookup.</p>
<p>Execute the command &quot;<b>postmap /etc/postfix/transport</b>&quot; to rebuild a default-type indexed file after changing the text file, or execute &quot;<b>postmap </b><i>type</i><b>:/etc/postfix/transport</b>&quot; to specify an explicit type.</p>
<p>The default indexed file type is configured with the default_database_type parameter. Depending on the platform this may be one of lmdb:, cdb:, hash:, or dbm: (without the trailing ':').</p>
<p>When the table is provided via other means such as NIS, LDAP or SQL, the same lookups are done as for ordinary indexed files. Managing such databases is outside the scope of Postfix.</p>
<p>Alternatively, the table can be provided as a regular-expression map where patterns are given as regular expressions, or lookups can be directed to a TCP-based server. In those case, the lookups are done in a slightly different way as described below under &quot;REGULAR EXPRESSION TABLES&quot; or &quot;TCP-BASED TABLES&quot;.</p> <h2>CASE FOLDING</h2>
<pre></pre>
<p>The search string is folded to lowercase before database lookup. As of Postfix 2.3, the search string is not case folded with database types such as regexp: or pcre: whose lookup fields can match both upper and lower case.</p> <h2>TABLE FORMAT</h2>
<pre></pre>
<p>The input format for the <b><a href="/docs/linux/man/1-postmap/">postmap</a></b>(1) command is as follows:</p>
<dl> 
<dt><i>pattern result</i></dt> 
<dd>When <i>pattern</i> matches the recipient address or domain, use the corresponding <i>result</i>.</dd> 
<dt>blank lines and comments</dt> 
<dd>Empty lines and whitespace-only lines are ignored, as are lines whose first non-whitespace character is a `#'.</dd> 
<dt>multi-line text</dt> 
<dd>A logical line starts with non-whitespace text. A line that starts with whitespace continues a logical line.</dd>
</dl>
<p>The <i>pattern</i> specifies an email address, a domain name, or a domain name hierarchy, as described in section &quot;TABLE SEARCH ORDER&quot;.</p>
<p>The <i>result</i> is of the form <i>transport:nexthop</i> and specifies how or where to deliver mail. This is described in section &quot;RESULT FORMAT&quot;.</p> <h2>TABLE SEARCH ORDER</h2>
<pre></pre>
<p>With lookups from indexed files such as DB or DBM, or from networked tables such as NIS, LDAP or SQL, patterns are tried in the order as listed below:</p>
<dl> 
<dt><i>user+extension@domain transport</i>:<i>nexthop</i></dt> 
<dd>Deliver mail for <i>user+extension@domain</i> through <i>transport</i> to <i>nexthop</i>.</dd> 
<dt><i>user@domain transport</i>:<i>nexthop</i></dt> 
<dd>Deliver mail for <i>user@domain</i> through <i>transport</i> to <i>nexthop</i>.</dd> 
<dt><i>domain transport</i>:<i>nexthop</i></dt> 
<dd>Deliver mail for <i>domain</i> through <i>transport</i> to <i>nexthop</i>.</dd> 
<dt><i>.domain transport</i>:<i>nexthop</i></dt> 
<dd>Deliver mail for any subdomain of <i>domain</i> through <i>transport</i> to <i>nexthop</i>. This applies only when the string <b>transport_maps</b> is not listed in the <b>parent_domain_matches_subdomains</b> configuration setting. Otherwise, a domain name matches itself and its subdomains.</dd> 
<dt><b>*</b><i> transport</i>:<i>nexthop</i></dt> 
<dd>The special pattern <b>*</b> represents any address (i.e. it functions as the wild-card pattern, and is unique to Postfix transport tables).</dd>
</dl>
<p>Note 1: the null recipient address is looked up as <b>$empty_address_recipient</b>@<b>$myhostname</b> (default: mailer-daemon@hostname).</p>
<p>Note 2: <i>user@domain</i> or <i>user+extension@domain</i> lookup is available in Postfix 2.0 and later.</p> <h2>RESULT FORMAT</h2>
<pre></pre>
<p>The lookup result is of the form <i>transport</i><b>:</b><i>nexthop</i>. The <i>transport</i> field specifies a mail delivery transport such as <b>smtp</b> or <b>local</b>. The <i>nexthop</i> field specifies where and how to deliver mail.</p>
<p>The transport field specifies the name of a mail delivery transport (the first name of a mail delivery service entry in the Postfix <b>master.cf</b> file).</p>
<p>The nexthop field usually specifies one recipient domain or hostname. In the case of the Postfix SMTP/LMTP client, the nexthop field may contain a list of nexthop destinations separated by comma or whitespace (Postfix 3.5 and later).</p>
<p>The syntax of a nexthop destination is transport dependent. With SMTP, specify a service on a non-default port as <i>host</i>:<i>service</i>, and disable MX (mail exchanger) DNS lookups with [<i>host</i>] or [<i>host</i>]:<i>port</i>. The [] form is required when you specify an IP address instead of a hostname.</p>
<p>A null <i>transport</i> and null <i>nexthop</i> field means &quot;do not change&quot;: use the delivery transport and nexthop information that would be used when the entire transport table did not exist.</p>
<p>A non-null <i>transport</i> field with a null <i>nexthop</i> field resets the nexthop information to the recipient domain.</p>
<p>A null <i>transport</i> field with non-null <i>nexthop</i> field does not modify the transport information.</p> <h2>EXAMPLES</h2>
<pre></pre>
<p>In order to deliver internal mail directly, while using a mail relay for all other mail, specify a null entry for internal destinations (do not change the delivery transport or the nexthop information) and specify a wildcard for all other destinations.</p>

<pre>     <b>my.domain    :</b>
     <b>.my.domain   :</b>
     <b>*            smtp:outbound-relay.my.domain</b></pre>
<p>In order to send mail for <b>example.com</b> and its subdomains via the <b>uucp</b> transport to the UUCP host named <b>example</b>:</p>

<pre>     <b>example.com      uucp:example</b>
     <b>.example.com     uucp:example</b></pre>
<p>When no nexthop destination is specified, Postfix uses (from low to high precedence): the recipient domain, the nexthop specified with relayhost, with sender_dependent_relayhost_maps (for remote deliveries only), with the transport for the address domain class (see DESCRIPTION above), or with sender_dependent_default_transport_maps (for remote deliveries only). For example, the following directs mail for <i>user</i>@<b>example.com</b> via the <b>slow</b> transport to a mail exchanger for <b>example.com</b>. The <b>slow</b> transport could be configured to run at most one delivery process at a time:</p>

<pre>     <b>example.com      slow:</b></pre>
<p>When no transport is specified, Postfix uses the transport that matches the address domain class (see DESCRIPTION above), or the transport specified with sender_dependent_default_transport_maps (for remote deliveries only). The following sends all mail for <b>example.com</b> and its subdomains to host <b>gateway.example.com</b>:</p>

<pre>     <b>example.com      :[gateway.example.com]</b>
     <b>.example.com     :[gateway.example.com]</b></pre>
<p>In the above example, the [] suppress MX lookups. This prevents mail routing loops when your machine is primary MX host for <b>example.com</b>.</p>
<p>In the case of delivery via SMTP or LMTP, one may specify <i>host</i>:<i>service</i> instead of just a host:</p>

<pre>     <b>example.com      smtp:bar.example:2025</b></pre>
<p>This directs mail for <i>user</i>@<b>example.com</b> to host <b>bar.example</b> port <b>2025</b>. Instead of a numerical port a symbolic name may be used. Specify [] around the hostname if MX lookups must be disabled.</p>
<p>Deliveries via SMTP or LMTP support multiple destinations (Postfix &gt;= 3.5):</p>

<pre>     <b>example.com      smtp:bar.example, foo.example</b></pre>
<p>This tries to deliver to <b>bar.example</b> before trying to deliver to <b>foo.example</b>.</p>
<p>The error mailer can be used to bounce mail:</p>

<pre>     <b>.example.com     error:mail for *.example.com is not deliverable</b></pre>
<p>This causes all mail for <i>user</i>@<i>anything</i><b>.example.com</b> to be bounced.</p> <h2>REGULAR EXPRESSION TABLES</h2>
<pre></pre>
<p>This section describes how the table lookups change when the table is given in the form of regular expressions. For a description of regular expression lookup table syntax, see <b><a href="/docs/linux/man/5-regexp_table/">regexp_table</a></b>(5) or <b><a href="/docs/linux/man/5-pcre_table/">pcre_table</a></b>(5).</p>
<p>Each pattern is a regular expression that is applied to the entire address being looked up. Thus, <i>some.domain.hierarchy</i> is not looked up via its parent domains, nor is <i>user+foo@domain</i> looked up as <i>user@domain</i>.</p>
<p>Patterns are applied in the order as specified in the table, until a pattern is found that matches the search string.</p>
<p>The <b><a href="/docs/linux/man/8-trivial-rewrite/">trivial-rewrite</a></b>(8) server disallows regular expression substitution of $1 etc. in regular expression lookup tables, because that could open a security hole (Postfix version 2.3 and later).</p> <h2>TCP-BASED TABLES</h2>
<pre></pre>
<p>This section describes how the table lookups change when lookups are directed to a TCP-based server. For a description of the TCP client/server lookup protocol, see <b><a href="/docs/linux/man/5-tcp_table/">tcp_table</a></b>(5). This feature is not available up to and including Postfix version 2.4.</p>
<p>Each lookup operation uses the entire recipient address once. Thus, <i>some.domain.hierarchy</i> is not looked up via its parent domains, nor is <i>user+foo@domain</i> looked up as <i>user@domain</i>.</p>
<p>Results are the same as with indexed file lookups.</p> <h2>CONFIGURATION PARAMETERS</h2>
<pre></pre>
<p>The following <b>main.cf</b> parameters are especially relevant. The text below provides only a parameter summary. See <b><a href="/docs/linux/man/5-postconf/">postconf</a></b>(5) for more details including examples.</p>
<dl> 
<dt><b>empty_address_recipient (MAILER-DAEMON)</b></dt> 
<dd>The recipient of mail addressed to the null address.</dd> 
<dt><b>parent_domain_matches_subdomains (see 'postconf -d' output)</b></dt> 
<dd>A list of Postfix features where the pattern &quot;example.com&quot; also matches subdomains of example.com, instead of requiring an explicit &quot;.example.com&quot; pattern.</dd> 
<dt><b>transport_maps (empty)</b></dt> 
<dd>Optional lookup tables with mappings from recipient address to (message delivery transport, next-hop destination).</dd>
</dl> <h2>SEE ALSO</h2>
<pre>trivial-rewrite(8), rewrite and resolve addresses
master(5), master.cf file format
postconf(5), configuration parameters
postmap(1), Postfix lookup table manager</pre> <h2>README FILES</h2>
<pre></pre>
<p>Use &quot;<b>postconf readme_directory</b>&quot; or &quot;<b>postconf html_directory</b>&quot; to locate this information.</p>
<pre>ADDRESS_REWRITING_README, address rewriting guide
DATABASE_README, Postfix lookup table overview
FILTER_README, external content filter</pre> <h2>LICENSE</h2>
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
