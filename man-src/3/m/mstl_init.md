---
title: "mstl_init(3)"
name: "mstl_init"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mstl_init/"
description: "mstl_init – Initializing and freeing MSTraceList structures"
---

<p>mstl_init – Initializing and freeing MSTraceList structures</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libmseed.h&gt;
MSTrace      *mstl_init ( MSTrace *mstl );
void          mstl_free ( MSTrace **ppmstl, flag freeprvtptr );</code></pre><h2>DESCRIPTION</h2>
<p><b>mstl_init</b> will initialize a MSTraceList structure. If the <i>mstl</i> parameter is not NULL the structure will be cleared before being reallocated any memory allocated for associated MSTraceID and relate sub-structures will be freed.</p>
<p><b>mstl_free</b> will free all memory associated with a MSTraceList structure and set the structure pointer (*<i>ppmstl</i>) to 0. If the <i>freeprvtptr</i> flag is true any memory pointed to by the <i>prvtptr</i> members of the MSTraceID or MSTraceSeg structures.</p>
 <h2>RETURN VALUES</h2>
<p><b>mstl_init</b> returns a pointer to the MSTraceList structure initialized on success or NULL on error.</p>
 <h2>SEE ALSO</h2>
<p><b>mstl_addmsr(3)</b>.</p>
 <h2>AUTHOR</h2>
<pre>Chad Trabant
IRIS Data Management Center</pre>
