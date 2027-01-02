---
title: "strinit(3)"
name: "strinit"
section: "3"
letter: "s"
url: "/docs/linux/man/3-strinit/"
description: "strinit – initialize a string with a given character to a given length"
---

<p>strinit – initialize a string with a given character to a given length</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;publib.h&gt;
char *strinit(char *s, int c, size_t len) {</code></pre><h2>DESCRIPTION</h2>
<p><i>strinit</i> initializes the string pointed to by <i>s</i> to be of length <i>len</i>, all characters being <i>c</i>, where the terminating '\0' is <i>not</i> included in the length, i.e., the string will use <i>len+1</i> characters.</p> <h2>RETURN VALUE</h2>
<p><i>strinit</i> will return <i>s</i>.</p> <h2>EXAMPLE</h2>
<p>To initialize a string to consist of twenty underscores, one would do the following.</p>

<pre>#include &lt;publib.h&gt;
char string[21];     /* note 21 to make room for '\0' */
strinit(string, '_', 20);
</pre> <h2>SEE ALSO</h2>
<p>publib(3)</p> <h2>AUTHOR</h2>
<p>Lars Wirzenius (lars.wirzenius@helsinki.fi)</p>
