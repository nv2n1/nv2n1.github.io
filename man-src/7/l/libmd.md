---
title: "libmd(7)"
name: "libmd"
section: "7"
letter: "l"
url: "/docs/linux/man/7-libmd/"
description: "libmd – Message Digest functions from BSD systems"
---

<p><code>libmd</code> – Message Digest functions from BSD systems</p> <h2>DESCRIPTION</h2>
<p>The <code>libmd</code> library provides message digest functions found on BSD systems either on their libc or libmd libraries and lacking on others like GNU systems, thus making it easier to port projects with strong BSD origins, without needing to embed the same code over and over again on each project.</p>
<p>The library provides a compatibility interface for the Aladding Enterprises MD5 implementation, but the interface is not exposed by default to avoid polluting the namespace. The <code>LIBMD_MD5_ALADDIN</code> pre-processor variable needs to be defined to expose this interface.</p>
<p>The library provides a pkgconf(1) entry named libmd.</p> <h2>HEADERS</h2>
<p>The <code>libmd</code> library provides compatibility with various BSD headers and interfaces.</p>
<p>The following headers are provided for compatibility with NetBSD and OpenBSD.</p>

<dl> 
<dt><code>&lt;md2.h&gt;</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>&lt;md4.h&gt;</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>&lt;md5.h&gt;</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>&lt;rmd160.h&gt;</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>&lt;sha1.h&gt;</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>&lt;sha2.h&gt;</code></dt> <dd style="width: auto;"> </dd>
</dl>
<p>The following headers are provided for compatibility with NetBSD.</p>

<dl> 
<dt><code>&lt;sha3.h&gt;</code></dt> <dd style="width: auto;"> </dd>
</dl>
<p>The following headers are provided for compatibility with FreeBSD and DragonFly.</p>

<dl> 
<dt><code>&lt;ripemd.h&gt;</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>&lt;sha.h&gt;</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>&lt;sha256.h&gt;</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>&lt;sha512.h&gt;</code></dt> <dd style="width: auto;"> </dd>
</dl> <h2>SEE ALSO</h2>
<p>md2(3), md4(3), md5(3), rmd160(3), sha1(3), sha2(3), sha3(3).</p> <h2>HISTORY</h2>
<p>The <code>libmd</code> project started in the Debian GNU/kFreeBSD port as part of the <code>libbsd</code> library, as a way to ease porting code from FreeBSD to the GNU-based system. It was subsequently split into a project created on Hadrons.Org (mirrored on FreeDesktop.Org) for other distributions and projects to use, and further extended to match the other BSD interfaces.</p>
<p>It is now distributed as part of most non-BSD distributions</p>
