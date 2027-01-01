---
title: "mfont_set_selection_priority(3)"
name: "mfont_set_selection_priority"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mfont_set_selection_priority/"
description: "mfont_set_selection_priority –"
---

<p>mfont_set_selection_priority –</p>

 <h2>SYNOPSIS</h2>
<pre><code>int mfont_set_selection_priority (MSymbol * keys)</code></pre><h2>DESCRIPTION</h2>
<p>Set the font selection priority. The <b>mfont_set_selection_priority()</b> function sets font selection priority according to <b>keys</b>, which is an array of six symbols. Each element must be one of the below. No two elements must be the same.</p>
<p>Mfamily, Mweight, Mstyle, Mstretch, Madstyle, Msize.</p>
<p>See the documentation of the function <b>mfont_selection_priority()</b> for details.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
