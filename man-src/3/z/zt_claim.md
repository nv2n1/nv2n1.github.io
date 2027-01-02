---
title: "zt_claim(3)"
name: "zt_claim"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zt_claim/"
description: "zt_claim – structure capturing unevaluated assertion"
---

<p><code>zt_claim</code> – structure capturing unevaluated assertion</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zt.h&gt;
typedef struct zt_claim { ... } zt_claim;</code></pre><table> <tr> <td><b>Type</b></td> <td><b>Member</b></td> <td><b>Description</b></td> </tr> <tr> <td><var>struct zt_verifier *(*)(void)</var></td> <td>make_verifier</td> <td>Verifier factory</td> </tr> <tr> <td><var>zt_value[3]</var></td> <td>args</td> <td>verifier arguments</td> </tr> <tr> <td><var>zt_location</var></td> <td>location</td> <td>origin of the claim</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>zt_claim</code> binds a verifier factory function with concrete arguments. This allows the entire claim to be passed around and evaluated on demand. In case of failure the location where the claim was made can be referenced for construction of error messages.</p> <h2>IMPLEMENTATION NOTES</h2>
<p>The verification system is comprised of the following chain of cooperating elements. For example a trivial integer relationship assertion behaves as follows. <code>ZT_CMP_INT</code>(), or another similar macro, invokes <code>zt_cmp_int</code>(), providing source code location as <code>zt_location</code>, and packaging specific types into common variant type <code>zt_value</code>. The result is a <code>zt_claim</code> which is then passed to <code>zt_assert</code>() or <code>zt_check</code>() for evaluation.</p>
<p>The roles of all the essential types and functions is summarized below.</p>
<ul> <li><code>zt_value</code> captures values expressed in a test case</li> <li><code>zt_claim</code> transports up to three values and an opaque verifier</li> <li><code>zt_check</code>() and <code>zt_assert</code>() validate the claim by instantiating <code>zt_verifier.</code></li> <li><code>zt_verifier</code> (private) wraps a verification function, including the arity and expected kind of each argument.</li> <li><code>zt_arg_info</code> (private) pairs expected argument kind with a customized error message used on kind mismatch.</li> <li><code>zt_verify_claim</code>() (private) ensures verifier function arity and argument kind matches what is encoded in the claim and invokes the verifier function.</li> <li>The specific verifier function inspects the argument and performs the actual verification of the desired property that the test is measuring.</li> <li><code>zt_test</code> (private) keeps track of test outcome, provides a stream for writing error messages and assists in performing non-local exit.</li>
</ul> <h2>SEE ALSO</h2>
<p>zt_assert(3), zt_check(3)</p> <h2>HISTORY</h2>
<p><code>zt_claim</code> first appeared in libzt 0.1</p> <h2>BUGS</h2>
<p>Part of the API is private which prevents third party verification functions from being written. This is done on purpose to to allow for some more experimentation before stabilizing the interface.</p> <h2>AUTHORS</h2>
<p>Zygmunt Krynicki &lt;<a href="mailto:me@zygoon.pl">me@zygoon.pl</a>&gt;</p>
