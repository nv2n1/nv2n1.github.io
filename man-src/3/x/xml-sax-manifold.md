---
title: "XML::SAX::Manifold(3)"
name: "xml-sax-manifold"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-sax-manifold/"
description: "XML::SAX::Manifold – Multipass processing of documents"
---

<p>XML::SAX::Manifold – Multipass processing of documents</p> <h2>VERSION</h2>
<p>version 0.46</p> <h2>SYNOPSIS</h2>
<pre><code>    use XML::SAX::Machines qw( Manifold ) ;
    my $m = Manifold(
        $channel0,
        $channel1,
        $channel2,
        {
            Handler =&gt; $h, ## optional
        }
    );</code></pre><h2>DESCRIPTION</h2>
<p>XML::SAX::Manifold is a SAX machine that allows &quot;multipass&quot; processing of a document by sending the document through several channels of SAX processors one channel at a time. A channel may be a single SAX processor or a pipeline (see XML::SAX::Pipeline).</p>
<p>The results of each channel are aggregated by a SAX filter that supports the &quot;end_all&quot; event, &quot;XML::Filter::Merger&quot; by default. See the section on writing an aggregator and XML::Filter::Merger.</p>
<p>This differs from XML::Filter::SAXT in that the channels are prioritized and each channel receives all events for a document before the next channel receives any events. XML::SAX::Manifold buffers all events while feeding them to the highest priority channel ($processor1 in the synopsis), and replays them for each lower priority channel one at a time.</p>
<p>The event flow for the example in the SYNOPSIS would look like the following, with the numbers next to the connection arrow indicating when the document's events flow along that arrow.</p>

<pre>   +--------------------------------------------------------+
   |         An XML::SAX::Manifold instance                 |
   |                                                        |
   |               +-----------+                            |
   |            +-&gt;| Channel_0 |-+                          |
   |          1/   +-----------+  \1                        |
   |  Intake  /                    \                        |
 1 |  +------+ 2   +-----------+  2 \    +--------+ Exhaust |   
 --+-&gt;| Dist |----&gt;| Channel_1 |-----*--&gt;| Merger |---------+--&gt; $h
   |  +------+     +-----------+    /    +--------+         |
   |          \3                  3/                        |
   |           \   +-----------+  /                         |
   |            +-&gt;| Channel_2 |-+                          |
   |               +-----------+                            |
   +--------------------------------------------------------+
</pre>
<p>Here's the timing of the event flows:</p>

<pre>   1: upstream -&gt; Dist. -&gt; Channel_0 -&gt; Merger -&gt; downstream
   2:             Dist. -&gt; Channel_1 -&gt; Merger -&gt; downstream
   3:             Dist. -&gt; Channel_2 -&gt; Merger -&gt; downstream
</pre>
<p>When the document arrives from upstream, the events all arrive during time period 1 and are buffered and also passed through Channel_0 and Channel_0's output is sent to the Merger. After all events have been received (as indicated by an &quot;end_document&quot; event from upstream), all events are then played back through Channel_1 and then through Channel_2 (which also output to the Merger).</p>
<p>It's the merger's job to assemble the three documents it receives in to one document; see XML::Filter::Merger for details.</p> <h2>NAME</h2>
<p>XML::SAX::Manifold - Multipass processing of documents</p> <h2>METHODS</h2>
<dl> 
<dt>new</dt> 
<dd> <pre>    my $d = XML::SAX::Manifold-&gt;new( @channels, \%options );
    </pre> <p>Longhand for calling the Manifold function exported by XML::SAX::Machines.</p> </dd>
</dl> <h2>Writing an aggregator.</h2>
<p>To be written. Pretty much just that &quot;start_manifold_processing&quot; and &quot;end_manifold_processing&quot; need to be provided. See XML::Filter::Merger and it's source code for a starter.</p> <h2>AUTHORS</h2>
<ul> <li>Barry Slaymaker</li> <li>Chris Prather &lt;chris@prather.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 by Barry Slaymaker.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
