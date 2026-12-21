---

title: "imaxdiv_t(3)"
name: "imaxdiv_t"
section: "3"
letter: "i"
url: "/docs/linux/man/3-imaxdiv_t/"
description: "div_t, ldiv_t, lldiv_t, imaxdiv_t – quotient and remainder of an integer division"
---

<p>div_t, ldiv_t, lldiv_t, imaxdiv_t – quotient and remainder of an integer division</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdlib.h&gt;
typedef struct {
    int quot; /* Quotient */
    int rem;  /* Remainder */
} div_t;
typedef struct {
    long quot; /* Quotient */
    long rem;  /* Remainder */
} ldiv_t;
typedef struct {
    long long quot; /* Quotient */
    long long rem;  /* Remainder */
} lldiv_t;
#include &lt;inttypes.h&gt;
typedef struct {
    intmax_t quot; /* Quotient */
    intmax_t rem;  /* Remainder */
} imaxdiv_t;</code></pre><h2>DESCRIPTION</h2>
<p>[[<i>l</i>]<i>l</i>]<i>div_t</i> is the type of the value returned by the [[<b>l</b>]<b>l</b>]<b><a href="/docs/linux/man/3-div/">div</a></b>(3) function.</p>
<p><i>imaxdiv_t</i> is the type of the value returned by the <b><a href="/docs/linux/man/3-imaxdiv/">imaxdiv</a></b>(3) function.</p> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2024.</p> <h2>HISTORY</h2>
<dl> 
<dt><i>div_t</i></dt> 
 
<dt><i>ldiv_t</i></dt> 
<dd>SUSv1, C99, POSIX.1-2001.</dd> 
<dt><i>lldiv_t</i></dt> 
 
<dt><i>imaxdiv_t</i></dt> 
<dd>C99, POSIX.1-2001.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-div/">div</a></b>(3), <b><a href="/docs/linux/man/3-imaxdiv/">imaxdiv</a></b>(3), <b><a href="/docs/linux/man/3-ldiv/">ldiv</a></b>(3), <b><a href="/docs/linux/man/3-lldiv/">lldiv</a></b>(3)</p>
