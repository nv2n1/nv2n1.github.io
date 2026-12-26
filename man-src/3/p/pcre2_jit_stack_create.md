---
title: "pcre2_jit_stack_create(3)"
name: "pcre2_jit_stack_create"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pcre2_jit_stack_create/"
description: "PCRE2 – Perl-compatible regular expressions (revised API)"
---

<p>PCRE2 – Perl-compatible regular expressions (revised API)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pcre2.h&gt;
pcre2_jit_stack *pcre2_jit_stack_create(size_t startsize,
  size_t maxsize, pcre2_general_context *gcontext);</code></pre><h2>DESCRIPTION</h2>
<p>This function is used to create a stack for use by the code compiled by the JIT compiler. The first two arguments are a starting size for the stack, and a maximum size to which it is allowed to grow. The final argument is a general context, for memory allocation functions, or NULL for standard memory allocation. The result can be passed to the JIT run-time code by calling <b>pcre2_jit_stack_assign()</b> to associate the stack with a compiled pattern, which can then be processed by <b>pcre2_match()</b> or <b>pcre2_jit_match()</b>. A maximum stack size of 512KiB to 1MiB should be more than enough for any pattern. If the stack couldn't be allocated or the values passed were not reasonable, NULL will be returned. For more details, see the <b>pcre2jit</b> page.</p>
<p>There is a complete description of the PCRE2 native API in the <b>pcre2api</b> page and a description of the POSIX API in the <b>pcre2posix</b> page.</p>
