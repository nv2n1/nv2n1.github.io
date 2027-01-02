---
title: "nng_sockaddr_inproc(5)"
name: "nng_sockaddr_inproc"
section: "5"
letter: "n"
url: "/docs/linux/man/5-nng_sockaddr_inproc/"
description: "nng_sockaddr_inproc – inproc socket address"
---

<p>nng_sockaddr_inproc – inproc socket address</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
enum sockaddr_family {
    NNG_AF_INPROC = 1,
};
typedef struct {
    uint16_t sa_family;
    uint16_t sa_name[128];
} nng_sockaddr_inproc;</code></pre><h2>DESCRIPTION</h2>
<p>An nng_sockaddr_inproc is the flavor of nng_sockaddr used to represent addresses associated with intra-process communication using the <i>inproc</i> transport.</p>
<p>The following structure members are present:</p>
<p>sa_family</p>
<p>This field will always have the value NNG_AF_INPROC.</p>
<p>sa_name</p>
<p>This field holds an arbitrary C string, which is the name of the address. The string must be NUL terminated, but no other restrictions exist.</p>

<p><br/>
<b>Tip</b></p><p>In order to ensure maximum compatibility, applications should avoid <br/> hard coding the size of the sa_name member explicitly, but use the sizeof operator to determine its actual size at compile time. Furthermore, the size is guaranteed to be at least 128.</p>
 <h2>SEE ALSO</h2>
<p>nng_sockaddr(5), nng_inproc(7) nng(7)</p>
