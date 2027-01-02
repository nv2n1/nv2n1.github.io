---
title: "Badger::Codec::Storable(3)"
name: "badger-codec-storable"
section: "3"
letter: "b"
url: "/docs/linux/man/3-badger-codec-storable/"
description: "Badger::Codec::Storable – encode/decode data using Storable"
---

<p>Badger::Codec::Storable – encode/decode data using Storable</p> <h2>SYNOPSIS</h2>
<pre><code>    use Badger::Codec::Storable;
    
    my $codec = Badger::Codec::Storable-&gt;new();
    my $enc   = $codec-&gt;encode({ pi =&gt; 3.14, e =&gt; 2.718 });
    my $dec   = $codec-&gt;decode($encoded);</code></pre><h2>DESCRIPTION</h2>
<p>This module implements a subclass of Badger::Codec which uses the freeze() and thaw() subroutines provided by the Storable module to encode and decode data.</p>
<p>It a very thin wrapper around the Storable module and offers no functional advantage over it. It exist only to provide a consistent API with other Badger::Codec modules.</p> <h2>METHODS</h2> <h3>encode($data)</h3>
<p>Encodes the data referenced by the first argument using freeze().</p>

<pre>    $encoded = Badger::Codec::Storable-&gt;encode($data);
</pre> <h3>decode($html)</h3>
<p>Decodes the encoded data passed as the first argument using thaw().</p>

<pre>    $decoded = Badger::Codec::Storable-&gt;decode($encoded);
</pre> <h3><b>encoder()</b></h3>
<p>This method returns a reference to the real subroutine that's doing all the encoding work, i.e. the freeze() method in Storable.</p> <h3><b>decoder()</b></h3>
<p>This method returns a reference to the real subroutine that's doing all the decoding work, i.e. the thaw() method in Storable.</p> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;http://wardley.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2005-2009 Andy Wardley. All rights reserved.</p> <h2>SEE ALSO</h2>
<p>Badger::Codec, Storable</p>
