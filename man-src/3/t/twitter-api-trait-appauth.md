---
title: "Twitter::API::Trait::AppAuth(3)"
name: "twitter-api-trait-appauth"
section: "3"
letter: "t"
url: "/docs/linux/man/3-twitter-api-trait-appauth/"
description: "Twitter::API::Trait::AppAuth – App-only (OAuth2) Authentication"
---

<p>Twitter::API::Trait::AppAuth – App-only (OAuth2) Authentication</p> <h2>VERSION</h2>
<p>version 1.0006</p> <h2>SYNOPSIS</h2>
<pre><code>    use Twitter::API;
    my $client = Twitter::API-&gt;new_with_traits(
        traits =&gt; [ qw/ApiMethods AppAuth/ ]);
    my $r = $client-&gt;oauth2_token;
    # return value is hash ref:
    # { token_type =&gt; 'bearer', access_token =&gt; 'AA...' }
    my $token = $r-&gt;{access_token};
    # you can use the token explicitly with the -token argument:
    my $user = $client-&gt;show_user('twitter_api', { -token =&gt; $token });
    # or you can set the access_token attribute to use it implicitly
    $client-&gt;access_token($token);
    my $user = $client-&gt;show_user('twitterapi');
    # to revoke a token
    $client-&gt;invalidate_token($token);
    # if you revoke the token stored in the access_token attribute, clear it:
    $client-&gt;clear_access_token;</code></pre><h2>METHODS</h2> <h3>oauth2_token</h3>
<p>Call the &quot;oauth2/token&quot; endpoint to get a bearer token. The token is not stored in Twitter::API's state. If you want that, set the &quot;access_token&quot; attribute with the returned token.</p>
<p>See &lt;https://developer.twitter.com/en/docs/basics/authentication/api-reference/token&gt; for details.</p> <h3>invalidate_token($token)</h3>
<p>Calls the &quot;oauth2/invalidate_token&quot; endpoint to revoke a token. See &lt;https://developer.twitter.com/en/docs/basics/authentication/api-reference/invalidate_token&gt; for details.</p> <h2>AUTHOR</h2>
<p>Marc Mims &lt;marc@questright.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015-2021 by Marc Mims.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
