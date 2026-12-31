---
title: "wdb_keys(3)"
name: "wdb_keys"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wdb_keys/"
description: "wdb_keys – return the key and column for the current database (clearsilver)"
---

<p>wdb_keys – return the key and column for the current database (clearsilver)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;util/wdb.h&gt;
NEOERR * wdb_keys (WDB *wdb, char **primary_key, ULIST **data);</code></pre><h2>ARGUMENTS</h2>
<p>wdb - open database</p>
 <h2>DESCRIPTION</h2>
<p>this function returns the key and column names for the current database</p>
 <h2>RETURN VALUE</h2>
<p>primary_key - pointer to the primary key <br/> data - pointer to a ULIST of the columns. <br/> both of these are allocated structures, you can clear data <br/> with uListDestroy (data, ULIST_FREE)</p>
 <h2>SEE ALSO</h2>
<p><b>wdb_destroy</b>(3), <b>wdbr_delete</b>(3), <b>wdb_update</b>(3), <b>wdbr_dump</b>(3), <b>wdb_save</b>(3), <b>wdbr_create</b>(3), <b>wdbr_destroy</b>(3), <b>wdb_attr_set</b>(3), <b>wdb_attr_next</b>(3), <b>wdb_open</b>(3), <b>wdb_column_exchange</b>(3), <b>wdbr_set</b>(3), <b>wdb_column_insert</b>(3), <b>wdbr_save</b>(3), <b>wdbr_next</b>(3), <b><a href="/docs/linux/man/3-wdb_keys/">wdb_keys</a></b>(3), <b>wdb_column_delete</b>(3), <b>wdbc_create</b>(3), <b>wdbr_get</b>(3), <b>wdb_attr_get</b>(3), <b>wdbr_find</b>(3), <b>wdbr_lookup</b>(3), <b>wdb_create</b>(3), <b>wdbc_destroy</b>(3), <b>wdb_column_update</b></p>
