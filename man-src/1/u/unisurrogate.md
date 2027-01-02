---
title: "unisurrogate(1)"
name: "unisurrogate"
section: "1"
letter: "u"
url: "/docs/linux/man/1-unisurrogate/"
description: "unisurr – Given a Unicode codepoint outside plane 0, reports its surrogate decomposition"
---

<p>unisurr – Given a Unicode codepoint outside plane 0, reports its surrogate decomposition</p> <h2>SYNOPSIS</h2>
<pre><code>unisurr ([option flags]) codepoint</code></pre><h2>DESCRIPTION</h2>
<p><i>unisurr</i> reads a Unicode codepoint from the command line and, if it lies outside plane 0, reports its UTF-16 surrogate decomposition. The codepoint may be given in raw hexadecimal or with the prefixes &quot;0x&quot; or &quot;U+&quot;.</p> <h2>COMMAND LINE FLAGS</h2>
<dl> 
<dt>-h</dt> 
<dd>Print usage information.</dd> 
<dt>-v</dt> 
<dd>Print version information.  </dd>
</dl> <h2>REFERENCES</h2>
<p>Unicode Standard, version 5.1</p> <h2>AUTHOR</h2>
<p>Bill Poser <br/> billposer@alum.mit.edu</p> <h2>LICENSE</h2>
<p>GNU General Public License</p>
