---
title: "msr_free_blktchain(3)"
name: "msr_free_blktchain"
section: "3"
letter: "m"
url: "/docs/linux/man/3-msr_free_blktchain/"
description: "msr_init – Initializing and freeing MSRecord and related structures"
---

<p>msr_init – Initializing and freeing MSRecord and related structures</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libmseed.h&gt;
MSRecord *msr_init ( MSRecord *msr );
void      msr_free ( MSRecord **ppmsr ); 
void      msr_free_blktchain ( MSRecord *msr );</code></pre><h2>DESCRIPTION</h2>
<p><b>msr_init</b> will initialize a MSRecord structure. If the <i>msr</i> parameter is NULL a new structure will be allocated. If the <i>msr</i> parameter is not NULL the blockette chain (MSRecord.blkts) will be freed but any memory allocated for MSRecord.fsdh and MSRecord.datasamples will be preserved as it will cleanly be re-used by routines such as <b>msr_unpack(3)</b>.</p>
<p><b>msr_free</b> will free all memory associated with a MSRecord structure including the blockette chain and set the structure pointer (*ppmsr) to 0.</p>
<p><b>msr_free_blktchain</b> will free all memory associated with the blockette chain of an MSRecord structure. The shortcut blockette pointers will also be reset.</p>
 <h2>RETURN VALUES</h2>
<p><b>msr_init</b> returns a pointer to the MSRecord structure initialized on success or NULL on error.</p>
 <h2>SEE ALSO</h2>
<p><b>ms_intro(3)</b>, <b>msr_pack(3)</b> and <b>msr_unpack(3)</b>.</p>
 <h2>AUTHOR</h2>
<pre>Chad Trabant
IRIS Data Management Center</pre>
