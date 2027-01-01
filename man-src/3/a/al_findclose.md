---
title: "al_findclose(3)"
name: "al_findclose"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_findclose/"
description: "al_findclose – Closes a previously opened search with al_findfirst(). Allegro game programming library."
---

<p>al_findclose – Closes a previously opened search with al_findfirst(). Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void al_findclose(struct al_ffblk *info);</code></pre><h2>DESCRIPTION</h2>
<p>This closes a previously opened search with al_findfirst(). You need to call this on all successfully opened searches to avoid memory leaks in your program.</p>
 <h2>SEE ALSO</h2>
<p><b>al_findfirst</b>(3alleg4), <b>al_findnext</b>(3alleg4)</p>
