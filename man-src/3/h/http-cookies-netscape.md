---
title: "HTTP::Cookies::Netscape(3)"
name: "http-cookies-netscape"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-cookies-netscape/"
description: "HTTP::Cookies::Netscape – Access to Netscape cookies files"
---

<p>HTTP::Cookies::Netscape – Access to Netscape cookies files</p> <h2>VERSION</h2>
<p>version 6.12</p> <h2>SYNOPSIS</h2>
<pre><code> use LWP;
 use HTTP::Cookies::Netscape;
 $cookie_jar = HTTP::Cookies::Netscape-&gt;new(
   file =&gt; "c:/program files/netscape/users/ZombieCharity/cookies.txt",
 );
 my $browser = LWP::UserAgent-&gt;new;
 $browser-&gt;cookie_jar( $cookie_jar );</code></pre><h2>DESCRIPTION</h2>
<p>This is a subclass of &quot;HTTP::Cookies&quot; that reads (and optionally writes) Netscape/Mozilla cookie files.</p>
<p>See the documentation for HTTP::Cookies.</p> <h2>CAVEATS</h2>
<p>Please note that the Netscape/Mozilla cookie file format can't store all the information available in the Set-Cookie2 headers, so you will probably lose some information if you save in this format.</p>
<p>At time of writing, this module seems to work fine with Mozilla Phoenix/Firebird.</p> <h2>SEE ALSO</h2>
<p>HTTP::Cookies::Microsoft</p> <h2>AUTHOR</h2>
<p>Gisle Aas &lt;gisle@activestate.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2002 by Gisle Aas.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
