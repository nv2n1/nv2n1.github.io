---
title: "xvfreeencodinginfo(3)"
name: "xvfreeencodinginfo"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xvfreeencodinginfo/"
description: "XvFreeEncodingInfo – free encoding information"
---

<p>XvFreeEncodingInfo – free encoding information</p> <h2>SYNOPSIS</h2>
<pre><code>void XvFreeEncodingInfo(XvEncodingInfo *p_encoding_info);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>p_encoding_info</i></dt> 
<dd>Pointer to where the encoding information is located.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b><a href="/docs/linux/man/3-xvfreeencodinginfo/">XvFreeEncodingInfo</a></b>(3) frees encoding information that was returned by <b><a href="/docs/linux/man/3-xvqueryencodings/">XvQueryEncodings</a></b>(3). The data structure used for encoding information is defined in the reference page for <b><a href="/docs/linux/man/3-xvqueryencodings/">XvQueryEncodings</a></b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xvqueryencodings/">XvQueryEncodings</a></b>(3)</p>
