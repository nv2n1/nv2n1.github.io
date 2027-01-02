---
title: "XML::Filter::Merger(3)"
name: "xml-filter-merger"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-filter-merger/"
description: "XML::Filter::Merger – Assemble multiple SAX streams in to one document"
---

<p>XML::Filter::Merger – Assemble multiple SAX streams in to one document</p> <h2>VERSION</h2>
<p>version 0.46</p> <h2>SYNOPSIS</h2>
<pre><code>    ## See XML::SAX::Manifold and XML::SAX::ByRecord for easy ways
    ## to use this processor.
    my $w = XML::SAX::Writer-&gt;new(           Output =&gt; \*STDOUT );
    my $h = XML::Filter::Merger-&gt;new(        Handler =&gt; $w );
    my $p = XML::SAX::ParserFactory-&gt;parser( Handler =&gt; $h );
    ## To insert second and later docs in to the first doc:
    $h-&gt;start_manifold_document( {} );
    $p-&gt;parse_file( $_ ) for @ARGV;
    $h-&gt;end_manifold_document( {} );
    ## To insert multiple docs inline (especially useful if
    ## a subclass does the inline parse):
    $h-&gt;start_document( {} );
    $h-&gt;start_element( { ... } );
    ....
    $h-&gt;start_element( { Name =&gt; "foo", ... } );
    $p-&gt;parse_uri( $uri );   ## Body of $uri inserted in &lt;foo&gt;...&lt;/foo&gt;
    $h-&gt;end_element( { Name =&gt; "foo", ... } );
    ...</code></pre><h2>DESCRIPTION</h2>
<p>Combines several documents in to one &quot;manifold&quot; document. This can be done in two ways, both of which start by parsing a master document in to which (the guts of) secondary documents will be inserted.</p> <h3>Inlining Secondary Documents</h3>
<p>The most SAX-like way is to simply pause the parsing of the master document between the two events where you want to insert a secondard document and parse the complete secondard document right then and there so it's events are inserted in the pipeline at the right spot. XML::Filter::Merger only passes the content of the secondary document's root element:</p>

<pre>    my $h = XML::Filter::Merger-&gt;new( Handler =&gt; $w );
    $h-&gt;start_document( {} );
    $h-&gt;start_element( { Name =&gt; &quot;foo1&quot; } );
        $p-&gt;parse_string( &quot;&lt;foo2&gt;&lt;baz /&gt;&lt;/foo2&gt;&quot; );
    $h-&gt;end_element( { Name =&gt; &quot;foo1&quot; } );
    $h-&gt;end_document( {} );
</pre>
<p>results in $w seeing a document like &quot;&lt;foo1&gt;&lt;baz/&gt;&lt;/foo1&gt;&quot;.</p>
<p>This technique is especially useful when subclassing XML::Filter::Merger to implement XInclude-like behavior. Here's a useless example that inserts some content after each &quot;characters()&quot; event:</p>

<pre>    package Subclass;
    use vars qw( @ISA );
    @ISA = qw( XML::Filter::Merger );
    sub characters {
        my $self = shift;
        return $self-&gt;SUPER::characters( @_ )  ## **
            unless $self-&gt;in_master_document;  ## **
        my $r = $self-&gt;SUPER::characters( @_ );
        $self-&gt;set_include_all_roots( 1 );
        XML::SAX::PurePerl-&gt;new( Handler =&gt; $self )-&gt;parse_string( &quot;&lt;hey/&gt;&quot; );
        return $r;
    }
    ## **: It is often important to use the recursion guard shown here
    ## to protect the decision making logic that should only be run on
    ## the events in the master document from being run on events in the
    ## subdocument.  Of course, if you want to apply the logic
    ## recursively, just leave the guard code out (and, yes, in this
    ## example, th guard code is phrased in a slightly redundant fashion,
    ## but we want to make the idiom clear).
