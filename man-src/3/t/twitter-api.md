---
title: "Twitter::API(3)"
name: "twitter-api"
section: "3"
letter: "t"
url: "/docs/linux/man/3-twitter-api/"
description: "Twitter::API – A Twitter REST API library for Perl"
---

<p>Twitter::API – A Twitter REST API library for Perl</p> <h2>VERSION</h2>
<p>version 1.0006</p> <h2>SYNOPSIS</h2>
<pre><code>    ### Common usage ###
    use Twitter::API;
    my $client = Twitter::API-&gt;new_with_traits(
        traits              =&gt; 'Enchilada',
        consumer_key        =&gt; $YOUR_CONSUMER_KEY,
        consumer_secret     =&gt; $YOUR_CONSUMER_SECRET,
        access_token        =&gt; $YOUR_ACCESS_TOKEN,
        access_token_secret =&gt; $YOUR_ACCESS_TOKEN_SECRET,
    );
    my $me   = $client-&gt;verify_credentials;
    my $user = $client-&gt;show_user('twitter');
    # In list context, both the Twitter API result and a Twitter::API::Context
    # object are returned.
    my ($r, $context) = $client-&gt;home_timeline({ count =&gt; 200, trim_user =&gt; 1 });
    my $remaning = $context-&gt;rate_limit_remaining;
    my $until    = $context-&gt;rate_limit_reset;
    ### No frills ###
    my $client = Twitter::API-&gt;new(
        consumer_key    =&gt; $YOUR_CONSUMER_KEY,
        consumer_secret =&gt; $YOUR_CONSUMER_SECRET,
    );
    my $r = $client-&gt;get('account/verify_credentials', {
        -token        =&gt; $an_access_token,
        -token_secret =&gt; $an_access_token_secret,
    });
    ### Error handling ###
    use Twitter::API::Util 'is_twitter_api_error';
    use Try::Tiny;
    try {
        my $r = $client-&gt;verify_credentials;
    }
    catch {
        die $_ unless is_twitter_api_error($_);
        # The error object includes plenty of information
        say $_-&gt;http_request-&gt;as_string;
        say $_-&gt;http_response-&gt;as_string;
        say 'No use retrying right away' if $_-&gt;is_permanent_error;
        if ( $_-&gt;is_token_error ) {
            say "There's something wrong with this token."
        }
        if ( $_-&gt;twitter_error_code == 326 ) {
            say "Oops! Twitter thinks you're spam bot!";
        }
    };</code></pre><h2>DESCRIPTION</h2>
