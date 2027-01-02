---
title: "XML::Filter::Tee(3)"
name: "xml-filter-tee"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-filter-tee/"
description: "XML::Filter::Tee – Send SAX events to multiple processor, with switching"
---

<p>XML::Filter::Tee – Send SAX events to multiple processor, with switching</p> <h2>VERSION</h2>
<p>version 0.46</p> <h2>SYNOPSIS</h2>
<pre><code>    my $t = XML::Filter::Tee-&gt;new(
        { Handler =&gt; $h0 },
        { Handler =&gt; $h1 },
        { Handler =&gt; $h2 },
        ...
    );
    ## Altering the handlers list:
    $t-&gt;set_handlers( $h0, $h1, $h2, $h3 );
    ## Controlling flow to a handler by number and by reference:
    $t-&gt;disable_handler( 0 );
    $t-&gt;enable_handler( 0 );
    $t-&gt;disable_handler( $h0 );
    $t-&gt;enable_handler( $h0 );
    ## Use in a SAX machine (though see L&lt;XML::SAX::Pipeline&gt; and
    ## L&lt;XML::SAX::Tap&gt; for a more convenient way to build a machine
    ## like this):
    my $m = Machine(
        [ Intake =&gt; "XML::Filter::Tee" =&gt; qw( A B ) ],
        [ A      =&gt; "&gt;&gt;log.xml" ],
        [ B      =&gt; \*OUTPUT ],
    );</code></pre><h2>DESCRIPTION</h2>
<p>XML::Filter::Tee is a SAX filter that passes each event it receives on to a list of downstream handlers.</p>
<p>It's like XML::Filter::SAXT in that the events are not buffered; each event is sent first to the tap, and then to the branch (this is different from XML::SAX::Dispatcher, which buffers the events). Unlike XML::Filter::SAXT, it allows it's list of handlers to be reconfigured (via &quot;set_handlers&quot;) and it allows control over which handlers are allowed to receive events. These features are designed to make XML::Filter::Tee instances more useful with SAX machines, but they to add some overhead relative to XML::Filter::SAXT.</p>
<p>The events are not copied, since they may be data structures that are difficult or impossibly to copy properly, like parts of a C-based DOM implementation. This means that the handlers must not alter the events or later handlers will see the alterations.</p> <h2>NAME</h2>
<p>XML::Filter::Tee - Send SAX events to multiple processor, with switching</p> <h2>METHODS</h2>
<dl> 
<dt>new</dt> 
<dd> <pre>    my $t = XML::Filter::Tee-&gt;new(
        { Handler =&gt; $h0 },
        { Handler =&gt; $h1 },
        { Handler =&gt; $h2 },
        ...
    );
    </pre> </dd> 
<dt>set_handlers</dt> 
<dd> <pre>    $t-&gt;set_handlers( $h0, $h1, $h2 );
    $t-&gt;set_handlers( {
            Handler =&gt; $h0,
        },
        {
            Handler =&gt; $h1,
        },
    );
    </pre> <p>Replaces the current list of handlers with new ones.</p> <p>Can also name handlers to make enabling/disabling them by name easier:</p>  <pre>    $m-&gt;set_handlers( {
            Handler =&gt; $validator,
            Name    =&gt; &quot;Validator&quot;,
        },
        {
            Handler =&gt; $outputer,
        },
    );
    $m-&gt;disable_handler( &quot;Validator&quot; );
    </pre> </dd> 
<dt>disable_handler</dt> 
<dd> <pre>    $t-&gt;disable_handler( 0 );            ## By location
    $t-&gt;disable_handler( &quot;Validator&quot; );  ## By name
    $t-&gt;disable_handler( $h0 );          ## By reference
    </pre> <p>Stops sending events to the indicated handler.</p> </dd> 
<dt>enable_handler</dt> 
<dd> <pre>    $t-&gt;enable_handler( 0 );            ## By location
    $t-&gt;enable_handler( &quot;Validator&quot; );  ## By name
    $t-&gt;enable_handler( $h0 );          ## By reference
    </pre> <p>Stops sending events to the indicated handler.</p> </dd>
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
