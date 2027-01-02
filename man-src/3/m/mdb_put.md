---
title: "mdb_put(3)"
name: "mdb_put"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mdb_put/"
description: "mdb_put – Write Flags"
---

<p>mdb_put – Write Flags</p> <h2>SYNOPSIS</h2>
<h3>Topics</h3><p>Copy Flags</p><h3>Macros</h3><pre><code>#define MDB_NOOVERWRITE 0x10
#define MDB_NODUPDATA 0x20
#define MDB_CURRENT 0x40
#define MDB_RESERVE 0x10000
#define MDB_APPEND 0x20000
#define MDB_APPENDDUP 0x40000
#define MDB_MULTIPLE 0x80000</code></pre><h3>Variables</h3><p>size_t MDB_val::mv_size void * MDB_val::mv_data unsigned int MDB_stat::ms_psize unsigned int MDB_stat::ms_depth size_t MDB_stat::ms_branch_pages size_t MDB_stat::ms_leaf_pages size_t MDB_stat::ms_overflow_pages size_t MDB_stat::ms_entries void * MDB_envinfo::me_mapaddr size_t MDB_envinfo::me_mapsize size_t MDB_envinfo::me_last_pgno size_t MDB_envinfo::me_last_txnid unsigned int MDB_envinfo::me_maxreaders unsigned int MDB_envinfo::me_numreaders</p><h2>Detailed Description</h2>
<p>LMDB Command Line Tools</p>
<p>The following describes the command line tools that are available for LMDB.</p>
<ul> <li><b>mdb_copy - environment copy tool</b></li> <li><b>mdb_dump - environment export tool</b></li> <li><b>mdb_load - environment import tool</b></li> <li><b>mdb_stat - environment status tool</b></li>
</ul> <h2>Macro Definition Documentation</h2> <h3>#define MDB_NOOVERWRITE 0x10</h3>
<p>For put: Don't write if the key already exists.</p> <h3>#define MDB_NODUPDATA 0x20</h3>
<p>Only for <b>MDB_DUPSORT</b> <br/> For put: don't write if the key and data pair already exist. <br/> For mdb_cursor_del: remove all duplicate data items.</p> <h3>#define MDB_CURRENT 0x40</h3>
<p>For mdb_cursor_put: overwrite the current key/data pair</p> <h3>#define MDB_RESERVE 0x10000</h3>
<p>For put: Just reserve space for data, don't copy it. Return a pointer to the reserved space.</p> <h3>#define MDB_APPEND 0x20000</h3>
<p>Data is being appended, don't split full pages.</p> <h3>#define MDB_APPENDDUP 0x40000</h3>
<p>Duplicate data is being appended, don't split full pages.</p> <h3>#define MDB_MULTIPLE 0x80000</h3>
<p>Store multiple data items in one call. Only for <b>MDB_DUPFIXED</b>.</p> <h2>Variable Documentation</h2> <h3>size_t MDB_val::mv_size</h3>
<p>size of the data item</p> <h3>void* MDB_val::mv_data</h3>
<p>address of the data item</p> <h3>unsigned int MDB_stat::ms_psize</h3>
<p>Size of a database page. This is currently the same for all databases.</p> <h3>unsigned int MDB_stat::ms_depth</h3>
<p>Depth (height) of the B-tree</p> <h3>size_t MDB_stat::ms_branch_pages</h3>
<p>Number of internal (non-leaf) pages</p> <h3>size_t MDB_stat::ms_leaf_pages</h3>
<p>Number of leaf pages</p> <h3>size_t MDB_stat::ms_overflow_pages</h3>
<p>Number of overflow pages</p> <h3>size_t MDB_stat::ms_entries</h3>
<p>Number of data items</p> <h3>void* MDB_envinfo::me_mapaddr</h3>
<p>Address of map, if fixed</p> <h3>size_t MDB_envinfo::me_mapsize</h3>
<p>Size of the data memory map</p> <h3>size_t MDB_envinfo::me_last_pgno</h3>
<p>ID of the last used page</p> <h3>size_t MDB_envinfo::me_last_txnid</h3>
<p>ID of the last committed transaction</p> <h3>unsigned int MDB_envinfo::me_maxreaders</h3>
<p>max reader slots in the environment</p> <h3>unsigned int MDB_envinfo::me_numreaders</h3>
<p>max reader slots used in the environment</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LMDB from the source code.</p>
