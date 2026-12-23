---
title: "mbstate_t(3)"
name: "mbstate_t"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mbstate_t/"
description: "mbstate_t – multi-byte-character conversion state"
---

<p>mbstate_t – multi-byte-character conversion state</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wchar.h&gt;
typedef /* ... */  mbstate_t;</code></pre><h2>DESCRIPTION</h2>
<p>Character conversion between the multibyte representation and the wide character representation uses conversion state, of type <i>mbstate_t</i>. Conversion of a string uses a finite-state machine; when it is interrupted after the complete conversion of a number of characters, it may need to save a state for processing the remaining characters. Such a conversion state is needed for the sake of encodings such as ISO/IEC 2022 and UTF-7.</p>
<p>The initial state is the state at the beginning of conversion of a string. There are two kinds of state: the one used by multibyte to wide character conversion functions, such as <b><a href="/docs/linux/man/3-mbsrtowcs/">mbsrtowcs</a></b>(3), and the one used by wide character to multibyte conversion functions, such as <b><a href="/docs/linux/man/3-wcsrtombs/">wcsrtombs</a></b>(3), but they both fit in a <i>mbstate_t</i>, and they both have the same representation for an initial state.</p>
<p>For 8-bit encodings, all states are equivalent to the initial state. For multibyte encodings like UTF-8, EUC-*, BIG5, or SJIS, the wide character to multibyte conversion functions never produce non-initial states, but the multibyte to wide-character conversion functions like <b><a href="/docs/linux/man/3-mbrtowc/">mbrtowc</a></b>(3) do produce non-initial states when interrupted in the middle of a character.</p>
<p>One possible way to create an <i>mbstate_t</i> in initial state is to set it to zero:</p>

<pre>mbstate_t state;
memset(&amp;state, 0, sizeof(state));
</pre><p>On Linux, the following works as well, but might generate compiler warnings:</p>

<pre>mbstate_t state = { 0 };
</pre><h2>STANDARDS</h2>
<p>C11, POSIX.1-2024.</p> <h2>HISTORY</h2>
<p>SUSv2, C99, POSIX.1-2001.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-mbrlen/">mbrlen</a></b>(3), <b><a href="/docs/linux/man/3-mbrtowc/">mbrtowc</a></b>(3), <b><a href="/docs/linux/man/3-mbsinit/">mbsinit</a></b>(3), <b><a href="/docs/linux/man/3-mbsrtowcs/">mbsrtowcs</a></b>(3), <b><a href="/docs/linux/man/3-wcrtomb/">wcrtomb</a></b>(3), <b><a href="/docs/linux/man/3-wcsrtombs/">wcsrtombs</a></b>(3)</p>
