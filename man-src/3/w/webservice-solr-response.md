---
title: "WebService::Solr::Response(3)"
name: "webservice-solr-response"
section: "3"
letter: "w"
url: "/docs/linux/man/3-webservice-solr-response/"
description: "WebService::Solr::Response – Parse responses from Solr"
---

<p>WebService::Solr::Response – Parse responses from Solr</p> <h2>SYNOPSIS</h2>
<pre><code>    my $res = WebService::Solr::Response-&gt;new( $http_res );
    for my $doc( $res-&gt;docs ) {
        print $doc-&gt;value_for( 'id'), "\n";
    }
    my $pager = $res-&gt;pager;</code></pre><h2>DESCRIPTION</h2>
<p>This class encapsulates responses from the Solr Web Service. Typically it is used when documents are returned from a search query, though it will accept all responses from the service.</p> <h2>ACCESSORS</h2>
<ul> <li>raw_response - the raw HTTP::Response object.</li> <li>content - a hashref of deserialized JSON data from the response.</li> <li>docs - an array of WebService::Solr::Document objects.</li> <li>pager - a Data::Page object for the search results.</li> <li>pageset - a Data::Pageset object for the search results. Takes the same arguments as &quot;Data::Pageset-&gt;new&quot; does. All arguments optional.</li>
</ul> <h2>METHODS</h2> <h3>new( $response )</h3>
<p>Given an HTTP::Response object, it will parse the returned data as required.</p> <h3>BUILDARGS( @args )</h3>
<p>A Moo override to allow our custom constructor.</p> <h3>facet_counts( )</h3>
<p>A shortcut to the &quot;facet_counts&quot; key in the response data.</p> <h3>spellcheck( )</h3>
<p>A shortcut to the &quot;spellcheck&quot; key in the response data.</p> <h3>solr_status( )</h3>
<p>Looks for the status value in the response data.</p> <h3>ok( )</h3>
<p>Calls &quot;solr_status()&quot; and check that it is equal to 0.</p> <h2>AUTHORS</h2>
<p>Andy Lester &quot;andy@petdance.com&quot;</p>
<p>Brian Cassidy &lt;bricas@cpan.org&gt;</p>
<p>Kirk Beers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2008-2014 National Adult Literacy Database Copyright 2015-2020 Andy Lester</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
