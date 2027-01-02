---
title: "mdb_env(3)"
name: "mdb_env"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mdb_env/"
description: "mdb_env – Environment Flags"
---

<p>mdb_env – Environment Flags</p> <h2>SYNOPSIS</h2>
<h3>Macros</h3><pre><code>#define MDB_FIXEDMAP 0x01
#define MDB_NOSUBDIR 0x4000
#define MDB_NOSYNC 0x10000
#define MDB_RDONLY 0x20000
#define MDB_NOMETASYNC 0x40000
#define MDB_WRITEMAP 0x80000
#define MDB_MAPASYNC 0x100000
#define MDB_NOTLS 0x200000
#define MDB_NOLOCK 0x400000
#define MDB_NORDAHEAD 0x800000
#define MDB_NOMEMINIT 0x1000000</code></pre> <h2>Macro Definition Documentation</h2> <h3>#define MDB_FIXEDMAP 0x01</h3>
<p>mmap at a fixed address (experimental)</p> <h3>#define MDB_NOSUBDIR 0x4000</h3>
<p>no environment directory</p> <h3>#define MDB_NOSYNC 0x10000</h3>
<p>don't fsync after commit</p> <h3>#define MDB_RDONLY 0x20000</h3>
<p>read only</p> <h3>#define MDB_NOMETASYNC 0x40000</h3>
<p>don't fsync metapage after commit</p> <h3>#define MDB_WRITEMAP 0x80000</h3>
<p>use writable mmap</p> <h3>#define MDB_MAPASYNC 0x100000</h3>
<p>use asynchronous msync when <b>MDB_WRITEMAP</b> is used</p> <h3>#define MDB_NOTLS 0x200000</h3>
<p>tie reader locktable slots to <b>MDB_txn</b> objects instead of to threads</p> <h3>#define MDB_NOLOCK 0x400000</h3>
<p>don't do any locking, caller must manage their own locks</p> <h3>#define MDB_NORDAHEAD 0x800000</h3>
<p>don't do readahead (no effect on Windows)</p> <h3>#define MDB_NOMEMINIT 0x1000000</h3>
<p>don't initialize malloc'd memory before writing to datafile</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LMDB from the source code.</p>
