---
title: "__setfpucw(3)"
name: "__setfpucw"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__setfpucw/"
description: "__setfpucw – set FPU control word on i386 architecture (obsolete)"
---

<p>__setfpucw – set FPU control word on i386 architecture (obsolete)</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;i386/fpu_control.h&gt;
[[deprecated]] void __setfpucw(unsigned short control_word);</code></pre><h2>DESCRIPTION</h2>
<p><b>__setfpucw</b>() transfers <i>control_word</i> to the registers of the FPU (floating-point unit) on the i386 architecture. This was used to control floating-point precision, rounding and floating-point exceptions.</p> <h2>STANDARDS</h2>
<p>GNU.</p> <h2>HISTORY</h2>
<p>Removed in glibc 2.1.</p> <h2>NOTES</h2>
<p>There are new functions from C99, with prototypes in <i>&lt;fenv.h&gt;</i>, to control FPU rounding modes, like <b><a href="/docs/linux/man/3-fegetround/">fegetround</a></b>(3), <b><a href="/docs/linux/man/3-fesetround/">fesetround</a></b>(3), and the floating-point environment, like <b><a href="/docs/linux/man/3-fegetenv/">fegetenv</a></b>(3), <b><a href="/docs/linux/man/3-feholdexcept/">feholdexcept</a></b>(3), <b><a href="/docs/linux/man/3-fesetenv/">fesetenv</a></b>(3), <b><a href="/docs/linux/man/3-feupdateenv/">feupdateenv</a></b>(3), and FPU exception handling, like <b><a href="/docs/linux/man/3-feclearexcept/">feclearexcept</a></b>(3), <b><a href="/docs/linux/man/3-fegetexceptflag/">fegetexceptflag</a></b>(3), <b><a href="/docs/linux/man/3-feraiseexcept/">feraiseexcept</a></b>(3), <b><a href="/docs/linux/man/3-fesetexceptflag/">fesetexceptflag</a></b>(3), and <b><a href="/docs/linux/man/3-fetestexcept/">fetestexcept</a></b>(3).</p>
<p>If direct access to the FPU control word is still needed, the <b>_FPU_GETCW</b> and <b>_FPU_SETCW</b> macros from <i>&lt;fpu_control.h&gt;</i> can be used.</p> <h2>EXAMPLES</h2>
<p><b>__setfpucw(0x1372)</b></p>
<p>Set FPU control word on the i386 architecture to</p> <dl> 
<dt>•</dt> 
<dd>extended precision</dd> 
<dt>•</dt> 
<dd>rounding to nearest</dd> 
<dt>•</dt> 
<dd>exceptions on overflow, zero divide and NaN</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-feclearexcept/">feclearexcept</a></b>(3)</p>
<p><i>&lt;fpu_control.h&gt;</i></p>
