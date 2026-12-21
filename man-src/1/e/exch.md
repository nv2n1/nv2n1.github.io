---
title: "exch(1)"
name: "exch"
section: "1"
letter: "e"
url: "/docs/linux/man/1-exch/"
description: "exch – atomically exchanges paths between two files"
---

<p>exch – atomically exchanges paths between two files</p> <h2>SYNOPSIS</h2>
<pre><code>exch oldpath newpath</code></pre><h2>DESCRIPTION</h2>
<p><b>exch</b> atomically exchanges oldpath and newpath. <b>exch</b> is a simple command wrapping <b>RENAME_EXCHANGE</b> of <b>renameat2</b> system call.</p> <h2>OPTIONS</h2>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help text and exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Display version and exit.</p> <h2>EXIT STATUS</h2>
<p><b>exch</b> has the following exit status values:</p>
<p><b>0</b></p>
<p>success</p>
<p><b>1</b></p>
<p>unspecified failure</p> <h2>AUTHORS</h2>
<p><i>Masatake YAMATO</i> &lt;yamato@redhat.com&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-renameat2/">renameat2</a></b>(2)</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>exch</b> command is part of the util-linux package which can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
