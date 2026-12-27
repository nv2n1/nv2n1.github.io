---
title: "PerlIO::mmap(3)"
name: "perlio-mmap"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perlio-mmap/"
description: "PerlIO::mmap – Memory mapped IO"
---

<p>PerlIO::mmap – Memory mapped IO</p> <h2>SYNOPSIS</h2>
<pre><code> open my $fh, '&lt;:mmap', $filename;</code></pre><h2>DESCRIPTION</h2>
<p>This layer does &quot;read&quot; and &quot;write&quot; operations by <b>mmap()</b>ing the file if possible, but falls back to the default behavior if not.</p> <h2>IMPLEMENTATION NOTE</h2>
<p>&quot;PerlIO::mmap&quot; only exists to use XSLoader to load C code that provides support for using memory mapped IO. One does not need to explicitly &quot;use PerlIO::mmap;&quot;.</p>
