---
title: "Twitter::API::Trait::DecodeHtmlEntities(3)"
name: "twitter-api-trait-decodehtmlentities"
section: "3"
letter: "t"
url: "/docs/linux/man/3-twitter-api-trait-decodehtmlentities/"
description: "Twitter::API::Trait::DecodeHtmlEntities – Decode HTML entities in strings"
---

<p>Twitter::API::Trait::DecodeHtmlEntities – Decode HTML entities in strings</p> <h2>VERSION</h2>
<p>version 1.0006</p> <h2>SYNOPSIS</h2>
<pre><code>    use Twitter::API;
    use open qw/:std :utf8/;
    my $client = Twitter::API-&gt;new_with_traits(
        traits =&gt; [ qw/ApiMethods DecodeHtmlEntites/ ],
        %other_options
    );
    my $status = $client-&gt;show_status(801814387723935744);
    say $status-&gt;{text};
    # output:
    # Test DecodeHtmlEntities trait. &lt; &amp; &gt; XX X 'single' "double"
    #
    # output without the DecodeHtmlEntities trait:
    # Test DecodeHtmlEntities trait. &amp;lt; &amp;amp; &amp;gt; XX X 'single' "double"</code></pre><h2>DESCRIPTION</h2>
<p>Twitter has trust issues. They assume you're going to push the text you receive in API responses to a web page without HTML encoding it. But you HTML encode all of your output right? And Twitter's lack of trust has you double encoding entities.</p>
<p>So, include this trait and Twitter::API will decode HTML entities in all of the text returned by the API.</p>
<p>You're welcome.</p> <h2>AUTHOR</h2>
<p>Marc Mims &lt;marc@questright.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015-2021 by Marc Mims.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
