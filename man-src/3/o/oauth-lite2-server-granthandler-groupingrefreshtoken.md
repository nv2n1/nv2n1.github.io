---
title: "OAuth::Lite2::Server::GrantHandler::GroupingRefreshToken(3)"
name: "oauth-lite2-server-granthandler-groupingrefreshtoken"
section: "3"
letter: "o"
url: "/docs/linux/man/3-oauth-lite2-server-granthandler-groupingrefreshtoken/"
description: "OAuth::Lite2::Server::GrantHandler::GroupingRefreshToken – handler for 'grouping-refresh-token' grant_type request"
---

<p>OAuth::Lite2::Server::GrantHandler::GroupingRefreshToken – handler for 'grouping-refresh-token' grant_type request</p> <h2>SYNOPSIS</h2>
<pre><code>    my $handler = OAuth::Lite2::Server::GrantHandler::GroupingRefreshToken-&gt;new;
    my $res = $handler-&gt;handle_request( $data_handler );</code></pre><h2>DESCRIPTION</h2>
<p>handler for 'grouping-refresh-token' grant_type request.</p> <h2>METHODS</h2> <h3>handle_request( $req )</h3>
<p>See OAuth::Lite2::Server::GrantHandler document.</p> <h2>AUTHOR</h2>
<p>Lyo Kato, &lt;lyo.kato@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2010 by Lyo Kato</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.8 or, at your option, any later version of Perl 5 you may have available.</p>
