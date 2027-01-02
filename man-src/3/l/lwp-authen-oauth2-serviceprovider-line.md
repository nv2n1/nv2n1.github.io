---
title: "LWP::Authen::OAuth2::ServiceProvider::Line(3)"
name: "lwp-authen-oauth2-serviceprovider-line"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lwp-authen-oauth2-serviceprovider-line/"
description: "LWP::Authen::OAuth2::ServiceProvider::Line – Access Line OAuth2 API v2"
---

<p>LWP::Authen::OAuth2::ServiceProvider::Line – Access Line OAuth2 API v2</p> <h2>VERSION</h2>
<p>version 0.20</p> <h2>SYNOPSIS</h2>
<pre><code>    my $oauth2 = LWP::Authen::OAuth2-&gt;new(
        service_provider =&gt; 'Line',
        redirect_uri     =&gt; 'http://example.com/',
        client_id        =&gt; 'line_client_id'      # Retrieved from https://developers.line.me/
        client_secret    =&gt; 'line_client_secret'  # Retrieved from https://developers.line.me/
    );
    my $url = $oauth2-&gt;authorization_url(state =&gt; $state);
    # ... Send user to authorization URL and get authorization $code ...
    $oauth2-&gt;request_tokens(code =&gt; $code);
    # Simple requests
    # User Info
    my $profile       = $oauth2-&gt;make_api_call('profile');
    my $userId        = $profile-&gt;{userId};
    my $displayName   = $profile-&gt;{displayName};
    my $pictureUrl    = $profile-&gt;{pictureUrl};
    my $statusMessage = $profile-&gt;{statusMessage};
    # Refresh
    $oauth2-&gt;refresh_access_token();
    # More complex requests...
    # Verify
    # Manually send the request using the internal user agent - see explanation in "Line API Documentation" below.
    my $access_token_str = $oauth2-&gt;access_token-&gt;access_token;
    my $res = $oauth2-&gt;user_agent-&gt;post($oauth2-&gt;api_url_base.'oauth/verify' =&gt; { access_token =&gt; $access_token_str });
    my $content = eval { decode_json($res-&gt;content) };
    my $scope      = $content-&gt;{scope};
    my $client_id  = $content-&gt;{client_id};
    my $expires_in = $content-&gt;{expires_in};
    # Revoke
    # Look up the internal refresh token - see explanation in "Line API Documentation" below.
    my $refresh_token_str = $oauth2-&gt;access_token-&gt;refresh_token;
    $oauth2-&gt;post($oauth2-&gt;api_url_base.'oauth/revoke' =&gt; { refresh_token =&gt; $refresh_token_str });</code></pre><h2>REGISTERING</h2>
<p>Individual users must have an account created with the Line application &lt;https://line.me/download&gt;. In order to log in with OAuth2, users must register their email address. Device-specific instructions can be found on the Line support site &lt;https://help.line.me/&gt;.</p>
<p>API clients can follow the Line Login &lt;https://developers.line.me/line-login/overview&gt; documentation to set up the OAuth2 credentials.</p> <h2>Line API Documentation</h2>
<p>See the Line Social REST API Reference &lt;https://devdocs.line.me/en/#how-to-use-the-apis&gt;.</p>
<p>As of writing, there are two simple API calls: &quot;profile&quot; and &quot;refresh&quot;.</p>
<p>There are also &quot;verify&quot; and &quot;revoke&quot; endpoints, which require a bit more work.</p>
<dl> 
<dt>&quot;verify&quot;</dt> 
<dd>&quot;verify&quot; is designed for verifying pre-existing access tokens. Instead of using the &quot;Authorization&quot; header, this endpoint expects the access token to be form-urlencoded in the request body. Because of this, it's necessary to get access to the internal access token string to send in the request body. The LWP::Authen::OAuth2::ServiceProvider::Line::AccessToken token class used by this service provider provides the &quot;access_token&quot; accessor for this purpose. <p>The server seems to ignore the &quot;Authorization&quot; header for this request, so including it is probably not a problem. If you want to avoid sending the access token in the header, it's necessary to manually construct the request and decode the response.</p> <p>See &quot;SYNOPSIS&quot; for usage examples.</p> </dd> 
<dt>&quot;revoke&quot;</dt> 
<dd>&quot;revoke&quot; requires the refresh token to be form-urlencoded in the request body. Because of this, it's necessary to get access to the internal refresh token string to send in the request body. The LWP::Authen::OAuth2::ServiceProvider::Line::AccessToken token class used by this service provider provides the &quot;refresh_token&quot; accessor for this purpose. See &quot;SYNOPSYS&quot; for usage examples.</dd>
</dl> <h2>Refresh timing</h2>
<p>Line access tokens can be refreshed at any time up until 10 days after the access token expires. The LWP::Authen::OAuth2::ServiceProvider::Line::AccessToken token class used by this service provider extends the &quot;should_refresh&quot; method for this purpose, causing &quot;$oauth2-&gt;should_refresh()&quot; to return false if this 10-day period has lapsed.</p> <h2>AUTHOR</h2>
<p>Adam Millerchip, &quot;&lt;adam at millerchip.net&gt;&quot;</p> <h2>AUTHORS</h2>
<ul> <li>Ben Tilly, &lt;btilly at gmail.com&gt;</li> <li>Thomas Klausner &lt;domm@plix.at&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 - 2022 by Ben Tilly, Rent.com, Thomas Klausner.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
