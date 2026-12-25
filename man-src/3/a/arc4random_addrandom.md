---

title: "arc4random_addrandom(3)"
name: "arc4random_addrandom"
section: "3"
letter: "a"
url: "/docs/linux/man/3-arc4random_addrandom/"
description: "arc4random, arc4random_uniform, arc4random_buf, arc4random_stir, arc4random_addrandom – random number generator"
---

<p><code>arc4random</code>, <code>arc4random_uniform</code>, <code>arc4random_buf</code>, <code>arc4random_stir</code>, <code>arc4random_addrandom</code> – random number generator</p> <h2>LIBRARY</h2>
<p>library “libbsd”</p> <h2>SYNOPSIS</h2>
<pre><code>#include
    &lt;stdlib.h&gt; (See libbsd(7)
    for include usage.)
  
  uint32_t
  
  arc4random(void);
uint32_t
  
  arc4random_uniform(uint32_t
    bound);
void
  
  arc4random_buf(void
    *buf, size_t
  len);
void
  
  arc4random_stir(void);
void
  
  arc4random_addrandom(unsigned
    char *buf, int
    len);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>arc4random</code> family of functions provides a cryptographic pseudorandom number generator automatically seeded from the system entropy pool and safe to use from multiple threads. <code>arc4random</code> is designed to prevent an adversary from guessing outputs, unlike <a href="/docs/linux/man/3-rand/">rand</a>(3) and <a href="/docs/linux/man/3-random/">random</a>(3), and is faster and more convenient than reading from /dev/urandom directly.</p>
