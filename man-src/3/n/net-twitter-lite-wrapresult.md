---
title: "Net::Twitter::Lite::WrapResult(3)"
name: "net-twitter-lite-wrapresult"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-twitter-lite-wrapresult/"
description: "Net::Twitter::Lite::WrapResult – Wrap the HTTP response and Twitter result"
---

<p>Net::Twitter::Lite::WrapResult – Wrap the HTTP response and Twitter result</p> <h2>VERSION</h2>
<p>version 0.12008</p> <h2>SYNOPSIS</h2>
<pre><code>    use Net::Twitter::Lite::WithAPIv1_1;
    my $nt = Net::Twitter::Lite::WithAPIv1_1-&gt;new(
        consumer_key        =&gt; $consumer_key,
        consumer_secret     =&gt; $consumer_secret,
        access_token        =&gt; $access_token,
        access_token_secret =&gt; $access_token_secret,
        wrap_result         =&gt; 1,
    );
    my $r = $nt-&gt;verify_credentials;
    my $http_response        = $r-&gt;http_response;
    my $twitter_result       = $r-&gt;result;
    my $rate_limit_remaining = $r-&gt;rate_limit_remaining;</code></pre><h2>DESCRIPTION</h2>
<p>Often, the result of a Twitter API call, inflated from the JSON body of the HTTP response does not contain all the information you need. Twitter includes meta data, such as rate limiting information, in HTTP response headers. This object wraps both the inflated Twitter result and the HTTP response giving the caller full access to all the meta data. It also provides accessors for the rate limit information.</p> <h2>METHODS</h2>
<dl> 
<dt>new($twitter_result, $http_response)</dt> 
<dd>Constructs an object wrapping the Twitter result and HTTP response.</dd> 
<dt>result</dt> 
<dd>Returns the inflated Twitter API result.</dd> 
<dt>http_response</dt> 
<dd>Returns the HTTP::Response object for the API call.</dd> 
<dt>rate_limit</dt> 
<dd>Returns the rate limit, per 15 minute window, for the API endpoint called. Returns undef if no suitable rate limit header is available.</dd> 
<dt>rate_limit_remaining</dt> 
<dd>Returns the calls remaining in the current 15 minute window for the API endpoint called. Returns undef if no suitable header is available.</dd> 
<dt>rate_limit_reset</dt> 
<dd>Returns the unix epoch time time of the next 15 minute window, i.e., when the rate limit will be reset, for the API endpoint called. Returns undef if no suitable header is available.</dd>
</dl> <h2>AUTHOR</h2>
<p>Marc Mims &lt;marc@questright.com&gt;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright (c) 2014 Marc Mims &lt;marc@questright.com&gt;</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as perl itself.</p>
