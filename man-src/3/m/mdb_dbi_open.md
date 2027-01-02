---
title: "mdb_dbi_open(3)"
name: "mdb_dbi_open"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mdb_dbi_open/"
description: "mdb_dbi_open – Database Flags"
---

<p>mdb_dbi_open – Database Flags</p> <h2>SYNOPSIS</h2>
<h3>Macros</h3><pre><code>#define MDB_REVERSEKEY 0x02
#define MDB_DUPSORT 0x04
#define MDB_INTEGERKEY 0x08
#define MDB_DUPFIXED 0x10
#define MDB_INTEGERDUP 0x20
#define MDB_REVERSEDUP 0x40
#define MDB_CREATE 0x40000</code></pre> <h2>Macro Definition Documentation</h2> <h3>#define MDB_REVERSEKEY 0x02</h3>
<p>use reverse string keys</p> <h3>#define MDB_DUPSORT 0x04</h3>
<p>use sorted duplicates</p> <h3>#define MDB_INTEGERKEY 0x08</h3>
<p>numeric keys in native byte order: either unsigned int or size_t. The keys must all be of the same size.</p> <h3>#define MDB_DUPFIXED 0x10</h3>
<p>with <b>MDB_DUPSORT</b>, sorted dup items have fixed size</p> <h3>#define MDB_INTEGERDUP 0x20</h3>
<p>with <b>MDB_DUPSORT</b>, dups are <b>MDB_INTEGERKEY</b>-style integers</p> <h3>#define MDB_REVERSEDUP 0x40</h3>
<p>with <b>MDB_DUPSORT</b>, use reverse string dups</p> <h3>#define MDB_CREATE 0x40000</h3>
<p>create DB if not already existing</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LMDB from the source code.</p>
