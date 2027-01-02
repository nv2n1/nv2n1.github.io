---
title: "Badger::Codec::Chain(3)"
name: "badger-codec-chain"
section: "3"
letter: "b"
url: "/docs/linux/man/3-badger-codec-chain/"
description: "Badger::Codec::Chain – encode/decode data using multiple codecs"
---

<p>Badger::Codec::Chain – encode/decode data using multiple codecs</p> <h2>SYNOPSIS</h2>
<pre><code>    use Badger::Codec::Chain;
    
    # compact form
    my $codec = Badger::Codec::Chain-&gt;new('storable+base64');
    
    # explicit form
    my $codec = Badger::Codec::Chain-&gt;new('storable', 'base64');
    
    # encode/decode data using codec chain
    my $enc   = $codec-&gt;encode({ pi =&gt; 3.14, e =&gt; 2.718 });
    my $dec   = $codec-&gt;decode($encoded);</code></pre><h2>DESCRIPTION</h2>
<p>This module implements a subclass of Badger::Codec which chains together any number of other codec modules.</p> <h2>METHODS</h2> <h3>new(@codecs)</h3>
<p>Constructor method to create a new codec chain. The codecs can be specified by name or as references to Badger::Codec objects.</p>

<pre>    # by name
    my $codec = Badger::Codec::Chain-&gt;new('storable', 'base64');
    
    # by object reference
    my $codec = Badger::Codec::Chain-&gt;new(
        Badger::Codec-&gt;codec('storable'), 
        Badger::Codec-&gt;codec('base64'), 
    );
</pre>
<p>You can also use the compact form where multiple codec names are separated by &quot;+&quot;.</p>

<pre>    # compact form
    my $codec = Badger::Codec::Chain-&gt;new('storable+base64');
</pre> <h3>encode($data)</h3>
<p>Encodes the data referenced by the first argument using all the codecs in the chain.</p>

<pre>    $encoded = $codec-&gt;encode($data);
</pre> <h3>decode($html)</h3>
<p>Decodes the encoded data passed as the first argument using all the codecs in the chain <b>in reverse order</b>.</p>

<pre>    $decoded = $codec-&gt;decode($encoded);
</pre> <h3><b>encoder()</b></h3>
<p>Returns a reference to a subroutine which performs the encoding operation.</p> <h3><b>decoder()</b></h3>
<p>Returns a reference to a subroutine which performs the decoding operation.</p> <h2>INTERNAL METHODS</h2> <h3>coder(@coders)</h3>
<p>Internal method to construct an encoder or decoder subroutine for a codec chain.</p> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;http://wardley.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2005-2009 Andy Wardley. All rights reserved.</p> <h2>SEE ALSO</h2>
<p>Badger::Codecs, Badger::Codec.</p>
