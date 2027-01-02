---
title: "factor.pl(1)"
name: "factor-pl"
section: "1"
letter: "f"
url: "/docs/linux/man/1-factor-pl/"
description: "factor.pl – Print prime factors"
---

<p>factor.pl – Print prime factors</p> <h2>SYNOPSIS</h2>
<pre><code>factor.pl [options] [number] ...</code></pre><h2>DESCRIPTION</h2>
<p>Print the prime factors of each positive integer given on the command line, or reads numbers from standard input if called without arguments.</p>
<p>Math expressions may be given as arguments, which will be evaluated before factoring. This includes most Math::Prime::Util functions including things like prime_count(#), nth_prime(#), primorial(#), random_nbit_prime(#), etc.</p>
<dl> 
<dt><b>--help</b></dt> 
<dd>displays this help message</dd> 
<dt><b>--version</b></dt> 
<dd>displays the version information</dd> 
<dt><b>--verbose</b></dt> 
<dd>as we factor, display information about what we're doing</dd>
</dl>
<p>Part of the Math::Prime::Util 0.74 package, wrapping the factor() function. See 'man Math::Prime::Util' for more information.</p> <h2>AUTHOR</h2>
<p>Written by Dana Jacobsen.</p>
