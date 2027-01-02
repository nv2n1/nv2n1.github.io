---
title: "XML::Filter::DocSplitter(3)"
name: "xml-filter-docsplitter"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-filter-docsplitter/"
description: "XML::Filter::DocSplitter – Multipass processing of documents"
---

<p>XML::Filter::DocSplitter – Multipass processing of documents</p> <h2>VERSION</h2>
<p>version 0.46</p> <h2>SYNOPSIS</h2>
<pre><code>    ## See XML::SAX::???? for an easier way to use this filter.
    use XML::SAX::Machines qw( Machine ) ;
    my $m = Machine(
        [ Intake =&gt; "XML::Filter::DocSplitter" =&gt; qw( Filter ) ],
        [ Filter =&gt; "My::Filter"               =&gt; qw( Merger ) ],
        [ Merger =&gt; "XML::Filter::Merger" =&gt; qw( Output ) ],
        [ Output =&gt; \*STDOUT ],
    );
    ## Let the distributor coordinate with the merger
    ## XML::SAX::Manifold does this for you.
    $m-&gt;Intake-&gt;set_aggregator( $m-&gt;Merger );
    $m-&gt;parse_file( "foo" );</code></pre><h2>DESCRIPTION</h2>
<p>XML::Filter::DocSplitter is a SAX filter that allows you to apply a filter to repeated sections of a document. It splits a document up at a predefined elements in to multiple documents and the filter is run on each document. The result can be left as a stream of separate documents or combined back in to a single document using a filter like XML::SAX::Merger.</p>
<p>By default, the input document is split in all children of the root element. By that reckoning, this document has three sub-documents in it:</p>

<pre>    &lt;doc&gt;
        &lt;subdoc&gt; .... &lt;/subdoc&gt;
        &lt;subdoc&gt; .... &lt;/subdoc&gt;
        &lt;subdoc&gt; .... &lt;/subdoc&gt;
    &lt;/doc&gt;
</pre>
<p>When using without an aggregator, all events up to the first record are lost; with an aggregator, they are passed directly in to the aggregator as the &quot;first&quot; document. All elements between the records (the &quot;\n &quot; text nodes, in this case) are also passed directly to the merger (these will arrive between the end_document and start_document calls for each of the records), as are all events from the last record until the end of the input document. This means that the first document, as seen by the merger, is incomplete; it's missing it's end_element, which is passed later.</p>
<p>The approach of passing events from the input document right on through to the merger differs from the way XML::Filter::Distributor works.</p>
<p>This class is derived from XML::SAX::Base, see that for details.</p> <h2>NAME</h2>
<p>XML::Filter::DocSplitter - Multipass processing of documents</p> <h2>METHODS</h2>
<dl> 
<dt>new</dt> 
<dd> <pre>    my $d = XML::Filter::DocSplitter-&gt;new(
        Handler    =&gt; $h,
        Aggregator =&gt; $a,    ## optional
    );
    </pre> </dd> 
<dt>set_aggregator</dt> 
<dd> <pre>    $h-&gt;set_aggregator( $a );
    </pre> <p>Sets the SAX filter that will stitch the resulting subdocuments back together. Set to &quot;undef&quot; to prevent such stitchery.</p> <p>The aggregator should support the &quot;start_manifold_document&quot;, &quot;end_manifold_document&quot;, and &quot;set_include_all_roots&quot; methods as described in XML::Filter::Merger.</p> </dd> 
<dt>get_aggregator</dt> 
<dd> <pre>    my $a = $h-&gt;get_aggregator;
    </pre> <p>Gets the SAX filter that will stitch the resulting subdocuments back together.</p> </dd> 
<dt>set_split_path</dt> 
<dd> <pre>    $h-&gt;set_split_path( &quot;/a/b/c&quot; );
    </pre> <p>Sets the pattern to use when splitting the document. Patterns are a tiny little subset of the XPath language:</p>  <pre>    Pattern     Description
    =======     ===========
    /*/*        splits the document on children of the root elt (default)
    //record    splits each &lt;record&gt; elt in to a document
    /*/record   splits each &lt;record&gt; child of the root elt
    /a/b/c/d    splits each of the &lt;d&gt; elts in to a document
    </pre> </dd> 
<dt>get_split_path</dt> 
<dd> <pre>    my $a = $h-&gt;get_split_path;
    </pre> </dd>
</dl> <h2>LIMITATIONS</h2>
<p>Can only feed a single aggregator at the moment :). I can fix this with a bit of effort.</p> <h2>AUTHOR</h2>
<pre>    Barrie Slaymaker &lt;barries@slaysys.com&gt;
</pre> <h2>COPYRIGHT</h2>
<pre>    Copyright 2000, Barrie Slaymaker, All Rights Reserved.
</pre>
<p>You may use this module under the terms of the Artistic, GPL, or the BSD licenses.</p> <h2>AUTHORS</h2>
<ul> <li>Barry Slaymaker</li> <li>Chris Prather &lt;chris@prather.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 by Barry Slaymaker.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
