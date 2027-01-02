---
title: "kcapi_rng_seed(3)"
name: "kcapi_rng_seed"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kcapi_rng_seed/"
description: "kcapi_rng_seed – seed the RNG"
---

<p>kcapi_rng_seed – seed the RNG</p> <h2>SYNOPSIS</h2>
<pre><code>int kcapi_rng_seed(struct kcapi_handle * handle, uint8_t * seed, uint32_t seedlen);</code></pre><h2>ARGUMENTS</h2>
<p><i>handle</i></p>
<p>[in] cipher handle</p>
<p><i>seed</i></p>
<p>[in] seed data</p>
<p><i>seedlen</i></p>
<p>[in] size of seed</p> <h2>DESCRIPTION</h2>
<p>Note, this call must be called to initialize the selected RNG. When the SP800-90A DRBG is used, this call causes the DRBG to seed itself from the internal noise sources.</p>
<p>Note, in case of using the SP800-90A DRBG, the seed buffer may be NULL. If it is not NULL, the DRBG uses the given data either as personalization string in case of the initial seeding or additional data for reseeding.</p>
<p><i>return</i> 0 upon success; a negative errno-style error code if an error occurred</p> <h2>AUTHOR</h2>
<p><b>Stephan Mueller</b> &lt;smueller@chronox.de&gt;</p>
<p>Author.</p>
