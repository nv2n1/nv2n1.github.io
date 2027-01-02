---
title: "libwget-random(3)"
name: "libwget-random"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libwget-random/"
description: "libwget-random – Random functions"
---

<p>libwget-random – Random functions</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>INITIALIZER (random_init)
void wget_random_init (void)
void wget_random_exit (void)
int wget_random (void)
void wget_srandom (unsigned int seed)</code></pre><h2>Detailed Description</h2>
<p>This is wrapper code around gnulib's srandom_r() and random_r() with automatic seeding</p> <h2>Function Documentation</h2> <h3>void wget_random_init (void )</h3>
<p>Random API initialization, allocating/preparing the internal resources.</p>

<p>On systems with automatic library constructors, this function doesn't have to be called explicitly.</p>

<p>This function is not thread-safe.</p> <h3>void wget_random_exit (void )</h3>
<p>Random API deinitialization, free'ing all internal resources.</p>

<p>On systems with automatic library destructors, this function doesn't have to be called explicitly.</p>

<p>This function is not thread-safe.</p> <h3>int wget_random (void )</h3>
<p><b>Returns</b></p>
<p>Random value between 0 and RAND_MAX</p>
<p>This functions wraps around gnulib's random_r(). It performs a thread-safe seeding on the first use, if not done before by <b>wget_srandom()</b>;</p> <h3>void wget_srandom (unsigned int seed)</h3>
<p><b>Parameters</b></p>
<p><i>seed</i> Value to seed the random generator</p>
<p>This functions wraps around srandom_r() to make a thread-safe seeding for <b>wget_random()</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for wget2 from the source code.</p>
