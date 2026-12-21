---

title: "fexcept_t(3)"
name: "fexcept_t"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fexcept_t/"
description: "fenv_t, fexcept_t – floating-point environment"
---

<p>fenv_t, fexcept_t – floating-point environment</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fenv.h&gt;
typedef /* ... */ fenv_t;
typedef /* ... */ fexcept_t;</code></pre><h2>DESCRIPTION</h2>
<p><i>fenv_t</i> represents the entire floating-point environment, including control modes and status flags.</p>
<p><i>fexcept_t</i> represents the floating-point status flags collectively.</p>
<p>For further details see <b><a href="/docs/linux/man/3-fenv/">fenv</a></b>(3).</p> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2024.</p> <h2>HISTORY</h2>
<p>C99, POSIX.1-2001.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-fenv/">fenv</a></b>(3)</p>
