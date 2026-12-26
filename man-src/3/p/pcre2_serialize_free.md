---
title: "pcre2_serialize_free(3)"
name: "pcre2_serialize_free"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pcre2_serialize_free/"
description: "PCRE2 – Perl-compatible regular expressions (revised API)"
---

<p>PCRE2 – Perl-compatible regular expressions (revised API)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pcre2.h&gt;
void pcre2_serialize_free(uint8_t *bytes);</code></pre><h2>DESCRIPTION</h2>
<p>This function frees the memory that was obtained by <b>pcre2_serialize_encode()</b> to hold a serialized byte stream. The argument must point to such a byte stream or be NULL, in which case the function returns without doing anything.</p>
<p>There is a complete description of the PCRE2 native API in the <b>pcre2api</b> page and a description of the serialization functions in the <b>pcre2serialize</b> page.</p>