<p>Twitter::API provides an interface to the Twitter REST API for perl.</p>
<p>Features:</p>
<ul> <li>full support for all Twitter REST API endpoints</li> <li>not dependent on a new distribution for new endpoint support</li> <li>optionally specify access tokens per API call</li> <li>error handling via an exception object that captures the full request/response context</li> <li>full support for OAuth handshake and Xauth authentication</li>
</ul>
<p>Additional features are available via optional traits:</p>
<ul> <li>convenient methods for API endpoints with simplified argument handling via ApiMethods</li> <li>normalized booleans (Twitter likes 'true' and 'false', except when it doesn't) via NormalizeBooleans</li> <li>automatic decoding of HTML entities via DecodeHtmlEntities</li> <li>automatic retry on transient errors via RetryOnError</li> <li>&quot;the whole enchilada&quot; combines all the above traits via Enchilada</li> <li>app-only (OAuth2) support via AppAuth</li> <li>automatic rate limiting via RateLimiting</li>
</ul>
<p>Some features are provided by separate distributions to avoid additional dependencies most users won't want or need:</p>
<ul> <li>async support via subclass Twitter::API::AnyEvent &lt;https://github.com/semifor/Twitter-API-AnyEvent&gt;</li> <li>inflate API call results to objects via Twitter::API::Trait::InflateObjects &lt;https://github.com/semifor/Twitter-API-Trait-InflateObjects&gt;</li>
</ul> <h2>OVERVIEW</h2> <h3>Migration from Net::Twitter and Net::Twitter::Lite</h3>
<p>Migration support is included to assist users migrating from Net::Twitter and Net::Twitter::Lite. It will be removed from a future release. See Migration for details about migrating your existing Net::Twitter/::Lite applications.</p> <h3>Normal usage</h3>
<p>Normally, you will construct a Twitter::API client with some traits, primarily <b>ApiMethods</b>. It provides methods for each known Twitter API endpoint. Documentation is provided for each of those methods in ApiMethods.</p>
<p>See the list of traits in the &quot;DESCRIPTION&quot; and refer to the documentation for each.</p> <h3>Minimalist usage</h3>
<p>Without any traits, Twitter::API provides access to API endpoints with the get and post methods described below, as well as methods for managing OAuth authentication. API results are simply perl data structures decoded from the JSON responses. Refer to the Twitter API Documentation &lt;https://dev.twitter.com/rest/public&gt; for available endpoints, parameters, and responses.</p> <h3>Twitter API V2 Beta Support</h3>
<p>Twitter intends to replace the current public API, version 1.1, with version 2.</p>
<p>See &lt;https://developer.twitter.com/en/docs/twitter-api/early-access&gt;.</p>
<p>You can use Twitter::API for the V2 beta with the minimalist usage described just above by passing values in the constructor for &quot;api_version&quot; and &quot;api_ext&quot;.</p>

<pre>    my $client = Twitter::API-&gt;new_with_traits(
        api_version =&gt; '2',
        api_ext     =&gt; '',
        %oauth_credentials,
    );
    my $user = $client-&gt;get(&quot;users/by/username/$username&quot;);
</pre>
<p>More complete V2 support is anticipated in a future release.</p> <h2>ATTRIBUTES</h2> <h3>consumer_key, consumer_secret</h3>
<p>Required. Every application has it's own application credentials.</p> <h3>access_token, access_token_secret</h3>
<p>Optional. If provided, every API call will be authenticated with these user credentials. See AppAuth for app-only (OAuth2) support, which does not require user credentials. You can also pass options &quot;-token&quot; and &quot;-token_secret&quot; to specify user credentials on each API call.</p> <h3>api_url</h3>
<p>Optional. Defaults to &quot;https://api.twitter.com&quot;.</p> <h3>upload_url</h3>
<p>Optional. Defaults to &quot;https://upload.twitter.com&quot;.</p> <h3>api_version</h3>
<p>Optional. Defaults to 1.1.</p> <h3>api_ext</h3>
<p>Optional. Defaults to &quot;.json&quot;.</p> <h3>agent</h3>
<p>Optional. Used for both the User-Agent and X-Twitter-Client identifiers. Defaults to &quot;Twitter-API-$VERSION (Perl)&quot;.</p> <h3>timeout</h3>
<p>Optional. Request timeout in seconds. Defaults to 10.</p> <h2>METHODS</h2> <h3>get($url, [ \%args ])</h3>
<p>Issues an HTTP GET request to Twitter. If $url is just a path part, e.g., &quot;account/verify_credentials&quot;, it will be expanded to a full URL by prepending the &quot;api_url&quot;, &quot;api_version&quot; and appending &quot;.json&quot;. A full URL can also be specified, e.g. &quot;https://api.twitter.com/1.1/account/verify_credentials.json&quot;.</p>
<p>This should accommodate any new API endpoints Twitter adds without requiring an update to this module.</p> <h3>post($url, [ \%args ])</h3>
<p>See &quot;get&quot; above, for a discussion $url. For file upload, pass an array reference as described in &lt;https://metacpan.org/pod/distribution/HTTP-Message/lib/HTTP/Request/Common.pm#POST-url-Header-Value-...-Content-content&gt;.</p> <h3>oauth_request_token([ \%args ])</h3>
<p>This is the first step in the OAuth handshake. The only argument expected is &quot;callback&quot;, which defaults to &quot;oob&quot; for PIN based verification. Web applications will pass a callback URL.</p>
<p>Returns a hashref that includes &quot;oauth_token&quot; and &quot;oauth_token_secret&quot;.</p>
<p>See &lt;https://developer.twitter.com/en/docs/basics/authentication/api-reference/request_token&gt;.</p> <h3>oauth_authentication_url(\%args)</h3>
<p>This is the second step in the OAuth handshake. The only required argument is &quot;oauth_token&quot;. Use the value returned by &quot;get_request_token&quot;. Optional arguments: &quot;force_login&quot; and &quot;screen_name&quot; to pre-fill Twitter's authentication form.</p>
<p>See &lt;https://developer.twitter.com/en/docs/basics/authentication/api-reference/authenticate&gt;.</p> <h3>oauth_authorization_url(\%args)</h3>
<p>Identical to &quot;oauth_authentication_url&quot;, but uses authorization flow, rather than authentication flow.</p>
<p>See &lt;https://developer.twitter.com/en/docs/basics/authentication/api-reference/authorize&gt;.</p> <h3>oauth_access_token(\%ags)</h3>
<p>This is the third and final step in the OAuth handshake. Pass the request &quot;token&quot;, request &quot;token_secret&quot; obtained in the &quot;get_request_token&quot; call, and either the PIN number if you used &quot;oob&quot; for the callback value in &quot;get_request_token&quot; or the &quot;verifier&quot; parameter returned in the web callback, as &quot;verfier&quot;.</p>
<p>See &lt;https://developer.twitter.com/en/docs/basics/authentication/api-reference/access_token&gt;.</p> <h3>xauth(\%args)</h3>
<p>Requires per application approval from Twitter. Pass &quot;username&quot; and &quot;password&quot;.</p> <h2>SEE ALSO</h2>
<ul> <li>API::Twitter - Twitter.com API Client</li> <li>AnyEvent::Twitter::Stream - Receive Twitter streaming API in an event loop</li> <li>AnyEvent::Twitter - A thin wrapper for Twitter API using OAuth</li> <li>Mojo::WebService::Twitter - Simple Twitter API client</li> <li>Net::Twitter - Twitter::API's predecessor (also Net::Twitter::Lite)</li>
</ul> <h2>AUTHOR</h2>
<p>Marc Mims &lt;marc@questright.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015-2021 by Marc Mims.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
