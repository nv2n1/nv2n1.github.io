---
title: "viClose(3)"
name: "viclose"
section: "3"
letter: "v"
url: "/docs/linux/man/3-viclose/"
description: "viClose – Close a handle to a VISA session, find list or event"
---

<p>viClose – Close a handle to a VISA session, find list or event</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;visa.h&gt;
ViStatus viClose(ViObject object);</code></pre><h2>DESCRIPTION</h2>
<p>Closes the handle <i>object</i> and frees the underlying object. Connections to a resource are terminated only when the last session is closed.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>VI_SUCCESS</b> is returned.</p> <h2>SEE ALSO</h2>
<p><b>viOpen(3visa)</b>, <b>viOpenDefaultRM(3visa)</b>, <b>viFindRsrc(3visa)</b>, <b>visa(7visa)</b></p>
