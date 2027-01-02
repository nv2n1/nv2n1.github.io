---
title: "musl-gcc(1)"
name: "musl-gcc"
section: "1"
letter: "m"
url: "/docs/linux/man/1-musl-gcc/"
description: "musl-gcc – musl wrapper for gcc"
---

<p><b>musl-gcc</b> - musl wrapper for gcc</p> <h2>SYNOPSIS</h2>
<pre><code>musl-gcc [OPTION...] FILENAME...</code></pre><h2>DESCRIPTION</h2>
<p><b>musl-gcc</b> acts as a wrapper around <a href="/docs/linux/man/1-gcc/">gcc</a>(1) which sets the correct system include paths for linking with musl libc library.</p>
<p>Since <b>musl-gcc</b> is a simple wrapper around <a href="/docs/linux/man/1-gcc/">gcc</a>(1) it uses the same command line arguments.</p> <h2>FILES</h2>
<p><i>/usr/lib/$ARCH-linux-musl/musl-gcc.specs</i> musl-gcc spec file that defines new/overwritten include paths.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-gcc/">gcc</a>(1)</p> <h2>AUTHORS</h2>
<p>Kevin Bortis &lt;pkgs@bortis.ch&gt;.</p>
<p><b>musl-gcc</b> was written by <br/> Rich Felker &lt;dalias@aerifal.cx&gt;</p>
