---
title: "RkShorten(3)"
name: "rkshorten"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rkshorten/"
description: "RkShorten – shorten the reading of the current clause"
---

<p><b><i>RkShorten</i></b> - shorten the reading of the current clause</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;canna/RK.h&gt;
int RkShorten(cxnum)
int cxnum;</code></pre><h2>DESCRIPTION</h2>
<p><i>RkShorten</i> shortens the reading of the current clause. It does nothing when the reading length is reduced to 0.</p> <h2>RETURN VALUE</h2>
<p>This function returns the number of clauses after the change.</p>
