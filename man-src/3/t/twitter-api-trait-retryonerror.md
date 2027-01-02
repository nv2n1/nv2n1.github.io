---
title: "Twitter::API::Trait::RetryOnError(3)"
name: "twitter-api-trait-retryonerror"
section: "3"
letter: "t"
url: "/docs/linux/man/3-twitter-api-trait-retryonerror/"
description: "Twitter::API::Trait::RetryOnError – Automatically retry API calls on error"
---

<p>Twitter::API::Trait::RetryOnError – Automatically retry API calls on error</p> <h2>VERSION</h2>
<p>version 1.0006</p> <h2>SYNOPSIS</h2>
<pre><code>    use Twitter::API;
    my $client = Twitter::API-&gt;new_with_options(
        traits =&gt; [ qw/ApiMethods RetryOnError/ ],
        %other_optons
    );
    my $statuses = $client-&gt;home_timeline;</code></pre><h2>DESCRIPTION</h2>
<p>With this trait applied, Twitter::API automatically retries API calls that result in an HTTP status code of 500 or greater. These errors often indicate a temporary problem, either on Twitter's end, locally, or somewhere in between. By default, it retries up to 5 times. The initial retry is delayed by 250ms. Additional retries double the delay time until the maximum delay is reached (default: 4 seconds). Twitter::API throws a &quot;Twitter::API::Error&quot; exception when it receives a permanent error (HTTP status code below 500), or the maximum number of retries has been reached.</p>
<p>For non-blocking applications, set a suitable &quot;retry_delay_code&quot; callback. This attribute can also be used to provided retry logging.</p> <h2>ATTRIBUTES</h2> <h3>initial_retry_delay</h3>
<p>Amount of time to delay before the initial retry. Specified in fractional seconds. Default: 0.25 (250ms).</p> <h3>max_retry_delay</h3>
<p>Maximum delay between retries, specified in fractional seconds. Default: 4.0.</p> <h3>retry_delay_multiplier</h3>
<p>After the initial delay, the delay time is multiplied by this factor to progressively back off allowing more time for the transient condition to resolve. However, the delay never exceeds &quot;max_retry_delay&quot;. Default: 2.0.</p> <h3>max_retries</h3>
<p>Maximum number of times to retry on error. Default: 5.</p> <h3>retry_delay_code</h3>
<p>A coderef, called to implement a delay. It takes a single parameter, the number of seconds to delay. E.g., 0.25. The default implementation is simply:</p>

<pre>    sub { Time::HiRes::sleep(shift) }
</pre> <h2>AUTHOR</h2>
<p>Marc Mims &lt;marc@questright.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015-2021 by Marc Mims.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
