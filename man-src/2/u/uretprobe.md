---
title: "uretprobe(2)"
name: "uretprobe"
section: "2"
letter: "u"
url: "/docs/linux/man/2-uretprobe/"
description: "uretprobe – execute pending return uprobes"
---

<p>uretprobe – execute pending return uprobes</p> <h2>SYNOPSIS</h2>
<pre><code>int uretprobe(void);</code></pre><h2>DESCRIPTION</h2>
<p><b>uretprobe</b>() is an alternative to breakpoint instructions for triggering return uprobe consumers.</p>
<p>Calls to <b>uretprobe</b>() are only made from the user-space trampoline provided by the kernel. Calls from any other place result in a <b>SIGILL</b>.</p> <h2>RETURN VALUE</h2>
<p>The return value is architecture-specific.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>SIGILL</b></dt> 
<dd><b>uretprobe</b>() was called by a user-space program.</dd>
</dl> <h2>VERSIONS</h2>
<p>The behavior varies across systems.</p> <h2>STANDARDS</h2>
<p>None.</p> <h2>HISTORY</h2>
<p>Linux 6.11.</p>
<p><b>uretprobe</b>() was initially introduced for the x86_64 architecture where it was shown to be faster than breakpoint traps. It might be extended to other architectures.</p> <h2>CAVEATS</h2>
<p><b>uretprobe</b>() exists only to allow the invocation of return uprobe consumers. It should <b>never</b> be called directly.</p>
