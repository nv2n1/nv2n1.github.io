---
title: "OAuth::Lite2::Server::Context(3)"
name: "oauth-lite2-server-context"
section: "3"
letter: "o"
url: "/docs/linux/man/3-oauth-lite2-server-context/"
description: "OAuth::Lite2::Server::Context – request context object."
---

<p>OAuth::Lite2::Server::Context – request context object.</p> <h2>SYNOPSIS</h2>
<pre><code>    my $context = OAuth::Lite2::Server::Context-&gt;new({
        request      =&gt; $req,
        data_handler =&gt; YourDataHandler-&gt;new,
    });</code></pre><h2>DESCRIPTION</h2>
<p>request context object.</p> <h2>METHODS</h2> <h3>request</h3>
<p>accessor for current Plack::Request object.</p> <h3>data_handler</h3>
<p>accessor for OAuth::Lite2::Server::DataHandler object.</p> <h2>SEE ALSO</h2>
<p>OAuth::Lite2::Server::DataHandler</p> <h2>AUTHOR</h2>
<p>Lyo Kato, &lt;lyo.kato@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2010 by Lyo Kato</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.8 or, at your option, any later version of Perl 5 you may have available.</p>
