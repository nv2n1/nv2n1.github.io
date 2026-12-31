---
title: "need_uconvert(3)"
name: "need_uconvert"
section: "3"
letter: "n"
url: "/docs/linux/man/3-need_uconvert/"
description: "need_uconvert – Tells if a string requires encoding conversion. Allegro game programming library."
---

<p>need_uconvert – Tells if a string requires encoding conversion. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int need_uconvert(const char *s, int type, int newtype);</code></pre><h2>DESCRIPTION</h2>
<p>Given a pointer to a string (`s'), a description of the type of the string (`type'), and the type that you would like this string to be converted into (`newtype'), this function tells you whether any conversion is required. No conversion will be needed if `type' and `newtype' are the same, or if one type is ASCII, the other is UTF-8, and the string contains only character values less than 128. As a convenience shortcut, you can pass the value U_CURRENT as either of the type parameters, to represent whatever text encoding format is currently selected. Example:</p>

<pre>   if (need_uconvert(text, U_UTF8, U_CURRENT)) {
      /* conversion is required */
   }</pre> <h2>RETURN VALUE</h2>
<p>Returns non-zero if any conversion is required or zero otherwise.</p>
 <h2>SEE ALSO</h2>
<p><b>set_uformat</b>(3alleg4), <b>get_uformat</b>(3alleg4), <b>do_uconvert</b>(3alleg4), <b>uconvert</b>(3alleg4)</p>
