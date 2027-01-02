---
title: "KinoSearch1::Highlight::SimpleHTMLEncoder(3)"
name: "kinosearch1-highlight-simplehtmlencoder"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kinosearch1-highlight-simplehtmlencoder/"
description: "KinoSearch1::Highlight::SimpleHTMLEncoder – encode a few HTML entities"
---

<p>KinoSearch1::Highlight::SimpleHTMLEncoder – encode a few HTML entities</p> <h2>SYNOPSIS</h2>
<pre><code>    # returns '&amp;quot;Hey, you!&amp;quot;'
    my $encoded = $encoder-&gt;encode('"Hey, you!"');</code></pre><h2>DESCRIPTION</h2>
<p>Implementation of KinoSearch1::Highlight::Encoder which encodes HTML entities. Currently, this module takes a minimal approach, encoding only '&lt;', '&gt;', '&amp;', and '&quot;'. That is likely to change in the future.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2006-2010 Marvin Humphrey</p> <h2>LICENSE, DISCLAIMER, BUGS, etc.</h2>
<p>See KinoSearch1 version 1.01.</p>
