---
title: "ba_or_not_ba(3)"
name: "ba_or_not_ba"
section: "3"
letter: "b"
url: "/docs/linux/man/3-ba_or_not_ba/"
description: "ba_and_ba, ba_clear, ba_clear_all, ba_copy, ba_create, ba_destroy, ba_not, ba_or_ba, ba_or_not_ba, ba_query, ba_resize, ba_set, ba_xor_ba – bit array manipulation"
---

<p>ba_and_ba, ba_clear, ba_clear_all, ba_copy, ba_create, ba_destroy, ba_not, ba_or_ba, ba_or_not_ba, ba_query, ba_resize, ba_set, ba_xor_ba – bit array manipulation</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bitarr.h&gt;
Bitarr *ba_create(void);
void ba_destroy(Bitarr *ba);
Bitarr *ba_copy(const Bitarr *ba);
int ba_resize(Bitarr *ba, size_t max_number);
int ba_set(Bitarr *ba, unsigned number);
int ba_clear(Bitarr *ba, unsigned number);
void ba_clear_all(Bitarr *ba);
int ba_query(Bitarr *ba, unsigned number);
void ba_and_ba(Bitarr *ba1, const Bitarr *ba2);
int ba_or_ba(Bitarr *ba1, const Bitarr *ba2);
void ba_xor_ba(Bitarr *ba1, const Bitarr *ba2);
void ba_or_not_ba(Bitarr *ba1, const Bitarr *ba2);
void ba_not(Bitarr *ba);</code></pre><h2>DESCRIPTION</h2>
<p>These functions operate on bit arrays. <i>ba_create</i> creates one and <i>ba_destroy</i> it. <i>ba_copy</i> makes a copy of one, and <i>ba_resize</i> changes its size. The bit arrays resize themselves automatically, but <i>ba_resize</i> can be used to get rid of extra memory allocated for the array, or to make sure there is enough memory allocated for the array (so that further operations are guaranteed to work).</p>
<p><i>ba_set</i> sets one element (bit) in the array to 1. <i>ba_clear</i> clears one element (sets it to 0), <i>ba_clear_all</i> clears all elements. <i>ba_query</i> returns the current value of an element.</p>
<p><i>ba_and_ba</i>, <i>ba_or_ba</i>, <i>ba_xor_ba</i>, and <i>ba_or_ba</i> do logical operations on two arrays. The result will be stored in the first one. <i>ba_not</i> will invert all elements in the array.</p> <h2>RETURNS</h2>
<p><i>ba_create</i> and <i>ba_copy</i> return a pointer to the new array, or NULL if they fail. Those that return an integer, return -1 for error, non-negative for success.</p> <h2>SEE ALSO</h2>
<p>publib(3), iset(3)</p> <h2>AUTHOR</h2>
<p>Lars Wirzenius (lars.wirzenius@helsinki.fi)</p>
