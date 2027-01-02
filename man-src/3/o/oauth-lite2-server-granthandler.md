---
title: "OAuth::Lite2::Server::GrantHandler(3)"
name: "oauth-lite2-server-granthandler"
section: "3"
letter: "o"
url: "/docs/linux/man/3-oauth-lite2-server-granthandler/"
description: "OAuth::Lite2::Server::GrantHandler – base class of each grant_type handler"
---

<p>OAuth::Lite2::Server::GrantHandler – base class of each grant_type handler</p> <h2>SYNOPSIS</h2>
<pre><code>    my $handler = OAuth::Lite2::Server::GrantHandler-&gt;new;
    my $res = $handler-&gt;handle_request( $ctx );</code></pre><h2>METHODS</h2> <h3>new</h3>
<p>Constructor</p> <h3>is_required_client_authentication</h3>
<p>Return whether each grant type requires the client authentication The grant type which are defined in spec require client authentication, but additional grant type may not.</p> <h3>handle_request( $data_handler )</h3>
<p>processes passed OAuth::Lite2::Server::DataHandler, and return hash represents that includes response-parameters.</p>

<pre>    my $res = $handler-&gt;handle_request( $data_handler );
</pre> <h2>SEE ALSO</h2>
<p>OAuth::Lite2::Server::GrantHandlers OAuth::Lite2::Server::GrantHandler::AuthorizationCode OAuth::Lite2::Server::GrantHandler::Password OAuth::Lite2::Server::GrantHandler::RefreshToken OAuth::Lite2::Server::GrantHandler::GroupingRefreshToken OAuth::Lite2::Server::GrantHandler::ServerState</p> <h2>AUTHOR</h2>
<p>Ryo Ito, &lt;ritou.06@gmail.com&gt;</p>
<p>Lyo Kato, &lt;lyo.kato@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2010 by Lyo Kato</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.8 or, at your option, any later version of Perl 5 you may have available.</p>
