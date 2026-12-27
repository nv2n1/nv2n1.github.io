---
title: "mariadb_dyncol_column_count(3)"
name: "mariadb_dyncol_column_count"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mariadb_dyncol_column_count/"
description: "mariadb_dyncol_column_count – Gets the number of columnns in a dynamic column blob."
---

<h3>Name</h3>
<p>mariadb_dyncol_column_count - Get number of columns in dynamic column blob ## Synopsis</p>
<dl> 
 
<dd> <pre>#include <b>&lt;mariadb_dyncol.h&gt;</b>
<b>enum</b> enum_dyncol_func_result
mariadb_dyncol_column_count(DYNAMIC_COLUMN *str,
                            unsigned int *column_count);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>Gets the number of columnns in a dynamic column blob.</p> <h3>Parameter</h3>
<dl> 
<dt>•</dt> 
<dd>*str - A pointer to a DYNAMIC_COLUMN structure</dd> 
<dt>•</dt> 
<dd>column_count - An unsigned integer pointer where the number of columns will be stored.</dd>
</dl> <h3>Return value</h3>
<p>Returns ER_DYNCOL_OK on success, otherwise error.</p> <h3>Notes</h3>
<dl> 
<dt>•</dt> 
<dd>mariadb_dyncol_column_count() doesn’t count NULL values.</dd>
</dl> <h3>See also</h3>
<dl> 
<dt>•</dt> 
<dd>Dynamic Column Error Codes</dd>
</dl>
