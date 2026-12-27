---
title: "elf_version(3)"
name: "elf_version"
section: "3"
letter: "e"
url: "/docs/linux/man/3-elf_version/"
description: "elf_version – set the ELF version for libelf."
---

<p>elf_version – set the ELF version for libelf.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libelf.h&gt;
unsigned int elf_version(unsigned int version);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>elf_version</b> function sets libelf's ELF version to the specified value. This function must be called before any other libelf functions are used.</p>
 <h2>PARAMETERS</h2>
<dl> 
<dt><i>version</i></dt> 
<dd>An <i>unsigned int</i> value specifying the desired ELF version for the library. This is should be set to <b>EV_CURRENT</b> to indicate the current ELF version. At this time the only supported ELF version is <b>EV_CURRENT</b>.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>The <b>elf_version</b> function returns <b>EV_CURRENT</b> if <i>version</i> is supported and sets the library's ELF version to this value. If the given <i>version</i> is <b>EV_NONE</b>, then this function returns <b>EV_CURRENT</b> and does not set the library's ELF version. If the specified version is not supported, this function returns <b>EV_NONE</b>.</p>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;elfutils-devel@sourceware.org&gt; or https://sourceware.org/bugzilla/.</p>