<p><code>arc4random</code>() returns an integer in [0, 2^32) chosen independently with uniform distribution.</p>
<p><code>arc4random_uniform</code>() returns an integer in [0, <var>bound</var>) chosen independently with uniform distribution.</p>
<p><code>arc4random_buf</code>() stores <var>len</var> bytes into the memory pointed to by <var>buf</var>, each byte chosen independently from [0, 256) with uniform distribution.</p>
<p><code>arc4random_stir</code>() draws entropy from the operating system and incorporates it into the library's PRNG state to influence future outputs.</p>
<p><code>arc4random_addrandom</code>() incorporates <var>len</var> bytes, which must be nonnegative, from the buffer <var>buf</var>, into the library's PRNG state to influence future outputs.</p>
<p>It is not necessary for an application to call <code>arc4random_stir</code>() or <code>arc4random_addrandom</code>() before calling other <code>arc4random</code> functions. The first call to any <code>arc4random</code> function will initialize the PRNG state unpredictably from the system entropy pool.</p> <h2>SECURITY MODEL</h2>
<p>The <code>arc4random</code> functions provide the following security properties against three different classes of attackers, assuming enough entropy is provided by the operating system:</p>
<ol> <li>An attacker who has seen some outputs of any of the <code>arc4random</code> functions cannot predict past or future unseen outputs.</li> <li>An attacker who has seen the library's PRNG state in memory cannot predict past outputs.</li> <li>An attacker who has seen one process's PRNG state cannot predict past or future outputs in other processes, particularly its parent or siblings.</li>
</ol>
<p>One ‘output’ means the result of any single request to an <code>arc4random</code> function, no matter how short it is.</p>
<p>The second property is sometimes called ‘forward secrecy’, ‘backtracking resistance’, or ‘key erasure after each output’.</p> <h2>IMPLEMENTATION NOTES</h2>
<p>The <code>arc4random</code> functions are currently implemented using the ChaCha20 pseudorandom function family. For any 32-byte string <var>s</var>, ChaCha20_<var>s</var> is a function from 16-byte strings to 64-byte strings. It is conjectured that if <var>s</var> is chosen with uniform distribution, then the distribution on ChaCha20_<var>s</var> is indistinguishable to a computationally bounded adversary from a uniform distribution on all functions from 16-byte strings to 64-byte strings.</p>
<p>The PRNG state is a 32-byte ChaCha20 key <var>s</var>. Each request to an <code>arc4random</code> function</p>
<ul> <li>computes the 64-byte quantity <var>x</var> = ChaCha20_<var>s</var>(0),</li> <li>splits <var>x</var> into two 32-byte quantities <var>s'</var> and <var>k</var>,</li> <li>replaces <var>s</var> by <var>s'</var>, and</li> <li>uses <var>k</var> as output.</li>
</ul>
<p><code>arc4random</code>() yields the first four bytes of <var>k</var> as output directly. <code>arc4random_buf</code>() either yields up to 32 bytes of <var>k</var> as output directly, or, for longer requests, uses <var>k</var> as a ChaCha20 key and yields the concatenation ChaCha20_<var>k</var>(0) || ChaCha20_<var>k</var>(1) || ... as output. <code>arc4random_uniform</code>() repeats <code>arc4random</code>() until it obtains an integer in [2^32 % <var>bound</var>, 2^32), and reduces that modulo <var>bound</var>.</p>
<p>The PRNG state is per-thread, unless memory allocation fails inside the library, in which case some threads may share global PRNG state with a mutex. The global PRNG state is zeroed on fork in the parent via <a href="/docs/linux/man/3-pthread_atfork/">pthread_atfork</a>(3), and the per-thread PRNG state is zeroed on fork in the child via minherit(2) with <code>MAP_INHERIT_ZERO</code>, so that the child cannot reuse or see the parent's PRNG state. The PRNG state is reseeded automatically from the system entropy pool on the first use of an <code>arc4random</code> function after zeroing.</p>
<p>The first use of an <code>arc4random</code> function may abort the process in the highly unlikely event that library initialization necessary to implement the security model fails. Additionally, <code>arc4random_stir</code>() and <code>arc4random_addrandom</code>() may abort the process in the highly unlikely event that the operating system fails to provide entropy.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-rand/">rand</a>(3), <a href="/docs/linux/man/3-random/">random</a>(3), rnd(4), cprng(9)</p>
<p><cite>Daniel J. Bernstein, ChaCha, a variant of Salsa20, <a href="http://cr.yp.to/papers.html#chacha">http://cr.yp.to/papers.html#chacha</a>, 2008-01-28, Document ID: 4027b5256e17b9796842e6d0f68b0b5e.</cite></p> <h2>HISTORY</h2>
<p>These functions first appeared in OpenBSD 2.1, FreeBSD 3.0, NetBSD 1.6, and DragonFly 1.0. The functions <code>arc4random</code>(), <code>arc4random_buf</code>() and <code>arc4random_uniform</code>() appeared in glibc 2.36.</p> <h2>BUGS</h2>
<p>There is no way to get deterministic, reproducible results out of <code>arc4random</code> for testing purposes.</p>
<p>The name ‘arc4random’ was chosen for hysterical raisins -- it was originally implemented using the RC4 stream cipher, which has been known since shortly after it was published in 1994 to have observable biases in the output, and is now known to be broken badly enough to admit practical attacks in the real world. Unfortunately, the library found widespread adoption and the name stuck before anyone recognized that it was silly.</p>
<p>The signature of <code>arc4random_addrandom</code>() is silly. There is no reason to require casts or accept negative lengths: it should take a <var>void *</var> buffer and a <var>size_t</var> length. But it's too late to change that now.</p>
<p><code>arc4random_uniform</code>() does not help to choose integers in [0, <var>n</var>) uniformly at random when <var>n</var> &gt; 2^32.</p>
<p>The security model of <code>arc4random</code> is stronger than many applications need, and stronger than other operating systems provide. For example, applications encrypting messages with random, but not secret, initialization vectors need only prevent an adversary from guessing future outputs, since past outputs will have been published already.</p>
<p>On the one hand, <code>arc4random</code> could be marginally faster if it were not necessary to prevent an adversary who sees the state from predicting past outputs. On the other hand, there are applications in the wild that use <code>arc4random</code> to generate key material, such as OpenSSH, so for the sake of NetBSD users it would be imprudent to weaken the security model. On the third hand, relying on the security model of <code>arc4random</code> in NetBSD may lead you to an unpleasant surprise on another operating system whose implementation of <code>arc4random</code> has a weaker security model.</p>
<p>One may be tempted to create new APIs to accommodate different security models and performance constraints without unpleasant surprises on different operating systems. This should not be done lightly, though, because there are already too many different choices, and too many opportunities for programmers to reach for one and pick the wrong one.</p>
