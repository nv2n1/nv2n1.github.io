---
title: "libmawk_register_function(3)"
name: "libmawk_register_function"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libmawk_register_function/"
description: "libmawk_register_function – registers a C function with a callback"
---

<p>libmawk_register_function – registers a C function with a callback</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libmawk.h&gt;
typedef CELL *libmawk_c_function(mawk_state_t *m, CELL *sp, int a_args);
int libmawk_register_function(mawk_state_t *MAWK, const char *fname, libmawk_c_function *callback);
CELL *libmawk_stackret(CELL *original_sp);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>libmawk_register_function</b>() call registers an user defined function donated by the host application in a mawk context so that it acts exactly like user defined functions in written in awk. The name of the new function is given in <i>fname</i> and should not match any of the user defined function names in the awk script.</p>
<p>When the user function is called back, argument <i>sp</i> is the stack pointer and <i>a_args</i> holds the number of arguments. The user function is responsible for managing the stack: it should pop all arguments before returning.</p>
<p>The user function should also generate a return value, which is done by calling libmawk_set_cell() on the stack slot returned by libmawk_stackret. Libmawk_stackret should be called with the modified <i>sp</i> after popping all arguments.</p>
<p>Argument m is a libmawk context previously returned by libmawk_initialize() or libmawk_initialize_stage3().</p>
<p>For more information about user function callbacks, especially on stack handling, see manual page example(3libmawk).</p> <h2>RETURN VALUE</h2>
<p>The user function should return the stack pointer after popping all arguments.</p>
<p>The libmawk_register_function call returns 0 on success.</p>
<p>Call libmawk_stackret returns a stack pointer to the slot where the user function should store its return value.</p>
 <h2>SEE ALSO</h2>
<p><b>libmawk_initialize_stage</b>(3libmawk), <b>libmawk_initialize</b>(3libmawk), <b>libmawk_set_cell</b>(3libmawk), <b>libmawk_print_cell</b>(3libmawk).</p>
