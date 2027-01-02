---
title: "mdb_todo(3)"
name: "mdb_todo"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mdb_todo/"
description: "todo – Todo List"
---

<p>todo – Todo List</p>

<dl> 
<dt><b>Global </b><b>MDB_rel_func</b><b> (</b><b>MDB_val</b><b> *item, void *oldptr, void *newptr, void *relctx)</b></dt> 
 
 
<dd>This feature is currently unimplemented.  </dd> 
<dt><b>Global </b><b>mdb_set_relfunc</b><b> (</b><b>MDB_txn</b><b> *txn, </b><b>MDB_dbi</b><b> dbi, </b><b>MDB_rel_func</b><b> *rel)</b></dt> 
 
 
<dd>The relocation function is called whenever it is necessary to move the data of an item to a different position in the database (e.g. through tree balancing operations, shifts as a result of adds or deletes, etc.). It is intended to allow address/position-dependent data items to be stored in a database in an environment opened with the <b>MDB_FIXEDMAP</b> option. Currently the relocation feature is unimplemented and setting this function has no effect.  </dd>
</dl>
