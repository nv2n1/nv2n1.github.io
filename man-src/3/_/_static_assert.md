---
title: "_Static_assert(3)"
name: "_static_assert"
section: "3"
letter: "_"
url: "/docs/linux/man/3-_static_assert/"
description: "static_assert, _Static_assert – fail compilation if assertion is false"
---

<p>static_assert, _Static_assert – fail compilation if assertion is false</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;assert.h&gt;
void static_assert(bool constant-expression, const char *msg);
/* Since C23: */
void static_assert(bool constant-expression);</code></pre><h2>DESCRIPTION</h2>
<p>This macro is similar to <b><a href="/docs/linux/man/3-assert/">assert</a></b>(3), but it works at compile time, generating a compilation error (with an optional message) when the input is false (i.e., compares equal to zero).</p>
<p>If the input is nonzero, no code is emitted.</p>
<p><i>msg</i> must be a string literal. Since C23, this argument is optional.</p>
<p>There's a keyword, <b>_Static_assert</b>(), that behaves identically, and can be used without including <i>&lt;assert.h&gt;</i>.</p> <h2>RETURN VALUE</h2>
<p>No value is returned.</p> <h2>STANDARDS</h2>
<p>C23.</p> <h2>HISTORY</h2>
<p>C11.</p>
<p>In C11, the second argument (<i>msg</i>) was mandatory; since C23, it can be omitted.</p> <h2>EXAMPLES</h2>
<p><b>static_assert</b>() can't be used in some places, like for example at global scope. For that, a macro <b>must_be</b>() can be written in terms of <b>static_assert</b>(). The following program uses the macro to get the size of an array safely.</p>

<pre>#include &lt;assert.h&gt;
#include &lt;stdint.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;string.h&gt;
/*
 * This macro behaves like static_assert(), failing to
 * compile if its argument is not true.  However, it always
 * returns 0, which allows using it everywhere an expression
 * can be used.
 */
#define must_be(e)                                        \
(                                                         \
    0 * (int) sizeof(                                     \
        struct {                                          \
            static_assert(e);                             \
            int  ISO_C_forbids_a_struct_with_no_members;  \
        }                                                 \
    )                                                     \
)
#define is_same_type(a, b)  \
    __builtin_types_compatible_p(typeof(a), typeof(b))
#define is_array(arr)       (!is_same_type((arr), &amp;*(arr)))
#define must_be_array(arr)  must_be(is_array(arr))
#define sizeof_array(arr)   (sizeof(arr) + must_be_array(arr))
#define NITEMS(arr)         (sizeof((arr)) / sizeof((arr)[0]) \
                             + must_be_array(arr))
int     foo[10];
int8_t  bar[sizeof_array(foo)];
int
main(void)
{
    for (size_t i = 0; i &lt; NITEMS(foo); i++) {
        foo[i] = i;
    }
    memcpy(bar, foo, sizeof_array(bar));
    for (size_t i = 0; i &lt; NITEMS(bar); i++) {
        printf(&quot;%d,&quot;, bar[i]);
    }
    exit(EXIT_SUCCESS);
}
</pre><h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-assert/">assert</a></b>(3)</p>
