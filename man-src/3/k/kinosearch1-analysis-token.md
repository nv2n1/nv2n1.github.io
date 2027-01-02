---
title: "KinoSearch1::Analysis::Token(3)"
name: "kinosearch1-analysis-token"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kinosearch1-analysis-token/"
description: "KinoSearch1::Analysis::Token – unit of text"
---

<p>KinoSearch1::Analysis::Token – unit of text</p> <h2>SYNOPSIS</h2>
<pre><code>    # private class - no public API</code></pre><h2>PRIVATE CLASS</h2>
<p>You can't actually instantiate a Token object at the Perl level -- however, you can affect individual Tokens within a TokenBatch by way of TokenBatch's (experimental) API.</p> <h2>DESCRIPTION</h2>
<p>Token is the fundamental unit used by KinoSearch1's Analyzer subclasses. Each Token has 4 attributes: text, start_offset, end_offset, and pos_inc (for position increment).</p>
<p>The text of a token is a string.</p>
<p>A Token's start_offset and end_offset locate it within a larger text, even if the Token's text attribute gets modified -- by stemming, for instance. The Token for &quot;beating&quot; in the text &quot;beating a dead horse&quot; begins life with a start_offset of 0 and an end_offset of 7; after stemming, the text is &quot;beat&quot;, but the end_offset is still 7.</p>
<p>The position increment, which defaults to 1, is a an advanced tool for manipulating phrase matching. Ordinarily, Tokens are assigned consecutive position numbers: 0, 1, and 2 for &quot;three blind mice&quot;. However, if you set the position increment for &quot;blind&quot; to, say, 1000, then the three tokens will end up assigned to positions 0, 1, and 1001 -- and will no longer produce a phrase match for the query '&quot;three blind mice&quot;'.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2006-2010 Marvin Humphrey</p> <h2>LICENSE, DISCLAIMER, BUGS, etc.</h2>
<p>See KinoSearch1 version 1.01.</p>
