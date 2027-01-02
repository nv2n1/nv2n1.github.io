---
title: "XML::RSS::Headline(3)"
name: "xml-rss-headline"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-rss-headline/"
description: "XML::RSS::Headline – Persistant XML RSS Encapsulation"
---

<p>XML::RSS::Headline – Persistant XML RSS Encapsulation</p> <h2>VERSION</h2>
<p>2.2</p> <h2>SYNOPSIS</h2>
<p>Headline object to encapsulate the headline/URL combination of a RSS feed. It provides a unique id either by way of the URL or by doing an MD5 checksum on the headline (when URL uniqueness fails).</p><h2>CONSTRUCTOR</h2> <h3>XML::RSS::Headline-&gt;new( headline =&gt; $headline, url =&gt; $url )</h3> <h3>XML::RSS::Headline-&gt;new( item =&gt; $item )</h3>
<p>A XML::RSS::Headline object can be initialized either with headline/url or with a parse XML::RSS item structure. The argument 'headline_as_id' is optional and takes a boolean as its value.</p> <h2>METHODS</h2> <h3>$headline-&gt;id</h3>
<p>The id is our unique identifier for a headline/url combination. Its how we can keep track of which headlines we have seen before and which ones are new. The id is either the URL or a MD5 checksum generated from the headline text (if <b>$headline</b><b>-&gt;headline_as_id</b> is true);</p> <h3>$headline-&gt;multiline_headline</h3>
<p>This method returns the headline as either an array or array reference based on context. It splits headline on newline characters into the array.</p> <h3>$headline-&gt;item( $item )</h3>
<p>Init the object for a parsed RSS item returned by XML::RSS.</p> <h3>$headline-&gt;set_first_seen</h3> <h3>$headline-&gt;set_first_seen( <b>Time::HiRes::time()</b> )</h3>
<p>Set the time of when the headline was first seen. If you pass in a value it will be used otherwise calls <b>Time::HiRes::time()</b>.</p> <h3>$headline-&gt;first_seen</h3>
<p>The time (in epoch seconds) of when the headline was first seen.</p> <h3>$headline-&gt;first_seen_hires</h3>
<p>The time (in epoch seconds and milliseconds) of when the headline was first seen.</p> <h2>GET/SET ACCESSOR METHODS</h2> <h3>$headline-&gt;headline</h3> <h3>$headline-&gt;headline( $headline )</h3>
<p>The rss headline/title. HTML::Entities::decode_entities is used when the headline is set. (not sure why XML::RSS doesn't do this)</p> <h3>$headline-&gt;url</h3> <h3>$headline-&gt;url( $url )</h3>
<p>The rss link/url. URI-&gt;canonical is called to attempt to normalize the URL</p> <h3>$headline-&gt;description</h3> <h3>$headline-&gt;description( $description )</h3>
<p>The description of the RSS headline.</p> <h3>$headline-&gt;headline_as_id</h3> <h3>$headline-&gt;headline_as_id( $bool )</h3>
<p>A bool value that determines whether the URL will be the unique identifier or the if an MD5 checksum of the RSS title will be used instead. (when the URL doesn't provide absolute uniqueness or changes within the RSS feed)</p>
<p>This is used in extreme cases when URLs aren't always unique to new healines (Use Perl Journals) and when URLs change within a RSS feed (www.debianplanet.org / debianplanet.org / search.cpan.org,search.cpan.org:80)</p> <h3>$headline-&gt;timestamp</h3> <h3>$headline-&gt;timestamp( <b>Time::HiRes::time()</b> )</h3>
<p>A high resolution timestamp that is set using <b>Time::HiRes::time()</b> when the object is created.</p> <h2>AUTHOR</h2>
<p>Jeff Bisbee, &quot;&lt;jbisbee at cpan.org&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-xml-rss-feed at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=XML-RSS-Feed&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc XML::RSS::Headline
</pre>
<p>You can also look for information at:</p>
<ul> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/XML-RSS-Feed&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/XML-RSS-Feed&gt;</p> </li> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=XML-RSS-Feed&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/XML-RSS-Feed&gt;</p> </li>
</ul> <h2>ACKNOWLEDGEMENTS</h2>
<p>Special thanks to Rocco Caputo, Martijn van Beers, Sean Burke, Prakash Kailasa and Randal Schwartz for their help, guidance, patience, and bug reports. Guys thanks for actually taking time to use the code and give good, honest feedback.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2006 Jeff Bisbee, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>XML::RSS::Feed, XML::RSS::Headline::PerlJobs, XML::RSS::Headline::Fark, XML::RSS::Headline::UsePerlJournals, POE::Component::RSSAggregator</p>
