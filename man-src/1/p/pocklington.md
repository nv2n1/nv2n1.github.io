---
title: "pocklington(1)"
name: "pocklington"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pocklington/"
description: "pocklington – generate a Pocklington primality certificate for a prime number"
---

<p>pocklington – generate a Pocklington primality certificate for a prime number</p> <h2>SYNOPSIS</h2>
<pre><code>pocklington [-o filename] prime
pocklington [-o filename] -next num
pocklington [-o filename] -size s
pocklington [-o filename] -proth k n
pocklington [-o filename] -lucas n
pocklington [-o filename] -mersenne n
pocklington [-o filename] -dec filename</code></pre><h2>DESCRIPTION</h2>
<p>This tool takes a prime number and (tries to) generate a Pocklington primality certificate.</p>
 <h2>OPTIONS</h2>
<p><b>-v</b> Enable verbose mode <b>-o &lt;filename&gt;</b> Prints the proof script in the file named &lt;filename&gt; (otherwise the name depends on the way the prime was given)</p>
<dl> 
<dt><b>&lt;prime&gt;</b></dt> 
<dd>A prime number. The default output filename is either prime&lt;prime&gt;.v or, if it's too long, Prime.v</dd> 
<dt><b>-next &lt;num&gt;</b></dt> 
<dd>Generate a certificate for the next prime number following &lt;num&gt;. The default output filename is as if the right number had been given.</dd> 
<dt><b>-size &lt;s&gt;</b></dt> 
<dd>Generate a certificate for a prime number with at least &lt;s&gt; decimal digits. The default output filename is as if the right number had been given.</dd> 
<dt><b>-proth &lt;k&gt; &lt;n&gt;</b></dt> 
<dd>Generate a certificate for the Proth number k*2^n+1. The default output filename is as if the right number had been given.</dd> 
<dt><b>-lucas &lt;n&gt;</b></dt> 
<dd>Generate a certificate for the Mersenne number 2^n-1 using Lucas' test (more efficient). The default output filename is lucas&lt;n&gt;.v.</dd> 
<dt><b>-mersenne &lt;n&gt;</b></dt> 
<dd>Generate a certificate for the Mersenne number 2^n-1 using Pocklington's test. The default output filename is mersenne&lt;n&gt;.v.</dd> 
<dt><b>-dec &lt;filename&gt;</b></dt> 
<dd>Generate a certificate for the number given in the file &lt;filename&gt; ; the file should also contain a partial factorization of the predecessor. The output filename is &lt;filename&gt;.v.</dd>
</dl>
