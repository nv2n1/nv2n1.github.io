---
title: "__pmHashPreAlloc(3)"
name: "__pmhashprealloc"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__pmhashprealloc/"
description: "__pmHashInit, __pmHashPreAlloc, __pmHashAdd, __pmHashDel, __pmHashSearch, __pmHashWalk, __pmHashWalkCB, __pmHashFree, __pmHashClear – general purpose hashing routines"
---

<p><b>__pmHashInit</b>, <b>__pmHashPreAlloc</b>, <b>__pmHashAdd</b>, <b>__pmHashDel</b>, <b>__pmHashSearch</b>, <b>__pmHashWalk</b>, <b>__pmHashWalkCB</b>, <b>__pmHashFree</b>, <b>__pmHashClear</b> - general purpose hashing routines</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b> <br/> #include &lt;pcp/libpcp.h&gt;</p>
<p>void __pmHashInit(__pmHashCtl *<i>hcp</i>); <br/> int __pmHashPreAlloc(int <i>hsize</i>, __pmHashCtl *<i>hcp</i>); <br/> int __pmHashAdd(unsigned int <i>key</i>, <br/> void *<i>data</i>, __pmHashCtl *<i>hcp</i>); <br/> <br/> int __pmHashDel(unsigned int <i>key</i>, <br/> void *<i>data</i>, __pmHashCtl *<i>hcp</i>); <br/> <br/> __pmHashNode *__pmHashSearch(unsigned int <i>key</i>, <br/> __pmHashCtl *<i>hcp</i>); <br/> <br/> __pmHashNode *__pmHashWalk(__pmHashCtl *<i>hcp</i>, <br/> __pmHashWalkState <i>state</i>); <br/> <br/> void __pmHashWalkCB(__pmHashWalkCallback <i>cb</i>, <br/> void *<i>cdata</i>, const __pmHashCtl *<i>hcp</i>); <br/> <br/> void __pmHashFree(__pmHashCtl *<i>hcp</i>); <br/> void __pmHashClear(__pmHashCtl *<i>hcp</i>);</p>
<p>cc ... -lpcp</p> <h2>CAVEAT</h2>
<p>This documentation is intended for internal Performance Co-Pilot (PCP) developer use.</p>
<p>These interfaces are not part of the PCP APIs that are guaranteed to remain fixed across releases, and at some point in the future they may not work or may provide different semantics.</p> <h2>DESCRIPTION</h2>
<p>The <b>__pmHash</b> group of routines implement a generalized suite of linear hashing services based on a <i>key</i> that is an unsigned int and <i>data</i> that is an opaque pointer to information the caller wishes to associate with <i>key</i>.</p>
<p>The data type of <i>key</i> makes is suitable for hashed access based on metric identifier (<b>pmID</b>), instance domain number (<b>pmInDom</b>) or internal instance identifiers within an instance domain.</p>
<p>Multiple hash tables may exist, each identified by a hash control struct (<b>__pmHashCtl</b>) <b>hcp</b> which is declared by the caller and initialized by calling <b>__pmHashInit</b>. Refer to the <b>HASH CONTROL</b> and <b>HASH NODE</b> sections below for more information on the hash table internal data structures.</p>
<p>The hash table is initially empty but dynamically grows by approximate doubling in size as entries are added, and this may cause some organizational overhead in relinking the hash chains when the hash table grows. This overhead can be avoided by optionally calling <b>__pmHashPreAlloc</b> with an initial hash table size of <i>hsize</i> entries, but this must be done after calling <b>__pmHashInit</b> and before any entries are added.</p>
<p>Entries are added to a hash table by calling <b>__pmHashAdd</b>. The opaque <i>data</i> is typically a pointer to a block of additional information to be associated with the <i>key</i>, although it may be <b>NULL</b> if there is no additional information required or currently available.</p>
<p>Although usually not required, duplicate <i>key</i> values can be stored in a hash table and <b>__pmHashAdd</b> will silently add these (presumably with a different <i>data</i> pointer). If uniqueness of <i>key</i>s is required, it is necessary to call <b>__pmHashSearch</b> first to determine that there is no entry for <i>key</i>, before calling <b>__pmHashAdd</b>.</p>
<p>Entries may be removed from a hash table using <b>__pmHashDel</b> where the entry to be deleted is the <i>first</i> one with a matching <i>key</i> and <i>data</i> pointer. See the note above about duplicate keys to understand why the <i>data</i> parameter is needed.</p>
<p><b>__pmHashSearch</b> finds the <i>first</i> entry with a matching <i>key</i>. If duplicate keys are being stored, then the caller will have to follow the <i>hp</i>-&gt;<i>next</i> chain looking for additional entries with the same <i>key</i>. Refer to the <b>HASH CONTROL</b> and <b>HASH NODE</b> sections below for more information on the hash table internal data structures.</p>
<p><b>__pmHashWalk</b> provides a stateful interface to walk each node in the hash table. It is first called with <i>state</i> set to <b>PM_HASH_WALK_START</b> to retrieve the first entry and then repeatedly called with <i>state</i> set to <b>PM_HASH_WALK_NEXT</b> to retrieve subsequent entries.</p>
<p><b>__pmHashWalkCB</b> provides an alternative method to traverse the hash table. The callback function <i>cb</i> is called with two arguments, a pointer to the current hash entry and <i>cdata</i> (the latter allows the caller to pass auxiliary information into the callback function, but can be <b>NULL</b> if this is not required). The callback function must return one of the following <b>__pmHashWalkState</b> values:</p>
<dl> 
<dt><b>PM_HASH_WALK_NEXT</b></dt> 
<dd>continue the traversal</dd> 
<dt><b>PM_HASH_WALK_STOP</b></dt> 
<dd>terminate the traversal</dd> 
<dt><b>PM_HASH_DELETE_NEXT</b></dt> 
<dd>delete the current node from the hash table and continue the traversal</dd> 
<dt><b>PM_HASH_DELETE_STOP</b></dt> 
<dd>delete the current node from the hash table and terminate the traversal</dd>
</dl>
<p><b>__pmHashFree</b> will release all storage associated with the hash table and return the hash table to the empty state, just like after <b>__pmHashInit</b> has been called. But <b>__pmHashFree</b> cannot free any storage attached via the <i>data</i> argument to <b>__pmHashAdd</b> calls. So the most appropriate way to clean up the hash table is to first traverse the table releasing any <i>data</i> and then call <b>__pmHashFree</b> as the example below shows.</p>

