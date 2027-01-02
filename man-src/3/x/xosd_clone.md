---
title: "xosd_clone(3)"
name: "xosd_clone"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xosd_clone/"
description: "xosd_clone – Duplicates an XOSD object with the same attributes"
---

<p>xosd_clone – Duplicates an XOSD object with the same attributes</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xosd.h&gt;
xosd* xosd_clone(xosd *osd2);</code></pre><h2>DESCRIPTION</h2>
<p><b>xosd_clone</b> creates a new unique xosd object with the same attributes as the original xosd object.</p>
 <h2>ARGUMENTS</h2>
<dl> 
<dt><i>osd2</i></dt> 
<dd>The on-screen display object to duplicate.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, returns a new xosd object.</p> <h2>AUTHOR</h2>
<p>libXosd team at Western Washington University</p>
