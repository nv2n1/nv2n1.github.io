---
title: "XML::SAX::ByRecord(3)"
name: "xml-sax-byrecord"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-sax-byrecord/"
description: "XML::SAX::ByRecord – Record oriented processing of (data) documents"
---

<p>XML::SAX::ByRecord – Record oriented processing of (data) documents</p> <h2>VERSION</h2>
<p>version 0.46</p> <h2>SYNOPSIS</h2>
<pre><code>    use XML::SAX::Machines qw( ByRecord ) ;
    my $m = ByRecord(
        "My::RecordFilter1",
        "My::RecordFilter2",
        ...
        {
            Handler =&gt; $h, ## optional
        }
    );
    $m-&gt;parse_uri( "foo.xml" );</code></pre><h2>DESCRIPTION</h2>
<p>XML::SAX::ByRecord is a SAX machine that treats a document as a series of records. Everything before and after the records is emitted as-is while the records are excerpted in to little mini-documents and run one at a time through the filter pipeline contained in ByRecord.</p>
<p>The output is a document that has the same exact things before, after, and between the records that the input document did, but which has run each record through a filter. So if a document has 10 records in it, the per-record filter pipeline will see 10 sets of ( start_document, body of record, end_document ) events. An example is below.</p>
<p>This has several use cases:</p>
<ul> <li>Big, record oriented documents <p>Big documents can be treated a record at a time with various DOM oriented processors like XML::Filter::XSLT.</p> </li> <li>Streaming XML <p>Small sections of an XML stream can be run through a document processor without holding up the stream.</p> </li> <li>Record oriented style sheets / processors <p>Sometimes it's just plain easier to write a style sheet or SAX filter that applies to a single record at at time, rather than having to run through a series of records.</p> </li>
</ul> <h3>Topology</h3>
<p>Here's how the innards look:</p>

<pre>   +-----------------------------------------------------------+
   |                  An XML:SAX::ByRecord                     |
   |    Intake                                                 |
   |   +----------+    +---------+         +--------+  Exhaust |
 --+--&gt;| Splitter |---&gt;| Stage_1 |--&gt;...--&gt;| Merger |----------+-----&gt;
   |   +----------+    +---------+         +--------+          |
   |               \                            ^              |
   |                \                           |              |
   |                 +----------&gt;---------------+              |
   |                   Events not in any records               |
   |                                                           |
   +-----------------------------------------------------------+
</pre>
<p>The &quot;Splitter&quot; is an XML::Filter::DocSplitter by default, and the &quot;Merger&quot; is an XML::Filter::Merger by default. The line that bypasses the &quot;Stage_1 ...&quot; filter pipeline is used for all events that do not occur in a record. All events that occur in a record pass through the filter pipeline.</p> <h3>Example</h3>
<p>Here's a quick little filter to uppercase text content:</p>

<pre>    package My::Filter::Uc;
    use vars qw( @ISA );
    @ISA = qw( XML::SAX::Base );
    use XML::SAX::Base;
    sub characters {
        my $self = shift;
        my ( $data ) = @_;
        $data-&gt;{Data} = uc $data-&gt;{Data};
        $self-&gt;SUPER::characters( @_ );
    }
</pre>
<p>And here's a little machine that uses it:</p>

<pre>    $m = Pipeline(
        ByRecord( &quot;My::Filter::Uc&quot; ),
        \$out,
    );
</pre>
<p>When fed a document like:</p>

<pre>    &lt;root&gt; a
        &lt;rec&gt;b&lt;/rec&gt; c
        &lt;rec&gt;d&lt;/rec&gt; e
        &lt;rec&gt;f&lt;/rec&gt; g
    &lt;/root&gt;
</pre>
<p>the output looks like:</p>

<pre>    &lt;root&gt; a
        &lt;rec&gt;B&lt;/rec&gt; c
        &lt;rec&gt;C&lt;/rec&gt; e
        &lt;rec&gt;D&lt;/rec&gt; g
    &lt;/root&gt;
</pre>
<p>and the My::Filter::Uc got three sets of events like:</p>

<pre>    start_document
    start_element: &lt;rec&gt;
    characters:    'b'
    end_element:   &lt;/rec&gt;
    end_document
    start_document
    start_element: &lt;rec&gt;
    characters:    'd'
    end_element:   &lt;/rec&gt;
    end_document
    start_document
    start_element: &lt;rec&gt;
    characters:   'f'
    end_element:   &lt;/rec&gt;
    end_document
</pre> <h2>NAME</h2>
<p>XML::SAX::ByRecord - Record oriented processing of (data) documents</p> <h2>METHODS</h2>
<dl> 
<dt>new</dt> 
<dd> <pre>    my $d = XML::SAX::ByRecord-&gt;new( @channels, \%options );
    </pre> <p>Longhand for calling the ByRecord function exported by XML::SAX::Machines.</p> </dd>
</dl> <h2>CREDIT</h2>
<p>Proposed by Matt Sergeant, with advise by Kip Hampton and Robin Berjon.</p> <h2>Writing an aggregator.</h2>
<p>To be written. Pretty much just that &quot;start_manifold_processing&quot; and &quot;end_manifold_processing&quot; need to be provided. See XML::Filter::Merger and it's source code for a starter.</p> <h2>AUTHORS</h2>
<ul> <li>Barry Slaymaker</li> <li>Chris Prather &lt;chris@prather.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 by Barry Slaymaker.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
