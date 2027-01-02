---
title: "mdb_idls(3)"
name: "mdb_idls"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mdb_idls/"
description: "idls – ID List Management"
---

<p>idls – ID List Management</p> <h2>SYNOPSIS</h2>
<h3>Data Structures</h3><p>struct MDB_ID2</p><h3>Macros</h3><pre><code>#define MDB_IDL_LOGN 16 /* DB_SIZE is 2^16, UM_SIZE is 2^17 */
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
#define mdb_midl_xappend(idl, id)
#define CMP(x, y)
#define SMALL 8
#define MIDL_SWAP(a, b)</code></pre><h3>Typedefs</h3><pre><code>typedef size_t MDB_ID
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
int mdb_mid2l_append (MDB_ID2L ids, MDB_ID2 *id)
static int mdb_midl_grow (MDB_IDL *idp, int num)</code></pre>  <h2>struct MDB_ID2</h2>
<p>An ID2 is an ID/pointer pair.</p>
<p> <br/> <b>Data Fields</b> <br/>
</p>
<p> <br/> <b>MDB_ID</b> <b>mid</b> <br/> void * <b>mptr</b> <br/> <br/>
</p> <h2>Field Documentation</h2> <h3><b>MDB_ID</b> MDB_ID2::mid</h3>
<p>The ID</p> <h3>void* MDB_ID2::mptr</h3>
<p>The pointer</p> <h2>Macro Definition Documentation</h2> <h3>#define MDB_IDL_SIZEOF( ids)</h3>
<p><b>Value:</b></p>
<pre>(((ids)[0]+1) * sizeof(MDB_ID))</pre>

 <h3>#define MDB_IDL_IS_ZERO( ids)</h3>
<p><b>Value:</b></p>
<pre>( (ids)[0] == 0 )</pre>

 <h3>#define MDB_IDL_CPY( dst, src)</h3>
<p><b>Value:</b></p>
<pre>(memcpy( dst, src, MDB_IDL_SIZEOF( src ) ))</pre>

 <h3>#define MDB_IDL_FIRST( ids)</h3>
<p><b>Value:</b></p>
<pre>( (ids)[1] )</pre>

 <h3>#define MDB_IDL_LAST( ids)</h3>
<p><b>Value:</b></p>
<pre>( (ids)[(ids)[0]] )</pre>

 <h3>#define MDB_IDL_ALLOCLEN( ids)</h3>
<p><b>Value:</b></p>
<pre>( (ids)[-1] )</pre>

<p>Current max length of an <b>mdb_midl_alloc()</b>ed IDL</p> <h3>#define mdb_midl_xappend( idl, id)</h3>
<p><b>Value:</b></p>
<pre>        do { \
        MDB_ID *xidl = (idl), xlen = ++(xidl[0]); \
        xidl[xlen] = (id); \
    } while (0)</pre>

<p>Append ID to IDL. The IDL must be big enough.</p> <h3>#define CMP( x, y)</h3>
<p><b>Value:</b></p>
<pre>( (x) &lt; (y) ? -1 : (x) &gt; (y) )</pre>

 <h3>#define MIDL_SWAP( a, b)</h3>
<p><b>Value:</b></p>
<pre>{ itmp=(a); (a)=(b); (b)=itmp; }</pre>

 <h2>Typedef Documentation</h2> <h3>typedef size_t <b>MDB_ID</b></h3>
