---
title: "mst_initgroup(3)"
name: "mst_initgroup"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mst_initgroup/"
description: "mst_init – Initializing and freeing MSTrace and MSTraceGroup structures"
---

<p>mst_init – Initializing and freeing MSTrace and MSTraceGroup structures</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libmseed.h&gt;
MSTrace      *mst_init ( MSTrace *mst );
void        mst_free ( MSTrace **ppmst ); 
MSTraceGroup *mst_initgroup ( MSTraceGroup *mstg );
void        mst_freegroup ( MSTraceGroup **ppmstg ); </code></pre><h2>DESCRIPTION</h2>
<p><b>mst_init</b> will initialize a MSTrace structure. If the <i>mst</i> parameter is NULL a new structure will be allocated. If the <i>mst</i> parameter is not NULL the structure will be cleared and any memory allocated for the MSTrace.datasamples and MSTrace.prvtptr members will be freed.</p>
<p><b>mst_free</b> will free all memory associated with a MSTrace structure and set the structure pointer (*<i>ppmst</i>) to 0. This includes any memory pointed to by the <i>prvtptr</i> member of the MSTrace structure.</p>
<p><b>mst_initgroup</b> will initialize a MSTraceGroup structure. If the <i>mstg</i> parameter is NULL a new structure will be allocated. If the <i>mstg</i> parameter is not NULL the structure will be cleared and any all associated MSTrace structures will be freed.</p>
<p><b>mst_freegroup</b> will free all memory associated with a MSTraceGroup structure and set the structure pointer (*<i>ppmstg</i>) to 0.</p>
 <h2>RETURN VALUES</h2>
<p><b>mst_init</b> returns a pointer to the MSTrace structure initialized on success or NULL on error.</p>
<p><b>mst_initgroup</b> returns a pointer to the MSTraceGroup structure initialized on success or NULL on error.</p>
 <h2>SEE ALSO</h2>
<p><b>ms_intro(3)</b>.</p>
 <h2>AUTHOR</h2>
<pre>Chad Trabant
IRIS Data Management Center</pre>
