---
title: "XML::RSS::Headline::Fark(3)"
name: "xml-rss-headline-fark"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-rss-headline-fark/"
description: "XML::RSS::Headline::Fark – XML::RSS::Headline Example Subclass"
---

<p>XML::RSS::Headline::Fark – XML::RSS::Headline Example Subclass</p> <h2>VERSION</h2>
<p>2.2</p> <h2>SYNOPSIS</h2>
<p>Strip out the extra Fark redirect URL and strip out the various [blahblah] blocks in the headline</p><pre><code>    use XML::RSS::Feed;
    use XML::RSS::Headline::Fark;
    use LWP::Simple qw(get);
    my $feed = XML::RSS::Feed-&gt;new(
        name  =&gt; "fark",
        url   =&gt; "http://www.pluck.com/rss/fark.rss",
        hlobj =&gt; "XML::RSS::Headline::Fark",
    );
    while (1) {
        $feed-&gt;parse(get($feed-&gt;url));
        print $_-&gt;headline . "\n" for $feed-&gt;late_breaking_news;
        sleep($feed-&gt;delay); 
    }</code></pre><p>Here is the before output in #news on irc.perl.org</p><pre><code>    &lt;rssbot&gt;  - [Sad] Elizabeth Edwards diagnosed with breast cancer
    &lt;rssbot&gt;    http://go.fark.com/cgi/fark/go.pl?IDLink=1200026&amp;location=http://www.msnbc.msn.com/id/6408022</code></pre><p>and here is the updated output</p><pre><code>    &lt;rssbot&gt;  - Elizabeth Edwards diagnosed with breast cancer
    &lt;rssbot&gt;    http://www.msnbc.msn.com/id/6408022</code></pre><h2>MUTAITED METHOD</h2>
<dl> 
<dt><b>$headline</b><b>-&gt;item( </b><b>$item</b><b> )</b></dt> 
<dd>Init the object for a parsed RSS item returned by XML::RSS.</dd>
</dl> <h2>AUTHOR</h2>
<p>Jeff Bisbee, &quot;&lt;jbisbee at cpan.org&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-xml-rss-feed at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=XML-RSS-Feed&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc XML::RSS::Headline::Fark
</pre>
<p>You can also look for information at:</p>
<ul> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/XML-RSS-Feed&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/XML-RSS-Feed&gt;</p> </li> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=XML-RSS-Feed&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/XML-RSS-Feed&gt;</p> </li>
</ul> <h2>ACKNOWLEDGEMENTS</h2>
<p>Special thanks to Rocco Caputo, Martijn van Beers, Sean Burke, Prakash Kailasa and Randal Schwartz for their help, guidance, patience, and bug reports. Guys thanks for actually taking time to use the code and give good, honest feedback.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2006 Jeff Bisbee, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>XML::RSS::Feed, XML::RSS::Headline, XML::RSS::Headline::PerlJobs, XML::RSS::Headline::UsePerlJournals, POE::Component::RSSAggregator</p>