</pre>
<p>Feeding this filter &quot;&lt;foo&gt; &lt;/foo&gt;&quot; results in &quot;&lt;foo&gt; &lt;hey/&gt;&lt;/foo&gt;&quot;. We've called set_include_all_roots( 1 ) to get the secondary document's root element included.</p> <h3>Inserting Manifold Documents</h3>
<p>A more involved way suitable to handling consecutive documents it to use the two non-SAX events--&quot;start_manifold_document&quot; and &quot;end_manifold_document&quot;--that are called before the first document to be combined and after the last one, respectively.</p>
<p>The first document to be started after the &quot;start_manifold_document&quot; is the master document and is emitted as-is except that it will contain the contents of all of the other documents just before the root &quot;end_element()&quot; tag. For example:</p>

<pre>    $h-&gt;start_manifold_document( {} );
    $p-&gt;parse_string( &quot;&lt;foo1&gt;&lt;bar /&gt;&lt;/foo1&gt;&quot; );
    $p-&gt;parse_string( &quot;&lt;foo2&gt;&lt;baz /&gt;&lt;/foo2&gt;&quot; );
    $h-&gt;end_manifold_document( {} );
</pre>
<p>results in &quot;&lt;foo&gt;&lt;bar /&gt;&lt;baz /&gt;&lt;/foo&gt;&quot;.</p> <h3>The details</h3>
<p>In case the above was a bit vague, here are the rules this filter lives by.</p>
<p>For the master document:</p>
<ul> <li>Events before the root &quot;end_element&quot; are forwarded as received. Because of the rules for secondary documents, any secondary documents sent to the filter in the midst of a master document will be inserted inline as their events are received.</li> <li>All remaining events, from the root &quot;end_element&quot; are buffered until the <b>end_manifold_document()</b> received, and are then forwarded on.</li>
</ul>
<p>For secondary documents:</p>
<ul> <li>All events before the root &quot;start_element&quot; are discarded. There is no way to recover these (though we can add an option for most non-DTD events, I believe).</li> <li>The root &quot;start_element&quot; is discarded by default, or forwarded if &quot;set_include_all_roots( $v )&quot; has been used to set a true value.</li> <li>All events up to, but not including, the root &quot;end_element&quot; are forwarded as received.</li> <li>The root &quot;end_element&quot; is discarded or forwarded if the matching &quot;start_element&quot; was.</li> <li>All remaining events until and including the &quot;end_document&quot; are forwarded and processing.</li> <li>Secondary documents may contain other secondary documents.</li> <li>Secondary documents need not be well formed. The must, however, be well balanced.</li>
</ul>
<p>This requires very little buffering and is &quot;most natural&quot; with the limitations:</p>
<ul> <li>All of each secondary document's events must all be received between two consecutive events of it's master document. This is because most master document events are not buffered and this filter cannot tell from which upstream source a document came.</li> <li>If the master document should happen to have some egregiously large amount of whitespace, commentary, or illegal events after the root element, buffer memory could be huge. This should be exceedingly rare, even non-existent in the real world.</li> <li>If any documents are not well balanced, the result won't be.</li> <li>  </li>
</ul> <h2>NAME</h2>
<p>XML::Filter::Merger - Assemble multiple SAX streams in to one document</p> <h2>METHODS</h2>
<dl> 
<dt>new</dt> 
<dd> <pre>    my $d = XML::Filter::Merger-&gt;new( \%options );
    </pre> </dd> 
