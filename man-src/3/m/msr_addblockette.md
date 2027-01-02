---
title: "msr_addblockette(3)"
name: "msr_addblockette"
section: "3"
letter: "m"
url: "/docs/linux/man/3-msr_addblockette/"
description: "msr_addblockette – Add a blockette to the blockette chain of an MSRecord structure"
---

<p>msr_addblockette – Add a blockette to the blockette chain of an MSRecord structure</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libmseed.h&gt;
BlktLink  *msr_addblockette ( MSRecord *msr, char *blktdata,
                              int length, int blkttype, int chainpos );</code></pre><h2>DESCRIPTION</h2>
<p><b>msr_addblockette</b> adds a blockette to a blockette chain of an MSRecord structure. The <i>chainpos</i> value controls which end of the chain the blockette is added to. If <i>chainpos</i> is 0 the blockette will be added to the end of the chain (last blockette), other wise it will be added to the beginning of the chain (first blockette). A blockette chain is composed of linked BlktLink structures. A blockette chain for a given MSRecord structure begins at MSRecord.blkts.</p>
<p><i>blktdata</i> should be the blockette body (no blockette type and next header) of <i>length</i> bytes and type <i>blkttype</i>.</p>
<p>Data structures for all SEED 2.4 data blockette types are defined in <b>libmseed.h</b> with these minor exceptions: Blockette 2000 (opaque data) is only partially represented as it has an unknown data structure by definition and Blockette 405 which depends on full SEED for a full data description. It is highly recommended to use these provided data structures when adding blockettes as it allows the library to manipulate the blockette (swap byte order, etc.) and assures SEED 2.4 compatibility.</p>
 <h2>RETURN VALUE</h2>
<p><b>msr_addblockette</b> returns a pointer to the BlktLink structure added to the blockette chain on success or NULL on error.</p>
 <h2>SEE ALSO</h2>
<p><b>ms_intro(3)</b>, <b>msr_pack(3)</b> and <b>msr_unpack(3)</b>.</p>
 <h2>AUTHOR</h2>
<pre>Chad Trabant
IRIS Data Management Center</pre>
