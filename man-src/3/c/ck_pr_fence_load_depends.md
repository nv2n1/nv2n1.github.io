---

title: "ck_pr_fence_load_depends(3)"
name: "ck_pr_fence_load_depends"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ck_pr_fence_load_depends/"
description: "ck_pr_fence_load_depends – data dependency barrier"
---

<p><code>ck_pr_fence_load_depends</code> – data dependency barrier</p> <h2>LIBRARY</h2>
<p>Concurrency Kit (libck, -lck)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ck_pr.h&gt;
void
ck_pr_fence_load_depends(void);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ck_pr_fence_load_depends</code>(<var>3</var>) emits necessary fences for pure data-dependent loads. It currently only serves as a compiler barrier for Concurrency Kit's supported platforms. Unless you're on architecture which re-orders data-dependent loads (such as the defunct Alpha), this function is unnecessary.</p> <h2>RETURN VALUES</h2>
<p>This function has no return value.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ck_pr_stall/">ck_pr_stall</a>(3), <a href="/docs/linux/man/3-ck_pr_fence_atomic/">ck_pr_fence_atomic</a>(3), <a href="/docs/linux/man/3-ck_pr_fence_atomic_store/">ck_pr_fence_atomic_store</a>(3), <a href="/docs/linux/man/3-ck_pr_fence_atomic_load/">ck_pr_fence_atomic_load</a>(3), <a href="/docs/linux/man/3-ck_pr_fence_load/">ck_pr_fence_load</a>(3), <a href="/docs/linux/man/3-ck_pr_fence_load_atomic/">ck_pr_fence_load_atomic</a>(3), <a href="/docs/linux/man/3-ck_pr_fence_load_store/">ck_pr_fence_load_store</a>(3), <a href="/docs/linux/man/3-ck_pr_fence_store/">ck_pr_fence_store</a>(3), <a href="/docs/linux/man/3-ck_pr_fence_memory/">ck_pr_fence_memory</a>(3), <a href="/docs/linux/man/3-ck_pr_barrier/">ck_pr_barrier</a>(3), <a href="/docs/linux/man/3-ck_pr_fas/">ck_pr_fas</a>(3), <a href="/docs/linux/man/3-ck_pr_load/">ck_pr_load</a>(3), <a href="/docs/linux/man/3-ck_pr_store/">ck_pr_store</a>(3), <a href="/docs/linux/man/3-ck_pr_faa/">ck_pr_faa</a>(3), <a href="/docs/linux/man/3-ck_pr_inc/">ck_pr_inc</a>(3), <a href="/docs/linux/man/3-ck_pr_dec/">ck_pr_dec</a>(3), <a href="/docs/linux/man/3-ck_pr_neg/">ck_pr_neg</a>(3), <a href="/docs/linux/man/3-ck_pr_not/">ck_pr_not</a>(3), <a href="/docs/linux/man/3-ck_pr_add/">ck_pr_add</a>(3), <a href="/docs/linux/man/3-ck_pr_sub/">ck_pr_sub</a>(3), <a href="/docs/linux/man/3-ck_pr_and/">ck_pr_and</a>(3), <a href="/docs/linux/man/3-ck_pr_or/">ck_pr_or</a>(3), <a href="/docs/linux/man/3-ck_pr_xor/">ck_pr_xor</a>(3), <a href="/docs/linux/man/3-ck_pr_cas/">ck_pr_cas</a>(3), <a href="/docs/linux/man/3-ck_pr_btc/">ck_pr_btc</a>(3), <a href="/docs/linux/man/3-ck_pr_bts/">ck_pr_bts</a>(3), <a href="/docs/linux/man/3-ck_pr_btr/">ck_pr_btr</a>(3)</p>
<p>Additional information available at http://concurrencykit.org/</p>
