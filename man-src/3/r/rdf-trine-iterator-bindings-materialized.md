---
title: "RDF::Trine::Iterator::Bindings::Materialized(3)"
name: "rdf-trine-iterator-bindings-materialized"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-trine-iterator-bindings-materialized/"
description: "RDF::Trine::Iterator::Bindings::Materialized – Materialized bindings class"
---

<p>RDF::Trine::Iterator::Bindings::Materialized – Materialized bindings class</p> <h2>VERSION</h2>
<p>This document describes RDF::Trine::Iterator::Bindings::Materialized version 1.019</p> <h2>SYNOPSIS</h2>
<pre><code>    use RDF::Trine::Iterator;
    
    my $iterator = RDF::Trine::Iterator::Bindings::Materialized-&gt;new( \@data, \@names );
    while (my $row = $iterator-&gt;next) {
        my @vars        = keys %$row;
        # do something with @vars
    }
    my $iterator = RDF::Trine::Iterator::Bindings-&gt;new( \&amp;code, \@names );
    my $miter = $iterator-&gt;materialize;
    while (my $row = $miter-&gt;next) {
        my @vars        = keys %$row;
        # do something with @vars
    }
    $miter-&gt;reset; # start the iteration again
    while (my $row = $miter-&gt;next) {
        # ...
    }</code></pre><h2>METHODS</h2>
<p>Beyond the methods documented below, this class inherits methods from the RDF::Trine::Iterator::Bindings class.</p>
<dl> 
<dt>&quot;new ( \@results, \@names, %args )&quot;</dt> 
<dd>Returns a new materialized bindings interator. Results must be a reference to an array containing individual results.</dd> 
<dt>&quot;reset&quot;</dt> 
<dd>Returns the iterator to its starting position.</dd> 
<dt>&quot;next&quot;</dt> 
<dd>Returns the next item in the iterator.</dd> 
<dt>&quot;length&quot;</dt> 
<dd>Returns the number of elements in the iterator.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/perlrdf/issues&gt;.</p> <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006-2012 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
