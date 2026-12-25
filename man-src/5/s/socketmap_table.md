---
title: "socketmap_table(5)"
name: "socketmap_table"
section: "5"
letter: "s"
url: "/docs/linux/man/5-socketmap_table/"
description: "socketmap_table – Postfix socketmap table lookup client"
---

<p>socketmap_table – Postfix socketmap table lookup client</p> <h2>SYNOPSIS</h2>
<pre><code>postmap -q "string" socketmap:inet:host:port:name
postmap -q "string" socketmap:unix:pathname:name
postmap -q - socketmap:inet:host:port:name &lt;inputfile
postmap -q - socketmap:unix:pathname:name &lt;inputfile</code></pre><h2>DESCRIPTION</h2><p>The Postfix mail system uses optional tables for address rewriting or mail routing. These tables are usually in <b>lmdb:</b>, <b>cdb:</b>, <b>hash:</b>, or <b>dbm:</b> format.</p>
<p>The Postfix socketmap client expects TCP endpoint names of the form <b>inet:</b><i>host</i><b>:</b><i>port</i><b>:</b><i>name</i>, or UNIX-domain endpoints of the form <b>unix:</b><i>pathname</i><b>:</b><i>name</i>. In both cases, <i>name</i> specifies the name field in a socketmap client request (see &quot;REQUEST FORMAT&quot; below).</p> <h2>PROTOCOL</h2>
<pre></pre>
<p>Socketmaps use a simple protocol: the client sends one request, and the server sends one reply. Each request and each reply are sent as one netstring object.</p> <h2>REQUEST FORMAT</h2>
<pre></pre>
<p>The socketmap protocol supports only the lookup request. The request has the following form:</p>

<dl> 
<dt><b></b><i>name</i><b> &lt;space&gt; </b><i>key</i></dt> 
<dd>Search the named socketmap for the specified key.</dd>
</dl>
<p>Postfix will not generate partial search keys such as domain names without one or more subdomains, network addresses without one or more least-significant octets, or email addresses without the localpart, address extension or domain portion. This behavior is also found with cidr:, pcre:, and regexp: tables.</p> <h2>REPLY FORMAT</h2>
<pre></pre>
<p>Replies must have the following form:</p>
<dl> 
<dt><b>OK &lt;space&gt; </b><i>data</i></dt> 
<dd>The requested data was found.</dd> 
<dt><b>NOTFOUND &lt;space&gt;</b></dt> 
<dd>The requested data was not found.</dd> 
<dt><b>TEMP &lt;space&gt; </b><i>reason</i></dt> 
 
<dt><b>TIMEOUT &lt;space&gt; </b><i>reason</i></dt> 
 
<dt><b>PERM &lt;space&gt; </b><i>reason</i></dt> 
<dd>The request failed. The reason, if non-empty, is descriptive text.</dd>
</dl> <h2>PROTOCOL LIMITS</h2>
<pre></pre>
<p>The Postfix socketmap client requires that replies are no longer than 100000 bytes (not including the netstring encapsulation). This limit can be changed with the socketmap_max_reply_size configuration parameter (Postfix 3.10 and later).</p>
<p>The Postfix socketmap client enforces a 100s time limit to connect to a socketmap server, to send a request, and to receive a reply. It closes an idle connection after 10s, and closes an active connection after 100s. These limits are not (yet) configurable.</p> <h2>SECURITY</h2>
<pre></pre>
<p>This map cannot be used for security-sensitive information, because neither the connection nor the server are authenticated.</p> <h2>CONFIGURATION PARAMETERS</h2>
<pre></pre>
<dl> 
<dt><b>socketmap_max_reply_size (100000)</b></dt> 
<dd>The maximum allowed reply size from a socketmap server, not including the netstring encapsulation.</dd>
</dl> <h2>SEE ALSO</h2>
<pre>https://cr.yp.to/proto/netstrings.txt, netstring definition
postconf(1), Postfix supported lookup tables
postmap(1), Postfix lookup table manager
regexp_table(5), format of regular expression tables
pcre_table(5), format of PCRE tables
cidr_table(5), format of CIDR tables</pre> <h2>README FILES</h2>
<pre></pre>
<p>Use &quot;<b>postconf readme_directory</b>&quot; or &quot;<b>postconf html_directory</b>&quot; to locate this information.</p>
<pre>DATABASE_README, Postfix lookup table overview</pre> <h2>BUGS</h2><p>The protocol time limits are not yet configurable.</p> <h2>LICENSE</h2>
<pre></pre>
<p>The Secure Mailer license must be distributed with this software.</p> <h2>HISTORY</h2><p>Socketmap support was introduced with Postfix version 2.10.</p>
<p>The socketmap protocol was published with Sendmail v8.13.</p> <h2>AUTHOR(S)</h2>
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
