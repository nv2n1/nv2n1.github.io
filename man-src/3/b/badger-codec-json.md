---
title: "Badger::Codec::JSON(3)"
name: "badger-codec-json"
section: "3"
letter: "b"
url: "/docs/linux/man/3-badger-codec-json/"
description: "Badger::Codec::JSON – encode/decode data using JSON"
---

<p>Badger::Codec::JSON – encode/decode data using JSON</p> <h2>SYNOPSIS</h2>
<pre><code>    use Badger::Codec::JSON;
    my $codec   = Badger::Codec::JSON-&gt;new();
    my $encoded = $codec-&gt;encode({ msg =&gt; "Hello World" });
    my $decoded = $codec-&gt;decode($encoded);</code></pre><h2>DESCRIPTION</h2>
<p>This module implements a subclass of Badger::Codec which uses the JSON::XS or JSON module (whichever you have installed) to encode and decode data to and from JSON. It is little more than an adapter module to fit JSON into the Badger::Codec mould.</p> <h2>METHODS</h2> <h3>encode($data)</h3>
<p>Encodes the Perl data in $data to a JSON string. This method is a wrapper around the internal the <b>encode_json()</b> subroutine.</p>

<pre>    $encoded = Badger::Codec::JSON-&gt;encode($data);
</pre> <h3>decode($json)</h3>
<p>Decodes the encoded JSON string in $json back into a Perl data structure. This method is a wrapper around the internal the <b>decode_json()</b> subroutine.</p>

<pre>    $decoded = Badger::Codec::JSON-&gt;decode($encoded);
</pre> <h3><b>encoder()</b></h3>
<p>This method returns a reference to the real subroutine that's doing all the encoding work, i.e. the internal encode_json() subroutine.</p> <h3><b>decoder()</b></h3>
<p>This method returns a reference to the real subroutine that's doing all the decoding work, i.e. the decode_json() subroutine in JSON.</p> <h2>INTERNAL SUBROUTINES</h2> <h3>encode_json($data)</h3>
<p>This is the internal subroutine that encodes the JSON data. It delegates to the JSON::XS or JSON module, depending on which you have installed.</p> <h3>decode_json($json)</h3>
<p>This is the internal subroutine that decodes the JSON data. As per <b>encode_json()</b>, it delegates the task to the JSON::XS or JSON module.</p> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;http://wardley.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2005-2009 Andy Wardley. All rights reserved.</p> <h2>SEE ALSO</h2>
<p>Badger::Codecs, Badger::Codec, JSON</p>
