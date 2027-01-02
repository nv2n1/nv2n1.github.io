---
title: "libwget-mem(3)"
name: "libwget-mem"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libwget-mem/"
description: "libwget-mem – Memory functions"
---

<p>libwget-mem – Memory functions</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>void * wget_memdup (const void *m, size_t n)
char * wget_strdup (const char *s)
char * wget_strmemdup (const void *m, size_t n)
size_t wget_strmemcpy (char *s, size_t ssize, const void *m, size_t n)
void * wget_strmemcpy_a (char *s, size_t ssize, const void *m, size_t n)</code></pre><h2>Detailed Description</h2>
<p>This is a collections of short memory function not available in standard libraries.</p> <h2>Function Documentation</h2> <h3>void * wget_memdup (const void * m, size_t n)</h3>
<p><b>Parameters</b></p>
<p><i>m</i> Memory to clone
<br/>
<i>n</i> Length of memory</p>
<p><b>Returns</b></p>
<p>Cloned memory</p>
<p>Clone's the memory region m with length n. Returns NULL if m is NULL.</p>

<p>You should free() the returned pointer when not needed any more.</p> <h3>char * wget_strdup (const char * s)</h3>
<p><b>Parameters</b></p>
<p><i>s</i> String to clone</p>
<p><b>Returns</b></p>
<p>Cloned string</p>
<p>Clone's the string s like strdup() does. Returns NULL if s is NULL.</p>

<p>You should free() the returned string when not needed any more.</p> <h3>char * wget_strmemdup (const void * m, size_t n)</h3>
<p><b>Parameters</b></p>
<p><i>m</i> Memory to convert into string
<br/>
<i>n</i> Length of memory</p>
<p><b>Returns</b></p>
<p>Created string</p>
<p>Convert the given memory region m with length n into a C string. Returns NULL if m is NULL.</p>

<p>You should free() the returned string when not needed any more.</p> <h3>size_t wget_strmemcpy (char * s, size_t ssize, const void * m, size_t n)</h3>
<p><b>Parameters</b></p>
<p><i>s</i> Buffer to hold the C string output
<br/>
<i>ssize</i> Size of the output buffer
<br/>
<i>m</i> Memory to read from
<br/>
<i>n</i> Length of memory</p>
<p><b>Returns</b></p>
<p>Number of bytes copied, not counting the trailing 0 byte</p>
<p>Convert the given memory region m with length n into a C string at s. A max. of ssize - 1 is copied into s.</p> <h3>void * wget_strmemcpy_a (char * s, size_t ssize, const void * m, size_t n)</h3>
<p><b>Parameters</b></p>
<p><i>s</i> Buffer to hold the C string output
<br/>
<i>ssize</i> Size of the output buffer
<br/>
<i>m</i> Memory to read from
<br/>
<i>n</i> Length of memory</p>
<p><b>Returns</b></p>
<p>Pointer to destination (either s or a freshly allocated buffer)</p>
<p>Convert the given memory region m with length n into a C string at s or at freshly allocated memory, if the space in s was not sufficient.</p>

<p>If s was too small to hold n + 1 bytes, the result must be free'd after use, e.g. if (res != s) wget_free(res);</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for wget2 from the source code.</p>
