---
title: "RkEnlarge(3)"
name: "rkenlarge"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rkenlarge/"
description: "RkEnlarge – enlarge the reading of the current clause"
---

<p><b><i>RkEnlarge</i></b> - enlarge the reading of the current clause</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;canna/RK.h&gt;
int RkEnlarge(cxnum)
int cxnum;</code></pre><h2>DESCRIPTION</h2>
<p><i>RkEnlarge</i> enlarges the reading of the current clause. It does nothing when the reading exceeds a limit length.</p> <h2>RETURN VALUE</h2>
<p>This function returns the number of clauses derived by conversion.</p>
