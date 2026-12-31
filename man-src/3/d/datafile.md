---
title: "datafile(3)"
name: "datafile"
section: "3"
letter: "d"
url: "/docs/linux/man/3-datafile/"
description: "DATAFILE – Stores an Allegro datafile in memory."
---

<p>DATAFILE – Stores an Allegro datafile in memory.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
typedef struct DATAFILE</code></pre><h2>DESCRIPTION</h2>
<pre>   void *dat;     - pointer to the actual data
   int type;      - type of the data
   long size;     - size of the data in bytes
   void *prop;    - list of object properties
   </pre>
<p>Read chapter &quot;Datafile routines&quot;, section &quot;Using datafiles&quot; for a description on how to obtain/use this structure.</p>
 <h2>SEE ALSO</h2>
<p><b>load_datafile</b>(3alleg4), <b>excustom</b>(3alleg4), <b>exdata</b>(3alleg4), <b>exexedat</b>(3alleg4), <b>exgui</b>(3alleg4), <b>exsprite</b>(3alleg4), <b>exunicod</b>(3alleg4)</p>
