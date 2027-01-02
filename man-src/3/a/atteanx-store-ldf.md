---
title: "AtteanX::Store::LDF(3)"
name: "atteanx-store-ldf"
section: "3"
letter: "a"
url: "/docs/linux/man/3-atteanx-store-ldf/"
description: "AtteanX::Store::LDF – Linked Data Fragment RDF store"
---

<p>AtteanX::Store::LDF – Linked Data Fragment RDF store</p> <h2>SYNOPSIS</h2>
<pre><code>    use v5.14;
    use Attean;
    use Attean::RDF qw(iri blank literal);
    use AtteanX::Store::LDF;
    my $uri   = 'http://fragments.dbpedia.org/2014/en';
    my $store = Attean-&gt;get_store('LDF')-&gt;new(start_url =&gt; $uri);
    my $iter = $store-&gt;get_triples(undef,undef,literal("Albert Einstein"));
    while (my $triple = $iter-&gt;next) {
     say $triple-&gt;subject-&gt;ntriples_string .
       " " .
       $triple-&gt;predicate-&gt;ntriples_string . 
       " " .
       $triple-&gt;object-&gt;ntriples_string  .
       " .";
    }</code></pre><h2>DESCRIPTION</h2>
<p>AtteanX::Store::LDF provides a triple-store connected to a Linked Data Fragment server. For more information on Triple Pattern Fragments consult &lt;http://linkeddatafragments.org/&gt;</p> <h2>METHODS</h2>
<p>Beyond the methods documented below, this class inherits methods from the Attean::API::TripleStore class.</p>
<dl> 
<dt>new( start_url =&gt; $start_url )</dt> 
<dd>Returns a new LDF-backed storage object. The required &quot;start_url&quot; argument is a URL pointing at any Linked Data Fragment. The attribure will be coerced, so it can be a string, a URI object, etc.</dd> 
<dt>count_triples_estimate( $subject, $predicate, $object )</dt> 
<dd>Return the count of triples matching the specified subject, predicate and objects.</dd> 
<dt>get_triples( $subject, $predicate, $object)</dt> 
<dd>Returns a stream object of all statements matching the specified subject, predicate and objects. Any of the arguments may be undef to match any value.</dd> 
<dt>cost_for_plan($plan)</dt> 
<dd>Returns an cost estimation for a single LDF triple based on estimates. The cost will be in the interval 10-1000 if the supplied argument is a AtteanX::Plan::LDF::Triple, undef otherwise.</dd> 
<dt>plans_for_algebra($algebra)</dt> 
<dd>Returns an empty plan since access_plans generates the needed plans.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Attean , Attean::API::TripleStore</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/phochste/AtteanX-Store-LDF&gt;.</p> <h2>AUTHOR</h2>
<p>Patrick Hochstenbach &quot;&lt;patrick.hochstenbach@ugent.be&gt;&quot; Kjetil Kjernsmo &lt;kjetilk@cpan.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>This software is copyright (c) 2015 by Patrick Hochstenbach. This software is copyright (c) 2016 by Patrick Hochstenbach and Kjetil Kjernsmo. This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
