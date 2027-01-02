---
title: "mdb_debug(3)"
name: "mdb_debug"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mdb_debug/"
description: "debug – Debug Macros"
---

<p>debug – Debug Macros</p> <h2>SYNOPSIS</h2>
<h3>Macros</h3><pre><code>#define MDB_DEBUG 0
#define MDB_DBG_INFO 1
#define MDB_DBG_TRACE 2
#define DPRINTF(args)
#define MDB_TRACE(args)
#define DPUTS(arg)
#define DDBI(mc)</code></pre> <h2>Macro Definition Documentation</h2> <h3>#define MDB_DEBUG 0</h3>
<p>Enable debug output. Needs variable argument macros (a C99 feature). Set this to 1 for copious tracing. Set to 2 to add dumps of all IDLs read from and written to the database (used for free space management).</p> <h3>#define DPRINTF( args)</h3>
<p><b>Value:</b></p>
<pre>((void) 0)</pre>

 <h3>#define MDB_TRACE( args)</h3>
<p><b>Value:</b></p>
<pre>((void) 0)</pre>

 <h3>#define DPUTS( arg)</h3>
<p><b>Value:</b></p>
<pre>DPRINTF((&quot;%s&quot;, arg))</pre>

<p>Print a debug string. The string is printed literally, with no format processing.</p> <h3>#define DDBI( mc)</h3>
<p><b>Value:</b></p>
<pre>    (((mc)-&gt;mc_flags &amp; C_SUB) ? -(int)(mc)-&gt;mc_dbi : (int)(mc)-&gt;mc_dbi)</pre>

<p>Debugging output value of a cursor DBI: Negative in a sub-cursor.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LMDB from the source code.</p>
