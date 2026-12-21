---
title: "Net::HTTPS(3)"
name: "net-https"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-https/"
description: "Net::HTTPS – Low-level HTTP over SSL/TLS connection (client)"
---

<p>Net::HTTPS – Low-level HTTP over SSL/TLS connection (client)</p> <h2>VERSION</h2>
<p>version 6.24</p> <h2>DESCRIPTION</h2>
<p>The &quot;Net::HTTPS&quot; is a low-level HTTP over SSL/TLS client. The interface is the same as the interface for &quot;Net::HTTP&quot;, but the constructor takes additional parameters as accepted by IO::Socket::SSL. The &quot;Net::HTTPS&quot; object is an &quot;IO::Socket::SSL&quot; too, which makes it inherit additional methods from that base class.</p>
<p>For historical reasons this module also supports using &quot;Net::SSL&quot; (from the Crypt-SSLeay distribution) as its SSL driver and base class. This base is automatically selected if available and &quot;IO::Socket::SSL&quot; isn't. You might also force which implementation to use by setting $Net::HTTPS::SSL_SOCKET_CLASS before loading this module. If not set this variable is initialized from the &quot;PERL_NET_HTTPS_SSL_SOCKET_CLASS&quot; environment variable.</p> <h2>ENVIRONMENT</h2>
<p>You might set the &quot;PERL_NET_HTTPS_SSL_SOCKET_CLASS&quot; environment variable to the name of the base SSL implementation (and Net::HTTPS base class) to use. The default is &quot;IO::Socket::SSL&quot;. Currently the only other supported value is &quot;Net::SSL&quot;.</p> <h2>SEE ALSO</h2>
<p>Net::HTTP, IO::Socket::SSL</p> <h2>AUTHOR</h2>
<p>Gisle Aas &lt;gisle@activestate.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2001 by Gisle Aas.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
