---
title: "TAP::Parser::Multiplexer(3)"
name: "tap-parser-multiplexer"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tap-parser-multiplexer/"
description: "TAP::Parser::Multiplexer – Multiplex multiple TAP::Parsers"
---

<p>TAP::Parser::Multiplexer – Multiplex multiple TAP::Parsers</p> <h2>VERSION</h2>
<p>Version 3.50</p> <h2>SYNOPSIS</h2>
<pre><code>    use TAP::Parser::Multiplexer;
    my $mux = TAP::Parser::Multiplexer-&gt;new;
    $mux-&gt;add( $parser1, $stash1 );
    $mux-&gt;add( $parser2, $stash2 );
    while ( my ( $parser, $stash, $result ) = $mux-&gt;next ) {
        # do stuff
    }</code></pre><h2>DESCRIPTION</h2>
<p>&quot;TAP::Parser::Multiplexer&quot; gathers input from multiple TAP::Parsers. Internally it calls select on the input file handles for those parsers to wait for one or more of them to have input available.</p>
<p>See TAP::Harness for an example of its use.</p> <h2>METHODS</h2> <h3>Class Methods</h3>
<p><i>&quot;new&quot;</i><i></i></p>

<pre>    my $mux = TAP::Parser::Multiplexer-&gt;new;
</pre>
<p>Returns a new &quot;TAP::Parser::Multiplexer&quot; object.</p> <h3>Instance Methods</h3>
<p><i>&quot;add&quot;</i><i></i></p>

<pre>  $mux-&gt;add( $parser, $stash );
</pre>
<p>Add a TAP::Parser to the multiplexer. $stash is an optional opaque reference that will be returned from &quot;next&quot; along with the parser and the next result.</p>
<p><i>&quot;parsers&quot;</i><i></i></p>

<pre>  my $count   = $mux-&gt;parsers;
</pre>
<p>Returns the number of parsers. Parsers are removed from the multiplexer when their input is exhausted.</p>
<p><i>&quot;next&quot;</i><i></i></p>
<p>Return a result from the next available parser. Returns a list containing the parser from which the result came, the stash that corresponds with that parser and the result.</p>

<pre>    my ( $parser, $stash, $result ) = $mux-&gt;next;
</pre>
<p>If $result is undefined the corresponding parser has reached the end of its input (and will automatically be removed from the multiplexer).</p>
<p>When all parsers are exhausted an empty list will be returned.</p>

<pre>    if ( my ( $parser, $stash, $result ) = $mux-&gt;next ) {
        if ( ! defined $result ) {
            # End of this parser
        }
        else {
            # Process result
        }
    }
    else {
        # All parsers finished
    }
</pre> <h2>See Also</h2>
<p>TAP::Parser</p>
<p>TAP::Harness</p>
