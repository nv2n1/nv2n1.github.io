---
title: "Badger::Codec::HTML(3)"
name: "badger-codec-html"
section: "3"
letter: "b"
url: "/docs/linux/man/3-badger-codec-html/"
description: "Badger::Codec::HTML – encode and decode reserved characters in HTML"
---

<p>Badger::Codec::HTML – encode and decode reserved characters in HTML</p> <h2>SYNOPSIS</h2>
<pre><code>    use Badger::Codec::HTML;
    
    # class methods
    my $enc = Badger::Codec::HTML-&gt;encode("http://foo.com/bar.html");
    my $dec = $codec-&gt;decode($enc);
    
    # object methods
    my $codec = Badger::Codec::HTML-&gt;new();
    my $enc   = $codec-&gt;encode("http://foo.com/bar.html");
    my $dec   = $codec-&gt;decode($enc);</code></pre><h2>DESCRIPTION</h2>
<p>This module implements a subclass of Badger::Codec for encoding and decoding HTML. It is based on code extracted from Lincoln Stein's CGI.pm module.</p>
<p>The <b>encode()</b> method encodes HTML by converting any reserved characters to the correct HTML entities.</p>
<p>The <b>decode()</b> method reverses this process.</p> <h2>METHODS</h2> <h3>encode($html, $charset)</h3>
<p>Encodes the HTML text passed as the first argument.</p>

<pre>    $encoded = Badger::Codec::HTML-&gt;encode($html);
</pre>
<p>The optional second argument can be used to indicate the character set in use. If this is set to &quot;ISO-8859-1&quot; &quot;WINDOWS-1252&quot; then the encoded data will undergo some additional processing in order to work around some known bugs in Microsoft's web browsers. See <b>fix_windows()</b>.</p> <h3>decode($html)</h3>
<p>Decodes the encoded HTML text passed as the first argument.</p>

<pre>    $html = Badger::Codec::HTML-&gt;decode($encoded);
</pre> <h3>fix_windows($text)</h3>
<p>This method is used internally to repair the damage caused by bugs in certain inferior browsers.</p> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;http://wardley.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2005-2009 Andy Wardley. All rights reserved.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>This code is derived from Lincoln D. Stein's CGI module.</p> <h2>SEE ALSO</h2>
<p>Badger::Codec</p>
