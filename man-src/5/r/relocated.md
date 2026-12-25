---
title: "relocated(5)"
name: "relocated"
section: "5"
letter: "r"
url: "/docs/linux/man/5-relocated/"
description: "relocated – Postfix relocated table format"
---

<p>relocated – Postfix relocated table format</p> <h2>SYNOPSIS</h2>
<pre><code>postmap /etc/postfix/relocated</code></pre><h2>DESCRIPTION</h2><p>The optional <b><a href="/docs/linux/man/5-relocated/">relocated</a></b>(5) table provides the information that is used in &quot;user has moved to <i>new_location</i>&quot; bounce messages.</p>
<p>Normally, the <b><a href="/docs/linux/man/5-relocated/">relocated</a></b>(5) table is specified as a text file that serves as input to the <b><a href="/docs/linux/man/1-postmap/">postmap</a></b>(1) command to create an indexed file for fast lookup.</p>
<p>Execute the command &quot;<b>postmap /etc/postfix/relocated</b>&quot; to rebuild a default-type indexed file after changing the text file, or execute &quot;<b>postmap </b><i>type</i><b>:/etc/postfix/relocated</b>&quot; to specify an explicit type.</p>
<p>The default indexed file type is configured with the default_database_type parameter. Depending on the platform this may be one of lmdb:, cdb:, hash:, or dbm: (without the trailing ':').</p>
<p>When the table is provided via other means such as NIS, LDAP or SQL, the same lookups are done as for ordinary indexed files. Managing such databases is outside the scope of Postfix.</p>
<p>Alternatively, the table can be provided as a regular-expression map where patterns are given as regular expressions, or lookups can be directed to a TCP-based server. In those case, the lookups are done in a slightly different way as described below under &quot;REGULAR EXPRESSION TABLES&quot; or &quot;TCP-BASED TABLES&quot;.</p>
<p>Table lookups are case insensitive.</p> <h2>CASE FOLDING</h2>
<pre></pre>
<p>The search string is folded to lowercase before database lookup. As of Postfix 2.3, the search string is not case folded with database types such as regexp: or pcre: whose lookup fields can match both upper and lower case.</p> <h2>TABLE FORMAT</h2>
<pre></pre>
<ul> <li>By default, Postfix will prepend a hard-coded prefix &quot;5.1.6 User has moved to &quot; to a table lookup result, and the format for a table entry is as follows:  <pre>     <i>pattern      new_location</i></pre> <p>Where <i>new_location</i> specifies contact information such as an email address, or perhaps a street address or telephone number.</p> </li> <li>Postfix 3.11 and later can optionally disable the hard-coded prefix. Specify &quot;relocated_prefix_enable = no&quot; in main.cf, and specify relocated_maps entries with your own RFC 3463-compliant enhanced status code and text, for example:  <pre>     <i>pattern</i>      5.1.6 Mailbox has moved to user@example
     <i>pattern</i>      5.2.0 Mailbox is unavailable
     <i>pattern</i>      5.2.1 Mailbox is disabled</pre> </li> <li>Empty lines and whitespace-only lines are ignored, as are lines whose first non-whitespace character is a `#'.</li> <li>A logical line starts with non-whitespace text. A line that starts with whitespace continues a logical line.</li>
</ul> <h2>TABLE SEARCH ORDER</h2>
<pre></pre>
<p>With lookups from indexed files such as DB or DBM, or from networked tables such as NIS, LDAP or SQL, patterns are tried in the order as listed below:</p>
<dl> 
<dt><i>user</i>@<i>domain</i></dt> 
<dd>Matches <i>user</i>@<i>domain</i>. This form has precedence over all other forms.</dd> 
<dt><i>user</i></dt> 
<dd>Matches <i>user</i>@<i>site</i> when <i>site</i> is $<b>myorigin</b>, when <i>site</i> is listed in $<b>mydestination</b>, or when <i>site</i> is listed in $<b>inet_interfaces</b> or $<b>proxy_interfaces</b>.</dd> 
<dt>@<i>domain</i></dt> 
<dd>Matches other addresses in <i>domain</i>. This form has the lowest precedence.</dd>
</dl> <h2>ADDRESS EXTENSION</h2>
<pre></pre>
<p>When a mail address localpart contains the optional recipient delimiter (e.g., <i>user+foo</i>@<i>domain</i>), the lookup order becomes: <i>user+foo</i>@<i>domain</i>, <i>user</i>@<i>domain</i>, <i>user+foo</i>, <i>user</i>, and @<i>domain</i>.</p> <h2>REGULAR EXPRESSION TABLES</h2>
<pre></pre>
<p>This section describes how the table lookups change when the table is given in the form of regular expressions or when lookups are directed to a TCP-based server. For a description of regular expression lookup table syntax, see <b><a href="/docs/linux/man/5-regexp_table/">regexp_table</a></b>(5) or <b><a href="/docs/linux/man/5-pcre_table/">pcre_table</a></b>(5). For a description of the TCP client/server table lookup protocol, see <b><a href="/docs/linux/man/5-tcp_table/">tcp_table</a></b>(5). This feature is available in Postfix 2.5 and later.</p>
<p>Each pattern is a regular expression that is applied to the entire address being looked up. Thus, <i>user@domain</i> mail addresses are not broken up into their <i>user</i> and <i>@domain</i> constituent parts, nor is <i>user+foo</i> broken up into <i>user</i> and <i>foo</i>.</p>
<p>Patterns are applied in the order as specified in the table, until a pattern is found that matches the search string.</p>
<p>Results are the same as with indexed file lookups, with the additional feature that parenthesized substrings from the pattern can be interpolated as <b>$1</b>, <b>$2</b> and so on.</p> <h2>TCP-BASED TABLES</h2>
<pre></pre>
<p>This section describes how the table lookups change when lookups are directed to a TCP-based server. For a description of the TCP client/server lookup protocol, see <b><a href="/docs/linux/man/5-tcp_table/">tcp_table</a></b>(5). This feature is available in Postfix 2.5 and later.</p>
<p>Each lookup operation uses the entire address once. Thus, <i>user@domain</i> mail addresses are not broken up into their <i>user</i> and <i>@domain</i> constituent parts, nor is <i>user+foo</i> broken up into <i>user</i> and <i>foo</i>.</p>
<p>Results are the same as with indexed file lookups.</p> <h2>BUGS</h2><p>The table format does not understand quoting conventions.</p> <h2>CONFIGURATION PARAMETERS</h2>
<pre></pre>
<p>The following <b>main.cf</b> parameters are especially relevant. The text below provides only a parameter summary. See <b><a href="/docs/linux/man/5-postconf/">postconf</a></b>(5) for more details including examples.</p>
<dl> 
<dt><b>relocated_maps (empty)</b></dt> 
<dd>Optional lookup tables with new contact information for users or domains that no longer exist.</dd>
</dl>
<p>Available with Postfix version 3.11 and later:</p>
<dl> 
<dt><b>relocated_prefix_enable (yes)</b></dt> 
<dd>Prepend the prefix &quot;<b>5.1.6 User has moved to </b>&quot; to all relocated_maps lookup results.</dd>
</dl>
<p>Other parameters of interest:</p>
<dl> 
<dt><b>inet_interfaces (all)</b></dt> 
<dd>The local network interface addresses that this mail system receives mail on.</dd> 
<dt><b>mydestination ($myhostname, localhost.$mydomain, localhost)</b></dt> 
<dd>The list of domains that are delivered via the $local_transport mail delivery transport.</dd> 
<dt><b>myorigin ($myhostname)</b></dt> 
<dd>The domain name that locally-posted mail appears to come from, and that locally posted mail is delivered to.</dd> 
<dt><b>proxy_interfaces (empty)</b></dt> 
<dd>The remote network interface addresses that this mail system receives mail on by way of a proxy or network address translation unit.</dd>
</dl> <h2>SEE ALSO</h2>
<pre>trivial-rewrite(8), address resolver
postmap(1), Postfix lookup table manager
postconf(5), configuration parameters</pre> <h2>README FILES</h2>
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
