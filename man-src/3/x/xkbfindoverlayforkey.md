---
title: "xkbfindoverlayforkey(3)"
name: "xkbfindoverlayforkey"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xkbfindoverlayforkey/"
description: "XkbFindOverlayForKey – Find the alternate name by using the primary name for a key that is part of an overlay"
---

<p>XkbFindOverlayForKey – Find the alternate name by using the primary name for a key that is part of an overlay</p> <h2>SYNOPSIS</h2>
<pre><code>char * XkbFindOverlayForKey (XkbGeometryPtr
    geom, XkbSectionPtr section,
    _Xconst char *under);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>geom</i></dt> 
<dd>geometry that contains the section</dd> 
<dt><i>section</i></dt> 
<dd>section to be searched for matching keys</dd> 
<dt><i>under</i></dt> 
<dd>primary name of the key to be considered</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Keys that can generate multiple keycodes may be associated with multiple names. Such keys have a primary name and an alternate name.</p>
<p><i>XkbFindOverlayForKey</i> uses the primary name of the key, <i>under,</i> to look up the alternate name, which it returns.</p>
