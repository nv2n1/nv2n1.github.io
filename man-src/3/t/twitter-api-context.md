---
title: "Twitter::API::Context(3)"
name: "twitter-api-context"
section: "3"
letter: "t"
url: "/docs/linux/man/3-twitter-api-context/"
description: "Twitter::API::Context – Encapsulated state for a request/response"
---

<p>Twitter::API::Context – Encapsulated state for a request/response</p> <h2>VERSION</h2>
<p>version 1.0006</p> <h2>SYNOPSIS</h2>
<pre><code>    my ( $r, $c ) = $client-&gt;verify_credentials;
    say sprintf '%d verify_credentials calls remaining unitl %s',
        $c-&gt;rate_limit_remaining,
        scalar localtime $c-&gt;rate_limit_reset;
    # output:
    74 verify_credentials_calls remaining until Sat Dec  3 22:05:41 2016</code></pre><h2>DESCRIPTION</h2>
<p>The state for every API call is stored in a context object. It is automatically created when a request is initiated and is returned to the caller as the second value in list context. The context includes the HTTP::Request and HTTP::Response objects, a reference to the API return data, and accessor for rate limit information.</p>
<p>A reference to the context is also included in a Twitter::API::Error exception.</p> <h2>METHODS</h2> <h3>http_request</h3>
<p>Returns the HTTP::Request object for the API call.</p> <h3>http_response</h3>
<p>Returns the HTTP::Response object for the API call.</p> <h3>result</h3>
<p>Returns the result data for the API call.</p> <h3>rate_limit</h3>
<p>Every API endpoint has a rate limit. This method returns the rate limit for the endpoint of the API call. See &lt;https://developer.twitter.com/en/docs/basics/rate-limiting&gt; for details.</p> <h3>rate_limit_remaining</h3>
<p>Returns the number of API calls remaining for the endpoint in the current rate limit window.</p> <h3>rate_limit_reset</h3>
<p>Returns the time of the next rate limit window in UTC epoch seconds.</p> <h2>AUTHOR</h2>
<p>Marc Mims &lt;marc@questright.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015-2021 by Marc Mims.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
