---
title: "s3d_clone_target(3)"
name: "s3d_clone_target"
section: "3"
letter: "s"
url: "/docs/linux/man/3-s3d_clone_target/"
description: "s3d_clone_target – changes the target of a clone-object"
---

<p>s3d_clone_target – changes the target of a clone-object</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;s3d.h&gt;
int s3d_clone_target(int oid, int toid);</code></pre><h2>DESCRIPTION</h2>
<p>Changes the clone target of oid to another object (toid). This assumes you've got oid from s3d_clone before.</p> <h2>AUTHOR</h2>
<p><b>Simon Wunderlich</b></p>
<p>Author of s3d</p>
