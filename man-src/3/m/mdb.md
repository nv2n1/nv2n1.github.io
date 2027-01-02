---
title: "mdb(3)"
name: "mdb"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mdb/"
description: "mdb – LMDB API"
---

<p>mdb – LMDB API</p>
<p> <br/> - OpenLDAP Lightning Memory-Mapped Database Manager.</p>
 <h2>SYNOPSIS</h2>
<h3>Topics</h3><p>Version Macros Environment Flags Database Flags Write Flags</p><h3>Data Structures</h3><p>struct MDB_val Generic structure used for passing keys and data in and out of the database.</p><h3>Typedefs</h3><pre><code>typedef unsigned int MDB_dbi
A handle for an individual database in the DB environment. typedef int MDB_cmp_func(const MDB_val *a, const MDB_val *b)
A callback function used to compare two keys in a database. typedef void MDB_rel_func(MDB_val *item, void *oldptr, void *newptr, void *relctx)
A callback function used to relocate a position-dependent data item in a fixed-address database.</code></pre><h2>Detailed Description</h2>
<p>OpenLDAP Lightning Memory-Mapped Database Manager.</p>

  <h2>struct MDB_val</h2>
<p>Generic structure used for passing keys and data in and out of the database.</p>
<p>Values returned from the database are valid only until a subsequent update operation, or the end of the transaction. Do not modify or free them, they commonly point into the database itself.</p>

<p>Key sizes must be between 1 and <b>mdb_env_get_maxkeysize()</b> inclusive. The same applies to data sizes in databases with the <b>MDB_DUPSORT</b> flag. Other data items can in theory be from 0 to 0xffffffff bytes long.</p>
<p> <br/> <b>Data Fields</b> <br/>
</p>
<p> <br/> size_t <b>mv_size</b> <br/> void * <b>mv_data</b> <br/> <br/>
</p> <h2>Typedef Documentation</h2> <h3>typedef void MDB_rel_func(<b>MDB_val</b> *item, void *oldptr, void *newptr, void *relctx)</h3>
<p>A callback function used to relocate a position-dependent data item in a fixed-address database. The <b>newptr</b> gives the item's desired address in the memory map, and <b>oldptr</b> gives its previous address. The item's actual data resides at the address in <b>item</b>. This callback is expected to walk through the fields of the record in <b>item</b> and modify any values based at the <b>oldptr</b> address to be relative to the <b>newptr</b> address.</p>
<p><b>Parameters</b></p>
<p><i>item</i> The item that is to be relocated.
<br/>
<i>oldptr</i> The previous address.
<br/>
<i>newptr</i> The new address to relocate to.
<br/>
<i>relctx</i> An application-provided context, set by <b>mdb_set_relctx()</b>.</p>
<p><b>Todo</b></p>
<p>This feature is currently unimplemented.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LMDB from the source code.</p>
