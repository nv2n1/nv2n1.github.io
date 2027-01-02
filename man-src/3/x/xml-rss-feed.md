---
title: "XML::RSS::Feed(3)"
name: "xml-rss-feed"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-rss-feed/"
description: "XML::RSS::Feed – Persistant XML RSS Encapsulation"
---

<p>XML::RSS::Feed – Persistant XML RSS Encapsulation</p> <h2>VERSION</h2>
<p>2.212</p> <h2>SYNOPSIS</h2>
<p>A quick and dirty non-POE example that uses a blocking sleep. The magic is in the late_breaking_news method that returns only headlines it hasn't seen.</p><pre><code>    use XML::RSS::Feed;
    use LWP::Simple qw(get);
    my $feed = XML::RSS::Feed-&gt;new(
        url    =&gt; "http://www.jbisbee.com/rdf/",
        name   =&gt; "jbisbee",
        delay  =&gt; 10,
        debug  =&gt; 1,
        tmpdir =&gt; "/tmp", # optional caching
    );
    while (1) {
        $feed-&gt;parse(get($feed-&gt;url));
        print $_-&gt;headline . "\n" for $feed-&gt;late_breaking_news;
        sleep($feed-&gt;delay); 
    }</code></pre><p>ATTENTION! - If you want a non-blocking way to watch multiple RSS sources with one process use POE::Component::RSSAggregator.</p><h2>CONSTRUCTOR</h2> <h3>XML::RSS::Feed-&gt;new( url =&gt; $url, name =&gt; $name )</h3>
<dl> 
<dt><b>Required Params</b></dt> 

</dl> <ul> <li><b>name</b> <p>Identifier and hash lookup key for the RSS feed.</p> </li> <li><b>url</b> <p>The URL of the RSS feed</p> </li>
</ul> 
<dl> 
<dt><b>Optional Params</b></dt> 

