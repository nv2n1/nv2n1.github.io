---
title: "OAuth::Lite2::Server::GrantHandlers(3)"
name: "oauth-lite2-server-granthandlers"
section: "3"
letter: "o"
url: "/docs/linux/man/3-oauth-lite2-server-granthandlers/"
description: "OAuth::Lite2::Server::GrantHandlers – store of handlers for each grant_type."
---

<p>OAuth::Lite2::Server::GrantHandlers – store of handlers for each grant_type.</p> <h2>SYNOPSIS</h2>
<pre><code>    my $handler = OAuth::Lite2::Server::GrantHandlers-&gt;get_handler( $grant_type );
    $handler-&gt;handle_request( $ctx );</code></pre><h2>DESCRIPTION</h2>
<p>store of handlers for each grant_type.</p> <h2>METHODS</h2> <h3>add_handler( $grant_type, $handler )</h3>
<p>add GrantHandler instance</p> <h3>get_handler( $grant_type )</h3>
<p>get GrantHandler instance</p> <h2>SEE ALSO</h2>
<p>OAuth::Lite2::Server::GrantHandler OAuth::Lite2::Server::GrantHandler::AuthorizationCode OAuth::Lite2::Server::GrantHandler::ClientCredentials OAuth::Lite2::Server::GrantHandler::Password OAuth::Lite2::Server::GrantHandler::RefreshToken OAuth::Lite2::Server::GrantHandler::GroupingRefreshToken OAuth::Lite2::Server::GrantHandler::ServerState OAuth::Lite2::Server::GrantHandler::ExternalService</p> <h2>AUTHOR</h2>
<p>Ryo Ito, &lt;ritou.06@gmail.com&gt;</p>
<p>Lyo Kato, &lt;lyo.kato@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2010 by Lyo Kato</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.8 or, at your option, any later version of Perl 5 you may have available.</p>
