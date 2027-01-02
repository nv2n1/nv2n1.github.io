---
title: "RDF::Trine::Store::LDF(3)"
name: "rdf-trine-store-ldf"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-trine-store-ldf/"
description: "RDF::Trine::Store::LDF – RDF Store proxy for a Linked Data Fragment endpoint"
---

<p>RDF::Trine::Store::LDF – RDF Store proxy for a Linked Data Fragment endpoint</p> <h2>SYNOPSIS</h2>
<pre><code>    use RDF::Trine::Store::LDF;
    use RDF::Trine::Store;
    my $store = RDF::Trine::Store-&gt;new_with_config({
            storetype =&gt; 'LDF',
            url =&gt; $url
    });
    my $it = $store-&gt;get_statements();
    while (my $st = $it-&gt;next) {
        # $st is a RDF::Trine::Statement
        print "$st\n";
    }
    # Or query the store with SPAQRL
    use RDF::Query;
    my $model =  RDF::Trine::Model-&gt;new($store);
    my $rdf_query = RDF::Query-&gt;new(&lt;&lt;EOF);
    .
    .
    SPARQL
    .
    .
    EOF
    my $iter = $rdf_query-&gt;execute($model);
    while (my $s = $iter-&gt;next) {
        # $s is a RDF::Trine::VariableBinding
        print $s-&gt;value . "\n";
    }</code></pre><h2>DESCRIPTION</h2>
<p>RDF::Trine::Store::LDF provides a RDF::Trine::Store API to interact with a remote Linked Data Fragment endpoint. For details see: &lt;http://linkeddatafragments.org/&gt;.</p> <h2>METHODS</h2>
<p>Beyond the methods documented below, this class inherits methods from the RDF::Trine::Store class.</p>
<dl> 
<dt>new({ url =&gt; url })</dt> 
<dd>Returns a new RDF::Trine::Store object that will act as a proxy for the Linked Data Fragment endpoint accessible via the supplied $url. <p>Expertimental: more than one url as an ARRAY reference can be provided for an federated query over many LDF endpoints.</p> </dd> 
<dt>new_with_config( $hashref )</dt> 
<dd>Returns a new RDF::Trine::Store object configured by a hashref with the url as required key.</dd> 
<dt>get_statements( $subject, $predicate, $object )</dt> 
<dd>Returns a stream object of all statements matching the specified subject, predicate and objects. Any of the arguments may be undef to match any value.</dd> 
<dt>get_pattern( $bgp )</dt> 
<dd>Returns an iterator object of all bindings matching the specified graph pattern.</dd> 
<dt>get_contexts</dt> 
<dd>Not supported.</dd> 
<dt>add_statement ( $statement [, $context] )</dt> 
<dd>Not supported.</dd> 
<dt>remove_statement ( $statement [, $context])</dt> 
<dd>Not supported.</dd> 
<dt>remove_statements ( $subject, $predicate, $object [, $context])</dt> 
<dd>Not supported.</dd> 
<dt>count_statements ( $subject, $predicate, $object )</dt> 
<dd>Returns a count of all the statements matching the specified subject, predicate and object. Any of the arguments may be undef to match any value.</dd> 
<dt>size</dt> 
<dd>Returns the number of statements in the store.</dd> 
<dt>supports ( [ $feature ] )</dt> 
<dd>Not supported.</dd>
</dl> <h2>AUTHOR</h2>
<p>Patrick Hochstenbach, &quot;patrick.hochstenbach at ugent.be&quot;</p> <h2>CONTRIBUTORS</h2>
<p>Gregory Todd Williams, &quot;greg@evilfunhouse.com&quot;</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See &lt;http://dev.perl.org/licenses/&gt; for more information.</p>
