---
title: "WebService::YouTube::Feeds(3)"
name: "webservice-youtube-feeds"
section: "3"
letter: "w"
url: "/docs/linux/man/3-webservice-youtube-feeds/"
description: "WebService::YouTube::Feeds – Perl interface to YouTube RSS Feeds"
---

<p>WebService::YouTube::Feeds – Perl interface to YouTube RSS Feeds</p> <h2>VERSION</h2>
<p>This document describes WebService::YouTube::Feeds version 1.0.3</p> <h2>SYNOPSIS</h2>
<pre><code>    use WebService::YouTube::Feeds;
    
    my $feeds = WebService::YouTube::Feeds-&gt;new( { ua =&gt; '...' } );
    
    my @videos = $feeds-&gt;tag($tag);
    my @videos = $feeds-&gt;user($user);
    my @videos = $feeds-&gt;recently_added;
    my @videos = $feeds-&gt;recently_featured;
    my @videos = $feeds-&gt;top_favorites;
    my @videos = $feeds-&gt;top_rated;
    my @videos = $feeds-&gt;most_discussed_month;
    my @videos = $feeds-&gt;most_discussed_today;
    my @videos = $feeds-&gt;most_discussed_week;
    my @videos = $feeds-&gt;top_viewed;
    my @videos = $feeds-&gt;top_viewed_month;
    my @videos = $feeds-&gt;top_viewed_today;
    my @videos = $feeds-&gt;top_viewed_week;</code></pre><h2>DESCRIPTION</h2>
<p>This is a Perl interface to YouTube RSS Feeds.</p>
<p>See <b>About RSS</b> &lt;http://youtube.com/rssls&gt; for details.</p> <h2>SUBROUTINES/METHODS</h2> <h3>new( \%fields )</h3>
<p>Creates and returns a new WebService::YouTube::Feeds object. %fields can contain parameters enumerated in &quot;ACCESSORS&quot; section.</p> <h3>parse_rss($rss)</h3>
<p>Parses RSS and returns the result. $rss should be an object that XML::Simple can understand.</p> <h3>tag( $tag )</h3>
<p>Returns an array of WebService::YouTube::Video object. $tag is a keyword string separated by a space.</p>
<p>See &lt;http://youtube.com/rssls&gt; for details.</p> <h3>user( $user )</h3>
<p>Returns an array of WebService::YouTube::Video object. $user is an username.</p>
<p>See &lt;http://youtube.com/rssls&gt; for details.</p> <h3>recently_added( )</h3>
<p>Returns an array of WebService::YouTube::Video object.</p>
<p>See &lt;http://youtube.com/rssls&gt; for details.</p> <h3>recently_featured( )</h3>
<p>Returns an array of WebService::YouTube::Video object.</p>
<p>See &lt;http://youtube.com/rssls&gt; for details.</p> <h3>top_favorites( )</h3>
<p>Returns an array of WebService::YouTube::Video object.</p>
<p>See &lt;http://youtube.com/rssls&gt; for details.</p> <h3>top_rated( )</h3>
<p>Returns an array of WebService::YouTube::Video object.</p>
<p>See &lt;http://youtube.com/rssls&gt; for details.</p> <h3>most_discussed_month( )</h3>
<p>Returns an array of WebService::YouTube::Video object.</p>
<p>See &lt;http://youtube.com/rssls&gt; for details.</p> <h3>most_discussed_today( )</h3>
<p>Returns an array of WebService::YouTube::Video object.</p>
<p>See &lt;http://youtube.com/rssls&gt; for details.</p> <h3>most_discussed_week( )</h3>
<p>Returns an array of WebService::YouTube::Video object.</p>
<p>See &lt;http://youtube.com/rssls&gt; for details.</p> <h3>top_viewed( )</h3>
<p>Returns an array of WebService::YouTube::Video object.</p>
<p>See &lt;http://youtube.com/rssls&gt; for details.</p> <h3>top_viewed_month( )</h3>
<p>Returns an array of WebService::YouTube::Video object.</p>
<p>See &lt;http://youtube.com/rssls&gt; for details.</p> <h3>top_viewed_today( )</h3>
<p>Returns an array of WebService::YouTube::Video object.</p>
<p>See &lt;http://youtube.com/rssls&gt; for details.</p> <h3>top_viewed_week( )</h3>
<p>Returns an array of WebService::YouTube::Video object.</p>
<p>See &lt;http://youtube.com/rssls&gt; for details.</p> <h3>ACCESSORS</h3>
<p><i>ua</i></p>
<p>LWP::UserAgent object</p>  <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>WebService::YouTube::Feeds requires no configuration files or environment variables.</p> <h2>DEPENDENCIES</h2>
<p>HTTP::Date, LWP::UserAgent, XML::Simple, WebService::YouTube::Util, WebService::YouTube::Video</p> <h2>INCOMPATIBILITIES</h2>
<p>None reported.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>No bugs have been reported.</p>
<p>Please report any bugs or feature requests to &quot;bug-webservice-youtube@rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=WebService-YouTube&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>AUTHOR</h2>
<p>Hironori Yoshida &lt;yoshida@cpan.org&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p>
