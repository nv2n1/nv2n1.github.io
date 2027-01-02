---
title: "libmawk_get_var(3)"
name: "libmawk_get_var"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libmawk_get_var/"
description: "libmawk_get_var – returns a pointer to a mawk variable"
---

<p>libmawk_get_var – returns a pointer to a mawk variable</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libmawk.h&gt;
const CELL *libmawk_get_var(mawk_state_t *m, const char *vname);
int libmawk_get_array_at(mawk_state_t *m, const char *arr_name,
            const char *idx, const char *res, int alloc);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>libmawk_get_var</b>() function returns a pointer to a mawk cell that represents the global variable with name passed in <i>vname</i> in the given context. The returned CELL should never be free'd or destroyed or modified. Function libmawk_print_cell may be used for converting the cell to string.</p>
<p>Function <b>libmawk_get_array_at</b>() performs the same operation for an element of an array. -1 is returned if <i>arr_name</i> is not an array or upon an error. If <i>idx</i> is not an existing index in the array it is allocated if <i>alloc</i> is non-zero. If <i>res</i> is not NULL, it is destroyed (regardless of the return value) and if the index exists (or is created by the call), is loaded with the value. The caller needs to destroy <i>res</i> after use. Since <i>res</i> is destroyed when non-NULL, it must be a valid cell with valid type.</p>
<p>Argument m is a libmawk context previously returned by libmawk_initialize() or libmawk_initialize_stage3().</p>
 <h2>SEE ALSO</h2>
<p><b>libmawk_initialize_stage</b>(3libmawk), <b>libmawk_initialize</b>(3libmawk), <b>libmawk_call_function</b>(3libmawk), <b>libmawk_print_cell</b>(3libmawk).</p>
