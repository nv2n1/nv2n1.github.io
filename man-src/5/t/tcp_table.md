---
title: "tcp_table(5)"
name: "tcp_table"
section: "5"
letter: "t"
url: "/docs/linux/man/5-tcp_table/"
description: "tcp_table – Postfix client/server table lookup protocol"
---

<p>tcp_table – Postfix client/server table lookup protocol</p> <h2>SYNOPSIS</h2>
<pre><code>postmap -q "string" tcp:host:port
postmap -q - tcp:host:port &lt;inputfile</code></pre><h2>DESCRIPTION</h2><p>The Postfix mail system uses optional tables for address rewriting or mail routing. These tables are usually in <b>lmdb:</b>, <b>cdb:</b>, <b>hash:</b>, or <b>dbm:</b> format.</p>
<p>Alternatively, table lookups can be directed to a TCP server. To test lookup tables, use the &quot;<b>postmap -q</b>&quot; command as described in the SYNOPSIS above.</p> <h2>PROTOCOL DESCRIPTION</h2>
<pre></pre>
<p>The TCP map class implements a very simple protocol: the client sends a request, and the server sends one reply. Requests and replies are sent as one line of ASCII text, terminated by the ASCII newline character. Request and reply parameters (see below) are separated by whitespace.</p>
<p>Send and receive operations must complete in 100 seconds.</p> <h2>REQUEST FORMAT</h2>
<pre></pre>
<p>The tcp_table protocol supports only the lookup request. The request has the following form:</p>
<dl> 
<dt><b>get</b> SPACE <i>key</i> NEWLINE</dt> 
<dd>Look up data under the specified key.</dd>
</dl>
<p>Postfix will not generate partial search keys such as domain names without one or more subdomains, network addresses without one or more least-significant octets, or email addresses without the localpart, address extension or domain portion. This behavior is also found with cidr:, pcre:, and regexp: tables.</p> <h2>REPLY FORMAT</h2>
<pre></pre>
<p>Each reply specifies a status code and text. Replies must be no longer than 4096 characters including the newline terminator.</p>
<dl> 
<dt><b>500</b> SPACE <i>text</i> NEWLINE</dt> 
<dd>In case of a lookup request, the requested data does not exist. The text describes the nature of the problem.</dd> 
<dt><b>400</b> SPACE <i>text</i> NEWLINE</dt> 
<dd>This indicates an error condition. The text describes the nature of the problem. The client should retry the request later.</dd> 
<dt><b>200</b> SPACE <i>text</i> NEWLINE</dt> 
<dd>The request was successful. In the case of a lookup request, the text contains an encoded version of the requested data.</dd>
</dl> <h2>ENCODING</h2>
<pre></pre>
<p>In request and reply parameters, the character %, each non-printing character, and each whitespace character must be replaced by %XX, where XX is the corresponding ASCII hexadecimal character value. The hexadecimal codes can be specified in any case (upper, lower, mixed).</p>
<p>The Postfix client always encodes a request. The server may omit the encoding as long as the reply is guaranteed to not contain the % or NEWLINE character.</p> <h2>SECURITY</h2>
<pre></pre>
<p>Do not use TCP lookup tables for security critical purposes. The client-server connection is not protected and the server is not authenticated.</p> <h2>BUGS</h2><p>Only the lookup method is currently implemented.</p>
<p>The client does not hang up when the connection is idle for a long time.</p> <h2>SEE ALSO</h2>
<pre>postmap(1), Postfix lookup table manager
regexp_table(5), format of regular expression tables
pcre_table(5), format of PCRE tables
cidr_table(5), format of CIDR tables</pre> <h2>README FILES</h2>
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
