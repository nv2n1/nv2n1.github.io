---
title: "mdb_txn(3)"
name: "mdb_txn"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mdb_txn/"
description: "mdb_txn – Transaction Flags"
---

<p>mdb_txn – Transaction Flags</p> <h2>SYNOPSIS</h2>
<h3>Macros</h3><pre><code>#define MDB_TXN_BEGIN_FLAGS MDB_RDONLY
#define MDB_TXN_RDONLY MDB_RDONLY
#define MDB_TXN_WRITEMAP MDB_WRITEMAP
#define MDB_TXN_FINISHED 0x01
#define MDB_TXN_ERROR 0x02
#define MDB_TXN_DIRTY 0x04
#define MDB_TXN_SPILLS 0x08
#define MDB_TXN_HAS_CHILD 0x10
#define MDB_TXN_BLOCKED (MDB_TXN_FINISHED|MDB_TXN_ERROR|MDB_TXN_HAS_CHILD)</code></pre> <h2>Macro Definition Documentation</h2> <h3>#define MDB_TXN_BEGIN_FLAGS <b>MDB_RDONLY</b></h3>
<p><b>mdb_txn_begin()</b> flags</p> <h3>#define MDB_TXN_RDONLY <b>MDB_RDONLY</b></h3>
<p>read-only transaction</p> <h3>#define MDB_TXN_WRITEMAP <b>MDB_WRITEMAP</b></h3>
<p>copy of <b>MDB_env</b> flag in writers</p> <h3>#define MDB_TXN_FINISHED 0x01</h3>
<p>txn is finished or never began</p> <h3>#define MDB_TXN_ERROR 0x02</h3>
<p>txn is unusable after an error</p> <h3>#define MDB_TXN_DIRTY 0x04</h3>
<p>must write, even if dirty list is empty</p> <h3>#define MDB_TXN_SPILLS 0x08</h3>
<p>txn or a parent has spilled pages</p> <h3>#define MDB_TXN_HAS_CHILD 0x10</h3>
<p>txn has an <b>MDB_txn</b>.mt_child</p> <h3>#define MDB_TXN_BLOCKED (<b>MDB_TXN_FINISHED</b>|<b>MDB_TXN_ERROR</b>|<b>MDB_TXN_HAS_CHILD</b>)</h3>
<p>most operations on the txn are currently illegal</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LMDB from the source code.</p>
