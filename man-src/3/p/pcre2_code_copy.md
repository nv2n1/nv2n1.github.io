---
title: "pcre2_code_copy(3)"
name: "pcre2_code_copy"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pcre2_code_copy/"
description: "PCRE2 – Perl-compatible regular expressions (revised API)"
---

<p>PCRE2 – Perl-compatible regular expressions (revised API)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pcre2.h&gt;
pcre2_code *pcre2_code_copy(const pcre2_code *code);</code></pre><h2>DESCRIPTION</h2>
<p>This function makes a copy of the memory used for a compiled pattern, excluding any memory used by the JIT compiler. Without a subsequent call to <b>pcre2_jit_compile()</b>, the copy can be used only for non-JIT matching. The pointer to the character tables is copied, not the tables themselves (see <b>pcre2_code_copy_with_tables()</b>). The yield of the function is NULL if <i>code</i> is NULL or if sufficient memory cannot be obtained.</p>
<p>There is a complete description of the PCRE2 native API in the <b>pcre2api</b> page and a description of the POSIX API in the <b>pcre2posix</b> page.</p>
