---
title: "KinoSearch1::Highlight::Formatter(3)"
name: "kinosearch1-highlight-formatter"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kinosearch1-highlight-formatter/"
description: "KinoSearch1::Highlight::Formatter – format highlighted bits within excerpts"
---

<p>KinoSearch1::Highlight::Formatter – format highlighted bits within excerpts</p> <h2>SYNOPSIS</h2>
<pre><code>        # abstract base class</code></pre><h2>DESCRIPTION</h2>
<p>Formatter objects serve one purpose: they highlight pieces of text within an excerpt. The text might be a single term, or it might be a phrase.</p> <h2>METHODS</h2> <h3>highlight</h3>
<pre>        my $highlighted = $formatter-&gt;highlight($text);
</pre>
<p>Highlight text by e.g. surrounding it with asterisks, or html &quot;strong&quot; tags, etc.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2006-2010 Marvin Humphrey</p> <h2>LICENSE, DISCLAIMER, BUGS, etc.</h2>
<p>See KinoSearch1 version 1.01.</p>