<pre>__pmHashCtl	hash;
__pmHashWalkState
mycallback(const __pmHashNode *hp, void *cp)
{
    (void)cp;
    if (hp-&gt;data) {
	/*
	 * free() if malloc'd or some datum-specific
	 * method, e.g. __pmFreeProfile()
	 */
        free(hp-&gt;data);
    }
    return PM_HASH_WALK_NEXT;
}
...
    __pmHashWalkCB(mycallback, NULL, &amp;hash);
    __pmHashFree(&amp;hash);
}
</pre><p><b>__pmHashClear</b> returns the hash table to the empty state, just like after <b>__pmHashInit</b> has been called. Beware that <b>__pmHashClear</b> does not release any storage associated with hash entries, and so risks leaking memory, however the following example shows how to release all memory in a single traversal of the hash table with <b>__pmHashWalkCB</b> before calling <b>__pmHashClear</b>.</p>

<pre>__pmHashCtl	hash;
__pmHashWalkState
mycallback(const __pmHashNode *hp, void *cp)
{
    (void)cp;
    if (hp-&gt;data) {
	/*
	 * free() if malloc'd or some datum-specific
	 * method, e.g. __pmFreeProfile()
	 */
        free(hp-&gt;data);
    }
    /*
     * compared to the previous example, this difference
     * is important and frees each hash node
     */
    return PM_HASH_DELETE_NEXT;
}
...
    __pmHashWalkCB(mycallback, NULL, &amp;hash);
    __pmHashClear(&amp;hash);
}
</pre><h2>HASH CONTROL</h2>
<p>The <b>__pmHashCtl</b> struct is defined as:</p>

<pre>typedef struct __pmHashCtl {
    int                 nodes;
    int                 hsize;
    __pmHashNode        **hash;
    __pmHashNode        *next;
    unsigned int        index;
} __pmHashCtl;</pre><p>The hash table <i>hash</i> contains <i>hsize</i> entries, each of which may point to a linked list of hash nodes. The total number of hash nodes is held in <i>nodes</i>. The <i>index</i> and <i>next</i> fields are used to maintain state during hash table walk operations.</p> <h2>HASH NODE</h2>
<p>The <b>__pmHashNode</b> struct is defined as:</p>

<pre>typedef struct __pmHashNode {
    struct __pmHashNode *next;
    unsigned int        key;
    void                *data;
} __pmHashNode;</pre><p>Each node holds the <i>key</i>, the opaque pointer (<i>data</i>) and <i>next</i> implements the linked list of hash nodes from each entry in the hash table.</p> <h2>DIAGNOSTICS AND RETURN VALUES</h2>
<p><b>__pmHashPreAlloc</b> returns -1 if the hash table is not empty, else a value &lt; 0 to indicate an error, probably from <b><a href="/docs/linux/man/3-calloc/">calloc</a></b>(3), that can be turned into an error message by calling <b><a href="/docs/linux/man/3-pmerrstr/">pmErrStr</a></b>(3).</p>
<p><b>__pmHashAdd</b> returns 1 for success, else a value &lt; 0 to indicate an error, probably from <b><a href="/docs/linux/man/3-calloc/">calloc</a></b>(3).</p>
<p>Return values from <b>__pmHashDel</b> are 0 if no matching entry is found, else 1 if a matching entry was deleted.</p>
<p><b>__pmHashSearch</b> returns with a pointer to the entry if found, else <b>NULL</b>.</p>
<p><b>__pmHashWalk</b> returns with a pointer to the next entry if found, else <b>NULL</b> when all entries have been traversed.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-calloc/">calloc</a></b>(3), <b><a href="/docs/linux/man/3-free/">free</a></b>(3) and <b><a href="/docs/linux/man/3-pmerrstr/">pmErrStr</a></b>(3).</p>
