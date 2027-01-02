---
title: "midl.c(3)"
name: "midl-c"
section: "3"
letter: "m"
url: "/docs/linux/man/3-midl-c/"
description: "midl.c – ldap bdb back-end ID List functions"
---

<p>midl.c – ldap bdb back-end ID List functions</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;limits.h&gt;
#include &lt;string.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;errno.h&gt;
#include &lt;sys/types.h&gt;
#include 'midl.h'</code></pre><h3>Macros</h3><pre><code>#define CMP(x, y)
#define SMALL 8
#define MIDL_SWAP(a, b)</code></pre><h3>Functions</h3><pre><code>unsigned mdb_midl_search (MDB_IDL ids, MDB_ID id)
MDB_IDL mdb_midl_alloc (int num)
void mdb_midl_free (MDB_IDL ids)
void mdb_midl_shrink (MDB_IDL *idp)
static int mdb_midl_grow (MDB_IDL *idp, int num)
int mdb_midl_need (MDB_IDL *idp, unsigned num)
int mdb_midl_append (MDB_IDL *idp, MDB_ID id)
int mdb_midl_append_list (MDB_IDL *idp, MDB_IDL app)
int mdb_midl_append_range (MDB_IDL *idp, MDB_ID id, unsigned n)
void mdb_midl_xmerge (MDB_IDL idl, MDB_IDL merge)
void mdb_midl_sort (MDB_IDL ids)
unsigned mdb_mid2l_search (MDB_ID2L ids, MDB_ID id)
int mdb_mid2l_insert (MDB_ID2L ids, MDB_ID2 *id)
int mdb_mid2l_append (MDB_ID2L ids, MDB_ID2 *id)</code></pre><h2>Detailed Description</h2>
<p>ldap bdb back-end ID List functions</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for LMDB from the source code.</p>
