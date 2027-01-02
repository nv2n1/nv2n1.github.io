---
title: "KinoSearch1::Highlight::Highlighter(3)"
name: "kinosearch1-highlight-highlighter"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kinosearch1-highlight-highlighter/"
description: "KinoSearch1::Highlight::Highlighter – create and highlight excerpts"
---

<p>KinoSearch1::Highlight::Highlighter – create and highlight excerpts</p> <h2>SYNOPSIS</h2>
<pre><code>    my $highlighter = KinoSearch1::Highlight::Highlighter-&gt;new(
        excerpt_field  =&gt; 'bodytext',
    );
    $hits-&gt;create_excerpts( highlighter =&gt; $highlighter );</code></pre><h2>DESCRIPTION</h2>
<p>KinoSearch1's Highlighter can be used to select a relevant snippet from a document, and to surround search terms with highlighting tags. It handles both stems and phrases correctly and efficiently, using special-purpose data generated at index-time.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>    my $highlighter = KinoSearch1::Highlight::Highlighter-&gt;new(
        excerpt_field  =&gt; 'bodytext', # required
        excerpt_length =&gt; 150,        # default: 200
        formatter      =&gt; $formatter, # default: SimpleHTMLFormatter
        encoder        =&gt; $encoder,   # default: SimpleHTMLEncoder
    );
</pre>
<p>Constructor. Takes hash-style parameters:</p>
<ul> <li><b>excerpt_field</b> - the name of the field from which to draw the excerpt. This field <b>must</b> be &quot;vectorized&quot;.</li> <li><b>excerpt_length</b> - the length of the excerpt, in <i>bytes</i>. This should probably use characters as a unit instead of bytes, and the behavior is likely to change in the future.</li> <li><b>formatter</b> - an object which subclasses KinoSearch1::Highlight::Formatter, used to perform the actual highlighting.</li> <li><b>encoder</b> - an object which subclasses KinoSearch1::Highlight::Encoder. All excerpt text gets passed through the encoder, including highlighted terms. By default, this is a SimpleHTMLEncoder, which encodes HTML entities.</li> <li><b>pre_tag</b> - deprecated.</li> <li><b>post_tag</b> - deprecated.</li>
</ul> <h2>COPYRIGHT</h2>
<p>Copyright 2005-2010 Marvin Humphrey</p> <h2>LICENSE, DISCLAIMER, BUGS, etc.</h2>
<p>See KinoSearch1 version 1.01.</p>