<p>A generic unsigned ID number. These were entryIDs in back-bdb. Preferably it should have the same size as a pointer.</p> <h3>typedef <b>MDB_ID</b>* <b>MDB_IDL</b></h3>
<p>An IDL is an ID List, a sorted array of IDs. The first element of the array is a counter for how many actual IDs are in the list. In the original back-bdb code, IDLs are sorted in ascending order. For libmdb IDLs are sorted in descending order.</p> <h3>typedef <b>MDB_ID2</b>* <b>MDB_ID2L</b></h3>
<p>An ID2L is an ID2 List, a sorted array of ID2s. The first element's <b>mid</b> member is a count of how many actual elements are in the array. The <b>mptr</b> member of the first element is unused. The array is sorted in ascending order by <b>mid</b>.</p> <h2>Function Documentation</h2> <h3>unsigned mdb_midl_search (<b>MDB_IDL</b> ids, <b>MDB_ID</b> id)</h3>
<p>Search for an ID in an IDL.</p>
<p><b>Parameters</b></p>
<p><i>ids</i> The IDL to search.
<br/>
<i>id</i> The ID to search for.</p>
<p><b>Returns</b></p>
<p>The index of the first ID greater than or equal to <b>id</b>.</p> <h3><b>MDB_IDL</b> mdb_midl_alloc (int num)</h3>
<p>Allocate an IDL. Allocates memory for an IDL of the given size.</p>
<p><b>Returns</b></p>
<p>IDL on success, NULL on failure.</p> <h3>void mdb_midl_free (<b>MDB_IDL</b> ids)</h3>
<p>Free an IDL.</p>
<p><b>Parameters</b></p>
<p><i>ids</i> The IDL to free.</p> <h3>void mdb_midl_shrink (<b>MDB_IDL</b> * idp)</h3>
<p>Shrink an IDL. Return the IDL to the default size if it has grown larger.</p>
<p><b>Parameters</b></p>
<p><i>idp</i> Address of the IDL to shrink.</p> <h3>int mdb_midl_need (<b>MDB_IDL</b> * idp, unsigned num)</h3>
<p>Make room for num additional elements in an IDL.</p>
<p><b>Parameters</b></p>
<p><i>idp</i> Address of the IDL.
<br/>
<i>num</i> Number of elements to make room for.</p>
<p><b>Returns</b></p>
<p>0 on success, ENOMEM on failure.</p> <h3>int mdb_midl_append (<b>MDB_IDL</b> * idp, <b>MDB_ID</b> id)</h3>
<p>Append an ID onto an IDL.</p>
<p><b>Parameters</b></p>
<p><i>idp</i> Address of the IDL to append to.
<br/>
<i>id</i> The ID to append.</p>
<p><b>Returns</b></p>
<p>0 on success, ENOMEM if the IDL is too large.</p> <h3>int mdb_midl_append_list (<b>MDB_IDL</b> * idp, <b>MDB_IDL</b> app)</h3>
<p>Append an IDL onto an IDL.</p>
<p><b>Parameters</b></p>
<p><i>idp</i> Address of the IDL to append to.
<br/>
<i>app</i> The IDL to append.</p>
<p><b>Returns</b></p>
<p>0 on success, ENOMEM if the IDL is too large.</p> <h3>int mdb_midl_append_range (<b>MDB_IDL</b> * idp, <b>MDB_ID</b> id, unsigned n)</h3>
<p>Append an ID range onto an IDL.</p>
<p><b>Parameters</b></p>
<p><i>idp</i> Address of the IDL to append to.
<br/>
<i>id</i> The lowest ID to append.
<br/>
<i>n</i> Number of IDs to append.</p>
<p><b>Returns</b></p>
<p>0 on success, ENOMEM if the IDL is too large.</p> <h3>void mdb_midl_xmerge (<b>MDB_IDL</b> idl, <b>MDB_IDL</b> merge)</h3>
<p>Merge an IDL onto an IDL. The destination IDL must be big enough.</p>
<p><b>Parameters</b></p>
<p><i>idl</i> The IDL to merge into.
<br/>
<i>merge</i> The IDL to merge.</p> <h3>void mdb_midl_sort (<b>MDB_IDL</b> ids)</h3>
<p>Sort an IDL.</p>
<p><b>Parameters</b></p>
<p><i>ids</i> The IDL to sort.</p> <h3>unsigned mdb_mid2l_search (<b>MDB_ID2L</b> ids, <b>MDB_ID</b> id)</h3>
<p>Search for an ID in an ID2L.</p>
<p><b>Parameters</b></p>
<p><i>ids</i> The ID2L to search.
<br/>
<i>id</i> The ID to search for.</p>
<p><b>Returns</b></p>
<p>The index of the first ID2 whose <b>mid</b> member is greater than or equal to <b>id</b>.</p> <h3>int mdb_mid2l_insert (<b>MDB_ID2L</b> ids, <b>MDB_ID2</b> * id)</h3>
<p>Insert an ID2 into a ID2L.</p>
<p><b>Parameters</b></p>
<p><i>ids</i> The ID2L to insert into.
<br/>
<i>id</i> The ID2 to insert.</p>
<p><b>Returns</b></p>
<p>0 on success, -1 if the ID was already present in the ID2L.</p> <h3>int mdb_mid2l_append (<b>MDB_ID2L</b> ids, <b>MDB_ID2</b> * id)</h3>
<p>Append an ID2 into a ID2L.</p>
<p><b>Parameters</b></p>
<p><i>ids</i> The ID2L to append into.
<br/>
<i>id</i> The ID2 to append.</p>
<p><b>Returns</b></p>
<p>0 on success, -2 if the ID2L is too big.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LMDB from the source code.</p>
