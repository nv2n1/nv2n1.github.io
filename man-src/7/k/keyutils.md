---
title: "keyutils(7)"
name: "keyutils"
section: "7"
letter: "k"
url: "/docs/linux/man/7-keyutils/"
description: "keyutils – in-kernel key management utilities"
---

<p>keyutils – in-kernel key management utilities</p> <h2>DESCRIPTION</h2>
<p>The <b>keyutils</b> package is a library and a set of utilities for accessing the kernel <b>keyrings</b> facility.</p>
<p>A header file is supplied to provide the definitions and declarations required to access the library:</p>

<p><b>#include &lt;keyutils.h&gt;</b></p>
<p>To link with the library, the following:</p>

<p><b>-lkeyutils</b></p>
<p>should be specified to the linker.</p>
<p>Three system calls are provided:</p>
<dl> 
<dt><b><a href="/docs/linux/man/2-add_key/">add_key</a></b>(2)</dt> 
<dd>Supply a new key to the kernel.</dd> 
<dt><b><a href="/docs/linux/man/2-request_key/">request_key</a></b>(2)</dt> 
<dd>Find an existing key for use, or, optionally, create one if one does not exist.</dd> 
<dt><b><a href="/docs/linux/man/2-keyctl/">keyctl</a></b>(2)</dt> 
<dd>Control a key in various ways. The library provides a variety of wrappers around this system call and those should be used rather than calling it directly.</dd>
</dl>
<p>See the <b><a href="/docs/linux/man/2-add_key/">add_key</a></b>(2), <b><a href="/docs/linux/man/2-request_key/">request_key</a></b>(2), and <b><a href="/docs/linux/man/2-keyctl/">keyctl</a></b>(2) manual pages for more information.</p>
<p>The <b>keyctl</b>() wrappers are listed on the <b><a href="/docs/linux/man/3-keyctl/">keyctl</a></b>(3) manual page.</p> <h2>UTILITIES</h2>
<p>A program is provided to interact with the kernel facility by a number of subcommands, e.g.:</p>

<p><b>keyctl add user foo bar @s</b></p>
<p>See the <b><a href="/docs/linux/man/1-keyctl/">keyctl</a></b>(1) manual page for information on that.</p>
<p>The kernel has the ability to upcall to userspace to fabricate new keys. This can be triggered by <b>request_key</b>(), but userspace is better off using <b>add_key</b>() instead if it possibly can.</p>
<p>The upcalling mechanism is usually routed via the <b><a href="/docs/linux/man/8-request-key/">request-key</a></b>(8) program. What this does with any particular key is configurable in:</p>

<p><i>/etc/request-key.conf</i>
<br/>
<i>/etc/request-key.d/</i></p>
<p>See the <b>request-key.conf</b>(5) and the <b><a href="/docs/linux/man/8-request-key/">request-key</a></b>(8) manual pages for more information.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-keyctl/">keyctl</a></b>(1), <b><a href="/docs/linux/man/3-keyctl/">keyctl</a></b>(3), <b><a href="/docs/linux/man/7-keyrings/">keyrings</a></b>(7), <b><a href="/docs/linux/man/7-persistent-keyring/">persistent-keyring</a></b>(7), <b><a href="/docs/linux/man/7-process-keyring/">process-keyring</a></b>(7), <b><a href="/docs/linux/man/7-session-keyring/">session-keyring</a></b>(7), <b><a href="/docs/linux/man/7-thread-keyring/">thread-keyring</a></b>(7), <b><a href="/docs/linux/man/7-user-keyring/">user-keyring</a></b>(7), <b><a href="/docs/linux/man/7-user-session-keyring/">user-session-keyring</a></b>(7), <b><a href="/docs/linux/man/8-pam_keyinit/">pam_keyinit</a></b>(8)</p>
