---
title: "RkGoto(3)"
name: "rkgoto"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rkgoto/"
description: "RkGoTo – change the current clause"
---

<p><b><i>RkGoTo</i></b> - change the current clause</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;canna/RK.h&gt;
int RkGoTo(cxnum, bnum)
int cxnum;
int bnum;</code></pre><h2>DESCRIPTION</h2>
<p><i>RkGoTo</i> sets the clause with the specified clause number <i>bnum</i> as the current clause. The clause number must be 0 or greater but less than the last clause number. The current clause does not change when a clause number outside this range is specified.</p> <h2>RETURN VALUE</h2>
<p>If successful, this function moves the current clause in the context and returns the current clause number after the move. It returns <b><i>0</i></b>, without doing anything, if it has been run in a nonconversion mode context.</p>
