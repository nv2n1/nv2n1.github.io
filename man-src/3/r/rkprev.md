---
title: "RkPrev(3)"
name: "rkprev"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rkprev/"
description: "RkPrev – set the previous candidate as the current candidate"
---

<p><b><i>RkPrev</i></b> - set the previous candidate as the current candidate</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;canna/RK.h&gt;
int RkPrev(cxnum)
int cxnum;</code></pre><h2>DESCRIPTION</h2>
<p><i>RkPrev</i> sets the previous candidate as the current candidate or, if the current candidate is the first candidate, moves to the last candidate.</p> <h2>RETURN VALUE</h2>
<p>If successful, this function moves the current candidate in the context and returns the current candidate number after the move. It returns <b><i>0</i></b>, without doing anything, if it has been run in a nonconversion mode context.</p>
