---
title: "rr-collect-symbols(1)"
name: "rr-collect-symbols"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rr-collect-symbols/"
description: "rr-collect-symbols – add symbols to rr traces"
---

<p>rr-collect-symbols – add symbols to rr traces</p> <h2>SYNOPSIS</h2>
<pre><code>rr-collect-symbols &lt;trace-dir&gt; [&lt;url&gt; | &lt;path&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>rr-collect-symbols</b> merges symbols into an <b>rr</b>(1) trace.</p>
<p>The trace in <i>trace-dir</i> must be package, with <b>rr pack</b>, so all relevant files appear in the trace directory.</p>
<p>Symbols can be extracted from a ZIP file downloaded from <i>url</i>, or from a .build-id directory under <i>path</i> with the usual structure. <i>path</i> defaults to /usr/lib/debug, thus using any available system debuginfo files.</p>
<p>The extracted debuginfo files are stored in the trace under a debug subdirectory, in a .build-id directory with the usual structure.</p>
<p>If a debuginfo file contains a .gnu_debugaltlink section then the referenced file will also be copied, if it's available, with the same file name as the .debug file, but with a .sup suffix.</p> <h2>AUTHORS</h2>
<p><b>rr</b> was written by Robert O'Callahan, Chris Jones, Nathan Froyd and others.</p>
<p>This manual page was adapted from the help output by Stephen Kitt &lt;skitt@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others). It was last modified for <b>rr</b> version 5.3.0.</p>
