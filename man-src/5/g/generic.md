---
title: "generic(5)"
name: "generic"
section: "5"
letter: "g"
url: "/docs/linux/man/5-generic/"
description: "generic – Postfix generic table format"
---

<p>generic – Postfix generic table format</p> <h2>SYNOPSIS</h2>
<pre><code>postmap /etc/postfix/generic
postmap -q "string" /etc/postfix/generic
postmap -q - /etc/postfix/generic &lt;inputfile</code></pre><h2>DESCRIPTION</h2><p>The optional <b><a href="/docs/linux/man/5-generic/">generic</a></b>(5) table specifies an address mapping that applies when mail is delivered. This is the opposite of <b><a href="/docs/linux/man/5-canonical/">canonical</a></b>(5) mapping, which applies when mail is received.</p>
<p>Typically, one would use the <b><a href="/docs/linux/man/5-generic/">generic</a></b>(5) table on a system that does not have a valid Internet domain name and that uses something like <i>localdomain.local</i> instead. The <b><a href="/docs/linux/man/5-generic/">generic</a></b>(5) table is then used by the <b><a href="/docs/linux/man/8-smtp/">smtp</a></b>(8) client to transform local mail addresses into valid Internet mail addresses when mail has to be sent across the Internet. See the EXAMPLE section at the end of this document.</p>
<p>The <b><a href="/docs/linux/man/5-generic/">generic</a></b>(5) mapping affects both message header addresses (i.e. addresses that appear inside messages) and message envelope addresses (for example, the addresses that are used in SMTP protocol commands).</p>
<p>Normally, the <b><a href="/docs/linux/man/5-generic/">generic</a></b>(5) table is specified as a text file that serves as input to the <b><a href="/docs/linux/man/1-postmap/">postmap</a></b>(1) command to create an indexed file for fast lookup.</p>
<p>Execute the command &quot;<b>postmap /etc/postfix/generic</b>&quot; to rebuild a default-type indexed file after changing the text file, or execute &quot;<b>postmap </b><i>type</i><b>:/etc/postfix/generic</b>&quot; to specify an explicit type.</p>
<p>The default indexed file type is configured with the default_database_type parameter. Depending on the platform this may be one of lmdb:, cdb:, hash:, or dbm: (without the trailing ':').</p>
<p>When the table is provided via other means such as NIS, LDAP or SQL, the same lookups are done as for ordinary indexed files. Managing such databases is outside the scope of Postfix.</p>
<p>Alternatively, the table can be provided as a regular-expression map where patterns are given as regular expressions, or lookups can be directed to a TCP-based server. In those cases, the lookups are done in a slightly different way as described below under &quot;REGULAR EXPRESSION TABLES&quot; or &quot;TCP-BASED TABLES&quot;.</p> <h2>CASE FOLDING</h2>
<pre></pre>
<p>The search string is folded to lowercase before database lookup. As of Postfix 2.3, the search string is not case folded with database types such as regexp: or pcre: whose lookup fields can match both upper and lower case.</p> <h2>TABLE FORMAT</h2>
<pre></pre>
<p>The input format for the <b><a href="/docs/linux/man/1-postmap/">postmap</a></b>(1) command is as follows:</p>
<dl> 
<dt><i>pattern result</i></dt> 
<dd>When <i>pattern</i> matches a mail address, replace it by the corresponding <i>result</i>.</dd> 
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
<dd>Replace <i>user</i>@<i>domain</i> by <i>address</i>. This form has the highest precedence.</dd> 
<dt><i>user address</i></dt> 
<dd>Replace <i>user</i>@<i>site</i> by <i>address</i> when <i>site</i> is equal to $<b>myorigin</b>, when <i>site</i> is listed in $<b>mydestination</b>, or when it is listed in $<b>inet_interfaces</b> or $<b>proxy_interfaces</b>.</dd> 
<dt>@<i>domain address</i></dt> 
<dd>Replace other addresses in <i>domain</i> by <i>address</i>. This form has the lowest precedence.</dd>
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
<p>This section describes how the table lookups change when lookups are directed to a TCP-based server. For a description of the TCP client/server lookup protocol, see <b><a href="/docs/linux/man/5-tcp_table/">tcp_table</a></b>(5). This feature is available in Postfix 2.5 and later.</p>
<p>Each lookup operation uses the entire address once. Thus, <i>user@domain</i> mail addresses are not broken up into their <i>user</i> and <i>@domain</i> constituent parts, nor is <i>user+foo</i> broken up into <i>user</i> and <i>foo</i>.</p>
<p>Results are the same as with indexed file lookups.</p> <h2>EXAMPLE</h2>
<pre></pre>
<p>The following shows a generic mapping with an indexed file. When mail is sent to a remote host via SMTP, this replaces <i>his@localdomain.local</i> by his ISP mail address, replaces <i>her@localdomain.local</i> by her ISP mail address, and replaces other local addresses by his ISP account, with an address extension of <i>+local</i> (this example assumes that the ISP supports &quot;+&quot; style address extensions).</p>