<dt>reset</dt> 
<dd>Clears the filter after an accident. Useful when reusing the filter. <b>new()</b> and <b>start_manifold_document()</b> both call this.</dd> 
<dt>start_manifold_document</dt> 
<dd>This must be called before the master document's &quot;start_document()&quot; if you want XML::Filter::Merger to insert documents that will be sent after the master document. <p>It does not need to be called if you are going to insert secondary documents by sending their events in the midst of processing the master document.</p> <p>It is passed an empty ({}) data structure.</p> </dd>
</dl> <h2>Additional Methods</h2>
<p>These are provided to make it easy for subclasses to find out roughly where they are in the document structure. Generally, these should be called after calling SUPER::start_...() and before calling SUPER::end_...() to be accurate.</p>
<dl> 
<dt>in_master_document</dt> 
<dd>Returns TRUE if the current event is in the first top level document.</dd> 
<dt>document_depth</dt> 
<dd>Gets how many nested documents surround the current document. 0 means that you are in a top level document. In manifold mode, This may or may not be a secondary document: secondary documents may also follow the primary document, in which case they have a document depth of 0.</dd> 
<dt>element_depth</dt> 
<dd>Gets how many nested elements surround the current element in the current input document. Does not count elements from documents surrounding this document.</dd> 
<dt>top_level_document_number</dt> 
<dd>Returns the number of the top level document in a manifold document. This is 0 for the first top level document, which is always the master document.</dd> 
<dt>end_manifold_document</dt> 
<dd>This must be called after the last document's end_document is called. It is passed an empty ({}) data structure which is passed on to the next processor's <b>end_document()</b> call. This call also causes the <b>end_element()</b> for the root element to be passed on.</dd> 
<dt>set_include_all_roots</dt> 
<dd> <pre>    $h-&gt;set_include_all_roots( 1 );
    </pre> <p>Setting this option causes the merger to include all root element nodes, not just the first document's. This means that later documents are treated as subdocuments of the output document, rather than as envelopes carrying subdocuments.</p> <p>Given two documents received are:</p>  <pre> Doc1:   &lt;root1&gt;&lt;foo&gt;&lt;/root1&gt;
 Doc1:   &lt;root2&gt;&lt;bar&gt;&lt;/root2&gt;
 Doc3:   &lt;root3&gt;&lt;baz&gt;&lt;/root3&gt;
    </pre> <p>then with this option cleared (the default), the result looks like:</p>  <pre>    &lt;root1&gt;&lt;foo&gt;&lt;bar&gt;&lt;baz&gt;&lt;/root1&gt;
    </pre> <p>. This is useful when processing document oriented XML and each upstream filter channel gets a complete copy of the document. This is the case with the machine XML::SAX::Manifold and the splitting filter XML::Filter::Distributor.</p> <p>With this option set, the result looks like:</p>  <pre>    &lt;root1&gt;&lt;foo&gt;&lt;root2&gt;&lt;bar&gt;&lt;/root2&gt;&lt;root3&gt;&lt;baz&gt;&lt;/root3&gt;&lt;/root1&gt;
    </pre> <p>This is useful when processing record oriented XML, where the first document only contains the preamble and postamble for the records and not all of the records. This is the case with the machine XML::SAX::ByRecord and the splitting filter XML::Filter::DocSplitter.</p> <p>The two splitter filters mentioned set this feature appropriately.</p> </dd>
</dl> <h2>LIMITATIONS</h2>
<p>The events before and after a secondary document's root element events are discarded. It is conceivable that characters, PIs and commentary outside the root element might need to be kept. This may be added as an option.</p>
<p>The DocumentLocators are not properly managed: they should be saved and restored around each each secondary document.</p>
<p>Does not yet buffer all events after the first document's root end_element event.</p>
<p>If these bite you, contact me.</p> <h2>AUTHOR</h2>
<pre>    Barrie Slaymaker &lt;barries@slaysys.com&gt;
</pre> <h2>COPYRIGHT</h2>
<pre>    Copyright 2002, Barrie Slaymaker, All Rights Reserved.
</pre>
<p>You may use this module under the terms of the Artistic, GNU Public, or BSD licenses, you choice.</p> <h2>AUTHORS</h2>
<ul> <li>Barry Slaymaker</li> <li>Chris Prather &lt;chris@prather.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 by Barry Slaymaker.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
