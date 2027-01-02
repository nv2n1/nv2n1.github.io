---
title: "RkXfer(3)"
name: "rkxfer"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rkxfer/"
description: "RkXfer – change the current candidate"
---

<p><b><i>RkXfer</i></b> - change the current candidate</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;canna/RK.h&gt;
int RkXfer(cxnum, knum)
int cxnum;
int knum;</code></pre><h2>DESCRIPTION</h2>
<p><i>RkXfer</i> sets the candidate with a specified candidate number <i>knum</i> as the current candidate. The candidate number must be 0 or greater but less than the highest candidate number in the current clause. The current clause does not change when a candidate number outside this range is specified.</p> <h2>RETURN VALUE</h2>
<p>If successful, this function moves the current candidate in the context and returns the candidate number after the move. It returns <b><i>0</i></b>, without doing anything, if it has been run in a nonconversion mode context.</p>
