---
title: "Attean::SPARQLClient(3)"
name: "attean-sparqlclient"
section: "3"
letter: "a"
url: "/docs/linux/man/3-attean-sparqlclient/"
description: "Attean::SPARQLClient – RDF blank nodes"
---

<p>Attean::SPARQLClient – RDF blank nodes</p> <h2>VERSION</h2>
<p>This document describes Attean::SPARQLClient version 0.035</p> <h2>SYNOPSIS</h2>
<pre><code>  use v5.14;
  use Attean;
  my $client = Attean::SPARQLClient-&gt;new(endpoint =&gt; 'http://example.org/sparql');
  my $results = $client-&gt;query('SELECT * WHERE { ?s ?p ?o }');
  while (my $r = $results-&gt;next) {
    say $r-&gt;as_string;
  }</code></pre><h2>DESCRIPTION</h2>
<p>The Attean::SPARQLClient class provides an API to execute SPARQL queries against a remote SPARQL Protocol endpoint.</p> <h2>ATTRIBUTES</h2>
<p>The following attributes exist:</p>
<dl> 
<dt>&quot;endpoint&quot;</dt> 
<dd>A URL of the remote service implementing the SPARQL 1.1 Protocol. This value is a Attean::API::IRI, but can be coerced from a string.</dd> 
<dt>&quot;silent&quot;</dt> 
 
<dt>&lt;&lt; user_agent &gt;&gt;</dt> 
 
<dt>&quot;request_signer&quot;</dt> 

</dl> <h2>METHODS</h2>
<dl> 
<dt>query_request( $sparql )</dt> 
<dd>Returns an HTTP::Request object for the given SPARQL query string.</dd> 
<dt>query( $sparql )</dt> 
<dd>Executes the given SPARQL query string at the remote endpoint. If execution is successful, returns an Attean::API::Iterator object with the results. If execution fails but the client &quot;silent&quot; flag is true, returns an empty iterator. Otherwise raises an error via &quot;die&quot;.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/attean/issues&gt;.</p> <h2>SEE ALSO</h2>
<p>SPARQL 1.1 Protocol &lt;https://www.w3.org/TR/sparql11-protocol/&gt;</p> <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2014--2022 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
