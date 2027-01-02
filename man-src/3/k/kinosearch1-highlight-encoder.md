---
title: "KinoSearch1::Highlight::Encoder(3)"
name: "kinosearch1-highlight-encoder"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kinosearch1-highlight-encoder/"
description: "KinoSearch1::Highlight::Encoder – encode excerpted text"
---

<p>KinoSearch1::Highlight::Encoder – encode excerpted text</p> <h2>SYNOPSIS</h2>
<pre><code>    # abstract base class</code></pre><h2>DESCRIPTION</h2>
<p>Encoder objects are invoked by Highlighter objects for every piece of text that makes it into an excerpt. The archetypal implementation is KinoSearch1::Highlight::SimpleHTMLEncoder.</p> <h2>METHODS</h2> <h3>encode</h3>
<pre>    my $encoded = $encoder-&gt;encode($text);
</pre> <h2>COPYRIGHT</h2>
<p>Copyright 2006-2010 Marvin Humphrey</p> <h2>LICENSE, DISCLAIMER, BUGS, etc.</h2>
<p>See KinoSearch1 version 1.01.</p>
