---
title: "pcre2_jit_match(3)"
name: "pcre2_jit_match"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pcre2_jit_match/"
description: "PCRE2 – Perl-compatible regular expressions (revised API)"
---

<p>PCRE2 – Perl-compatible regular expressions (revised API)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pcre2.h&gt;
int pcre2_jit_match(const pcre2_code *code, PCRE2_SPTR subject,
  PCRE2_SIZE length, PCRE2_SIZE startoffset,
  uint32_t options, pcre2_match_data *match_data,
  pcre2_match_context *mcontext);</code></pre><h2>DESCRIPTION</h2>
<p>This function matches a compiled regular expression that has been successfully processed by the JIT compiler against a given subject string, using a matching algorithm that is similar to Perl's. It is a &quot;fast path&quot; interface to JIT, and it bypasses some of the sanity checks that <b>pcre2_match()</b> applies.</p>
<p>In UTF mode, the subject string is not checked for UTF validity. Unless PCRE2_MATCH_INVALID_UTF was set when the pattern was compiled, passing an invalid UTF string results in undefined behaviour. Your program may crash or loop or give wrong results. In the absence of PCRE2_MATCH_INVALID_UTF you should only call <b>pcre2_jit_match()</b> in UTF mode if you are sure the subject is valid.</p>
<p>The arguments for <b>pcre2_jit_match()</b> are exactly the same as for <b>pcre2_match()</b>, except that the subject string must be specified with a length; PCRE2_ZERO_TERMINATED is not supported.</p>
<p>The supported options are PCRE2_NOTBOL, PCRE2_NOTEOL, PCRE2_NOTEMPTY, PCRE2_NOTEMPTY_ATSTART, PCRE2_PARTIAL_HARD, and PCRE2_PARTIAL_SOFT. Unsupported options are ignored.</p>
<p>The return values are the same as for <b>pcre2_match()</b> plus PCRE2_ERROR_JIT_BADOPTION if a matching mode (partial or complete) is requested that was not compiled. For details of partial matching, see the <b>pcre2partial</b> page.</p>
<p>There is a complete description of the PCRE2 native API in the <b>pcre2api</b> page and a description of the JIT API in the <b>pcre2jit</b> page.</p>
