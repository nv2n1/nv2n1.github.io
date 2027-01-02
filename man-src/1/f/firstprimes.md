---
title: "firstprimes(1)"
name: "firstprimes"
section: "1"
letter: "f"
url: "/docs/linux/man/1-firstprimes/"
description: "firstprimes – primality certification for the first primes"
---

<p>firstprimes – primality certification for the first primes</p> <h2>SYNOPSIS</h2>
<pre><code>firstprimes [-o filename] -base maxindex
firstprimes [-o filename] minindex maxindex</code></pre><h2>DESCRIPTION</h2>
<p>This tool outputs in the file filename (default: FirstPrimes.v) the proof of primality for the primes between the minimum and the maximum indexes.</p>
<p>It contains a rather large list (thousands) of the first primes, and is able to output a proof of primality for each of them ; the indexes are relative to this list.</p>
 <h2>OPTIONS</h2>
<p><b>-o &lt;filename&gt;</b> Prints the proof script in the file named &lt;filename&gt; (otherwise: FirstPrimes.v)</p>
<dl> 
<dt><b>-base &lt;maxindex&gt;</b></dt> 
<dd>Gives proofs for the primes from 0 (included) to &lt;maxindex&gt; (excluded)</dd> 
<dt><b>&lt;minindex&gt; &lt;maxindex&gt;</b></dt> 
<dd>Gives proofs for the primes from &lt;minindex&gt; (included) to &lt;maxindexoo&gt; (excluded)</dd>
</dl>
