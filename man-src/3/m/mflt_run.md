---
title: "mflt_run(3)"
name: "mflt_run"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mflt_run/"
description: "mflt_run –"
---

<p>mflt_run –</p>

 <h2>SYNOPSIS</h2>
<pre><code>int mflt_run (MFLTGlyphString * gstring, int from, int to, MFLTFont * font, MFLT * flt)</code></pre><h2>DESCRIPTION</h2>
<p>Layout characters with an FLT. The <b>mflt_run()</b> function layouts characters in <b>gstring</b> between <b>from</b> (inclusive) and <b>to</b> (exclusive) with <b>font</b>. If <b>flt</b> is nonzero, it is used for all the charaters. Otherwise, appropriate FLTs are automatically chosen.</p>
<p><b>Return values</b></p>

<p><i>&gt;=0</i> The operation was successful. The value is the index to the glyph, which was previously indexed by <b>to</b>, in <b>gstring-&gt;glyphs</b>.
<br/>
<i>-2</i> <b>gstring-&gt;glyphs</b> is too short to store the result. The caller can call this fucntion again with a longer <b>gstring-&gt;glyphs</b>.
<br/>
<i>-1</i> Some other error occurred.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
