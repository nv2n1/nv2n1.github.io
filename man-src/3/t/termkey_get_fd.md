---
title: "termkey_get_fd(3)"
name: "termkey_get_fd"
section: "3"
letter: "t"
url: "/docs/linux/man/3-termkey_get_fd/"
description: "termkey_get_fd – obtain the file descriptor for the terminal"
---

<p>termkey_get_fd – obtain the file descriptor for the terminal</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;termkey.h&gt;
int termkey_get_fd(TermKey *tk);</code></pre><p>Link with -ltermkey.</p><h2>DESCRIPTION</h2>
<p><b>termkey_get_fd</b>() returns the file descriptor that the <b>termkey</b>(7) instance is using to read bytes from.</p> <h2>RETURN VALUE</h2>
<p><b>termkey_get_fd</b>() returns the current file descriptor, or -1 if no file descriptor is associated with this instance.</p> <h2>SEE ALSO</h2>
<p><b>termkey_new</b>(3), <b>termkey_get_flags</b>(3), <b>termkey</b>(7)</p>
