---
title: "kcapi_handle_reinit(3)"
name: "kcapi_handle_reinit"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kcapi_handle_reinit/"
description: "kcapi_handle_reinit – re-initialize a new kernel interface"
---

<p>kcapi_handle_reinit – re-initialize a new kernel interface</p> <h2>SYNOPSIS</h2>
<pre><code>int kcapi_handle_reinit(struct kcapi_handle ** newhandle, struct kcapi_handle * existing, uint32_t flags);</code></pre><h2>ARGUMENTS</h2>
<p><i>newhandle</i></p>
<p>[out] cipher handle filled during the call</p>
<p><i>existing</i></p>
<p>[in] existing cipher handle from which a new handle shall be re-initialized</p>
<p><i>flags</i></p>
<p>[in] flags specifying the type of cipher handle</p> <h2>DESCRIPTION</h2>
<p>The kernel crypto API interface operates with two types of file descriptors, the TFM file descriptor and the OP file descriptor.</p>
<p>The TFM file descriptor receives the cipher-operation static information: the key, and the AEAD tag size.</p>
<p>The OP file descriptor receives the volatile data, such as the plaintext / ciphertext, the IV, or the AEAD AD size.</p>
<p>The kernel crypto API AF_ALG interface supports the concept that one TFM file descriptor can operate with multiple OP file descriptors. The different OP file descriptors can perform completely separate cipher operations using the same key which can execute in parallel. The parallel execution can be performed in the same or different process threads.</p>
<p><b>kcapi_handle_reinit</b> function allows the allocation of a new cipher handle with a new OP file descriptor but using the same TFM file descriptor. To obtain a reference to the TFM file descriptor, an <i>existing</i> cipher handle is used as source. <b>kcapi_handle_reinit</b> can be invoked multiple times. Each resulting cipher handle must be deallocated with <b>kcapi_cipher_destroy</b>. The deallocation ensures that the TFM resource is only released if the last handle using this TFM resource is released.</p>
<p><i>return</i> 0 upon success; -EINVAL - accept syscall failed -ENOMEM - cipher handle cannot be allocated</p> <h2>AUTHOR</h2>
<p><b>Stephan Mueller</b> &lt;smueller@chronox.de&gt;</p>
<p>Author.</p>
