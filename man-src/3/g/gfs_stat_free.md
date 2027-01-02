---
title: "gfs_stat_free(3)"
name: "gfs_stat_free"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gfs_stat_free/"
description: "gfs_stat_free – free dynamic memory of file status"
---

<p>gfs_stat_free – free dynamic memory of file status</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gfarm/gfarm.h&gt;
void gfs_stat_free(struct gfs_stat * status);</code></pre><h2>DESCRIPTION</h2>
<p><b>gfs_stat_free()</b> frees the memory space of file status <i>status</i> allocated by gfs_stat(3).</p> <h2>SEE ALSO</h2>
<p><b>gfs_stat</b>(3)</p>
