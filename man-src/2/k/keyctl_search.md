---
title: "KEYCTL_SEARCH(2)"
name: "keyctl_search"
section: "2"
letter: "k"
url: "/docs/linux/man/2-keyctl_search/"
description: "keyctl_search – search a keyring for a key"
---

<p>KEYCTL_SEARCH – search a keyring for a key</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/keyctl.h&gt;  /* Definition of KEY* constants */
#include &lt;sys/syscall.h&gt;   /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
long syscall(SYS_keyctl, KEYCTL_SEARCH, key_serial_t src,
             char *type, char *desc,
             unsigned long dst);</code></pre><h2>DESCRIPTION</h2>
<p>Search for a key in a keyring tree, returning its ID and optionally linking it to a specified keyring.</p>
<p>The tree to be searched is specified by passing the ID of the head keyring in <i>src</i>. The search is performed breadth-first and recursively.</p>
<p>The <i>type</i> and <i>desc</i> arguments specify the key to be searched for: <i>type</i> contains the key type (a null-terminated character string up to 32 bytes in size, including the terminating null byte), and <i>desc</i> contains the description of the key (a null-terminated character string up to 4096 bytes in size, including the terminating null byte).</p>
<p>The source keyring must grant <i>search</i> permission to the caller. When performing the recursive search, only keyrings that grant the caller <i>search</i> permission will be searched. Only keys with for which the caller has <i>search</i> permission can be found.</p>
<p>If the key is found, its ID is returned as the function result.</p>
<p>If the key is found and <i>dst</i> is nonzero, then, subject to the same constraints and rules as <b><a href="/docs/linux/man/2-keyctl_link/">KEYCTL_LINK</a></b>(2const), the key is linked into the keyring whose ID is specified in <i>dst</i>. If the destination keyring specified in <i>dst</i> already contains a link to a key that has the same type and description, then that link will be displaced by a link to the key found by this operation.</p>
<p>Instead of valid existing keyring IDs, the source (<i>src</i>) and destination (<i>dst</i>) keyrings can be one of the special keyring IDs listed under <b><a href="/docs/linux/man/2-keyctl_get_keyring_id/">KEYCTL_GET_KEYRING_ID</a></b>(2const).</p> <h2>RETURN VALUE</h2>
<p>On success, the ID of the key that was found.</p>
<p>On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>The size of the description in <i>desc</i> (including the terminating null byte) exceeded 4096 bytes.</dd>
</dl> <h2>VERSIONS</h2>
<p>A wrapper is provided in the <i>libkeyutils</i> library: <b><a href="/docs/linux/man/3-keyctl_search/">keyctl_search</a></b>(3).</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.6.10.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-keyctl/">keyctl</a></b>(2), <b><a href="/docs/linux/man/3-keyctl_search/">keyctl_search</a></b>(3)</p>
