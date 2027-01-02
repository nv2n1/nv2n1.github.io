---
title: "Badger::Codec::Encoding(3)"
name: "badger-codec-encoding"
section: "3"
letter: "b"
url: "/docs/linux/man/3-badger-codec-encoding/"
description: "Badger::Codec::Encoding – base class codec for different encodings"
---

<p>Badger::Codec::Encoding – base class codec for different encodings</p> <h2>SYNOPSIS</h2>
<pre><code>    package My::Encoding::utf8;
    use base 'Badger::Codec::Encoding';
    use constant encoding =&gt; 'utf8';
    package main;
    my $codec = My::Encoding::utf8-&gt;new;
    my $encoded = $codec-&gt;encode("...some utf8 data...");
    my $decoded = $codec-&gt;decode($encoded);</code></pre><h2>DESCRIPTION</h2>
<p>This module is a subclass of Badger::Codec which itself acts as a base class for various specific encoding modules.</p> <h2>METHODS</h2> <h3><b>encoding()</b></h3>
<p>This constant method returns the encoding for the codec. Subclasses are expected to redefine this method to return a string representing their specific encoding.</p> <h3>encode($data)</h3>
<p>Method for encoding data. It uses the <b>encoding()</b> method to determine the encoding type and then calls the Encode <b>encode()</b> subroutine to do all the hard work.</p>

<pre>    $encoded = $codec-&gt;encode($uncoded);
</pre> <h3>decode($data)</h3>
<p>Method for decoding data. It uses the <b>encoding()</b> method to determine the encoding type and then calls the Encode <b>decode()</b> subroutine to do all the hard work.</p>

<pre>    $decoded = $codec-&gt;decode($encoded);
</pre> <h3><b>encoder()</b></h3>
<p>This method returns a subroutine reference which can be called to encode data.</p>

<pre>    my $encoder = $codec-&gt;encode;
    $encoded = $encoder-&gt;($data);
</pre> <h3><b>decoder()</b></h3>
<p>This method returns a suboroutine reference which can be called to decode data.</p>

<pre>    my $decoder = $codec-&gt;decode;
    $decoded = $decoder-&gt;($data);
</pre> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;http://wardley.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2005-2009 Andy Wardley. All rights reserved.</p> <h2>SEE ALSO</h2>
<p>Encode, Badger::Codec::Encode, Badger::Codec::Unicode, Badger::Codecs, Badger::Codec,</p>
