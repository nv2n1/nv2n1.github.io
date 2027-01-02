---
title: "vdodebugmetadata(8)"
name: "vdodebugmetadata"
section: "8"
letter: "v"
url: "/docs/linux/man/8-vdodebugmetadata/"
description: "vdodebugmetadata – load a metadata dump of a VDO device"
---

<p>vdodebugmetadata – load a metadata dump of a VDO device</p> <h2>SYNOPSIS</h2>
<pre><code>vdodebugmetadata [--pbn=pbn ...] [--searchLBN=lbn ...] filename</code></pre><h2>DESCRIPTION</h2>
<p><b>vdodebugmetadata</b> loads the metadata regions dumped by <b>vdodumpmetadata</b>. It should be run under GDB, with a breakpoint on the function doNothing.</p>
<p>Variables vdo, slabSummary, slabs, and recoveryJournal are available, providing access to the VDO super block state, the slab summary blocks, all slab journal and reference blocks per slab, and all recovery journal blocks.</p>
<p>Please note that this tool does not provide access to block map pages.</p> <h2>OPTIONS</h2>
<dl> 
<dt>--pbn</dt> 
<dd>Print the slab journal entries for the given PBN. This option may be specified up to 255 times.</dd> 
<dt>--searchLBN</dt> 
<dd>Print the recovery journal entries for the given LBN. This includes PBN, increment/decrement, mapping state, recovery journal position information, and whether the recovery journal block is valid. This option may be specified up to 255 times.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>vdo</b>(8), <b>vdodumpmetadata(8).</b></p>