<pre>/etc/postfix/main.cf:
    smtp_generic_maps = hash:/etc/postfix/generic
/etc/postfix/generic:
    his@localdomain.local   hisaccount@hisisp.example
    her@localdomain.local   heraccount@herisp.example
    @localdomain.local      hisaccount+local@hisisp.example
</pre><p>Execute the command &quot;<b>postmap /etc/postfix/generic</b>&quot; whenever the table is changed. Instead of <b>hash</b>, some systems use <b>dbm</b> database files. To find out what tables your system supports use the command &quot;<b>postconf</b> <b>-m</b>&quot;.</p><h2>BUGS</h2><p>The table format does not understand quoting conventions.</p> <h2>CONFIGURATION PARAMETERS</h2>
<pre></pre>
<p>The following <b>main.cf</b> parameters are especially relevant. The text below provides only a parameter summary. See <b><a href="/docs/linux/man/5-postconf/">postconf</a></b>(5) for more details including examples.</p>
<dl> 
<dt><b>smtp_generic_maps (empty)</b></dt> 
<dd>Optional lookup tables that perform address rewriting in the Postfix SMTP client, typically to transform a locally valid address into a globally valid address when sending mail across the Internet.</dd> 
<dt><b>propagate_unmatched_extensions (canonical, virtual)</b></dt> 
<dd>What address lookup tables copy an address extension from the lookup key to the lookup result.</dd>
</dl>
<p>Other parameters of interest:</p>
<dl> 
<dt><b>inet_interfaces (all)</b></dt> 
<dd>The local network interface addresses that this mail system receives mail on.</dd> 
<dt><b>proxy_interfaces (empty)</b></dt> 
<dd>The remote network interface addresses that this mail system receives mail on by way of a proxy or network address translation unit.</dd> 
<dt><b>mydestination ($myhostname, localhost.$mydomain, localhost)</b></dt> 
<dd>The list of domains that are delivered via the $local_transport mail delivery transport.</dd> 
<dt><b>myorigin ($myhostname)</b></dt> 
<dd>The domain name that locally-posted mail appears to come from, and that locally posted mail is delivered to.</dd> 
<dt><b>owner_request_special (yes)</b></dt> 
<dd>Enable special treatment for owner-<i>listname</i> entries in the <b><a href="/docs/linux/man/5-aliases/">aliases</a></b>(5) file, and don't split owner-<i>listname</i> and <i>listname</i>-request address localparts when the recipient_delimiter is set to &quot;-&quot;.</dd>
</dl> <h2>SEE ALSO</h2>
<pre>postmap(1), Postfix lookup table manager
postconf(5), configuration parameters
smtp(8), Postfix SMTP client</pre> <h2>README FILES</h2>
<pre></pre>
<p>Use &quot;<b>postconf readme_directory</b>&quot; or &quot;<b>postconf html_directory</b>&quot; to locate this information.</p>
<pre>ADDRESS_REWRITING_README, address rewriting guide
DATABASE_README, Postfix lookup table overview
STANDARD_CONFIGURATION_README, configuration examples</pre> <h2>LICENSE</h2>
<pre></pre>
<p>The Secure Mailer license must be distributed with this software.</p> <h2>HISTORY</h2><p>A genericstable feature appears in the Sendmail MTA.</p>
<p>This feature is available in Postfix 2.2 and later.</p> <h2>AUTHOR(S)</h2>
<pre>Wietse Venema
IBM T.J. Watson Research
P.O. Box 704
Yorktown Heights, NY 10598, USA
Wietse Venema
Google, Inc.
111 8th Avenue
New York, NY 10011, USA</pre>
