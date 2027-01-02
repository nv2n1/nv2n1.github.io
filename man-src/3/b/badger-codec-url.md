---
title: "Badger::Codec::URL(3)"
name: "badger-codec-url"
section: "3"
letter: "b"
url: "/docs/linux/man/3-badger-codec-url/"
description: "Badger::Codec::URL – URL encode/decode"
---

<p>Badger::Codec::URL – URL encode/decode</p> <h2>SYNOPSIS</h2>
<pre><code>    use Badger::Codec::URL;
    my $codec   = Badger::Codec::URL-&gt;new();
    my $encoded = $codec-&gt;encode("Hello World!");
    my $decoded = $codec-&gt;decode($encoded);</code></pre><h2>DESCRIPTION</h2>
<p>This module implements a subclass of Badger::Codec for URL encoding and decoding. Note the difference between URI and URL. URI encoding is strict and encodes characters like &quot;;&quot;, &quot;?&quot; and &quot;/&quot;. The URL codec is more lax and does not encode these characters.</p>
<p>The URI codec should be used for encoding URL parameters. The URL codec can be used to encode complete URLs.</p> <h2>FUNCTIONS</h2> <h3>encode_url($data)</h3>
<p>This function URL-encodes the $data passed as an argument.</p> <h3>decode_url($data)</h3>
<p>This function URL-decodes the $data passed as an argument.</p> <h2>METHODS</h2> <h3>encode($data)</h3>
<p>This method URL-encodes the data referenced by the first argument. It delegates to the <b>encode_url()</b> function.</p>

<pre>    $encoded = Badger::Codec::URL-&gt;encode($data);
</pre> <h3>decode($data)</h3>
<p>This method decodes the encoded data passed as the first argument. It delegates to the <b>decode_url()</b> function.</p>

<pre>    $decoded = Badger::Codec::URL-&gt;decode($encoded);
</pre> <h3><b>encoder()</b></h3>
<p>This method returns a reference to the <b>encode_url()</b> function.</p> <h3><b>decoder()</b></h3>
<p>This method returns a reference to the <b>decode_url()</b> function.</p> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;http://wardley.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2008-2009 Andy Wardley. All rights reserved.</p> <h2>SEE ALSO</h2>
<p>Badger::Codecs, Badger::Codec</p>
