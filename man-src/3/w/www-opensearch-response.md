---
title: "WWW::OpenSearch::Response(3)"
name: "www-opensearch-response"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-opensearch-response/"
description: "WWW::OpenSearch::Response – Encapsulate a response received from an A9 OpenSearch compatible engine"
---

<p>WWW::OpenSearch::Response – Encapsulate a response received from an A9 OpenSearch compatible engine</p> <h2>SYNOPSIS</h2>
<pre><code>    use WWW::OpenSearch;
    
    my $url = "http://bulkfeeds.net/opensearch.xml";
    my $engine = WWW::OpenSearch-&gt;new($url);
    
    # Retrieve page 4 of search results for "iPod"
    my $response = $engine-&gt;search("iPod",{ startPage =&gt; 4 });
    for my $item (@{$response-&gt;feed-&gt;items}) {
        print $item-&gt;{description};
    }
    
    # Retrieve page 3 of results
    $response = $response-&gt;previous_page;
    
    # Retrieve page 5 of results
    $response = $response-&gt;next_page;</code></pre><h2>DESCRIPTION</h2>
<p>WWW::OpenSearch::Response is a module designed to encapsulate a response received from an A9 OpenSearch compatible engine. See http://opensearch.a9.com/spec/1.1/response/ for details.</p> <h2>CONSTRUCTOR</h2> <h3>new( $response )</h3>
<p>Constructs a new instance of WWW::OpenSearch::Response from the WWWW::OpenSearch:Response returned by the search request.</p> <h2>METHODS</h2> <h3>parse_response( )</h3>
<p>Parses the content of the HTTP response using XML::Feed. If successful, parse_feed( ) is also called.</p> <h3>parse_feed( )</h3>
<p>Parses the XML::Feed originally parsed from the HTTP response content. Sets the pager object appropriately.</p> <h3>previous_page( ) / next_page( )</h3>
<p>Performs another search on the parent object, returning a WWW::OpenSearch::Response instance containing the previous/next page of results. If the current response includes a &amp;lt;link rel=&quot;previous/next&quot; href=&quot;...&quot; /&amp;gt; tag, the page will simply be the parsed content of the URL specified by the tag's href attribute. However, if the current response does not include the appropriate link, a new query is constructed using the startPage or startIndex query arguments.</p> <h3>_get_link( $type )</h3>
<p>Gets the href attribute of the first link whose rel attribute is equal to $type.</p> <h2>ACCESSORS</h2> <h3>feed( )</h3> <h3>pager( )</h3> <h2>AUTHOR</h2>
<ul> <li>Tatsuhiko Miyagawa &lt;miyagawa@bulknews.net&gt;</li> <li>Brian Cassidy &lt;bricas@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2005-2013 by Tatsuhiko Miyagawa and Brian Cassidy</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
