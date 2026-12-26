---
title: "xvfreeadaptorinfo(3)"
name: "xvfreeadaptorinfo"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xvfreeadaptorinfo/"
description: "XvFreeAdaptorInfo – free adaptor information"
---

<p>XvFreeAdaptorInfo – free adaptor information</p> <h2>SYNOPSIS</h2>
<pre><code>void XvFreeAdaptorInfo(XvAdaptorInfo *p_adaptor_info);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>p_adaptor_info</i></dt> 
<dd>Pointer to where the adaptor information is located.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b><a href="/docs/linux/man/3-xvfreeadaptorinfo/">XvFreeAdaptorInfo</a></b>(3) frees adaptor information that was returned by <b><a href="/docs/linux/man/3-xvqueryadaptors/">XvQueryAdaptors</a></b>(3). The data structure used for adaptor information is defined in the reference page for <b><a href="/docs/linux/man/3-xvqueryadaptors/">XvQueryAdaptors</a></b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xvqueryadaptors/">XvQueryAdaptors</a></b>(3), <b><a href="/docs/linux/man/3-xvfreeencodinginfo/">XvFreeEncodingInfo</a></b>(3)</p>
