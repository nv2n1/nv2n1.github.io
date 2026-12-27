---
title: "sd-dlopen(3)"
name: "sd-dlopen"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd-dlopen/"
description: "sd-dlopen – ELF dlopen metadata annotation macros"
---

<p>sd-dlopen – ELF dlopen metadata annotation macros</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-dlopen.h&gt;</code></pre><p>pkg-config --cflags libsystemd</p><h2>DESCRIPTION</h2>
<p>sd-dlopen.h provides macros for embedding .note.dlopen metadata in ELF binaries, implementing the <b>ELF dlopen metadata</b>[1] specification for declaring optional shared library dependencies that are loaded via <b><a href="/docs/linux/man/3-dlopen/">dlopen</a></b>(3) at runtime.</p>
<p>The header is self-contained and does not require runtime linkage against <b>libsystemd</b>(3). Projects only need the installed header to use the macros.</p>
<p>Package managers and build systems can read the embedded ELF notes to discover runtime dependencies that are not visible in ELF <b>DT_NEEDED</b> entries.</p>
<p>See <b>SD_ELF_NOTE_DLOPEN</b>(3) for details on the available macros and constants.</p> <h2>NOTES</h2>
<p>The macros described here are header-only and do not require runtime linkage against <b>libsystemd</b>(3). Only the installed header and include path (as provided by <b>pkg-config --cflags libsystemd</b>) are needed.</p> <h2>HISTORY</h2>
<p><b>SD_ELF_NOTE_DLOPEN()</b> and associated macros and constants were added in version 261.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>SD_ELF_NOTE_DLOPEN</b>(3), <b><a href="/docs/linux/man/3-dlopen/">dlopen</a></b>(3)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>ELF dlopen metadata</dd>
</dl>
<p>https://uapi-group.org/specifications/specs/elf_dlopen_metadata/</p>
