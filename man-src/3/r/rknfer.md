---
title: "RkNfer(3)"
name: "rknfer"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rknfer/"
description: "RkNfer – set a reading itself as the current candidate"
---

<p><b><i>RkNfer</i></b> - set a reading itself as the current candidate</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;canna/RK.h&gt;
int RkNfer(cxnum)
int cxnum;</code></pre><h2>DESCRIPTION</h2>
<p><i>RkNfer</i> sets a reading itself as the current candidate.</p> <h2>RETURN VALUE</h2>
<p>If successful, this function moves the current candidate in the context and returns the current candidate number after the move. It returns <b><i>0</i></b>, without doing anything, if it has been run in a nonconversion mode context.</p>
