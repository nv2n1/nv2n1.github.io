---
title: "mariadb_dyncol_create_many_named(3)"
name: "mariadb_dyncol_create_many_named"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mariadb_dyncol_create_many_named/"
description: "mariadb_dyncol_create_many_named – Create a dynamic column from arrays of values and names."
---

<h3>Name</h3>
<p>mariadb_dyncol_create_many_named - Creates a dynamic column with named keys</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mariadb_dyncol.h&gt;</b>
<b>enum</b> enum_dyncol_func_result
mariadb_dyncol_create_many_named(DYNAMIC_COLUMN *str,
                                 uint column_count,
                                 MYSQL_LEX_STRING *column_keys,
                                 DYNAMIC_COLUMN_VALUE *values,
                                 my_bool new_string);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>Create a dynamic column from arrays of values and names.</p> <h3>Parameter</h3>
<dl> 
<dt>•</dt> 
<dd>*str - A pointer to a dynamic column structure</dd> 
<dt>•</dt> 
<dd>column_count - number of columns</dd> 
<dt>•</dt> 
<dd>*column_keys - an array of column keys</dd> 
<dt>•</dt> 
<dd>*values - an array of values</dd> 
<dt>•</dt> 
<dd>new_string - if set str will be reinitialized (not freed) before usage</dd>
</dl> <h3>Return value</h3>
<p>Returns ER_DYNCOL_OK on success, otherwise error.</p> <h3>Notes</h3>
<dl> 
<dt>•</dt> 
<dd>To delete, update or insert new columns into an existing dynamic column use mariadb_dyncol_update_many_named function</dd>
</dl> <h3>See also</h3>
<dl> 
<dt>•</dt> 
<dd>mariadb_dyncol_create_many_num</dd> 
<dt>•</dt> 
<dd>mariadb_dyncol_update_many_named</dd> 
<dt>•</dt> 
<dd>Dynamic Column Error Codes</dd>
</dl>
