---
title: "Badger::Codec::Encode(3)"
name: "badger-codec-encode"
section: "3"
letter: "b"
url: "/docs/linux/man/3-badger-codec-encode/"
description: "Badger::Codec::Encode – codec wrapper around Encode"
---

<p>Badger::Codec::Encode – codec wrapper around Encode</p> <h2>SYNOPSIS</h2>
<pre><code>    use Badger::Codec::Encode;
    
    my $codec    = Badger::Codec::Encode-&gt;new();
    my $encoded = $codec-&gt;encode( utf8 =&gt; "...some utf8 data..." );
    my $decoded = $codec-&gt;decode( utf8 =&gt; $encoded );</code></pre><h2>DESCRIPTION</h2>
<p>This module is a subclass of Badger::Codec implementing a very thin wrapper around the Encode module. It exists only to provide a consistent API with other Badger::Codec modules and to facilitate codec chaining.</p>
<p>You would normally use a codec via the Badger::Codecs module.</p>

<pre>    use Badger::Codecs 
        codec =&gt; 'encode';
    
    my $encoding = 'UTF-8';
    my $uncoded  = &quot;...some UTF-8 data...&quot;;
    my $encoded  = encode($encoding, $uncoded);
    my $decoded  = decode($encoding, $encoded)
</pre>
<p>The above example is identical to using the Encode module directly:</p>

<pre>    use Encode;     # also exports encode()/decode()
</pre>
<p>In addition, a Badger::Codec::Encode object will be available via the codec() subroutine.</p>

<pre>    my $encoded  = codec-&gt;encode($encoding, $uncoded);
    my $decoded  = codec-&gt;decode($encoding, $encoded)
</pre> <h2>METHODS</h2> <h3>encode($encoding, $data)</h3>
<p>Method for encoding data which forwards all arguments to the Encode encode() method. The first argument is the encoding, the second is the data to encode.</p>

<pre>    $encoded = Badger::Codec::Encode-&gt;encode( utf8 =&gt; $data );
</pre> <h3>decode($encoding, $data)</h3>
<p>Method for decoding data which forwards all arguments to the Encode decode() method. The first argument is the encoding, the second is the data to decode.</p>

<pre>    $decoded = Badger::Codec::Encode-&gt;decode( utf8 =&gt; $encoded );
</pre> <h3><b>encoder()</b></h3>
<p>This method returns a reference to the real subroutine that's doing all the encoding work, i.e. the encode() function in Encode.</p> <h3><b>decoder()</b></h3>
<p>This method returns a reference to the real subroutine that's doing all the encoding work, i.e. the decode() method in Encode.</p> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;http://wardley.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2005-2009 Andy Wardley. All rights reserved.</p> <h2>SEE ALSO</h2>
<p>Encode, Badger::Codecs, Badger::Codec, Badger::Codec::Unicode.</p>
