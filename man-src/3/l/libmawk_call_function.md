---
title: "libmawk_call_function(3)"
name: "libmawk_call_function"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libmawk_call_function/"
description: "libmawk_call_function – call an user defined (script) function"
---

<p>libmawk_call_function – call an user defined (script) function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libmawk.h&gt;
int libmawk_call_function(mawk_state_t *MAWK, const char *fname, CELL *res, const char *argtpes, ...);
int libmawk_call_functionp(mawk_state_t *MAWK, const char *fname, CELL *res, const char *argtpes, void **args);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>libmawk_call_function</b>() function looks up an user defined awk function called <i>fname</i> , fills the stack with arguments converted from the varargs and calls the function. The <b>libmawk_call_functionp</b>() performs the same action but avoids using vararg by requiring an array of generic pointers to the function arguments.</p>
<p>Argtype is a zero terminated string for both functions, each character corresponding to an argument. Type characters are described in libmawk_set_cell() manual page.</p>
<p>If res is non-NULL, it is cell_destroyed (regardless of errors) and the return value of the user function is copied into it. The caller shall run libmawk_cell_destroy on it.</p>
<p>Argument m is a libmawk context previously returned by libmawk_initialize() or libmawk_initialize_stage3().</p>
 <h2>RETURN VALUE</h2>
<p>A pointer to the cell returned by the user function. The cell returnedmust be destroyed by the application using libmawk_cell_destroy.</p> <h2>SEE ALSO</h2>
<p><b>libmawk_initialize_stage</b>(3libmawk), <b>libmawk_initialize</b>(3libmawk), <b>libmawk_cell_destroy</b>(3libmawk), <b>libmawk_set_cell</b>(3libmawk),</p>
