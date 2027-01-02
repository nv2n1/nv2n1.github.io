---
title: "RDF::Trine::Iterator(3)"
name: "rdf-trine-iterator"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-trine-iterator/"
description: "RDF::Trine::Iterator – Iterator class for SPARQL query results"
---

<p>RDF::Trine::Iterator – Iterator class for SPARQL query results</p> <h2>VERSION</h2>
<p>This document describes RDF::Trine::Iterator version 1.019.</p> <h2>SYNOPSIS</h2>
<pre><code>    use RDF::Trine::Iterator;
    my $iterator = RDF::Trine::Iterator-&gt;new( \&amp;data, 'bindings', \@names );
    while (my $row = $iterator-&gt;next) {
        my @vars        = keys %$row;
        # do something with @vars
    }</code></pre><h2>METHODS</h2>
<dl> 
<dt>&quot;new ( \@results, $type, \@names, %args )&quot;</dt> 
 
<dt>&quot;new ( \&amp;results, $type, \@names, %args )&quot;</dt> 
<dd>Returns a new SPARQL Result interator object. Results must be either an reference to an array containing results or a CODE reference that acts as an iterator, returning successive items when called, and returning undef when the iterator is exhausted. <p>$type should be one of: bindings, boolean, graph.</p> </dd> 
<dt>&quot;type&quot;</dt> 
<dd>Returns the underlying result type (boolean, graph, bindings).</dd> 
<dt>&quot;is_boolean&quot;</dt> 
<dd>Returns true if the underlying result is a boolean value.</dd> 
<dt>&quot;is_bindings&quot;</dt> 
<dd>Returns true if the underlying result is a set of variable bindings.</dd> 
<dt>&quot;is_graph&quot;</dt> 
<dd>Returns true if the underlying result is an RDF graph.</dd> 
<dt>&quot;to_string ( $format )&quot;</dt> 
<dd>Returns a string representation of the stream data in the specified $format. If $format is missing, defaults to XML serialization. Other options are:  <pre>  http://www.w3.org/2001/sw/DataAccess/json-sparql/
    </pre> </dd> 
<dt>&quot;from_string ( $xml )&quot;</dt> 
<dd>Returns a new iterator using the supplied XML string in the SPARQL XML Results format.</dd> 
<dt>&quot;from_bytes ( $xml )&quot;</dt> 
<dd>Returns a new iterator using the supplied XML byte sequence (note: not character data) in the SPARQL XML Results format.</dd> 
<dt>&quot;from_json ( $json )&quot;</dt> 
 
<dt>&quot;next_result&quot;</dt> 
 
<dt>&quot;next&quot;</dt> 
<dd>Returns the next item in the stream.</dd> 
<dt>&quot;peek&quot;</dt> 
<dd>Returns the next value from the iterator without consuming it. The value will remain in queue until the next call to &quot;next&quot;.</dd> 
<dt>&quot;current&quot;</dt> 
<dd>Returns the current item in the stream.</dd> 
<dt>&quot;end&quot;</dt> 
 
<dt>&quot;finished&quot;</dt> 
<dd>Returns true if the end of the stream has been reached, false otherwise.</dd> 
<dt>&quot;open&quot;</dt> 
<dd>Returns true if the first element of the stream has been retrieved, false otherwise.</dd> 
<dt>&quot;close&quot;</dt> 
<dd>Closes the stream. Future attempts to retrieve data from the stream will act as if the stream had been exhausted.</dd> 
<dt>&quot;concat ( $stream )&quot;</dt> 
<dd>Returns a new stream resulting from the concatenation of the referant and the argument streams. The new stream uses the stream type, and optional binding names and &quot;&lt;%args&quot;&gt; from the referant stream.</dd> 
<dt>&quot;seen_count&quot;</dt> 
<dd>Returns the count of elements that have been returned by this iterator at the point of invocation.</dd> 
<dt>&quot;get_boolean&quot;</dt> 
<dd>Returns the boolean value of the first item in the stream.</dd> 
<dt>&quot;get_all&quot;</dt> 
<dd>Returns an array containing all the items in the stream.</dd> 
<dt>&quot;construct_args&quot;</dt> 
<dd>Returns the arguments necessary to pass to a stream constructor to re-create this stream (assuming the same closure as the first argument).</dd> 
<dt>&quot;each ( \&amp;callback )&quot;</dt> 
<dd>Calls the callback function once for each item in the iterator, passing the item as an argument to the function. Any arguments to &quot;each&quot; beyond the callback function will be passed as supplemental arguments to the callback function.</dd>
</dl> <h2>FUNCTIONS</h2>
<dl> 
<dt>&quot;sgrep { COND } $stream&quot;</dt> 
 
<dt>&quot;smap { EXPR } $stream&quot;</dt> 
 
<dt>&quot;swatch { EXPR } $stream&quot;</dt> 

</dl> <h2>DEPENDENCIES</h2>
<p>JSON</p>
<p>Scalar::Util</p>
<p>XML::SAX</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/perlrdf/issues&gt;.</p> <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006-2012 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
