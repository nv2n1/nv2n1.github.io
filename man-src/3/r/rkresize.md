---
title: "RkResize(3)"
name: "rkresize"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rkresize/"
description: "RkResize – change the reading length of the current clause to len bytes"
---

<p><b><i>RkResize</i></b> - change the reading length of the current clause to len bytes</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;canna/RK.h&gt;
int RkResize(cxnum, len)
int cxnum;
int len;</code></pre><h2>DESCRIPTION</h2>
<p><i>RkResize</i> changes the reading length of the current clause to <i>len</i> bytes and reconverts the right part of the current clause. The value of <i>len</i> must be adjusted to character boundaries in the EUC code. The analysis result of the reconverted clause is destroyed because of the reading length change, but the analysis result of any other clause does not change. The current clause does not change either.</p> <h2>RETURN VALUE</h2>
<p>This function returns the number of clauses after the change.</p>
