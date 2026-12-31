---

title: "do_uconvert(3)"
name: "do_uconvert"
section: "3"
letter: "d"
url: "/docs/linux/man/3-do_uconvert/"
description: "do_uconvert – Converts a string to another encoding format. Allegro game programming library."
---

<p>do_uconvert – Converts a string to another encoding format. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void do_uconvert(const char *s, int type, char *buf, int newtype, int size);</code></pre><h2>DESCRIPTION</h2>
<p>Converts the specified string `s' from `type' to `newtype', storing at most `size' bytes into the output `buf'. The type parameters can use the value U_CURRENT as a shortcut to represent the currently selected encoding format. Example:</p>

<pre>   char temp_string[256];
   do_uconvert(input_string, U_CURRENT, temp_string, U_ASCII, 256);
   </pre><p>Note that, even for empty strings, your destination string must have at least enough bytes to store the terminating null character of the string, and your parameter `size' must reflect this. Otherwise, the debug version of Allegro will abort at an assertion, and the release version of Allegro will overrun the destination buffer.</p> <h2>SEE ALSO</h2>
<p><b>uconvert</b>(3alleg4)</p>
