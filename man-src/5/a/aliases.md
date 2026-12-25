---
title: "aliases(5)"
name: "aliases"
section: "5"
letter: "a"
url: "/docs/linux/man/5-aliases/"
description: "aliases – Postfix local alias database format"
---

<p>aliases – Postfix local alias database format</p> <h2>SYNOPSIS</h2>
<pre><code></code></pre><p>newaliases</p><p>postalias -q name [file-type]:[file-name]</p><h2>DESCRIPTION</h2><p>The optional <b><a href="/docs/linux/man/5-aliases/">aliases</a></b>(5) table (alias_maps) redirects mail for local recipients. The redirections are processed by the Postfix <b><a href="/docs/linux/man/8-local/">local</a></b>(8) delivery agent. This table is always searched with an email address localpart (no domain portion).</p>
<p>This is unlike <b><a href="/docs/linux/man/5-virtual/">virtual</a></b>(5) aliasing (virtual_alias_maps) which applies to all recipients: <a href="/docs/linux/man/8-local/">local</a>(8), virtual, and remote, and which is implemented by the <b><a href="/docs/linux/man/8-cleanup/">cleanup</a></b>(8) daemon. That table is often searched with a full email address (including domain).</p>
<p>Normally, the <b><a href="/docs/linux/man/5-aliases/">aliases</a></b>(5) table is specified as a text file that serves as input to the <b><a href="/docs/linux/man/1-postalias/">postalias</a></b>(1) command to create an indexed file for fast lookup. The location of this file is system-dependent. This text will use <b>/path/to/aliases</b>.</p>
<p>Execute the command &quot;<b>newaliases</b> to rebuild the indexed file after changing the text file. Execute &quot;<b>postalias -q</b> <b></b><i>name</i><b> /path/to/aliases</b>&quot; to query a default-type indexed file, or execute &quot;<b>postalias -q </b><i>name</i><b></b> <b></b><i>type</i><b>:/path/to/aliases</b>&quot; to specify an explicit type.</p>
<p>The default indexed file type is configured with the default_database_type parameter. Depending on the platform this may be one of lmdb:, cdb:, hash:, or dbm: (without the trailing ':').</p>
<p>When the table is provided via other means such as NIS, LDAP or SQL, the same lookups are done as for ordinary indexed files. Managing such databases is outside the scope of Postfix.</p>
<p>Alternatively, the table can be provided as a regular-expression map where patterns are given as regular expressions. In this case, the lookups are done in a slightly different way as described below under &quot;REGULAR EXPRESSION TABLES&quot;.</p>
<p>Users can control delivery of their own mail by setting up <b>.forward</b> files in their home directory. Lines in per-user <b>.forward</b> files have the same syntax as the right-hand side of <b><a href="/docs/linux/man/5-aliases/">aliases</a></b>(5) entries.</p>
<p>The format of the alias database input file is as follows:</p>
<ul> <li>An alias definition has the form  <pre>     <i>name</i>: <i>value1</i>, <i>value2</i>, <i>...</i></pre> </li> <li>Empty lines and whitespace-only lines are ignored, as are lines whose first non-whitespace character is a `#'.</li> <li>A logical line starts with non-whitespace text. A line that starts with whitespace continues a logical line.</li>
</ul>
<p>The <i>name</i> is a local address (no domain part). Use double quotes when the name contains any special characters such as whitespace, `#', `:', or `@'. The <i>name</i> is folded to lowercase, in order to make database lookups case insensitive.</p>
<p>In addition, when an alias exists for <b>owner-</b><i>name</i>, this will override the envelope sender address, so that delivery diagnostics are directed to <b>owner-</b><i>name</i>, instead of the originator of the message (for details, see <b>owner_request_special</b>, <b>expand_owner_alias</b> and <b>reset_owner_alias</b>). This is typically used to direct delivery errors to the maintainer of a mailing list, who is in a better position to deal with mailing list delivery problems than the originator of the undelivered mail.</p>
<p>The <i>value</i> contains one or more of the following:</p>
<dl> 
<dt><i>address</i></dt> 
<dd>Mail is forwarded to <i>address</i>, which is compatible with the RFC 822 standard.</dd> 
<dt><i>/file/name</i></dt> 
<dd>Mail is appended to <i>/file/name</i>. For details on how a file is written see the sections &quot;EXTERNAL FILE DELIVERY&quot; and &quot;DELIVERY RIGHTS&quot; in the <b><a href="/docs/linux/man/8-local/">local</a></b>(8) documentation. Delivery is not limited to regular files. For example, to dispose of unwanted mail, deflect it to <b>/dev/null</b>.</dd> 
<dt>|<i>command</i></dt> 
<dd>Mail is piped into <i>command</i>. Commands that contain special characters, such as whitespace, should be enclosed between double quotes. For details on how a command is executed see &quot;EXTERNAL COMMAND DELIVERY&quot; and &quot;DELIVERY RIGHTS&quot; in the <b><a href="/docs/linux/man/8-local/">local</a></b>(8) documentation. <p>When the command fails, a limited amount of command output is mailed back to the sender. The file <b>/usr/include/sysexits.h</b> defines the expected exit status codes. For example, use <b>&quot;|exit 67&quot;</b> to simulate a &quot;user unknown&quot; error, and <b>&quot;|exit 0&quot;</b> to implement an expensive black hole.</p> </dd> 
<dt><b>:include:</b><i>/file/name</i></dt> 
<dd>Mail is sent to the destinations listed in the named file. Lines in <b>:include:</b> files have the same syntax as the right-hand side of <b><a href="/docs/linux/man/5-aliases/">aliases</a></b>(5) entries. <p>A destination can be any destination that is described in this manual page. However, delivery to &quot;|<i>command</i>&quot; and <i>/file/name</i> is disallowed by default. To enable, edit the <b>allow_mail_to_commands</b> and <b>allow_mail_to_files</b> configuration parameters.</p> </dd>
</dl> <h2>ADDRESS EXTENSION</h2>
<pre></pre>
<p>When alias database search fails, and the recipient localpart contains the optional recipient delimiter (e.g., <i>user+foo</i>), the search is repeated for the unextended address (e.g., <i>user</i>).</p>
<p>The <b>propagate_unmatched_extensions</b> parameter controls whether an unmatched address extension (<i>+foo</i>) is propagated to the result of table lookup.</p> <h2>CASE FOLDING</h2>
<pre></pre>
<p>The <a href="/docs/linux/man/8-local/">local</a>(8) delivery agent always folds the search string to lowercase before database lookup.</p> <h2>REGULAR EXPRESSION TABLES</h2>
<pre></pre>
<p>This section describes how the table lookups change when the table is given in the form of regular expressions. For a description of regular expression lookup table syntax, see <b><a href="/docs/linux/man/5-regexp_table/">regexp_table</a></b>(5) or <b><a href="/docs/linux/man/5-pcre_table/">pcre_table</a></b>(5). NOTE: these formats do not use &quot;:&quot; at the end of a pattern.</p>
<p>Each regular expression is applied to the entire search string. Thus, a search string <i>user+foo</i> is not broken up into <i>user</i> and <i>foo</i>.</p>
<p>Regular expressions are applied in the order as specified in the table, until a regular expression is found that matches the search string.</p>
<p>Lookup results are the same as with indexed file lookups. For security reasons there is no support for <b>$1</b>, <b>$2</b> etc. substring interpolation.</p> <h2>SECURITY</h2>
<pre></pre>
<p>The <b><a href="/docs/linux/man/8-local/">local</a></b>(8) delivery agent disallows regular expression substitution of $1 etc. in <b>alias_maps</b>, because that would open a security hole.</p>
<p>The <b><a href="/docs/linux/man/8-local/">local</a></b>(8) delivery agent will silently ignore requests to use the <b><a href="/docs/linux/man/8-proxymap/">proxymap</a></b>(8) server within <b>alias_maps</b>. Instead it will open the table directly. Before Postfix version 2.2, the <b><a href="/docs/linux/man/8-local/">local</a></b>(8) delivery agent will terminate with a fatal error.</p> <h2>CONFIGURATION PARAMETERS</h2>
<pre></pre>
<p>The following <b>main.cf</b> parameters are especially relevant. The text below provides only a parameter summary. See <b><a href="/docs/linux/man/5-postconf/">postconf</a></b>(5) for more details including examples.</p>
<dl> 
<dt><b>alias_database (see 'postconf -d' output)</b></dt> 
<dd>The alias databases for <b><a href="/docs/linux/man/8-local/">local</a></b>(8) delivery that are updated with &quot;<b>newaliases</b>&quot; or with &quot;<b>sendmail -bi</b>&quot;.</dd> 
<dt><b>alias_maps (see 'postconf -d' output)</b></dt> 
<dd>Optional lookup tables that are searched only with an email address localpart (no domain) and that apply only to <b><a href="/docs/linux/man/8-local/">local</a></b>(8) recipients; this is unlike virtual_alias_maps that are often searched with a full email address (including domain) and that apply to all recipients: <b><a href="/docs/linux/man/8-local/">local</a></b>(8), virtual, and remote.</dd> 
<dt><b>allow_mail_to_commands (alias, forward)</b></dt> 
<dd>Restrict <b><a href="/docs/linux/man/8-local/">local</a></b>(8) mail delivery to external commands.</dd> 
<dt><b>allow_mail_to_files (alias, forward)</b></dt> 
<dd>Restrict <b><a href="/docs/linux/man/8-local/">local</a></b>(8) mail delivery to external files.</dd> 
<dt><b>expand_owner_alias (no)</b></dt> 
<dd>When delivering to an alias &quot;<i>aliasname</i>&quot; that has an &quot;owner-<i>aliasname</i>&quot; companion alias, set the envelope sender address to the expansion of the &quot;owner-<i>aliasname</i>&quot; alias.</dd> 
<dt><b>propagate_unmatched_extensions (canonical, virtual)</b></dt> 
<dd>What address lookup tables copy an address extension from the lookup key to the lookup result.</dd> 
<dt><b>owner_request_special (yes)</b></dt> 
<dd>Enable special treatment for owner-<i>listname</i> entries in the <b><a href="/docs/linux/man/5-aliases/">aliases</a></b>(5) file, and don't split owner-<i>listname</i> and <i>listname</i>-request address localparts when the recipient_delimiter is set to &quot;-&quot;.</dd> 
<dt><b>recipient_delimiter (empty)</b></dt> 
<dd>The set of characters that can separate an email address localpart, user name, or a .forward file name from its extension.</dd>
</dl>
<p>Available in Postfix version 2.3 and later:</p>
<dl> 
<dt><b>frozen_delivered_to (yes)</b></dt> 
<dd>Update the <b><a href="/docs/linux/man/8-local/">local</a></b>(8) delivery agent's idea of the Delivered-To: address (see prepend_delivered_header) only once, at the start of a delivery attempt; do not update the Delivered-To: address while expanding aliases or .forward files.</dd>
</dl> <h2>STANDARDS</h2>
<pre>RFC 822 (ARPA Internet Text Messages)</pre> <h2>SEE ALSO</h2>
<pre>local(8), local delivery agent
newaliases(1), create/update alias database
postalias(1), create/update alias database
postconf(5), configuration parameters</pre> <h2>README FILES</h2>
<pre></pre>
<p>Use &quot;<b>postconf readme_directory</b>&quot; or &quot;<b>postconf html_directory</b>&quot; to locate this information.</p>
<pre>DATABASE_README, Postfix lookup table overview</pre> <h2>LICENSE</h2>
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
