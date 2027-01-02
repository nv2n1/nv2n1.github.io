---
title: "ostree-pull-local(1)"
name: "ostree-pull-local"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ostree-pull-local/"
description: "ostree-pull-local – Copy data from a source repository"
---

<p>ostree-pull-local – Copy data from a source repository</p> <h2>SYNOPSIS</h2>
<pre><code>ostree pull-local [OPTIONS...] {SOURCE_REPO} [REFS...]</code></pre><h2>DESCRIPTION</h2>
<p>Copies data from a given repository; optimized for copies only between repositories on the same system.</p> <h2>OPTIONS</h2>
<p><b>--remote</b>=&quot;REMOTE&quot;</p>
<p>Add REMOTE to refspec.</p>
<p><b>--disable-fsync</b></p>
<p>Do no invoke fsync().</p>
<p><b>--untrusted</b></p>
<p>Do not trust source, verify checksums and don't hardlink into source.</p>
<p><b>--disable-verify-bindings</b></p>
<p>Disable verification of commit metadata bindings.</p> <h2>EXAMPLE</h2>
<p><b>$ ostree pull-local /ostree/repo</b></p>
 <pre>        Enumerating objects...
        pull: 25709/25709 scanned, 0 objects copied
        Writing 5 refs</pre>
