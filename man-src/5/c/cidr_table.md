---
title: "cidr_table(5)"
name: "cidr_table"
section: "5"
letter: "c"
url: "/docs/linux/man/5-cidr_table/"
description: "cidr_table – format of Postfix CIDR tables"
---

<p>cidr_table – format of Postfix CIDR tables</p> <h2>SYNOPSIS</h2>
<pre><code>postmap -q "string" cidr:/etc/postfix/filename
postmap -q - cidr:/etc/postfix/filename &lt;inputfile</code></pre><h2>DESCRIPTION</h2><p>The Postfix mail system uses optional lookup tables. These tables are usually in <b>lmdb:</b>, <b>cdb:</b>, <b>hash:</b>, or <b>dbm:</b> format.</p>
<p>Alternatively, lookup tables can be specified in CIDR (Classless Inter-Domain Routing) form. In this case, each input is compared against a list of patterns. When a match is found, the corresponding result is returned and the search is terminated.</p>
<p>To find out what types of lookup tables your Postfix system supports use the &quot;<b>postconf -m</b>&quot; command.</p>
<p>To test lookup tables, use the &quot;<b>postmap -q</b>&quot; command as described in the SYNOPSIS above.</p> <h2>TABLE FORMAT</h2>
<pre></pre>
<p>The general form of a Postfix CIDR table is:</p>
<dl> 
<dt><i>pattern result</i></dt> 
<dd>When a search string matches the specified <i>pattern</i>, use the corresponding <i>result</i> value. The <i>pattern</i> must be in <i>network/prefix</i> or <i>network_address</i> form (see ADDRESS PATTERN SYNTAX below).</dd> 
<dt><b>!</b><i>pattern result</i></dt> 
<dd>When a search string does not match the specified <i>pattern</i>, use the specified <i>result</i> value. The <i>pattern</i> must be in <i>network/prefix</i> or <i>network_address</i> form (see ADDRESS PATTERN SYNTAX below). <p>This feature is available in Postfix 3.2 and later.</p> </dd> 
<dt><b>if </b><i>pattern</i></dt> 
 
<dt><b>endif</b></dt> 
<dd>When a search string matches the specified <i>pattern</i>, match that search string against the patterns between <b>if</b> and <b>endif</b>. The <i>pattern</i> must be in <i>network/prefix</i> or <i>network_address</i> form (see ADDRESS PATTERN SYNTAX below). The <b>if</b>..<b>endif</b> can nest. <p>Note: do not prepend whitespace to text between <b>if</b>..<b>endif</b>.</p> <p>This feature is available in Postfix 3.2 and later.</p> </dd> 
<dt><b>if !</b><i>pattern</i></dt> 
 
<dt><b>endif</b></dt> 
<dd>When a search string does not match the specified <i>pattern</i>, match that search string against the patterns between <b>if</b> and <b>endif</b>. The <i>pattern</i> must be in <i>network/prefix</i> or <i>network_address</i> form (see ADDRESS PATTERN SYNTAX below). The <b>if</b>..<b>endif</b> can nest. <p>Note: do not prepend whitespace to text between <b>if</b>..<b>endif</b>.</p> <p>This feature is available in Postfix 3.2 and later.</p> </dd> 
<dt>blank lines and comments</dt> 
<dd>Empty lines and whitespace-only lines are ignored, as are lines whose first non-whitespace character is a `#'.</dd> 
<dt>multi-line text</dt> 
<dd>A logical line starts with non-whitespace text. A line that starts with whitespace continues a logical line.</dd>
</dl> <h2>TABLE SEARCH ORDER</h2>
<pre></pre>
<p>Patterns are applied in the order as specified in the table, until a pattern is found that matches the search string.</p> <h2>ADDRESS PATTERN SYNTAX</h2>
<pre></pre>
<p>Postfix CIDR tables are pattern-based. A pattern is either a <i>network_address</i> which requires an exact match, or a <i>network_address/prefix_length</i> where the <i>prefix_length</i> part specifies the length of the <i>network_address</i> prefix that must be matched (the other bits in the <i>network_address</i> part must be zero).</p>
<p>An IPv4 network address is a sequence of four decimal octets separated by &quot;.&quot;, and an IPv6 network address is a sequence of three to eight hexadecimal octet pairs separated by &quot;:&quot; or &quot;::&quot;, where the latter is short-hand for a sequence of one or more all-zero octet pairs. The pattern 0.0.0.0/0 matches every IPv4 address, and ::/0 matches every IPv6 address. IPv6 support is available in Postfix 2.2 and later.</p>
<p>Before comparisons are made, lookup keys and table entries are converted from string to binary. Therefore, IPv6 patterns will be matched regardless of leading zeros (a leading zero in an IPv4 address octet indicates octal notation).</p>
<p>Note: address information may be enclosed inside &quot;[]&quot; but this form is not required.</p> <h2>INLINE SPECIFICATION</h2>
<pre></pre>
<p>The contents of a table may be specified in the table name (Postfix 3.7 and later). The basic syntax is:</p>

<pre>main.cf:
    <i>parameter</i> <b>= .. cidr:{ { </b><i>rule-1</i><b> }, { </b><i>rule-2</i><b> } .. } ..</b>
master.cf:
    <b>.. -o { </b><i>parameter</i> <b>= .. cidr:{ { </b><i>rule-1</i><b> }, { </b><i>rule-2</i><b> } .. } .. } ..</b></pre>
<p>Postfix recursively expands any <i>$parametername</i> instances in the above parameter value, ignores whitespace after '{' and before '}', and writes each <i>rule</i> as one text line to an in-memory file:</p>

<pre>in-memory file:
    rule-1
    rule-2
    ..</pre>
<p>Postfix parses the result as if it is a file in /etc/postfix.</p>
<p>Note: if a rule contains <b>$</b>, specify <b>$$</b> to keep Postfix from trying to do <i>$name</i> expansion as it evaluates a parameter value.</p> <h2>EXAMPLE SMTPD ACCESS MAP</h2>
<pre>/etc/postfix/main.cf:
    smtpd_client_restrictions = ... cidr:/etc/postfix/client.cidr ...
/etc/postfix/client.cidr:
    # Rule order matters. Put more specific allowlist entries
    # before more general denylist entries.
    192.168.1.1             OK
    192.168.0.0/16          REJECT
    2001:db8::1             OK
    2001:db8::/32           REJECT</pre> <h2>SEE ALSO</h2>
<pre>postmap(1), Postfix lookup table manager
regexp_table(5), format of regular expression tables
pcre_table(5), format of PCRE tables</pre> <h2>README FILES</h2>
<pre></pre>
<p>Use &quot;<b>postconf readme_directory</b>&quot; or &quot;<b>postconf html_directory</b>&quot; to locate this information.</p>
<pre>DATABASE_README, Postfix lookup table overview</pre> <h2>HISTORY</h2><p>CIDR table support was introduced with Postfix version 2.1.</p> <h2>AUTHOR(S)</h2>
<pre>The CIDR table lookup code was originally written by:
Jozsef Kadlecsik
KFKI Research Institute for Particle and Nuclear Physics
POB. 49
1525 Budapest, Hungary
Adopted and adapted by:
Wietse Venema
IBM T.J. Watson Research
P.O. Box 704
Yorktown Heights, NY 10598, USA
Wietse Venema
Google, Inc.
111 8th Avenue
New York, NY 10011, USA</pre>
