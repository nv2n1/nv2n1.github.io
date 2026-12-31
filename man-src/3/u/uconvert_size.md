---
title: "uconvert_size(3)"
name: "uconvert_size"
section: "3"
letter: "u"
url: "/docs/linux/man/3-uconvert_size/"
description: "uconvert_size – Number of bytes needed to store a string after conversion. Allegro game programming library."
---

<p>uconvert_size – Number of bytes needed to store a string after conversion. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int uconvert_size(const char *s, int type, int newtype);</code></pre><h2>DESCRIPTION</h2>
<p>Finds out how many bytes are required to store the specified string `s' after a conversion from `type' to `newtype', including the mandatory zero terminator of the string. You can use U_CURRENT for either `type' or `newtype' as a shortcut to represent whatever text encoding format is currently selected. Example:</p>

<pre>   length = uconvert_size(old_string, U_CURRENT, U_UNICODE);
   new_string = malloc(length);
   ustrcpy(new_string, old_string);</pre> <h2>RETURN VALUE</h2>
<p>Returns the number of bytes required to store the string after conversion.</p>
 <h2>SEE ALSO</h2>
<p><b>need_uconvert</b>(3alleg4), <b>do_uconvert</b>(3alleg4)</p>
