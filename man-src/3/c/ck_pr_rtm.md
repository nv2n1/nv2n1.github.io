---

title: "ck_pr_rtm(3)"
name: "ck_pr_rtm"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ck_pr_rtm/"
description: "ck_pr_rtm_begin, ck_pr_rtm_end, ck_pr_rtm_abort, ck_pr_rtm_test – restricted transactional memory"
---

<p><code>ck_pr_rtm_begin</code>, <code>ck_pr_rtm_end</code>, <code>ck_pr_rtm_abort</code>, <code>ck_pr_rtm_test</code> – restricted transactional memory</p> <h2>LIBRARY</h2>
<p>Concurrency Kit (libck, -lck)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ck_pr.h&gt;
unsigned int
ck_pr_rtm_begin(void);
void
ck_pr_rtm_end(void);
void
ck_pr_rtm_abort(const unsigned int status);
bool
ck_pr_rtm_test(void);</code></pre><h2>DESCRIPTION</h2>
<p>These family of functions implement support for restricted transactional memory, if available on the underlying platform. Currently, support is only provided for Intel Haswell and newer x86 microarchitectures that have the TSX-NI feature.</p>
<p>The <code>ck_pr_rtm_begin</code>() function returns CK_PR_RTM_STARTED if a transaction was successfully started. In case of an abort, either internal (through a ck_pr_rtm_abort) or external, program flow will return to the point which the function was called except the return value will consist of a bitmap with one or more of the following bits set:</p>
<dl> 
<dt>CK_PR_RTM_EXPLICIT</dt> 
<dd>Set if the transactionally was explicitly aborted through <code>ck_pr_rtm_abort</code>().</dd> 
<dt>CK_PR_RTM_RETRY</dt> 
<dd>Set if the transaction failed but can still succeed if retried.</dd> 
<dt>CK_PR_RTM_CONFLICT</dt> 
<dd>The transaction failed due to a conflict in one of the memory addresses that are part of the working set of the transaction.</dd> 
<dt>CK_PR_RTM_CAPACITY</dt> 
<dd>Set if the architecture-defined transaction size limit was exceeded.</dd> 
<dt>CK_PR_RTM_DEBUG</dt> 
<dd>Set if a hardware breakpoint was triggered.</dd> 
<dt>CK_PR_RTM_NESTED</dt> 
<dd>Set if a nested transaction failed.</dd>
</dl>
<p>The user is also able to specify a one byte abort status by calling <code>ck_pr_rtm_abort</code>(). This status byte can be extracted by calling the <code>CK_PR_RTM_CODE</code>() function with the return value of <code>ck_pr_rtm_begin</code>() as an argument. The return value of <code>CK_PR_RTM_CODE</code>() will be the value of this status byte. For additional information, please see the Intel instruction set manuals.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ck_pr_fence_load/">ck_pr_fence_load</a>(3), <a href="/docs/linux/man/3-ck_pr_fence_load_depends/">ck_pr_fence_load_depends</a>(3), <a href="/docs/linux/man/3-ck_pr_fence_store/">ck_pr_fence_store</a>(3), <a href="/docs/linux/man/3-ck_pr_fence_memory/">ck_pr_fence_memory</a>(3), <a href="/docs/linux/man/3-ck_pr_load/">ck_pr_load</a>(3), <a href="/docs/linux/man/3-ck_pr_store/">ck_pr_store</a>(3), <a href="/docs/linux/man/3-ck_pr_fas/">ck_pr_fas</a>(3), <a href="/docs/linux/man/3-ck_pr_faa/">ck_pr_faa</a>(3), <a href="/docs/linux/man/3-ck_pr_inc/">ck_pr_inc</a>(3), <a href="/docs/linux/man/3-ck_pr_dec/">ck_pr_dec</a>(3), <a href="/docs/linux/man/3-ck_pr_neg/">ck_pr_neg</a>(3), <a href="/docs/linux/man/3-ck_pr_not/">ck_pr_not</a>(3), <a href="/docs/linux/man/3-ck_pr_sub/">ck_pr_sub</a>(3), <a href="/docs/linux/man/3-ck_pr_and/">ck_pr_and</a>(3), <a href="/docs/linux/man/3-ck_pr_or/">ck_pr_or</a>(3), <a href="/docs/linux/man/3-ck_pr_xor/">ck_pr_xor</a>(3), <a href="/docs/linux/man/3-ck_pr_add/">ck_pr_add</a>(3), <a href="/docs/linux/man/3-ck_pr_btc/">ck_pr_btc</a>(3), <a href="/docs/linux/man/3-ck_pr_bts/">ck_pr_bts</a>(3), <a href="/docs/linux/man/3-ck_pr_btr/">ck_pr_btr</a>(3)</p>
<p>Additional information available at http://concurrencykit.org/</p>
