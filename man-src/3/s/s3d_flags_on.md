---
title: "s3d_flags_on(3)"
name: "s3d_flags_on"
section: "3"
letter: "s"
url: "/docs/linux/man/3-s3d_flags_on/"
description: "s3d_flags_on – enable flags of object"
---

<p>s3d_flags_on – enable flags of object</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;s3d.h&gt;
int s3d_flags_on(int object, uint32_t flags);</code></pre><h2>DESCRIPTION</h2>
<p>Turn some flags on for object.</p>

<p><br/>
<b>Warning</b>
</p><p>If you don't toggle OF_VISIBLE on, you won't see your object. usually you want this. (at least after you *push()d all your content)</p>
 <h2>AUTHOR</h2>
<p><b>Simon Wunderlich</b></p>
<p>Author of s3d</p>
