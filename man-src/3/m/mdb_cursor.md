---
title: "mdb_cursor(3)"
name: "mdb_cursor"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mdb_cursor/"
description: "mdb_cursor – Cursor Flags"
---

<p>mdb_cursor – Cursor Flags</p> <h2>SYNOPSIS</h2>
<h3>Macros</h3><pre><code>#define C_INITIALIZED 0x01
#define C_EOF 0x02
#define C_SUB 0x04
#define C_DEL 0x08
#define C_UNTRACK 0x40</code></pre><h2>Detailed Description</h2>
<p>Cursor state flags.</p> <h2>Macro Definition Documentation</h2> <h3>#define C_INITIALIZED 0x01</h3>
<p>cursor has been initialized and is valid</p> <h3>#define C_EOF 0x02</h3>
<p>No more data</p> <h3>#define C_SUB 0x04</h3>
<p>Cursor is a sub-cursor</p> <h3>#define C_DEL 0x08</h3>
<p>last op was a cursor_del</p> <h3>#define C_UNTRACK 0x40</h3>
<p>Un-track cursor when closing</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LMDB from the source code.</p>
