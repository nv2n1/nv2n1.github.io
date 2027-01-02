---
title: "WebService::Solr(3)"
name: "webservice-solr"
section: "3"
letter: "w"
url: "/docs/linux/man/3-webservice-solr/"
description: "WebService::Solr – Module to interface with the Solr (Lucene) webservice"
---

<p>WebService::Solr – Module to interface with the Solr (Lucene) webservice</p> <h2>SYNOPSIS</h2>
<pre><code>    my $solr = WebService::Solr-&gt;new;
    $solr-&gt;add( @docs );
    my $response = $solr-&gt;search( $query );
    for my $doc ( $response-&gt;docs ) {
        print $doc-&gt;value_for( $id );
    }</code></pre><h2>DESCRIPTION</h2>
<p>WebService::Solr is a client library for Apache Lucene's Solr; an enterprise-grade indexing and searching platform.</p> <h2>ACCESSORS</h2>
<ul> <li>url - the webservice base url</li> <li>agent - a user agent object</li> <li>autocommit - a boolean value for automatic <b>commit()</b> after add/update/delete (default: enabled)</li> <li>default_params - a hashref of parameters to send on every request</li> <li>last_response - stores a WebService::Solr::Response for the last request</li>
</ul> <h2>HTTP KEEP-ALIVE</h2>
<p>Enabling HTTP Keep-Alive is as simple as passing your custom user-agent to the constructor.</p>

<pre>    my $solr = WebService::Solr-&gt;new( $url,
        { agent =&gt; LWP::UserAgent-&gt;new( keep_alive =&gt; 1 ) }
    );
</pre>
<p>Visit LWP::UserAgent's documentation for more information and available options.</p> <h2>METHODS</h2> <h3>new( $url, \%options )</h3>
<p>Creates a new WebService::Solr instance. If $url is omitted, then &quot;http://localhost:8983/solr&quot; is used as a default. Available options are listed in the ACCESSORS section.</p> <h3>BUILDARGS( @args )</h3>
<p>A Moo override to allow our custom constructor.</p> <h3>add( $doc|\@docs, \%options )</h3>
<p>Adds a number of documents to the index. Returns true on success, false otherwise. A document can be a WebService::Solr::Document object or a structure that can be passed to &quot;WebService::Solr::Document-&gt;new&quot;. Available options as of Solr 1.4 are:</p>
<ul> <li>overwrite (default: true) - Replace previously added documents with the same uniqueKey</li> <li>commitWithin (in milliseconds) - The document will be added within the specified time</li>
</ul> <h3>update( $doc|\@docs, \%options )</h3>
<p>Alias for &quot;add()&quot;.</p> <h3>delete( \%options )</h3>
<p>Deletes documents matching the options provided. The delete operation currently accepts &quot;query&quot; and &quot;id&quot; parameters. Multiple values can be specified as array references.</p>

<pre>    # delete documents matching &quot;title:bar&quot; or uniqueId 13 or 42
    $solr-&gt;delete( {
        query =&gt; 'title:bar',
        id    =&gt; [ 13, 42 ],
    } );
</pre> <h3>delete_by_id( $id )</h3>
<p>Deletes all documents matching the id specified. Returns true on success, false otherwise.</p> <h3>delete_by_query( $query )</h3>
<p>Deletes documents matching $query. Returns true on success, false otherwise.</p> <h3>search( $query, \%options )</h3>
<p>Searches the index given a $query. Returns a WebService::Solr::Response object. All key-value pairs supplied in &quot;\%options&quot; are serialized in the request URL.</p>
<p>If filter queries are needed, create WebService::Solr::Query objects and pass them into the %options. For example, if you were searching a database of books for a subject of &quot;Perl&quot;, but wanted only paperbacks and a copyright year of 2011 or 2012:</p>

<pre>    my $query = WebService::Solr::Query-&gt;new( { subject =&gt; 'Perl' } );
    my %options = (
        fq =&gt; [
            WebService::Solr::Query-&gt;new( { binding =&gt; 'Paperback' } ),
            WebService::Solr::Query-&gt;new( { year =&gt; [ 2011, 2012 ] } ),
        ],
    );
    my $response = $solr-&gt;search( $query, \%options );
</pre>
<p>The filter queries are typically added when drilling down into search results and selecting a facet to drill into.</p>
<p>In order to enable facets, the option &quot;facet =&gt; &quot;on&quot;&quot; must be passed. Facet options are detailed in the wiki (https://wiki.apache.org/solr/SimpleFacetParameters).</p> <h3>auto_suggest( \%options )</h3>
<p>Get suggestions from a list of terms for a given field. The Solr wiki has more details about the available options (http://wiki.apache.org/solr/TermsComponent)</p> <h3>commit( \%options )</h3>
<p>Sends a commit command. Returns true on success, false otherwise. You must do a commit after an add, update or delete. By default, autocommit is enabled. You may disable autocommit to allow you to issue commit commands manually:</p>

<pre>    my $solr = WebService::Solr-&gt;new( undef, { autocommit =&gt; 0 } );
    $solr-&gt;add( $doc ); # will not automatically call commit()
    $solr-&gt;commit;
</pre>
<p>Options as of Solr 1.4 include:</p>
<ul> <li>maxSegments (default: 1) - Optimizes down to at most this number of segments</li> <li>waitFlush (default: true) - Block until index changes are flushed to disk</li> <li>waitSearcher (default: true) - Block until a new searcher is opened</li> <li>expungeDeletes (default: false) - Merge segments with deletes away</li>
</ul> <h3>rollback( )</h3>
<p>This method will rollback any additions/deletions since the last commit.</p> <h3>optimize( \%options )</h3>
<p>Sends an optimize command. Returns true on success, false otherwise.</p>
<p>Options as of Solr 1.4 are the same as &quot;commit()&quot;.</p> <h3>ping( )</h3>
<p>Sends a basic ping request. Returns true on success, false otherwise.</p> <h3>generic_solr_request( $path, \%query )</h3>
<p>Performs a simple &quot;GET&quot; request appending $path to the base URL and using key-value pairs from &quot;\%query&quot; to generate the query string. This should allow you to access parts of the Solr API that don't yet have their own correspondingly named function (e.g. &quot;dataimport&quot; ).</p> <h2>SEE ALSO</h2>
<ul> <li>http://lucene.apache.org/solr/</li> <li>Solr - an alternate library</li>
</ul> <h2>AUTHORS</h2>
<p>Andy Lester &quot;andy@petdance.com&quot;</p>
<p>Brian Cassidy &lt;bricas@cpan.org&gt;</p>
<p>Kirk Beers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2008-2014 National Adult Literacy Database Copyright 2015-2020 Andy Lester</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
