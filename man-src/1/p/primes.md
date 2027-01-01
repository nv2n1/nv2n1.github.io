---
title: "primes(1)"
name: "primes"
section: "1"
letter: "p"
url: "/docs/linux/man/1-primes/"
description: "factor, primes – factor a number, generate large primes"
---

<p>factor, primes – factor a number, generate large primes</p> <h2>SYNOPSIS</h2>
<p>factor [ number ]</p><p>primes [ start [ finish ] ]</p><h2>DESCRIPTION</h2>
<p><i>Factor</i> prints <i>number</i> and its prime factors, each repeated the proper number of times. The number must be positive and less than 2**54 (about 1.8e16)</p>
<p>If no <i>number</i> is given, <i>factor</i> reads a stream of numbers from the standard input and factors them. It exits on any input not a positive integer. Maximum running time is proportional to sqrt(n).</p>
<p><i>Primes</i> prints the prime numbers ranging from <i>start</i> to <i>finish</i>, where <i>start</i> and <i>finish</i> are positive numbers less than 2**56. If <i>finish</i> is missing, <i>primes</i> prints without end; if <i>start</i> is missing, it reads the starting number from the standard input.</p> <h2>SOURCE</h2>
<p><b>/src/cmd/factor.c</b> <br/> <b>/src/cmd/primes.c</b></p>
