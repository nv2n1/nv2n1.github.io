---
title: "cifsdd(8)"
name: "cifsdd"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cifsdd/"
description: "cifsdd – convert and copy a file over SMB"
---

<p>cifsdd – convert and copy a file over SMB</p> <h2>SYNOPSIS</h2>
<p>cifsdd [OPERAND]...</p><p>cifsdd OPTION</p><h2>DESCRIPTION</h2>
<p>This tool is part of the <b><a href="/docs/linux/man/7-samba/">samba</a></b>(7) suite.</p>
<p>Copy a file, converting and formatting according to the operands.</p>
<p>bs=BYTES</p>
<p>read and write up to BYTES bytes at a time (default: 4096)</p>
<p>ibs=BYTES</p>
<p>read up to BYTES bytes at a time (default: 4096)</p>
<p>obs=BYTES</p>
<p>write BYTES bytes at a time (default: 4096)</p>
<p>if=FILE</p>
<p>read from FILE instead of stdin</p>
<p>of=FILE</p>
<p>write to FILE instead of stdout</p>
<p>count=N</p>
<p>copy only N input blocks</p>
<p>seek=N</p>
<p>skip N obs-sized blocks at start of output</p>
<p>skip=N</p>
<p>skip N ibs-sized blocks at start of input</p>
<p>direct</p>
<p>use direct I/O for data</p>
<p>sync</p>
<p>use synchronous writes</p>
<p>oplock</p>
<p>take oplocks on the input and output files</p> <h2>AUTHOR</h2>
<p>The original Samba software and related utilities were created by Andrew Tridgell. Samba is now developed by the Samba Team as an Open Source project similar to the way the Linux kernel is developed.</p>
<p>The cifsdd manpage was written by Andreas Schneider.</p>
