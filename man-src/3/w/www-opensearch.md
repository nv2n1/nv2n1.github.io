---
title: "WWW::OpenSearch(3)"
name: "www-opensearch"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-opensearch/"
description: "WWW::OpenSearch – Search A9 OpenSearch compatible engines"
---

<p>WWW::OpenSearch – Search A9 OpenSearch compatible engines</p> <h2>SYNOPSIS</h2>
<pre><code>    use WWW::OpenSearch;
    
    my $url = "http://bulkfeeds.net/opensearch.xml";
    my $engine = WWW::OpenSearch-&gt;new($url);
    
    my $name = $engine-&gt;description-&gt;ShortName;
    my $tags = $engine-&gt;description-&gt;Tags;
    
    # Perform search for "iPod"
    my $response = $engine-&gt;search("iPod");
    for my $item (@{$response-&gt;feed-&gt;items}) {
        print $item-&gt;{description};
    }
    
    # Retrieve the next page of results
    my $next_page = $response-&gt;next_page;
    for my $item (@{$next_page-&gt;feed-&gt;items}) {
        print $item-&gt;{description};
    }</code></pre><h2>DESCRIPTION</h2>
<p>WWW::OpenSearch is a module to search A9's OpenSearch compatible search engines. See http://opensearch.a9.com/ for details.</p> <h2>CONSTRUCTOR</h2> <h3>new( $url )</h3>
<p>Constructs a new instance of WWW::OpenSearch using the given URL as the location of the engine's OpenSearch Description document (retrievable via the description_url accessor).</p> <h2>METHODS</h2> <h3>fetch_description( [ $url ] )</h3>
<p>Fetches the OpenSearch Descsription found either at the given URL or at the URL specified by the description_url accessor. Fetched description may be accessed via the description accessor.</p> <h3>search( $query [, \%params] )</h3>
<p>Searches the engine for the given query using the given search parameters. Valid search parameters include:</p>
<ul> <li>startPage</li> <li>totalResults</li> <li>startIndex</li> <li>itemsPerPage</li>
</ul>
<p>See http://opensearch.a9.com/spec/1.1/response/#elements for details.</p> <h3>do_search( $url [, $method] )</h3>
<p>Performs a request for the given URL and returns a WWW::OpenSearch::Response object. Method defaults to 'GET'.</p> <h2>ACCESSORS</h2> <h3>description_url( [$description_url] )</h3> <h3>agent( [$agent] )</h3> <h3>description( [$description] )</h3> <h2>AUTHOR</h2>
<p>Brian Cassidy &lt;bricas@cpan.org&gt;</p>
<p>Tatsuhiko Miyagawa &lt;miyagawa@bulknews.net&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2005-2013 by Tatsuhiko Miyagawa and Brian Cassidy</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
