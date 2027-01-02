---
title: "RkStoreYomi(3)"
name: "rkstoreyomi"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rkstoreyomi/"
description: "RkStoreYomi – change the reading of the current clause, reconverting the subsequent clauses"
---

<p><b><i>RkStoreYomi</i></b> - change the reading of the current clause, reconverting the subsequent clauses</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;canna/RK.h&gt;
int RkStoreYomi(cxnum, yomi, maxyomi)
int cxnum;
unsigned char *yomi;
int maxyomi;</code></pre><h2>DESCRIPTION</h2>
<p><i>RkStoreYomi</i> changes the reading of the current clause to a specified reading, reconverting the subsequent clauses. It changes the reading <i>yomi</i> with a length of <i>maxyomi</i> bytes. The value of <i>maxyomi</i> must be adjusted to character boundaries in the EUC code.</p> <h2>RETURN VALUE</h2>
<p>This function returns the number of clauses after the change.</p>
