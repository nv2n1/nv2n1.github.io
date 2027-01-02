---
title: "kcapi_kpp_ssgen_aio(3)"
name: "kcapi_kpp_ssgen_aio"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kcapi_kpp_ssgen_aio/"
description: "kcapi_kpp_ssgen_aio – generate a shared secret (asynchronous one shot)"
---

<p>kcapi_kpp_ssgen_aio – generate a shared secret (asynchronous one shot)</p> <h2>SYNOPSIS</h2>
<pre><code>ssize_t kcapi_kpp_ssgen_aio(struct kcapi_handle * handle, struct iovec * iniov, struct iovec * outiov, size_t iovlen, int access);</code></pre><h2>ARGUMENTS</h2>
<p><i>handle</i></p>
<p>[in] cipher handle</p>
<p><i>iniov</i></p>
<p>[in] head of scatter-gather list of the source buffers with the public keys of the peer</p>
<p><i>outiov</i></p>
<p>[out] head of scatter-gather list of the destination buffers filled with the generated shared secret</p>
<p><i>iovlen</i></p>
<p>[in] number of scatter-gather list entries</p>
<p><i>access</i></p>
<p>[in] kernel access type (KCAPI_ACCESS_HEURISTIC - use internal heuristic for fastest kernel access; KCAPI_ACCESS_VMSPLICE - use vmsplice access; KCAPI_ACCESS_SENDMSG - sendmsg access)</p> <h2>DESCRIPTION</h2>
<p>The individual scatter-gather list entries are processed with separate invocations of the the given cipher.</p>
<p>The memory should be aligned at the page boundary using posix_memalign(sysconf(_SC_PAGESIZE)), If it is not aligned at the page boundary, the vmsplice call may not send all data to the kernel.</p>
<p><i>return</i> number of bytes verify upon success; a negative errno-style error code if an error occurred</p> <h2>AUTHOR</h2>
<p><b>Stephan Mueller</b> &lt;smueller@chronox.de&gt;</p>
<p>Author.</p>
