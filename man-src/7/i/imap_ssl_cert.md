---
title: "imap_ssl_cert(7)"
name: "imap_ssl_cert"
section: "7"
letter: "i"
url: "/docs/linux/man/7-imap_ssl_cert/"
description: "imap_ssl_cert – connects to an IMAP server using SSL and saves the server certificate into a .pem file"
---

<p>imap_ssl_cert – connects to an IMAP server using SSL and saves the server certificate into a .pem file</p> <h2>SYNOPSIS</h2>
<pre><code> imap_ssl_cert -H imap.server.com &gt; server_ca_file.pem
 imap_ssl_cert -?
 imap_ssl_cert --help</code></pre><h2>DEPENDENCIES</h2>
<p>This utility requires the following perl modules to be installed:</p>
<p>Getopt::Long Mail::IMAPClient IO::Socket::SSL Net::SSLeay</p> <h2>OPTIONS</h2>
<dl> 
<dt>--timeout &lt;seconds&gt;</dt> 
<dd>Abort with critical status if it takes longer than &lt;seconds&gt; to connect to the IMAP server. Default is 60 seconds. The difference between timeout and critical is that, with the default settings, if it takes 45 seconds to connect to the server then the connection will succeed but the plugin will return CRITICAL because it took longer than 30 seconds. Also known as: -t &lt;seconds&gt;</dd> 
<dt>--hostname &lt;server&gt;</dt> 
<dd>Address or name of the IMAP server. Examples: mail.server.com, localhost, 192.168.1.100 Also known as: -H &lt;server&gt;</dd> 
<dt>--port &lt;number&gt;</dt> 
<dd>Service port on the IMAP server. Default is 143. If you use SSL, default is 993. Also known as: -p &lt;number&gt;</dd> 
<dt>--verbose</dt> 
<dd>Display additional information. Useful for troubleshooting. <p>Also known as: -v</p> </dd> 
<dt>--version</dt> 
<dd>Display plugin version and exit. Also known as: -V</dd> 
<dt>--help</dt> 
<dd>Display this documentation and exit. Also known as: -h</dd> 
<dt>--usage</dt> 
<dd>Display a short usage instruction and exit.</dd>
</dl> <h2>EXAMPLES</h2> <h3>Print the server's SSL certificate chain</h3>
<pre> $ perl imap_ssl_cert.pl -H imap.server.com &gt; ca_file.pem
 $ cat ca_file.pem
 -----BEGIN CERTIFICATE-----
 MIID1zCCAr+gAwIBAgIQPr3bVk0SkuXygjxgA7EVGDANBgkqhkiG9w0BAQUFADA8
 [...snip...]
 0FF4warjskrfqaVtWeIV58LJheaM4cPJkc2M
 -----END CERTIFICATE-----
 $ openssl x509 -in ca_file.pem -text
</pre> <h2>SEE ALSO</h2>
<p>http://en.wikipedia.org/wiki/X.509 http://en.wikipedia.org/wiki/Privacy_Enhanced_Mail http://tools.ietf.org/html/rfc1422 http://search.cpan.org/~mikem/Net-SSLeay-1.42/lib/Net/SSLeay.pm http://search.cpan.org/~plobbes/Mail-IMAPClient-3.29/lib/Mail/IMAPClient.pod</p> <h2>CHANGES</h2>
<pre> Fri Nov 11 03:38:13 AST 2011
 + version 0.1
</pre> <h2>AUTHOR</h2>
<p>Jonathan Buhacoff &lt;jonathan@buhacoff.net&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<pre> Copyright (C) 2011 Jonathan Buhacoff
 This program is free software; you can redistribute it and/or modify
 it under the terms of the GNU General Public License as published by
 the Free Software Foundation; either version 3 of the License, or
 (at your option) any later version.
 This program is distributed in the hope that it will be useful,
 but WITHOUT ANY WARRANTY; without even the implied warranty of
 MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
 GNU General Public License for more details.
 You should have received a copy of the GNU General Public License
 along with this program.  If not, see &lt;http://www.gnu.org/licenses/&gt;.
 http://www.gnu.org/licenses/gpl.txt
</pre>
