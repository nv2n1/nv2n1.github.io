---
title: "nng_inproc(7)"
name: "nng_inproc"
section: "7"
letter: "n"
url: "/docs/linux/man/7-nng_inproc/"
description: "nng_inproc – intra-process transport"
---

<p>nng_inproc – intra-process transport</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/transport/inproc/inproc.h&gt;
int nng_inproc_register(void);</code></pre><h2>DESCRIPTION</h2>

<p>The <i>inproc</i> transport provides communication support between sockets within the same process. This may be used as an alternative to slower transports when data must be moved within the same process.</p>
<p>This transport tries hard to avoid copying data, and thus is very light-weight.</p> <h3>Registration</h3>
<p>This transport is generally built-in to the core, so no extra steps to use it should be necessary.</p> <h3>URI Format</h3>
<p>This transport uses URIs using the scheme inproc://, followed by an arbitrary string of text, terminated by a NUL byte.</p>
<p>Multiple URIs can be used within the same application, and they will not interfere with one another.</p>
<p>Two applications may also use the same URI without interfering with each other, and they will be unable to communicate with each other using that URI.</p> <h3>Socket Address</h3>
<p>When using an nng_sockaddr structure, the actual structure is of type nng_sockaddr_inproc.</p> <h3>Transport Options</h3>
<p>The <i>inproc</i> transport has no special options.</p>

<p><br/>
<b>Note</b></p><p>While <i>inproc</i> accepts the option <br/> NNG_OPT_RECVMAXSZ for compatibility, the value of the option is ignored with no enforcement. As <i>inproc</i> peers are in the same address space, they are implicitly trusted, and thus it makes no sense to spend cycles protecting a program from itself.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-nng_inproc_register/">nng_inproc_register</a>(3), nng_sockaddr_inproc(5), nng(7)</p>
