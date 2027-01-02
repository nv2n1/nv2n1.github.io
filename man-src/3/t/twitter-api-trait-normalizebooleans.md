---
title: "Twitter::API::Trait::NormalizeBooleans(3)"
name: "twitter-api-trait-normalizebooleans"
section: "3"
letter: "t"
url: "/docs/linux/man/3-twitter-api-trait-normalizebooleans/"
description: "Twitter::API::Trait::NormalizeBooleans – Normalize Booleans"
---

<p>Twitter::API::Trait::NormalizeBooleans – Normalize Booleans</p> <h2>VERSION</h2>
<p>version 1.0006</p> <h2>SYNOPSIS</h2>
<pre><code>    use Twitter::API;
    my $client = Twitter::API-&gt;new_with_traits(
        traits =&gt; [ qw/ApiMethods NormalizeBooleans/ ],
        %other_new_options
    );
    my ( $r, $c ) = $client-&gt;home_timeline({ trim_user =&gt; 1 });
    say $c-&gt;http_request-&gt;uri;
    # output:
    https://api.twitter.com/1.1/statuses/home_timeline.json?trim_user=true</code></pre><h2>DESCRIPTION</h2>
<p>Twitter has a strange concept of boolean values. Usually, the API accepts &quot;t&quot;, &quot;true&quot;, or 1 for true. Sometimes it accepts &quot;f&quot;, &quot;false&quot;, or 0 for false. But then you have strange cases like the &quot;include_email&quot; parameter used for authorized applications by the &quot;verify_credentials&quot; endpoint. It only accepts &quot;true&quot;. Worse, for some boolean values, passing &quot;f&quot;, &quot;false&quot;, or 0 all work as if you passed &quot;true&quot;. For those values, false means not including the parameter at all.</p>
<p>So, this trait attempts to normalize booleans by transforming any perl truthy value to the Twitter API's preference, &quot;true&quot;. It transforms falsey values to &quot;false&quot;. And then it removes false parameters that the API always treats as true.</p>
<p>You're welcome.</p> <h2>AUTHOR</h2>
<p>Marc Mims &lt;marc@questright.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015-2021 by Marc Mims.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
