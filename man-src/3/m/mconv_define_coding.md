---
title: "mconv_define_coding(3)"
name: "mconv_define_coding"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mconv_define_coding/"
description: "mconv_define_coding –"
---

<p>mconv_define_coding –</p>

 <h2>SYNOPSIS</h2>
<pre><code>MSymbol mconv_define_coding (const char * name, MPlist * plist, int(*)(MConverter *) resetter, int(*)(const unsigned char *, int, MText *, MConverter *) decoder, int(*)(MText *, int, int, unsigned char *, int, MConverter *) encoder, void * extra_info)</code></pre><h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
