---
title: "Badger::Codec::YAML(3)"
name: "badger-codec-yaml"
section: "3"
letter: "b"
url: "/docs/linux/man/3-badger-codec-yaml/"
description: "Badger::Codec::YAML – encode/decode data using YAML"
---

<p>Badger::Codec::YAML – encode/decode data using YAML</p> <h2>SYNOPSIS</h2>
<pre><code>    use Badger::Codec::YAML;
    my $codec   = Badger::Codec::YAML-&gt;new();
    my $encoded = $codec-&gt;encode("Hello World");
    my $decoded = $codec-&gt;decode($encoded);</code></pre><h2>DESCRIPTION</h2>
<p>This module implements a subclass of Badger::Codec which uses the YAML module to encode and decode data to and from YAML.</p> <h2>METHODS</h2> <h3>encode($data)</h3>
<p>Encodes $data to YAML.</p>

<pre>    $encoded = Badger::Codec::YAML-&gt;encode($data);
</pre> <h3>decode($data)</h3>
<p>Decodes $data from YAML.</p>

<pre>    $decoded = Badger::Codec::YAML-&gt;decode($encoded);
</pre> <h3><b>encoder()</b></h3>
<p>This method returns a reference to the real subroutine that's doing all the encoding work, i.e. the Dump() subroutine in YAML.</p> <h3><b>decoder()</b></h3>
<p>This method returns a reference to the real subroutine that's doing all the decoding work, i.e. the Load() subroutine in YAML.</p> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;http://wardley.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2005-2009 Andy Wardley. All rights reserved.</p> <h2>SEE ALSO</h2>
<p>Badger::Codecs, Badger::Codec, YAML</p>
