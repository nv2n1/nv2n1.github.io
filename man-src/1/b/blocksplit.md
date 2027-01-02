---
title: "blocksplit(1)"
name: "blocksplit"
section: "1"
letter: "b"
url: "/docs/linux/man/1-blocksplit/"
description: "blocksplit – XFMA file splitter script for clonalorigin"
---

<p>blocksplit – XFMA file splitter script for clonalorigin</p> <h2>SYNOPSIS</h2>
<pre><code>blocksplit &lt;xfmafile&gt;</code></pre><h2>DESCRIPTION</h2>
<p>blocksplit will read an XFMA file and output multiple XFMA files, each one storing one block of the initial file. The cut is done after each time a line with the character “=” is encountered.</p>
<p>It is part of the clonalorigin suite. It takes one mandatory argument:</p>
<dl> 
<dt>xfmafile</dt> 
<dd>This is the input file passed to the script.</dd>
</dl>
<p>If the input file is for instance example.xfma, and it has three blocks, then the script will output three files named example.xfma.1, example.xfma.2, and example.xfma.3, storing the first, second and third block respectively.</p> <h2>AUTHOR</h2>
<p>This manpage was written by Étienne Mollier for the Debian distribution and can be used for any other usage of the program.</p>
