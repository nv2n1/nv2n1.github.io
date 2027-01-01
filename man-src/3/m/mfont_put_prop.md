---
title: "mfont_put_prop(3)"
name: "mfont_put_prop"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mfont_put_prop/"
description: "mfont_put_prop –"
---

<p>mfont_put_prop –</p>

 <h2>SYNOPSIS</h2>
<pre><code>int mfont_put_prop (MFont * font, MSymbol key, void * val)</code></pre><h2>DESCRIPTION</h2>
<p>Put a property value to a font. The <b>mfont_put_prop()</b> function puts a font property whose key is <b>key</b> and value is <b>val</b> to font <b>font</b>. <b>key</b> must be one of the following symbols:</p>
<p>Mfoundry, Mfamily, Mweight, Mstyle, Mstretch, Madstyle, Mregistry, Msize, Mresolution.</p>
<p>If <b>key</b> is Msize or Mresolution, <b>val</b> must be an integer. Otherwise, <b>val</b> must be a symbol of a property value name. But, if the name is 'nil', a symbol of name 'Nil' must be specified.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
