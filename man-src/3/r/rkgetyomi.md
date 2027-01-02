---
title: "RkGetYomi(3)"
name: "rkgetyomi"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rkgetyomi/"
description: "RkGetYomi – get the reading of the current clause"
---

<p><b><i>RkGetYomi</i></b> - get the reading of the current clause</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;canna/RK.h&gt;
int RkGetYomi(cxnum, yomi, maxyomi)
int cxnum;
unsigned char *yomi;
int maxyomi;</code></pre><h2>DESCRIPTION</h2>
<p><i>RkGetYomi</i> gets the reading of the current clause and sets it in the area <i>yomi</i>. The resulting character string is truncated when its byte length exceeds <i>maxyomi</i> -1.</p> <h2>RETURN VALUE</h2>
<p>This function returns the length of the reading of the current clause, or returns <b><i>-1</i></b>, without doing anything, if it has been run in a nonconversion mode context.</p>
