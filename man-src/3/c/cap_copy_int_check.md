---
title: "cap_copy_int_check(3)"
name: "cap_copy_int_check"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cap_copy_int_check/"
description: "cap_copy_ext, cap_size, cap_copy_int – capability state external representation translation"
---

<p>cap_copy_ext, cap_size, cap_copy_int – capability state external representation translation</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/capability.h&gt;
ssize_t cap_size(cap_t cap_p);
ssize_t cap_copy_ext(void *ext_p, cap_t cap_p, ssize_t size);
cap_t cap_copy_int(const void * ext_p);
cap_t cap_copy_int_check(const void *cap_ext, ssize_t length);</code></pre><p>Link with -lcap.</p><h2>DESCRIPTION</h2>
<p>These functions translate between internal and external representations of a capability state. The external representation is an exportable, contiguous, persistent representation of a capability state in user-managed space. The internal representation is managed by the capability functions in working storage.</p>
<p><b>cap_size</b>() returns the total length (in bytes) that the capability state in working storage identified by <i>cap_p</i> would require when converted by <b>cap_copy_ext</b>(). This function is used primarily to determine the amount of buffer space that must be provided to the <b>cap_copy_ext</b>() function in order to hold the capability data record created from <i>cap_p</i>.</p>
<p><b>cap_copy_ext</b>() copies a capability state in working storage, identified by <i>cap_p</i>, from system-managed space to user-managed space (pointed to by <i>ext_p</i>) and returns the length of the resulting data record. The size parameter represents the maximum size, in bytes, of the resulting data record. The <b>cap_copy_ext</b>() function will do any conversions necessary to convert the capability state from the undefined internal format to an exportable, contiguous, persistent data record. It is the responsibility of the user to allocate a buffer large enough to hold the copied data. The buffer length required to hold the copied data may be obtained by a call to the <b>cap_size</b>() function.</p>
<p><b>cap_copy_int</b>() copies a capability state from a capability data record in user-managed space to a new capability state in working storage, allocating any memory necessary, and returning a pointer to the newly created capability state. The function initializes the capability state and then copies the capability state from the record pointed to by <i>ext_p</i> into the capability state, converting, if necessary, the data from a contiguous, persistent format to an opaque, internal format. Once copied into internal format, the object can be manipulated by the capability state manipulation functions (see <b><a href="/docs/linux/man/3-cap_clear/">cap_clear</a></b>(3)). Note that the record pointed to by <i>ext_p</i> must have been obtained from a previous, successful call to <b>cap_copy_ext</b>() for this function to work successfully. The caller should free any releasable memory, when the capability state in working storage is no longer required, by calling <b>cap_free</b>() with the <i>cap_t</i> as an argument.</p>
<p><b>cap_copy_int_check</b>() performs the same operation as <b>cap_copy_int</b>() but additionally checks that the provided external data's size is not larger than the noted length.</p> <h2>RETURN VALUE</h2>
<p><b>cap_size</b>() returns the length required to hold a capability data record on success, and -1 on failure.</p>
<p><b>cap_copy_ext</b>() returns the number of bytes placed in the user managed space pointed to by <i>ext_p</i> on success, and -1 on failure.</p>
<p><b>cap_copy_int</b>() and <b>cap_copy_int_check</b>() return a pointer to the newly created capability state in working storage on success, and NULL on failure.</p>
<p>On failure, <b>errno</b> is set to <b>EINVAL</b>, <b>ENOMEM</b>, or <b>ERANGE</b>.</p> <h2>CONFORMING TO</h2>
<p>These functions are specified in the withdrawn POSIX.1e draft specification.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libcap/">libcap</a></b>(3), <b><a href="/docs/linux/man/3-cap_clear/">cap_clear</a></b>(3), <b><a href="/docs/linux/man/3-cap_from_text/">cap_from_text</a></b>(3), <b><a href="/docs/linux/man/3-cap_get_file/">cap_get_file</a></b>(3), <b><a href="/docs/linux/man/3-cap_get_proc/">cap_get_proc</a></b>(3), <b><a href="/docs/linux/man/3-cap_init/">cap_init</a></b>(3), <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7)</p>
