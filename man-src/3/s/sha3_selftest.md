---
title: "SHA3_Selftest(3)"
name: "sha3_selftest"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sha3_selftest/"
description: "SHA3_Selftest – NIST FIPS PUB 202: SHA-3 Standard: Permutation-Based Hash and Extendable-Output Functions"
---

<p><code>SHA3_Selftest</code> – NIST FIPS PUB 202: SHA-3 Standard: Permutation-Based Hash and Extendable-Output Functions</p> <h2>LIBRARY</h2>
<p>Message Digest (MD4, MD5, etc.) Support Library (libmd, -lmd)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sha3.h&gt;
int
SHA3_Selftest(void);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>SHA3_Selftest</code> function automatically tests a number of SHA-3 computations on fixed inputs with with known outputs to make sure the sha3(3) library is not catastrophically broken. Applications should call <code>SHA3_Selftest</code>() and confirm that it succeeded before using the sha3(3), or shake(3) functions.</p>
<p><code>SHA3_Selftest</code>() returns 0 if successful, or -1 if the self-test failed.</p>
<p>The <code>SHA3_Selftest</code>() function costs a few hundred thousand cycles on most CPUs, since it involves a little over a hundred calls to the Keccak permutation, which usually take one or two thousand cycles each.</p> <h2>SEE ALSO</h2>
<p>sha3(3), shake(3)</p> <h2>STANDARDS</h2>
<p><cite>National Institute of Standards and Technology, SHA-3 Standard: Permutation-Based Hash and Extendable-Output Functions, August 2015, FIPS PUB 202.</cite></p> <h2>AUTHORS</h2>
<p>Taylor R Campbell ⟨campbell+sha3@mumble.net⟩</p>
