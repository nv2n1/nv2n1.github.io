---
title: "Twitter::API::Error(3)"
name: "twitter-api-error"
section: "3"
letter: "t"
url: "/docs/linux/man/3-twitter-api-error/"
description: "Twitter::API::Error – Twitter API exception"
---

<p>Twitter::API::Error – Twitter API exception</p> <h2>VERSION</h2>
<p>version 1.0006</p> <h2>SYNOPSIS</h2>
<pre><code>    use Try::Tiny;
    use Twitter::API;
    use Twitter::API::Util 'is_twitter_api_error';
    my $client = Twitter::API-&gt;new(%options);
    try {
        my $r = $client-&gt;get('account/verify_credentials');
    }
    catch {
        die $_ unless is_twitter_api_error($_);
        warn "Twitter says: ", $_-&gt;twitter_error_text;
    };</code></pre><h2>DESCRIPTION</h2>
<p>Twitter::API dies, throwing a Twitter::API::Error exception when it receives an error. The error object contains information about the error so your code can decide how to respond to various error conditions.</p> <h2>METHODS</h2> <h3>http_request</h3>
<p>Returns the HTTP::Request object used to make the Twitter API call.</p> <h3>http_response</h3>
<p>Returns the HTTP::Response object for the API call.</p> <h3>twitter_error</h3>
<p>Returns the inflated JSON error response from Twitter (if any).</p> <h3>stack_trace</h3>
<p>Returns a Devel::StackTrace object encapsulating the call stack so you can discover, where, in your application the error occurred.</p> <h3>stack_frame</h3>
<p>Delegates to &quot;stack_trace-&gt;frame&quot;. See Devel::StackTrace for details.</p> <h3>next_stack_fram</h3>
<p>Delegates to &quot;stack_trace-&gt;next_frame&quot;. See Devel::StackTrace for details.</p> <h3>error</h3>
<p>Returns a reasonable string representation of the exception. If Twitter returned error information in the form of a JSON body, it is mined for error text. Otherwise, the HTTP response status line is used. The stack frame is mined for the point in your application where the request initiated and appended to the message.</p>
<p>When used in a string context, &quot;error&quot; is called to stringify exception.</p> <h3>twitter_error_code</h3>
<p>Returns the numeric error code returned by Twitter, or 0 if there is none. See &lt;https://developer.twitter.com/en/docs/basics/response-codes&gt; for details.</p> <h3>is_token_error</h3>
<p>Returns true if the error represents a problem with the access token or its Twitter account, rather than with the resource being accessed.</p>
<p>Some Twitter error codes indicate a problem with authentication or the token/secret used to make the API call. For example, the account has been suspended or access to the application revoked by the user. Other error codes indicate a problem with the resource requested. For example, the target account no longer exists.</p>
<p>is_token_error returns true for the following Twitter API errors:</p>
<ul> <li>32: Could not authenticate you</li> <li>64: Your account is suspended and is not permitted to access this feature</li> <li>88: Rate limit exceeded</li> <li>89: Invalid or expired token</li> <li>99: Unable to verify your credentials.</li> <li>135: Could not authenticate you</li> <li>136: You have been blocked from viewing this user's profile.</li> <li>215: Bad authentication data</li> <li>226: This request looks like it might be automated. To protect our users from spam and other malicious activity, we canXt complete this action right now.</li> <li>326: To protect our users from spamX</li>
</ul>
<p>For error 215, Twitter's API documentation says, &quot;Typically sent with 1.1 responses with HTTP code 400. The method requires authentication but it was not presented or was wholly invalid.&quot; In practice, though, this error seems to be spurious, and often succeeds if retried, even with the same tokens.</p>
<p>The Twitter API documentation describes error code 226, but in practice, they use code 326 instead, so we check for both. This error code means the account the tokens belong to has been locked for spam like activity and can't be used by the API until the user takes action to unlock their account.</p>
<p>See Twitter's Error Codes &amp; Responses &lt;https://dev.twitter.com/overview/api/response-codes&gt; documentation for more information.</p> <h3>http_response_code</h3>
<p>Delegates to &quot;http_response-&gt;code&quot;. Returns the HTTP status code of the response.</p> <h3>is_pemanent_error</h3>
<p>Returns true for HTTP status codes representing an error and with values less than 500. Typically, retrying an API call with one of these statuses right away will simply result in the same error, again.</p> <h3>is_temporary_error</h3>
<p>Returns true or HTTP status codes of 500 or greater. Often, these errors indicate a transient condition. Retrying the API call right away may result in success. See the RetryOnError for automatically retrying temporary errors.</p> <h2>AUTHOR</h2>
<p>Marc Mims &lt;marc@questright.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015-2021 by Marc Mims.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
