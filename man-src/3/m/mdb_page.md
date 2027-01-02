---
title: "mdb_page(3)"
name: "mdb_page"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mdb_page/"
description: "mdb_page – Page Flags"
---

<p>mdb_page – Page Flags</p> <h2>SYNOPSIS</h2>
<h3>Macros</h3><pre><code>#define P_BRANCH 0x01
#define P_LEAF 0x02
#define P_OVERFLOW 0x04
#define P_META 0x08
#define P_DIRTY 0x10
#define P_LEAF2 0x20
#define P_SUBP 0x40
#define P_LOOSE 0x4000
#define P_KEEP 0x8000</code></pre><h2>Detailed Description</h2>
<p>Flags for the page headers.</p> <h2>Macro Definition Documentation</h2> <h3>#define P_BRANCH 0x01</h3>
<p>branch page</p> <h3>#define P_LEAF 0x02</h3>
<p>leaf page</p> <h3>#define P_OVERFLOW 0x04</h3>
<p>overflow page</p> <h3>#define P_META 0x08</h3>
<p>meta page</p> <h3>#define P_DIRTY 0x10</h3>
<p>dirty page, also set for <b>P_SUBP</b> pages</p> <h3>#define P_LEAF2 0x20</h3>
<p>for <b>MDB_DUPFIXED</b> records</p> <h3>#define P_SUBP 0x40</h3>
<p>for <b>MDB_DUPSORT</b> sub-pages</p> <h3>#define P_LOOSE 0x4000</h3>
<p>page was dirtied then freed, can be reused</p> <h3>#define P_KEEP 0x8000</h3>
<p>leave this page alone during spill</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LMDB from the source code.</p>
