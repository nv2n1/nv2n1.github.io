---
title: "stranaxfrm(3)"
name: "stranaxfrm"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stranaxfrm/"
description: "stranaxfrm – make a string into canonical form for anagram comparison"
---

<p>stranaxfrm – make a string into canonical form for anagram comparison</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;publib.h&gt;
char *stranaxfrm(char *str);</code></pre><h2>DESCRIPTION</h2>
<p><i>stranaxfrm</i> transforms a string into a canonical form for anagram comparisons. To check whether two strings are anagrams of each other (i.e., they contain the same characters, but in different order), compare their canonical forms. The canonical form merely has all the characters in the string sorted into ascending order.</p>
<p>To write a program to find anagrams, first convert a word list into canonical order, then look up words in that version of the word list by transforming them also to canonical order.</p> <h2>RETURN VALUE</h2>
<p><i>stranaxfrm</i> returns its argument.</p> <h2>BUGS</h2>
<p>This function is of a whimsical nature.</p> <h2>SEE ALSO</h2>
<p>publib(3), <a href="/docs/linux/man/3-strcmp/">strcmp</a>(3), <a href="/docs/linux/man/3-strcasecmp/">strcasecmp</a>(3)</p> <h2>AUTHOR</h2>
<p>Lars Wirzenius (lars.wirzenius@helsinki.fi)</p>
