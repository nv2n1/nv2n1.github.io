---
title: "Badger::Codec::Unicode(3)"
name: "badger-codec-unicode"
section: "3"
letter: "b"
url: "/docs/linux/man/3-badger-codec-unicode/"
description: "Badger::Codec::Unicode – encode/decode Unicode"
---

<p>Badger::Codec::Unicode – encode/decode Unicode</p> <h2>SYNOPSIS</h2>
<pre><code>    use Badger::Codec::Unicode;
    my $codec   = Badger::Codec::Unicode-&gt;new();
    my $uncoded = "...some Unicode data...";
    my $encoded = $codec-&gt;encode($uncoded);
    my $decoded = $codec-&gt;decode($encoded);</code></pre><h2>DESCRIPTION</h2>
<p>This module is a subclass of Badger::Codec implementing a very thin wrapper around the Encode module for encoding and decoding Unicode.</p>
<p>A &quot;Badger::Codec::Unicode&quot; object provides the <b>encode()</b> and <b>decode()</b> methods for encoding and decoding Unicode.</p>

<pre>    use Badger::Codec::Unicode;
    my $codec   = Badger::Codec::Unicode-&gt;new();
    my $uncoded = &quot;...some Unicode data...&quot;;
    my $encoded = $codec-&gt;encode($uncoded);
    my $decoded = $codec-&gt;decode($encoded);
</pre>
<p>You can also call <b>encode()</b> and <b>decode()</b> as class methods.</p>

<pre>    my $encoded = Badger::Code::Unicode-&gt;encode($uncoded);
    my $decoded = Badger::Code::Unicode-&gt;decode($encoded);
</pre>
<p>You can also use a codec via the Badger::Codecs module.</p>

<pre>    use Badger::Codecs 
        codec =&gt; 'unicode';
</pre>
<p>This exports the encode() and decode() subroutines.</p>

<pre>    my $uncoded  = &quot;...some Unicode data...&quot;;
    my $encoded  = encode($uncoded);
    my $decoded  = decode($encoded)
</pre> <h2>METHODS</h2> <h3>encode($encoding, $data)</h3>
<p>Method for encoding Unicode data. If two arguments are provided then the first is the encoding and the second the data to encode.</p>

<pre>    $encoded = $codec-&gt;encode( utf8 =&gt; $data );
</pre>
<p>If one argument is provided then the encoding defaults to &quot;UTF-8&quot;.</p>

<pre>    $utf8 = $codec-&gt;encode($data);
</pre> <h3>decode($encoding, $data)</h3>
<p>Method for decoding Unicode data. If two arguments are provided then the first is the encoding and the second the data to decode.</p>

<pre>    $decoded = $codec-&gt;decode( utf8 =&gt; $encoded );
</pre>
<p>If one argument is provided then the method will look for a Byte Order Mark (BOM) to determine the encoding. If a BOM isn't present, or if the BOM doesn't match a supported Unicode BOM (any of &quot;UTF-8&quot;, &quot;UTF-32BE&quot; &quot;UTF-32LE&quot;, &quot;UTF-16BE&quot; or &quot;UTF-16LE&quot;) then the data will not be decoded as Unicode.</p>

<pre>    $decoded = $codec-&gt;decode($encoded);    # use BOM to detect encoding
</pre> <h3><b>encoder()</b></h3>
<p>This method returns a subroutine reference which can be called to encode Unicode data. Internally it calls the <b>encode()</b> method.</p>

<pre>    my $encoder = $codec-&gt;encode;
    $encoded = $encoder-&gt;($data);
</pre> <h3><b>decoder()</b></h3>
<p>This method returns a suboroutine reference which can be called to decode Unicode data. Internally it calls the <b>decode()</b> method.</p>

<pre>    my $decoder = $codec-&gt;decode;
    $decoded = $decoder-&gt;($data);
</pre> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;http://wardley.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2005-2009 Andy Wardley. All rights reserved.</p> <h2>SEE ALSO</h2>
<p>Encode, Badger::Codec::Encode, Badger::Codecs, Badger::Codec.</p>
