---
title: "RDF::Query::Client(3)"
name: "rdf-query-client"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-query-client/"
description: "RDF::Query::Client – get data from W3C SPARQL Protocol 1.0 servers"
---

<p>RDF::Query::Client – get data from W3C SPARQL Protocol 1.0 servers</p> <h2>SYNOPSIS</h2>
<pre><code> use RDF::Query::Client;
 
 my $query = RDF::Query::Client
               -&gt;new('SELECT DISTINCT ?s WHERE { ?s ?p ?o . }');
 
 my $iterator = $query-&gt;execute('http://example.com/sparql');
 
 while (my $row = $iterator-&gt;next) {
    print $row-&gt;{s}-&gt;as_string;
 }</code></pre><h2>DESCRIPTION</h2> <h3>Constructor</h3>
<dl> 
<dt>&quot;new ( $sparql, \%opts )&quot;</dt> 
<dd>Returns a new RDF::Query::Client object for the specified $sparql. The object's interface is designed to be roughly compatible with RDF::Query objects, though RDF::Query is not required by this module. <p>Options include:</p> </dd>
</dl> <dl> 
<dt><b>UserAgent</b> - an LWP::UserAgent to handle HTTP requests.</dt> 

</dl> <p>Unlike RDF::Query, where you get a choice of query language, the query language for RDF::Query::Client is always 'sparql'. RDF::TrineShortcuts offers a way to perform RDQL queries on remote SPARQL stores though (by transforming RDQL to SPARQL).</p> <h3>Public Methods</h3>
<dl> 
<dt>&quot;execute ( $endpoint, \%opts )&quot;</dt> 
<dd>$endpoint is a URI object or string containing the endpoint URI to be queried. <p>Options include:</p> </dd>
</dl> <ul> <li><b>UserAgent</b> - an LWP::UserAgent to handle HTTP requests.</li> <li><b>QueryMethod</b> - 'GET', 'POST', 'PATCH' or undef (automatic).</li> <li><b>QueryParameter</b> - defaults to 'query'.</li> <li><b>AuthUsername</b> - HTTP Basic authorization.</li> <li><b>AuthPassword</b> - HTTP Basic authorization.</li> <li><b>Headers</b> - additional headers to include (hashref).</li> <li><b>Parameters</b> - additional GET/POST fields to include (hashref).</li> <li><b>ContentType</b> - 'application/sparql-query', 'application/sparql-update' or 'application/x-www-form-urlencoded' (default).</li>
</ul> <p>Returns undef on error; an RDF::Trine::Iterator if called in a scalar context; an array obtained by calling &quot;get_all&quot; on the iterator if called in list context.</p> <dl> 
<dt>&quot;discover_execute( $resource_uri, \%opts )&quot;</dt> 
<dd>Experimental feature. Discovers a SPARQL endpoint relevant to $resource_uri and then calls &quot;$query-&gt;execute&quot; against that. Uses an LRDD-like method to discover the endpoint. If you're publishing data and want people to be able to find your SPARQL endpoint automatically, the easiest way is to include an Link header in HTTP responses:  <pre> Link: &lt;/my/endpoint&gt;; rel=&quot;http://ontologi.es/sparql#endpoint&quot;
    </pre> <p>Change the URL in the angled brackets, but not the URL in the rel string.</p> <p>This feature requires the HTTP::LRDD package to be installed.</p> </dd> 
<dt>&quot;get ( $endpoint, \%opts )&quot;</dt> 
<dd>Executes the query using the specified endpoint, and returns the first matching row as a LIST of values. Takes the same arguments as &quot;execute&quot;.</dd> 
<dt>&quot;as_sparql&quot;</dt> 
<dd>Returns the query as a string in the SPARQL syntax.</dd> 
<dt>&quot;useragent&quot;</dt> 
<dd>Returns the LWP::UserAgent object used for retrieving web content.</dd> 
<dt>&quot;http_response&quot;</dt> 
<dd>Returns the last HTTP Response the client experienced.</dd> 
<dt>&quot;error&quot;</dt> 
<dd>Returns the last error the client experienced.</dd>
</dl> <h3>Security</h3>
<p>The &quot;execute&quot; and &quot;get&quot; methods allow AuthUsername and AuthPassword options to be passed to them for HTTP Basic authentication. For more complicated authentication (Digest, OAuth, Windows, etc), it is also possible to pass these methods a customised LWP::UserAgent.</p>
<p>If you have the Crypt::SSLeay package installed, requests to HTTPS endpoints should work. It's possible to specify a client X.509 certificate (e.g. for WebID authentication) by setting particular environment variables. See Crypt::SSLeay documentation for details.</p> <h2>BUGS</h2>
<p>Probably.</p>
<p>Please report any you find here: &lt;https://rt.cpan.org/Dist/Display.html?Queue=RDF-Query-Client&gt;.</p> <h2>SEE ALSO</h2>
<ul> <li>RDF::Trine, RDF::Trine::Iterator</li> <li>RDF::Query</li> <li>LWP::UserAgent</li> <li>&lt;http://www.w3.org/TR/rdf-sparql-protocol/&gt;</li> <li>&lt;http://www.w3.org/TR/rdf-sparql-query/&gt;</li> <li>&lt;http://www.perlrdf.org/&gt;</li>
</ul> <h2>AUTHOR</h2>
<p>Toby Inkster, &lt;tobyink@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2009-2013 by Toby Inkster</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
