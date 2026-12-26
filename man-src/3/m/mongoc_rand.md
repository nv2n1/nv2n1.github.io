---
title: "mongoc_rand(3)"
name: "mongoc_rand"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_rand/"
description: "MongoDB Random Number Generator"
---

<p>MongoDB Random Number Generator</p> <h2>SYNOPSIS</h2>
<pre><code>void
mongoc_rand_add (const void *buf, int num, double entropy);
void
mongoc_rand_seed (const void *buf, int num);
int
mongoc_rand_status (void);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>mongoc_rand</b> family of functions provide access to the low level randomness primitives used by the MongoDB C Driver. In particular, they control the creation of cryptographically strong pseudo-random bytes required by some security mechanisms.</p>
<p>While we can usually pull enough entropy from the environment, you may be required to seed the PRNG manually depending on your OS, hardware and other entropy consumers running on the same system.</p> <h2>ENTROPY</h2>
<p><b>mongoc_rand_add</b> and <b>mongoc_rand_seed</b> allow the user to directly provide entropy. They differ insofar as <b>mongoc_rand_seed</b> requires that each bit provided is fully random. <b>mongoc_rand_add</b> allows the user to specify the degree of randomness in the provided bytes as well.</p> <h2>STATUS</h2>
<p>The <b>mongoc_rand_status</b> function allows the user to check the status of the mongoc PRNG. This can be used to guarantee sufficient entropy at program startup, rather than waiting for runtime errors to occur.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
