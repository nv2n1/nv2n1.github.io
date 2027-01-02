---
title: "mdb_node(3)"
name: "mdb_node"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mdb_node/"
description: "mdb_node – Node Flags"
---

<p>mdb_node – Node Flags</p> <h2>SYNOPSIS</h2>
<h3>Macros</h3><pre><code>#define F_BIGDATA 0x01
#define F_SUBDATA 0x02
#define F_DUPDATA 0x04
#define NODE_ADD_FLAGS (F_DUPDATA|F_SUBDATA|MDB_RESERVE|MDB_APPEND)</code></pre><h2>Detailed Description</h2>
<p>Flags for node headers.</p> <h2>Macro Definition Documentation</h2> <h3>#define F_BIGDATA 0x01</h3>
<p>data put on overflow page</p> <h3>#define F_SUBDATA 0x02</h3>
<p>data is a sub-database</p> <h3>#define F_DUPDATA 0x04</h3>
<p>data has duplicates</p> <h3>#define NODE_ADD_FLAGS (<b>F_DUPDATA</b>|<b>F_SUBDATA</b>|<b>MDB_RESERVE</b>|<b>MDB_APPEND</b>)</h3>
<p>valid flags for <b>mdb_node_add()</b></p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LMDB from the source code.</p>
