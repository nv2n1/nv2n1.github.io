---
title: "KinoSearch1::InvIndexer(3)"
name: "kinosearch1-invindexer"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kinosearch1-invindexer/"
description: "KinoSearch1::InvIndexer – build inverted indexes"
---

<p>KinoSearch1::InvIndexer – build inverted indexes</p> <h2>SYNOPSIS</h2>
<pre><code>    use KinoSearch1::InvIndexer;
    use KinoSearch1::Analysis::PolyAnalyzer;
    my $analyzer
        = KinoSearch1::Analysis::PolyAnalyzer-&gt;new( language =&gt; 'en' );
    my $invindexer = KinoSearch1::InvIndexer-&gt;new(
        invindex =&gt; '/path/to/invindex',
        create   =&gt; 1,
        analyzer =&gt; $analyzer,
    );
    $invindexer-&gt;spec_field( 
        name  =&gt; 'title' 
        boost =&gt; 3,
    );
    $invindexer-&gt;spec_field( name =&gt; 'bodytext' );
    while ( my ( $title, $bodytext ) = each %source_documents ) {
        my $doc = $invindexer-&gt;new_doc($title);
        $doc-&gt;set_value( title    =&gt; $title );
        $doc-&gt;set_value( bodytext =&gt; $bodytext );
        $invindexer-&gt;add_doc($doc);
    }
    $invindexer-&gt;finish;</code></pre><h2>DESCRIPTION</h2>
<p>The InvIndexer class is KinoSearch1's primary tool for creating and modifying inverted indexes, which may be searched using KinoSearch1::Searcher.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>    my $invindexer = KinoSearch1::InvIndexer-&gt;new(
        invindex =&gt; '/path/to/invindex',  # required
        create   =&gt; 1,                    # default: 0
        analyzer =&gt; $analyzer,            # default: no-op Analyzer
    );
</pre>
<p>Create an InvIndexer object.</p>
<ul> <li><b>invindex</b> - can be either a filepath, or an InvIndex subclass such as KinoSearch1::Store::FSInvIndex or KinoSearch1::Store::RAMInvIndex.</li> <li><b>create</b> - create a new invindex, clobbering an existing one if necessary.</li> <li><b>analyzer</b> - an object which subclasses KinoSearch1::Analysis::Analyzer, such as a PolyAnalyzer.</li>
</ul> <h3>spec_field</h3>
<pre>    $invindexer-&gt;spec_field(
        name       =&gt; 'url',      # required
        boost      =&gt; 1,          # default: 1,
        analyzer   =&gt; undef,      # default: analyzer spec'd in new()
        indexed    =&gt; 0,          # default: 1
        analyzed   =&gt; 0,          # default: 1
        stored     =&gt; 1,          # default: 1
        compressed =&gt; 0,          # default: 0
        vectorized =&gt; 0,          # default: 1
    );
</pre>
<p>Define a field.</p>
<ul> <li><b>name</b> - the field's name.</li> <li><b>boost</b> - A multiplier which determines how much a field contributes to a document's score.</li> <li><b>analyzer</b> - By default, all indexed fields are analyzed using the analyzer that was supplied to <b>new()</b>. Supplying an alternate for a given field overrides the primary analyzer.</li> <li><b>indexed</b> - index the field, so that it can be searched later.</li> <li><b>analyzed</b> - analyze the field, using the relevant Analyzer. Fields such as &quot;category&quot; or &quot;product_number&quot; might be indexed but not analyzed.</li> <li><b>stored</b> - store the field, so that it can be retrieved when the document turns up in a search.</li> <li><b>compressed</b> - compress the stored field, using the zlib compression algorithm.</li> <li><b>vectorized</b> - store the field's &quot;term vectors&quot;, which are required by KinoSearch1::Highlight::Highlighter for excerpt selection and search term highlighting.</li>
</ul> <h3>new_doc</h3>
<pre>    my $doc = $invindexer-&gt;new_doc;
</pre>
<p>Spawn an empty KinoSearch1::Document::Doc object, primed to accept values for the fields spec'd by spec_field.</p> <h3>add_doc</h3>
<pre>    $invindexer-&gt;add_doc($doc);
</pre>
<p>Add a document to the invindex.</p> <h3>add_invindexes</h3>
<pre>    my $invindexer = KinoSearch1::InvIndexer-&gt;new( 
        invindex =&gt; $invindex,
        analyzer =&gt; $analyzer,
    );
    $invindexer-&gt;add_invindexes( $another_invindex, $yet_another_invindex );
    $invindexer-&gt;finish;
</pre>
<p>Absorb existing invindexes into this one. May only be called once per InvIndexer. <b>add_invindexes()</b> and <b>add_doc()</b> cannot be called on the same InvIndexer.</p> <h3>delete_docs_by_term</h3>
<pre>    my $term = KinoSearch1::Index::Term-&gt;new( 'id', $unique_id );
    $invindexer-&gt;delete_docs_by_term($term);
</pre>
<p>Mark any document which contains the supplied term as deleted, so that it will be excluded from search results. For more info, see Deletions in KinoSearch1::Docs::FileFormat.</p> <h3>finish</h3>
<pre>    $invindexer-&gt;finish( 
        optimize =&gt; 1, # default: 0
    );
</pre>
<p>Finish the invindex. Invalidates the InvIndexer. Takes one hash-style parameter.</p>
<dl> 
<dt>•</dt> 
<dd><b>optimize</b> - If optimize is set to 1, the invindex will be collapsed to its most compact form, which will yield the fastest queries.</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright 2005-2010 Marvin Humphrey</p> <h2>LICENSE, DISCLAIMER, BUGS, etc.</h2>
<p>See KinoSearch1 version 1.01.</p>
