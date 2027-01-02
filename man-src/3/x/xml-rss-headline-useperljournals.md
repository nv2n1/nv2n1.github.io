---
title: "XML::RSS::Headline::UsePerlJournals(3)"
name: "xml-rss-headline-useperljournals"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-rss-headline-useperljournals/"
description: "XML::RSS::Headline::UsePerlJournals – XML::RSS::Headline Example Subclass"
---

<p>XML::RSS::Headline::UsePerlJournals – XML::RSS::Headline Example Subclass</p> <h2>VERSION</h2>
<p>2.2</p> <h2>SYNOPSIS</h2>
<pre><code>You can also subclass XML::RSS::Headline to tweak the rss content to your liking. In this example. I change the headline to remove the date/time and add the Use Perl Journal author's ID. Also in this use Perl; rss feed you get the actual link to the journal entry, rather than the link just to the user's journal. (meaning that the journal URLs contain the entry's ID)
    use XML::RSS::Feed;
    use XML::RSS::Headline::UsePerlJournals;
    use LWP::Simple qw(get);
    my $feed = XML::RSS::Feed-&gt;new(
        name  =&gt; "useperljournals",
        hlobj =&gt; "XML::RSS::Headline::UsePerlJournals",
        delay =&gt; 60,
        url   =&gt; "http://use.perl.org/search.pl?tid=&amp;query=&amp;" 
                 . "author=&amp;op=journals&amp;content_type=rss",
    );
    while (1) {
        $feed-&gt;parse(get($feed-&gt;url));
        print $_-&gt;headline . "\n" for $feed-&gt;late_breaking_news;
        sleep($feed-&gt;delay); 
    }
Here is the output from rssbot on irc.perl.org in channel #news (which uses these modules)
    &lt;rssbot&gt;  + [pudge] New Cool Journal RSS Feeds at use Perl;
    &lt;rssbot&gt;    http://use.perl.org/~pudge/journal/21884</code></pre><h2>MUTAITED METHOD</h2> <h3>$headline-&gt;item( $item )</h3>
<p>Init the object for a parsed RSS item returned by XML::RSS.</p> <h2>AUTHOR</h2>
<p>Jeff Bisbee, &quot;&lt;jbisbee at cpan.org&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-xml-rss-feed at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=XML-RSS-Feed&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc XML::RSS::Headline::UsePerlJournals
</pre>
<p>You can also look for information at:</p>
<ul> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/XML-RSS-Feed&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/XML-RSS-Feed&gt;</p> </li> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=XML-RSS-Feed&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/XML-RSS-Feed&gt;</p> </li>
</ul> <h2>ACKNOWLEDGEMENTS</h2>
<p>Special thanks to Rocco Caputo, Martijn van Beers, Sean Burke, Prakash Kailasa and Randal Schwartz for their help, guidance, patience, and bug reports. Guys thanks for actually taking time to use the code and give good, honest feedback.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2006 Jeff Bisbee, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>XML::RSS::Feed, XML::RSS::Headline, XML::RSS::Headline::PerlJobs, XML::RSS::Headline::Fark, POE::Component::RSSAggregator</p>
