---
title: "Badger::Codec::Base64(3)"
name: "badger-codec-base64"
section: "3"
letter: "b"
url: "/docs/linux/man/3-badger-codec-base64/"
description: "Badger::Codec::Base64 – encode/decode data using MIME::Base64"
---

<p>Badger::Codec::Base64 – encode/decode data using MIME::Base64</p> <h2>SYNOPSIS</h2>
<pre><code>    use Badger::Codec::Base64;
    my $codec   = Badger::Codec::Base64-&gt;new();
    my $encoded = $codec-&gt;encode("Hello World");
    my $decoded = $codec-&gt;decode($encoded);</code></pre><h2>DESCRIPTION</h2>
<p>This module implements a subclass of Badger::Codec which uses the &quot;encode_base64&quot; and &quot;decode_base64&quot; subroutines provided by the MIME::Base64 module to encode and decode data.</p>
<p>It a very thin wrapper around the &quot;MIME::Base64&quot; module and offers no functional advantage over it. It exist only to provide a consistent API with other Badger::Codec modules.</p> <h2>METHODS</h2> <h3>encode($data)</h3>
<p>Encodes the data referenced by the first argument using encode_base64().</p>

<pre>    $encoded = Badger::Codec::Base64-&gt;encode($data);
</pre> <h3>decode($data)</h3>
<p>Decodes the encoded data passed as the first argument using decode_base64().</p>

<pre>    $decoded = Badger::Codec::Base64-&gt;decode($encoded);
</pre> <h3><b>encoder()</b></h3>
<p>This method returns a reference to the real subroutine that's doing all the encoding work, i.e. the encode_base64() method in MIME::Base64.</p> <h3><b>decoder()</b></h3>
<p>This method returns a reference to the real subroutine that's doing all the decoding work, i.e. the decode_base64() method in MIME::Base64.</p> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;http://wardley.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2005-2009 Andy Wardley. All rights reserved.</p> <h2>SEE ALSO</h2>
<p>Badger::Codecs, Badger::Codec, MIME::Base64</p>
