---
title: "RkLeft(3)"
name: "rkleft"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rkleft/"
description: "RkLeft – move the current clause to the clause to its left"
---

<p><b><i>RkLeft</i></b> - move the current clause to the clause to its left</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;canna/RK.h&gt;
int RkLeft(cxnum)
int cxnum;</code></pre><h2>DESCRIPTION</h2>
<p><i>RkLeft</i> moves the current clause to the clause to its left, or to the last clause if the current clause is 0.</p> <h2>RETURN VALUE</h2>
<p>If successful, this function moves the current clause in the context and returns the current clause number after the move. It returns <b><i>0</i></b>, without doing anything, if it has been run in a nonconversion mode context.</p>
