---
title: "Twitter::API::Util(3)"
name: "twitter-api-util"
section: "3"
letter: "t"
url: "/docs/linux/man/3-twitter-api-util/"
description: "Twitter::API::Util – Utilities for working with the Twitter API"
---

<p>Twitter::API::Util – Utilities for working with the Twitter API</p> <h2>VERSION</h2>
<p>version 1.0006</p> <h2>SYNOPSIS</h2>
<pre><code>    use Twitter::API::Util ':all';
    # Given a timestamp in Twitter's text format:
    my $ts = $status-&gt;{created_at}; # "Wed Jun 06 20:07:10 +0000 2012"
    # Convert it UNIX epoch seconds (a Perl "time" value):
    my $time = timestamp_to_time($status-&gt;{created_at});
    # Or a Perl localtime:
    my $utc = timestamp_to_timepiece($status-&gt;{created_at});
    # Or a Perl gmtime:
    my $utc = timestamp_to_gmtime($status-&gt;{created_at});
    # Check to see if an exception is a Twitter::API::Error
    if ( is_twitter_api_error($@) ) {
        warn "Twitter API error: " . $@-&gt;twitter_error_text;
    }</code></pre><h2>DESCRIPTION</h2>
<p>Exports helpful utility functions.</p> <h2>METHODS</h2> <h3>timestamp_to_gmtime</h3>
<p>Returns &quot;gmtime&quot; from a Twitter timestamp string. See &quot;gmtime-EXPR&quot; in perlfunc for details.</p> <h3>timestamp_to_localtime</h3>
<p>Returns &quot;localtime&quot; for a Twitter timestamp string. See &quot;localtime-EXPR&quot; in perlfunc for details.</p> <h3>timestamp_to_time</h3>
<p>Returns a UNIX epoch time for a Twitter timestamp string. See &quot;time&quot; in perlfunc for details.</p> <h3>is_twitter_api_error</h3>
<p>Returns true if the scalar passed to it is a Twitter::API::Error. Otherwise, it returns false.</p> <h2>AUTHOR</h2>
<p>Marc Mims &lt;marc@questright.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015-2021 by Marc Mims.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
