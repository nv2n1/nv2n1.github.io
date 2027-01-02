---
title: "OAuth::Lite2::Client::Token(3)"
name: "oauth-lite2-client-token"
section: "3"
letter: "o"
url: "/docs/linux/man/3-oauth-lite2-client-token/"
description: "OAuth::Lite2::Client::Token – Class represents access-token response"
---

<p>OAuth::Lite2::Client::Token – Class represents access-token response</p> <h2>SYNOPSIS</h2>
<pre><code>    my $t = $client-&gt;get_access_token( ... );
    $t-&gt;access_token;
    $t-&gt;expires_in;
    $t-&gt;refresh_token;
    $t-&gt;scope;</code></pre><h2>DESCRIPTION</h2>
<p>Class represents access-token response</p> <h2>ACCESSORS</h2> <h3>access_token</h3>
<p>The access token issued by the authorization serve</p> <h3>expires_in</h3>
<p>The lifetime in seconds of the access token</p> <h3>refresh_token</h3>
<p>The refresh token, which can be used to obtain new access tokens using the same authorization grant</p> <h3>scope</h3>
<p>The scope of the access token</p> <h3>access_token_secret</h3>
<p>DEPRECATED.</p> <h2>AUTHOR</h2>
<p>Lyo Kato, &lt;lyo.kato@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2010 by Lyo Kato</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.8 or, at your option, any later version of Perl 5 you may have available.</p>
