---
title: "xkbfreeindicatormaps(3)"
name: "xkbfreeindicatormaps"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xkbfreeindicatormaps/"
description: "XkbFreeIndicatorMaps – Frees memory used by the indicators member of an XkbDescRec structure"
---

<p>XkbFreeIndicatorMaps – Frees memory used by the <i>indicators</i> member of an XkbDescRec structure</p> <h2>SYNOPSIS</h2>
<pre><code>void XkbFreeIndicatorMaps (XkbDescPtr
    xkb);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>xkb</i></dt> 
<dd>keyboard description structure</dd>
</dl> <h2>DESCRIPTION</h2>
<p>If the <i>indicators</i> member of the keyboard description record pointed to by <i>xkb</i> is not NULL, <i>XkbFreeIndicatorMaps</i> frees the memory associated with the <i>indicators</i> member of <i>xkb.</i></p>
<p>If xkb is NULL, no operation is performed.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xkballocindicatormaps/">XkbAllocIndicatorMaps</a></b>(3)</p>
