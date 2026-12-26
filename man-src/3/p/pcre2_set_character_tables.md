---
title: "pcre2_set_character_tables(3)"
name: "pcre2_set_character_tables"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pcre2_set_character_tables/"
description: "PCRE2 – Perl-compatible regular expressions (revised API)"
---

<p>PCRE2 – Perl-compatible regular expressions (revised API)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pcre2.h&gt;
int pcre2_set_character_tables(pcre2_compile_context *ccontext,
  const uint8_t *tables);</code></pre><h2>DESCRIPTION</h2>
<p>This function sets a pointer to custom character tables within a compile context. The second argument must point to a set of PCRE2 character tables or be NULL to request the default tables. The result is always zero. Character tables can be created by calling <b>pcre2_maketables()</b> or by running the <b>pcre2_dftables</b> maintenance command in binary mode (see the <b>pcre2build</b> documentation).</p>
<p>There is a complete description of the PCRE2 native API in the <b>pcre2api</b> page and a description of the POSIX API in the <b>pcre2posix</b> page.</p>
