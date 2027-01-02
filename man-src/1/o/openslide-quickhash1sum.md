---
title: "openslide-quickhash1sum(1)"
name: "openslide-quickhash1sum"
section: "1"
letter: "o"
url: "/docs/linux/man/1-openslide-quickhash1sum/"
description: "openslide-quickhash1sum – Print OpenSlide quickhash-1 checksums"
---

<p>openslide-quickhash1sum – Print OpenSlide quickhash-1 checksums</p>
 <h2>SYNOPSIS</h2>
<pre><code>openslide-quickhash1sum [--help] [--version] slide...</code></pre><h2>DESCRIPTION</h2>
<p>Print OpenSlide <i>quickhash-1</i> checksums for one or more virtual slide files, in a format similar to <b><a href="/docs/linux/man/1-sha256sum/">sha256sum</a></b>(1).</p>
<p><i>quickhash-1</i> is a non-cryptographic, 256-bit hash of a subset of a slide's data. It uniquely identifies a particular virtual slide, but cannot be used to detect corruption or modification of the slide file.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Display usage summary.  </dd> 
<dt><b>--version</b></dt> 
<dd>Display version and copyright information.  </dd>
</dl> <h2>EXIT STATUS</h2>
<p><b>openslide-quickhash1sum</b> returns 0 on success, 1 if a <i>quickhash-1</i> could not be calculated, or 2 if the arguments are invalid.</p>
 <h2>BUGS</h2>
<p><i>quickhash-1</i> is not defined for all slide files supported by OpenSlide. If a slide does not have a <i>quickhash-1</i>, &quot;No quickhash-1 available&quot; will be printed.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2012 Carnegie Mellon University and others</p>
<p>OpenSlide is free software: you can redistribute it and/or modify it under the terms of the</p>
<p>OpenSlide comes with NO WARRANTY, to the extent permitted by law. See the GNU Lesser General Public License for more details.</p>
 <h2>SEE ALSO</h2>
<p><b>openslide-show-properties</b>(1), <b>openslide-write-png</b>(1), <b><a href="/docs/linux/man/1-sha256sum/">sha256sum</a></b>(1)</p>
