---
title: "RkRight(3)"
name: "rkright"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rkright/"
description: "RkRight – move the current clause to the clause to its right"
---

<p><b><i>RkRight</i></b> - move the current clause to the clause to its right</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;canna/RK.h&gt;
int RkRight(cxnum)
int cxnum;</code></pre><h2>DESCRIPTION</h2>
<p><i>RkRight</i> moves the current clause to the clause to its right, or to the first clause if the current clause is the last statement.</p> <h2>RETURN VALUE</h2>
<p>If successful, this function moves the current clause in the context and returns the current clause number after the move. It returns <b><i>0</i></b>, without doing anything, if it has been run in a nonconversion mode context.</p>
