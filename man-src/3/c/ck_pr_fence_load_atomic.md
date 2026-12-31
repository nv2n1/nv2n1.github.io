---

title: "ck_pr_fence_load_atomic(3)"
name: "ck_pr_fence_load_atomic"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ck_pr_fence_load_atomic/"
description: "ck_pr_fence_load_atomic – enforce ordering of load operations to atomic read-modify-write operations"
---

<p><code>ck_pr_fence_load_atomic</code> – enforce ordering of load operations to atomic read-modify-write operations</p> <h2>LIBRARY</h2>
<p>Concurrency Kit (libck, -lck)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ck_pr.h&gt;
void
ck_pr_fence_load_atomic(void);
void
ck_pr_fence_strict_load_atomic(void);</code></pre><h2>DESCRIPTION</h2>
<p>This function enforces the ordering of any memory load and <code>ck_pr_load</code>(<var>3</var>) operations with respect to store operations relative to the invocation of the function. Any store operations that were committed on remote processors and received by the calling processor before the invocation of <code>ck_pr_fence_load_atomic</code>() is also be made visible only after a call to the ck_pr_fence_load family of functions. This function always serves as an implicit compiler barrier. On architectures with CK_MD_TSO or CK_MD_PSO specified (total store ordering and partial store ordering respectively), this operation only serves as a compiler barrier and no fence instructions will be emitted. To force the unconditional emission of a load fence, use <code>ck_pr_fence_strict_load_atomic</code>(). Architectures implementing CK_MD_RMO always emit a fence.</p> <h2>EXAMPLE</h2> <pre>#include &lt;ck_pr.h&gt;

static unsigned int a;
static unsigned int b;

void
function(void)
{
	unsigned int snapshot_a, snapshot_b;

	snapshot_a = ck_pr_load_uint(&amp;a);

	/*
	 * Guarantee that the load from &quot;a&quot; completes
	 * before the update to &quot;b&quot;.
	 */
	ck_pr_fence_load_atomic();
	ck_pr_fas_uint(&amp;b, 1);

	return;
}</pre> <h2>RETURN VALUES</h2>
<p>This function has no return value.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ck_pr_stall/">ck_pr_stall</a>(3), <a href="/docs/linux/man/3-ck_pr_fence_atomic/">ck_pr_fence_atomic</a>(3), <a href="/docs/linux/man/3-ck_pr_fence_atomic_store/">ck_pr_fence_atomic_store</a>(3), <a href="/docs/linux/man/3-ck_pr_fence_atomic_load/">ck_pr_fence_atomic_load</a>(3), <a href="/docs/linux/man/3-ck_pr_fence_load_depends/">ck_pr_fence_load_depends</a>(3), <a href="/docs/linux/man/3-ck_pr_fence_load_store/">ck_pr_fence_load_store</a>(3), <a href="/docs/linux/man/3-ck_pr_fence_store/">ck_pr_fence_store</a>(3), <a href="/docs/linux/man/3-ck_pr_fence_memory/">ck_pr_fence_memory</a>(3), <a href="/docs/linux/man/3-ck_pr_barrier/">ck_pr_barrier</a>(3), <a href="/docs/linux/man/3-ck_pr_fas/">ck_pr_fas</a>(3), <a href="/docs/linux/man/3-ck_pr_load/">ck_pr_load</a>(3), <a href="/docs/linux/man/3-ck_pr_store/">ck_pr_store</a>(3), <a href="/docs/linux/man/3-ck_pr_faa/">ck_pr_faa</a>(3), <a href="/docs/linux/man/3-ck_pr_inc/">ck_pr_inc</a>(3), <a href="/docs/linux/man/3-ck_pr_dec/">ck_pr_dec</a>(3), <a href="/docs/linux/man/3-ck_pr_neg/">ck_pr_neg</a>(3), <a href="/docs/linux/man/3-ck_pr_not/">ck_pr_not</a>(3), <a href="/docs/linux/man/3-ck_pr_add/">ck_pr_add</a>(3), <a href="/docs/linux/man/3-ck_pr_sub/">ck_pr_sub</a>(3), <a href="/docs/linux/man/3-ck_pr_and/">ck_pr_and</a>(3), <a href="/docs/linux/man/3-ck_pr_or/">ck_pr_or</a>(3), <a href="/docs/linux/man/3-ck_pr_xor/">ck_pr_xor</a>(3), <a href="/docs/linux/man/3-ck_pr_cas/">ck_pr_cas</a>(3), <a href="/docs/linux/man/3-ck_pr_btc/">ck_pr_btc</a>(3), <a href="/docs/linux/man/3-ck_pr_bts/">ck_pr_bts</a>(3), <a href="/docs/linux/man/3-ck_pr_btr/">ck_pr_btr</a>(3)</p>
<p>Additional information available at http://concurrencykit.org/</p>
