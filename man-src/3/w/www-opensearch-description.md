---
title: "WWW::OpenSearch::Description(3)"
name: "www-opensearch-description"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-opensearch-description/"
description: "WWW::OpenSearch::Description – Encapsulate an OpenSearch Description provided by an A9 OpenSearch compatible engine"
---

<p>WWW::OpenSearch::Description – Encapsulate an OpenSearch Description provided by an A9 OpenSearch compatible engine</p> <h2>SYNOPSIS</h2>
<pre><code>    use WWW::OpenSearch;
    
    my $url = "http://bulkfeeds.net/opensearch.xml";
    my $engine = WWW::OpenSearch-&gt;new($url);
    my $description = $engine-&gt;description;
    
    my $format   = $description-&gt;Format;   # or $description-&gt;format
    my $longname = $description-&gt;LongName; # or $description-&gt;longname</code></pre><h2>DESCRIPTION</h2>
<p>WWW::OpenSearch::Description is a module designed to encapsulate an OpenSearch Description provided by an A9 OpenSearch compatible engine. See http://opensearch.a9.com/spec/1.1/description/ for details.</p> <h2>CONSTRUCTOR</h2> <h3>new( [ $xml ] )</h3>
<p>Constructs a new instance of WWW::OpenSearch::Description. If scalar parameter $xml is provided, data will be automatically loaded from it using load( $xml ).</p> <h2>METHODS</h2> <h3>load( $xml )</h3>
<p>Loads description data by parsing provided argument using XML::LibXML.</p> <h3>urls( )</h3>
<p>Return all of the urls associated with this description in an array.</p> <h3>get_best_url( )</h3>
<p>Attempts to retrieve the best URL associated with this description, based on the following content types (from most preferred to least preferred):</p>
<ul> <li>application/atom+xml</li> <li>application/rss+xml</li> <li>text/xml</li>
</ul> <h3>get_url_by_type( $type )</h3>
<p>Retrieves the first WWW::OpenSearch::URL associated with this description whose type is equal to $type.</p> <h2>ACCESSORS</h2> <h3>version( )</h3> <h3>ns( )</h3> <h3>AdultContent( )</h3> <h3>Attribution( )</h3> <h3>Contact( )</h3> <h3>Description( )</h3> <h3>Developer( )</h3> <h3>Format( )</h3> <h3>InputEncoding( )</h3> <h3>Image( )</h3> <h3>Language( )</h3> <h3>LongName( )</h3> <h3>OutputEncoding( )</h3> <h3>Query( )</h3> <h3>SampleSearch( )</h3> <h3>ShortName( )</h3> <h3>SyndicationRight( )</h3> <h3>Tags( )</h3> <h3>Url( )</h3> <h2>AUTHOR</h2>
<ul> <li>Tatsuhiko Miyagawa &lt;miyagawa@bulknews.net&gt;</li> <li>Brian Cassidy &lt;bricas@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2005-2013 by Tatsuhiko Miyagawa and Brian Cassidy</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
