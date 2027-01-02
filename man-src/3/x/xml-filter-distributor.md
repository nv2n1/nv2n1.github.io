---
title: "XML::Filter::Distributor(3)"
name: "xml-filter-distributor"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-filter-distributor/"
description: "XML::Filter::Distributor – Multipass processing of documents"
---

<p>XML::Filter::Distributor – Multipass processing of documents</p> <h2>VERSION</h2>
<p>version 0.46</p> <h2>SYNOPSIS</h2>
<pre><code>    ## See XML::SAX::Manifold for an easier way to use this filter.
    use XML::SAX::Machines qw( Machine ) ;
    ## See the wondrous ASCII ART below for help visualizing this
    ## XML::SAX::Manifold makes this a lot easier.
    my $m = Machine(
        [ Intake =&gt; "XML::Filter::Distributor" =&gt; qw( V TOC Body ) ],
            [ V      =&gt; "My::Validator" ],
            [ TOC    =&gt; "My::TOCExtractor" =&gt; qw( Merger ) ],
            [ Body   =&gt; "My::BodyMasseuse" =&gt; qw( Merger ) ],
        [ Merger =&gt; "XML::Filter::Merger" =&gt; qw( Output ) ],
        [ Output =&gt; \*STDOUT ],
    );
    ## Let the distributor coordinate with the merger.
    ## XML::SAX::Manifold does this for you.
    $m-&gt;Intake-&gt;set_aggregator( $m-&gt;Merger );
    $m-&gt;parse_file( "foo" );</code></pre><h2>DESCRIPTION</h2>
<p>XML::Filter::Distributor is a SAX filter that allows &quot;multipass&quot; processing of a document by sending the document through several channels of SAX processors one channel at a time. A channel may be a single SAX processor or a machine like a pipeline (see XML::SAX::Pipeline).</p>
<p>This can be used to send the source document through one entire processing chain before beginning the next one, for instance if the first channel is a validator or linter that throws exceptions on error.</p>
<p>It can also be used to run the document through multiple processing chains and glue all of the chains' output documents back together with something like XML::Filter::Merger. The SYNOPSIS does both.</p>
<p>This differs from XML::Filter::SAXT in that the channels are prioritized and each channel receives all events for a document before the next channel receives any events. XML::Filter::Distributor buffers all events while feeding them to the highest priority channel ($processor1 in the synopsis), and replays them for each lower priority channel one at a time.</p>
<p>The event flow for the example in the SYNOPSIS would look like, with the numbers next to the connection arrow indicating when the document's events flow along that arrow.</p>

<pre>                            +-------------+
                         +-&gt;| Validator   |
                       1/   +-------------+
                       /
          1   +-------+ 2   +--------------+ 2    +--------+      
 upstream ----| Dist. |----&gt;| TOCExtractor |--*--&gt;| Merger |-&gt; STDOUT
              +-------+     +--------------+ /    +--------+   
                       \3                   /3
                        \   +--------------+
                         +-&gt;| BodyMasseuse |
                            +--------------+                         |
</pre>
<p>Here's the timing of the event flows:</p>

<pre>   1: upstream -&gt; Dist -&gt;  Validator
   2:             Dist -&gt; TOCExtractorc -&gt; Merger -&gt; STDOUT
   3:             Dist -&gt; BodyMassseuse -&gt; Merger -&gt; STDOUT
</pre>
<p>When the document arrives from upstream, the events all arrive during time period 1 and are buffered and also passed through processor 1. After all events have been received (as indicated by an &quot;end_document&quot; event from upstream), all events are then played back through processor 2, and then through processor 3.</p> <h2>NAME</h2>
<p>XML::Filter::Distributor - Multipass processing of documents</p> <h2>METHODS</h2>
<dl> 
<dt>new</dt> 
<dd> <pre>    my $d = XML::Filter::Distributor-&gt;new(
        { Handler =&gt; $h1 },
        { Handler =&gt; $h2 },
        ...
    );
    </pre> <p>A channel may be any SAX machine, frequently they are pipelines.</p> </dd> 
<dt>set_handlers</dt> 
<dd> <pre>    $p-&gt;set_handlers( $handler1, $handler2 );
    </pre> <p>Provided for compatibility with other SAX processors, use set_handlers instead.</p> </dd> 
<dt>set_handler</dt> 
<dd>Provided for compatibility with other SAX processors, use set_handlers instead.</dd>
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
