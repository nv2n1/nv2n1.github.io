---
title: "HTTP::LRDD(3)"
name: "http-lrdd"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-lrdd/"
description: "HTTP::LRDD – link-based resource descriptor discovery"
---

<p>HTTP::LRDD – link-based resource descriptor discovery</p> <h2>SYNOPSIS</h2>
<pre><code> use HTTP::LRDD;
 
 my $lrdd        = HTTP::LRDD-&gt;new;
 my @descriptors = $lrdd-&gt;discover($resource);
 foreach my $descriptor (@descriptors)
 {
   my $description = $lrdd-&gt;parse($descriptor);
   # $description is an RDF::Trine::Model
 }</code></pre><h2>DESCRIPTION</h2>
<p>Note: the LRDD specification has ceased to be, with some parts being merged into the host-meta Internet Draft. This CPAN module will go in its own direction, bundling up best-practice techniques for discovering links and descriptors for a given URI.</p> <h3>Import Routine</h3>
<dl> 
<dt>&quot;use HTTP::LRDD (@predicates)&quot;</dt> 
<dd>When importing HTTP::LRDD, you can optionally provide a list of predicate URIs (i.e. the URIs which rel values expand to). This may also include IANA-registered link types, which are short tokens rather than full URIs. If you do not provide a list of predicate URIs, then a sensible default set is used. <p>Because this configuration is global in nature, it is not recommended. It is better to supply a list of predicates to the constructor instead, or rely on the defaults. This feature should be regarded as deprecated.</p> </dd>
</dl> <h3>Constructors</h3>
<dl> 
<dt>&quot;HTTP::LRDD-&gt;new(@predicates)&quot;</dt> 
<dd>Create a new LRDD discovery object using the given predicate URIs. If @predicates is omitted, then the predicates passed to the import routine are used instead.</dd> 
<dt>&quot;HTTP::LRDD-&gt;new_strict&quot;</dt> 
<dd>Create a new LRDD discovery object using the 'describedby' and 'lrdd' IANA-registered predicates.</dd> 
<dt>&quot;HTTP::LRDD-&gt;new_default&quot;</dt> 
<dd>Create a new LRDD discovery object using the default set of predicates ('describedby', 'lrdd', 'wdrs:describedby', 'xhv:meta' and 'rdfs:seeAlso').</dd>
</dl> <h3>Public Methods</h3>
<dl> 
<dt>&quot;$lrdd-&gt;discover($resource_uri)&quot;</dt> 
<dd>Discovers a descriptor for the given resource; or if called in a list context, a list of descriptors. <p>A descriptor is a resource that provides a description for something. So, if the given resource URI was the web address for an image, then the descriptor might be the web address for a metadata file about the image. If the given URI was an e-mail address, then the descriptor might be a profile document for the person to whom the address belongs.</p> <p>The following sources are checked (in order) to find links to descriptors.</p> </dd>
</dl> <ul> <li>HTTP response headers (&quot;Link&quot; header; &quot;303 See Other&quot; status)</li> <li>HTTP response message (RDF or RDFa)</li> <li>https://HOSTNAME/.well-known/host-meta</li> <li>http://HOSTNAME/.well-known/host-meta</li>
</ul> <p>If none of the above is able to yield a link to a descriptor, then the resource URI itself may be returned if it is in a self-describing format (e.g. RDF).</p>
<p>There is no guaranteed file format for the descriptor, but it is usually RDF, POWDER XML or XRD.</p>
<p>This method can also be called without an object (as a class method) in which case, a temporary object is created automatically using &quot;new&quot;.</p> <dl> 
<dt>&quot;$lrdd-&gt;parse($descriptor_uri)&quot;</dt> 
<dd>Parses a descriptor in XRD or RDF (RDF/XML, RDFa, Turtle, etc). <p>Returns an RDF::Trine::Model or undef if unable to process.</p> <p>This method can also be called without an object (as a class method) in which case, a temporary object is created automatically using &quot;new&quot;.</p> </dd> 
<dt>&quot;$lrdd-&gt;process($resource_uri)&quot;</dt> 
<dd>Performs the equivalent of &quot;discover&quot; and &quot;parse&quot; in one easy step. <p>Calls &quot;discover&quot; in a non-list context, so only the first descriptor is used.</p> </dd> 
<dt>&quot;$lrdd-&gt;process_all($resource_uri)&quot;</dt> 
<dd>Performs the equivalent of &quot;discover&quot; and &quot;parse&quot; in one easy step. <p>Calls &quot;discover&quot; in a list context, so multiple descriptors are combined into the resulting graph.</p> </dd>
</dl> <h2>EXAMPLES</h2>
<p>Discover the hub address (PubSubHubub) for a feed:</p>

<pre> my $lrdd = HTTP::LRDD-&gt;new('hub');
 my $hub  = $lrdd-&gt;discover('http://example.net/feed.atom');
</pre>
<p>Discover an author link (rel=&quot;author&quot;) from an HTML page:</p>

<pre> my $lrdd   = HTTP::LRDD-&gt;new('author');
 my $author = $lrdd-&gt;discover('http://example.com/page.html');
</pre>
<p>(For RDF people, you should note that rel=&quot;author&quot; is not semantically equivalent to the &quot;foaf:maker&quot; property but closer to the &quot;foaf:maker/foaf:homepage&quot; SPARQL 1.1 property path - i.e. the rel=&quot;author&quot; link destination is not a URI for the author themselves, but a page about the author.)</p>
<p>If that author resource is in a machine-readable format (e.g. RDF), then parse the data:</p>

<pre> my $author_data = $lrdd-&gt;parse($author);
</pre>
<p>Or, you can combine &quot;discover&quot; and &quot;parse&quot;:</p>

<pre> my $lrdd        = HTTP::LRDD-&gt;new('author');
 my $author_data = $lrdd-&gt;process('http://example.com/page.html');
</pre>
<p>Get metadata for an image:</p>

<pre> my $lrdd = HTTP::LRDD-&gt;new;
 my $data = $lrdd-&gt;process_all('http://example.org/flower.jpeg');
</pre>
<p>As we're not passing any arguments to the constructor, we can use a shortcut:</p>

<pre> my $data = HTTP::LRDD-&gt;process_all('http://example.org/flower.jpeg');
</pre>
<p>Find the title of the image:</p>

<pre> use RDF::QueryX::Lazy;
 
 my $image   = q&lt;http://example.org/flower.jpeg&gt;;
 my $results = RDF::QueryX::Lazy
   -&gt; new(&quot;SELECT * WHERE { &lt;$image&gt; dc:title ?t }&quot;)
   -&gt; execute( HTTP::LRDD-&gt;process_all($image) );
</pre> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/&gt;.</p>
<p><b>Note</b>: many problems can stem from servers that send incorrect &quot;Content-Type&quot; headers. If you send an XRD file as &quot;text/html&quot;, then this module will not guess what you're doing - it will assume the file is really HTML, and inspect it for RDFa. For host-meta files, this module is slightly more relaxed, as there's a strong assumption that they are XRD... but YOU SHOULD NOT RELY ON THIS. If you're running a server, use the correct media type.</p> <h2>SEE ALSO</h2>
<p>HTTP::Link::Parser, XRD::Parser, XML::Atom::OWL WWW::Finger.</p>
<p>&lt;http://www.perlrdf.org/&gt;.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>Copyright 2010-2012 Toby Inkster</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
