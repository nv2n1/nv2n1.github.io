---
title: "pcre2_set_optimize(3)"
name: "pcre2_set_optimize"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pcre2_set_optimize/"
description: "PCRE2 – Perl-compatible regular expressions (revised API)"
---

<p>PCRE2 – Perl-compatible regular expressions (revised API)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pcre2.h&gt;
int pcre2_set_optimize(pcre2_compile_context *ccontext,
  uint32_t directive);</code></pre><h2>DESCRIPTION</h2>
<p>This function controls which performance optimizations will be applied by <b>pcre2_compile()</b>. It can be called multiple times with the same compile context; the effects are cumulative, with the effects of later calls taking precedence over earlier ones.</p>
<p>The result is zero for success, PCRE2_ERROR_NULL if <i>ccontext</i> is NULL, or PCRE2_ERROR_BADOPTION if <i>directive</i> is unknown. The latter could be useful to detect if a certain optimization is available.</p>
<p>The list of possible values for the <i>directive</i> parameter are:</p>
<p> <br/> PCRE2_OPTIMIZATION_FULL Enable all optimizations (default) <br/> PCRE2_OPTIMIZATION_NONE Disable all optimizations <br/> PCRE2_AUTO_POSSESS Enable auto-possessification <br/> PCRE2_AUTO_POSSESS_OFF Disable auto-possessification <br/> PCRE2_DOTSTAR_ANCHOR Enable implicit dotstar anchoring <br/> PCRE2_DOTSTAR_ANCHOR_OFF Disable implicit dotstar anchoring <br/> PCRE2_START_OPTIMIZE Enable start-up optimizations at match time <br/> PCRE2_START_OPTIMIZE_OFF Disable start-up optimizations at match time</p>
<p>There is a complete description of the PCRE2 native API, including detailed descriptions <i>directive</i> parameter values in the <b>pcre2api</b> page.</p>
