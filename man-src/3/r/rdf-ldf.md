---
title: "RDF::LDF(3)"
name: "rdf-ldf"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-ldf/"
description: "RDF::LDF – Linked Data Fragments client"
---

<p>RDF::LDF – Linked Data Fragments client</p> <h2>SYNOPSIS</h2>
<pre><code>    use RDF::Trine::Store::LDF;
    use RDF::Trine::Store;
    # To use a HTTP cache:
    use LWP::UserAgent::CHICaching;
    my $cache = CHI-&gt;new( driver =&gt; 'Memory', global =&gt; 1 );
    my $ua = LWP::UserAgent::CHICaching-&gt;new(cache =&gt; $cache);
    RDF::Trine-&gt;default_useragent($ua);
    my $store = RDF::Trine::Store-&gt;new_with_config({
            storetype =&gt; 'LDF',
            url =&gt; $url
    });
    my $it = $store-&gt;get_statements();
    while (my $st = $it-&gt;next) {
        # $st is a RDF::Trine::Statement
        print "$st\n";
    }
    # Or the low level modules themselves
    use RDF::LDF;
    my $client = RDF::LDF-&gt;new(url =&gt; 'http://fragments.dbpedia.org/2014/en');
    my $iterator = $client-&gt;get_statements($subject, $predicate, $object);
    while (my $statement = $iterator-&gt;()) {
        # $model is a RDF::Trine::Statement
    }</code></pre><h2>DESCRIPTION</h2>
<p>RDF::LDF implements a basic Linked Data Fragment &lt;http://linkeddatafragments.org/&gt; client.</p>
<p>This a low level module to implement the Linked Data Fragment protocol. You probably want to use RDF::Trine::Store::LDF.</p> <h2>CONFIGURATION</h2>
<dl> 
<dt>url</dt> 
<dd>URL to retrieve RDF from. <p>Experimental: more than one URL can be provided for federated search over many LDF endpoints.</p>  <pre>    my $store = RDF::Trine::Store-&gt;new_with_config({
            storetype =&gt; 'LDF',
            url =&gt; [ $url1, $url2, $url3 ]
    });
    # or
    my $client = RDF::LDF-&gt;new(url =&gt; [ $url1, $url2, $url3 ]);
    </pre> </dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>get_statements( $subject, $predicate, $object )</dt> 
<dd>Return an iterator for every RDF::Trine::Statement served by the LDF server.</dd> 
<dt>get_pattern( $bgp );</dt> 
<dd>Returns a stream object of all bindings matching the specified graph pattern.</dd>
</dl> <h2>CONTRIBUTORS</h2>
<p>Patrick Hochstenbach, &quot;patrick.hochstenbach at ugent.be&quot;</p>
<p>Gregory Todd Williams, &quot;greg@evilfunhouse.com&quot;</p>
<p>Jacob Voss, &quot;voss@gbv.de&quot;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015 by Patrick Hochstenbach.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
