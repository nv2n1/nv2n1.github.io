---

title: "ck_pr_fence_store(3)"
name: "ck_pr_fence_store"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ck_pr_fence_store/"
description: "ck_pr_fence_store – enforce partial ordering of store operations"
---

<p><code>ck_pr_fence_store</code> – enforce partial ordering of store operations</p> <h2>LIBRARY</h2>
<p>Concurrency Kit (libck, -lck)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ck_pr.h&gt;
void
ck_pr_fence_store(void);
void
ck_pr_fence_strict_store(void);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ck_pr_fence_store</code>() function enforces the ordering of any memory store, <code>ck_pr_store</code>() and atomic read-modify-write operations relative to the invocation of the function. This function always serve as an implicit compiler barrier. On architectures implementing CK_MD_TSO, this operation only serves as a compiler barrier and no fences are emitted. On architectures implementing CK_MD_PSO and CK_MD_RMO, a store fence is emitted. To force the unconditional emission of a store fence, use <code>ck_pr_fence_strict_store</code>().</p> <h2>EXAMPLE</h2> <pre>#include &lt;ck_pr.h&gt;

static int a = 0;
static int b = 0;
static int c = 0;

void
function(void)
{

	ck_pr_store_int(&amp;a, 1);

	/*
	 * Guarantee that the store to a is completed
	 * with respect to the stores of b and c.
	 */
	ck_pr_fence_store();
	ck_pr_store_int(&amp;b, 2);
	ck_pr_store_int(&amp;c, 2);

	return;
}</pre> <h2>RETURN VALUES</h2>
<p>This function has no return value.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ck_pr_stall/">ck_pr_stall</a>(3), <a href="/docs/linux/man/3-ck_pr_fence_atomic/">ck_pr_fence_atomic</a>(3), <a href="/docs/linux/man/3-ck_pr_fence_atomic_store/">ck_pr_fence_atomic_store</a>(3), <a href="/docs/linux/man/3-ck_pr_fence_atomic_load/">ck_pr_fence_atomic_load</a>(3), <a href="/docs/linux/man/3-ck_pr_fence_load/">ck_pr_fence_load</a>(3), <a href="/docs/linux/man/3-ck_pr_fence_load_atomic/">ck_pr_fence_load_atomic</a>(3), <a href="/docs/linux/man/3-ck_pr_fence_load_store/">ck_pr_fence_load_store</a>(3), <a href="/docs/linux/man/3-ck_pr_fence_load_depends/">ck_pr_fence_load_depends</a>(3), <a href="/docs/linux/man/3-ck_pr_fence_memory/">ck_pr_fence_memory</a>(3), <a href="/docs/linux/man/3-ck_pr_barrier/">ck_pr_barrier</a>(3), <a href="/docs/linux/man/3-ck_pr_fas/">ck_pr_fas</a>(3), <a href="/docs/linux/man/3-ck_pr_load/">ck_pr_load</a>(3), <a href="/docs/linux/man/3-ck_pr_store/">ck_pr_store</a>(3), <a href="/docs/linux/man/3-ck_pr_faa/">ck_pr_faa</a>(3), <a href="/docs/linux/man/3-ck_pr_inc/">ck_pr_inc</a>(3), <a href="/docs/linux/man/3-ck_pr_dec/">ck_pr_dec</a>(3), <a href="/docs/linux/man/3-ck_pr_neg/">ck_pr_neg</a>(3), <a href="/docs/linux/man/3-ck_pr_not/">ck_pr_not</a>(3), <a href="/docs/linux/man/3-ck_pr_add/">ck_pr_add</a>(3), <a href="/docs/linux/man/3-ck_pr_sub/">ck_pr_sub</a>(3), <a href="/docs/linux/man/3-ck_pr_and/">ck_pr_and</a>(3), <a href="/docs/linux/man/3-ck_pr_or/">ck_pr_or</a>(3), <a href="/docs/linux/man/3-ck_pr_xor/">ck_pr_xor</a>(3), <a href="/docs/linux/man/3-ck_pr_cas/">ck_pr_cas</a>(3), <a href="/docs/linux/man/3-ck_pr_btc/">ck_pr_btc</a>(3), <a href="/docs/linux/man/3-ck_pr_bts/">ck_pr_bts</a>(3), <a href="/docs/linux/man/3-ck_pr_btr/">ck_pr_btr</a>(3)</p>
<p>Additional information available at http://concurrencykit.org/</p>