</dl> <ul> <li><b>delay</b> <p>Number of seconds between updates (defaults to 600)</p> </li> <li><b>tmpdir</b> <p>Directory to keep a cached feed (using Storable) to keep persistance between instances.</p> </li> <li><b>debug</b> <p>Turn debuging on.</p> </li> <li><b>headline_as_id</b> <p>Boolean value to use the headline as the id when URL isn't unique within a feed.</p> </li> <li><b>hlobj</b> <p>A class name sublcassed from XML::RSS::Headline</p> </li> <li><b>max_headlines</b> <p>The max number of headlines to keep. (default is unlimited)</p> </li>
</ul>  <h2>METHODS</h2> <h3>$feed-&gt;parse( $xml_string )</h3>
<p>Pass in a xml string to parse with XML::RSS and then call process to process the results.</p> <h3>$feed-&gt;process( $items, $title, $link )</h3> <h3>$feed-&gt;process( $items, $title )</h3> <h3>$feed-&gt;process( $items )</h3>
<p>Calls <b>pre_process</b>, <b>process_items</b>, <b>post_process</b>, <b>title</b>, and <b>link</b> methods to process the parsed results of an RSS XML feed.</p>
<ul> <li><b>$items</b><b></b> <p>An array of hash refs which will eventually become XML::RSS::Headline objects. Look at XML::RSS::Headline-&gt;<b>new()</b> for acceptable arguments.</p> </li> <li><b>$title</b><b></b> <p>The title of the RSS feed.</p> </li> <li><b>$link</b><b></b> <p>The RSS channel link (normally a URL back to the homepage) of the RSS feed.</p> </li>
</ul> <h3>$feed-&gt;pre_process</h3>
<p>Mark all headlines from previous run as seen.</p> <h3>$feed-&gt;process_items( $items )</h3>
<p>Turn an array refs of hash refs into XML::RSS::Headline objects and added to the internal list of headlines.</p> <h3>$feed-&gt;post_process</h3>
<p>Post process cleanup, cache headlines (if tmpdir), and debug messages.</p> <h3>$feed-&gt;create_headline( %args)</h3>
<p>Create a new XML::RSS::Headline object and add it to the interal list. Check <b>XML::RSS::Headline-&gt;new()</b> for acceptable values for <b>%args</b><b></b>.</p> <h3>$feed-&gt;num_headlines</h3>
<p>Returns the number of headlines for the feed.</p> <h3>$feed-&gt;seen_headline( $id )</h3>
<p>Just a boolean test to see if we've seen a headline or not.</p> <h3>$feed-&gt;headlines</h3>
<p>Returns an array or array reference (based on context) of XML::RSS::Headline objects</p> <h3>$feed-&gt;late_breaking_news</h3>
<p>Returns an array or the number of elements (based on context) of the <b>latest</b> XML::RSS::Headline objects.</p> <h3>$feed-&gt;cache</h3>
<p>If tmpdir is defined the rss info is cached.</p> <h3>$feed-&gt;set_last_updated</h3> <h3>$feed-&gt;set_last_updated( Time::HiRes::time )</h3>
<p>Set the time of when the feed was last processed. If you pass in a value it will be used otherwise calls Time::HiRes::time.</p> <h3>$feed-&gt;last_updated</h3>
<p>The time (in epoch seconds) of when the feed was last processed.</p> <h3>$feed-&gt;last_updated_hires</h3>
<p>The time (in epoch seconds and milliseconds) of when the feed was last processed.</p> <h2>SET/GET ACCESSOR METHODS</h2> <h3>$feed-&gt;title</h3> <h3>$feed-&gt;title( $title )</h3>
<p>The title of the RSS feed.</p> <h3>$feed-&gt;debug</h3> <h3>$feed-&gt;debug( $bool )</h3>
<p>Turn on debugging messages</p> <h3>$feed-&gt;init</h3> <h3>$feed-&gt;init( $bool )</h3>
<p>init is used so that we just load the current headlines and don't return all headlines. in other words we initialize them. Takes a boolean argument.</p> <h3>$feed-&gt;name</h3> <h3>$feed-&gt;name( $name )</h3>
<p>The identifier of an RSS feed.</p> <h3>$feed-&gt;delay</h3> <h3>$feed-&gt;delay( $seconds )</h3>
<p>Number of seconds between updates.</p> <h3>$feed-&gt;link</h3> <h3>$feed-&gt;link( $rss_channel_url )</h3>
<p>The url in the RSS feed with a link back to the site where the RSS feed came from.</p> <h3>$feed-&gt;url</h3> <h3>$feed-&gt;url( $url )</h3>
<p>The url in the RSS feed with a link back to the site where the RSS feed came from.</p> <h3>$feed-&gt;headline_as_id</h3> <h3>$feed-&gt;headline_as_id( $bool )</h3>
<p>Within some RSS feeds the URL may not always be unique, in these cases you can use the headline as the unique id. The id is used to check whether or not a feed is new or has already been seen.</p> <h3>$feed-&gt;hlobj</h3> <h3>$feed-&gt;hlobj( $class )</h3>
<p>Ablity to use a subclass of XML::RSS::Headline. (See Perl Jobs example in XML::RSS::Headline::PerlJobs). This should just be the name of the subclass.</p> <h3>$feed-&gt;tmpdir</h3> <h3>$feed-&gt;tmpdir( $tmpdir )</h3>
<p>Temporay directory to store cached RSS XML between instances for persistance.</p> <h3>$feed-&gt;max_headlines</h3> <h3>$feed-&gt;max_headlines( $integer )</h3>
<p>The maximum number of headlines you'd like to keep track of. (0 means infinate)</p> <h2>DEPRECATED METHODS</h2> <h3>$feed-&gt;failed_to_fetch</h3>
<p>This should was deprecated because, the object shouldn't really know anything about fetching, it just processes the results. This method currently will always return false</p> <h3>$feed-&gt;failed_to_parse</h3>
<p>This method was deprecated because, $feed-&gt;parse now returns a bool value. This method will always return false</p> <h2>AUTHOR</h2>
<p>Jeff Bisbee, &quot;&lt;jbisbee at cpan.org&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-xml-rss-feed at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=XML-RSS-Feed&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc XML::RSS::Feed
</pre>
<p>You can also look for information at:</p>
<ul> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/XML-RSS-Feed&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/XML-RSS-Feed&gt;</p> </li> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=XML-RSS-Feed&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/XML-RSS-Feed&gt;</p> </li>
</ul> <h2>ACKNOWLEDGEMENTS</h2>
<p>Special thanks to Rocco Caputo, Martijn van Beers, Sean Burke, Prakash Kailasa and Randal Schwartz for their help, guidance, patience, and bug reports. Guys thanks for actually taking time to use the code and give good, honest feedback.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2006 Jeff Bisbee, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>XML::RSS::Headline, XML::RSS::Headline::PerlJobs, XML::RSS::Headline::Fark, XML::RSS::Headline::UsePerlJournals, POE::Component::RSSAggregator</p>
