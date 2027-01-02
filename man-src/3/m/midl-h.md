---
title: "midl.h(3)"
name: "midl-h"
section: "3"
letter: "m"
url: "/docs/linux/man/3-midl-h/"
description: "midl.h – LMDB ID List header file."
---

<p>midl.h – LMDB ID List header file.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stddef.h&gt;</code></pre><h3>Data Structures</h3><p>struct MDB_ID2</p><h3>Macros</h3><pre><code>#define MDB_IDL_LOGN 16 /* DB_SIZE is 2^16, UM_SIZE is 2^17 */
#define MDB_IDL_DB_SIZE (1&lt;&lt;MDB_IDL_LOGN)
#define MDB_IDL_UM_SIZE (1&lt;&lt;(MDB_IDL_LOGN+1))
#define MDB_IDL_DB_MAX (MDB_IDL_DB_SIZE-1)
#define MDB_IDL_UM_MAX (MDB_IDL_UM_SIZE-1)
#define MDB_IDL_SIZEOF(ids)
#define MDB_IDL_IS_ZERO(ids)
#define MDB_IDL_CPY(dst, src)
#define MDB_IDL_FIRST(ids)
#define MDB_IDL_LAST(ids)
#define MDB_IDL_ALLOCLEN(ids)
#define mdb_midl_xappend(idl, id)</code></pre><h3>Typedefs</h3><pre><code>typedef size_t MDB_ID
typedef MDB_ID * MDB_IDL
typedef MDB_ID2 * MDB_ID2L</code></pre><h3>Functions</h3><pre><code>unsigned mdb_midl_search (MDB_IDL ids, MDB_ID id)
MDB_IDL mdb_midl_alloc (int num)
void mdb_midl_free (MDB_IDL ids)
void mdb_midl_shrink (MDB_IDL *idp)
int mdb_midl_need (MDB_IDL *idp, unsigned num)
int mdb_midl_append (MDB_IDL *idp, MDB_ID id)
int mdb_midl_append_list (MDB_IDL *idp, MDB_IDL app)
int mdb_midl_append_range (MDB_IDL *idp, MDB_ID id, unsigned n)
void mdb_midl_xmerge (MDB_IDL idl, MDB_IDL merge)
void mdb_midl_sort (MDB_IDL ids)
unsigned mdb_mid2l_search (MDB_ID2L ids, MDB_ID id)
int mdb_mid2l_insert (MDB_ID2L ids, MDB_ID2 *id)
int mdb_mid2l_append (MDB_ID2L ids, MDB_ID2 *id)</code></pre><h2>Detailed Description</h2>
<p>LMDB ID List header file.</p>
<p>This file was originally part of back-bdb but has been modified for use in libmdb. Most of the macros defined in this file are unused, just left over from the original.</p>

<p>This file is only used internally in libmdb and its definitions are not exposed publicly.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LMDB from the source code.</p>
