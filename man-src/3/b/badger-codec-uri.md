---
title: "Badger::Codec::URI(3)"
name: "badger-codec-uri"
section: "3"
letter: "b"
url: "/docs/linux/man/3-badger-codec-uri/"
description: "Badger::Codec::URI – URI encode/decode"
---

<p>Badger::Codec::URI – URI encode/decode</p> <h2>SYNOPSIS</h2>
<pre><code>    use Badger::Codec::URI;
    my $codec   = Badger::Codec::URI-&gt;new();
    my $encoded = $codec-&gt;encode("Hello World!");
    my $decoded = $codec-&gt;decode($encoded);</code></pre><h2>DESCRIPTION</h2>
<p>This module implements a subclass of Badger::Codec for URI encoding and decoding.</p> <h2>FUNCTIONS</h2> <h3>encode_uri($data)</h3>
<p>This function URI-encodes the $data passed as an argument.</p> <h3>decode_uri($data)</h3>
<p>This function URI-decodes the $data passed as an argument.</p> <h2>METHODS</h2> <h3>encode($data)</h3>
<p>This method URI-encodes the data referenced by the first argument. It delegates to the <b>encode_uri()</b> function.</p>

<pre>    $encoded = Badger::Codec::URI-&gt;encode($data);
</pre> <h3>decode($data)</h3>
<p>This method decodes the encoded data passed as the first argument. It delegates to the <b>decode_uri()</b> function.</p>

<pre>    $decoded = Badger::Codec::URI-&gt;decode($encoded);
</pre> <h3><b>encoder()</b></h3>
<p>This method returns a reference to the <b>encode_uri()</b> function.</p> <h3><b>decoder()</b></h3>
<p>This method returns a reference to the <b>decode_uri()</b> function.</p> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;http://wardley.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2008-2009 Andy Wardley. All rights reserved.</p> <h2>SEE ALSO</h2>
<p>Badger::Codecs, Badger::Codec</p>
