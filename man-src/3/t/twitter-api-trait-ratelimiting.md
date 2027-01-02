---
title: "Twitter::API::Trait::RateLimiting(3)"
name: "twitter-api-trait-ratelimiting"
section: "3"
letter: "t"
url: "/docs/linux/man/3-twitter-api-trait-ratelimiting/"
description: "Twitter::API::Trait::RateLimiting – Automatically sleep as needed to handle rate limiting"
---

<p>Twitter::API::Trait::RateLimiting – Automatically sleep as needed to handle rate limiting</p> <h2>VERSION</h2>
<p>version 1.0006</p> <h2>SYNOPSIS</h2>
<pre><code>    use Twitter::API;
    my $client = Twitter::API-&gt;new_with_options(
        traits =&gt; [ qw/ApiMethods RateLimiting/ ],
        %other_options,
    );
    # Use $client as normal</code></pre><h2>DESCRIPTION</h2>
<p>Twitter's API implements rate limiting in a 15-minute window, and will serve up an HTTP 429 error if the rate limit is exceeded for a window. Applying this trait will give Twitter::API the ability to automatically sleep as much as is needed and then retry a request instead of simply throwing an exception.</p> <h2>ATTRIBUTES</h2> <h3>rate_limit_sleep_code</h3>
<p>A coderef, called to implement sleeping. It takes a single parameter - the number of seconds to sleep. The default implementation is:</p>

<pre>    sub { sleep shift }
</pre> <h2>SEE ALSO</h2>
<p>&lt;https://developer.twitter.com/en/docs/basics/rate-limiting&gt;</p> <h2>AUTHOR</h2>
<p>Marc Mims &lt;marc@questright.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015-2021 by Marc Mims.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
