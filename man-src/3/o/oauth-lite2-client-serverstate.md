---
title: "OAuth::Lite2::Client::ServerState(3)"
name: "oauth-lite2-client-serverstate"
section: "3"
letter: "o"
url: "/docs/linux/man/3-oauth-lite2-client-serverstate/"
description: "OAuth::Lite2::Client::ServerState – Class represents server-state response"
---

<p>OAuth::Lite2::Client::ServerState – Class represents server-state response</p> <h2>SYNOPSIS</h2>
<pre><code>    my $t = $client-&gt;get_server_state( ... );
    $t-&gt;server_state;
    $t-&gt;expires_in;</code></pre><h2>DESCRIPTION</h2>
<p>Class represents server-state response</p> <h2>ACCESSORS</h2> <h3>server_state</h3>
<p>server_state string</p> <h3>expires_in</h3>
<p>Seconds to expires</p> <h2>AUTHOR</h2>
<p>Ryo Ito, &lt;ritou.06@gmail.com&gt;</p>
<p>Lyo Kato, &lt;lyo.kato@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2010 by Lyo Kato</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.8 or, at your option, any later version of Perl 5 you may have available.</p>
