---
title: "XML::SAX::Tap(3)"
name: "xml-sax-tap"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-sax-tap/"
description: "XML::SAX::Tap – Tap a pipeline of SAX processors"
---

<p>XML::SAX::Tap – Tap a pipeline of SAX processors</p> <h2>VERSION</h2>
<p>version 0.46</p> <h2>SYNOPSIS</h2>
<pre><code>    use XML::SAX::Machines qw( Pipeline Tap ) ;
    my $m = Pipeline(
        "UpstreamFilter",
        Tap( "My::Reformatter", \*STDERR ),
        "DownstreamFilter",
    );
    my $m = Pipeline(
        "UpstreamFilter",
        Tap( "| xmllint --format -" ),
        "DownstreamFilter",
    );</code></pre><h2>DESCRIPTION</h2>
<p>XML::SAX::Tap is a SAX machine that passes each event it receives on to a brach handler and then on down to it's main handler. This allows debugging output, logging output, validators, and other processors (and machines, of course) to be placed in a pipeline. This differs from XML::Filter::Tee, XML::Filter::SAXT and XML::SAX::Distributer in that a tap is also a pipeline; it contains the processoring that handles the tap.</p>
<p>It's like XML::Filter::Tee in that the events are not buffered; each event is sent first to the tap, and then to the branch (this is different from XML::SAX::Dispatcher, which buffers the events).</p>
<p>It's like XML::SAX::Pipeline in that it contains a series of processors in a pipeline; these comprise the &quot;tapping&quot; processors:</p>

<pre>            +----------------------------------------------+
            |                  Tap instance                |
            |                                              |
            |  Intake                                      |
            |  +-----+    +---------+        +---------+   |
 upstream --+-&gt;| Tee |---&gt;| Stage_0 |--...--&gt;| Stage_N |   |
            |  +-----+    +---------+        +---------+   |
            |         \                                    |
            |          \                          Exhaust  |
            |           +----------------------------------+--&gt; downstream
            |                                              |
            +----------------------------------------------+
</pre>
<p>The events are not copied, since they may be data structures that are difficult or impossibly to copy properly, like parts of a C-based DOM implementation.</p>
<p>Events go to the tap first so that you can validate events using a tap that throws exceptions and they will be acted on before the tap's handler sees them.</p>
<p>This machine has no &quot;Exhaust&quot; port (see XML::SAX::Machine for details about &quot;Intake&quot; and &quot;Exhaust&quot; ports).</p> <h2>NAME</h2>
<p>XML::SAX::Tap - Tap a pipeline of SAX processors</p> <h2>METHODS</h2>
<dl> 
<dt>new</dt> 
<dd> <pre>    my $tap = XML::SAX::Tap-&gt;new( @tap_processors, \%options );
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<pre>    Barrie Slaymaker &lt;barries@slaysys.com&gt;
</pre> <h2>COPYRIGHT</h2>
<pre>    Copyright 2002, Barrie Slaymaker, All Rights Reserved
</pre>
<p>You may use this module under the terms of the Artistic, GNU Public, or BSD licenses, as you choose.</p> <h2>AUTHORS</h2>
<ul> <li>Barry Slaymaker</li> <li>Chris Prather &lt;chris@prather.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 by Barry Slaymaker.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
