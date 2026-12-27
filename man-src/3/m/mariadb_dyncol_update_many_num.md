---
title: "mariadb_dyncol_update_many_num(3)"
name: "mariadb_dyncol_update_many_num"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mariadb_dyncol_update_many_num/"
description: "mariadb_dyncol_update_many_num – Add, delete or update columns in a dynamic column with a numeric key."
---

<h3>Name</h3>
<p>mariadb_dyncol_update_many_num - Update, insert or delete values in a dynamic column using numeric keys</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mariadb_dyncol.h&gt;</b>
<b>enum</b> enum_dyncol_func_result
mariadb_dyncol_update_many_num(DYNAMIC_COLUMN *str,
                               uint column_count,
                               uint *column_keys,
                               DYNAMIC_COLUMN_VALUE *values)
    </pre> </dd>
</dl> <h3>Description</h3>
<p>Add, delete or update columns in a dynamic column with a numeric key.</p> <h3>Parameter</h3>
<dl> 
<dt>•</dt> 
<dd>*str - A pointer to a dynamic column structure</dd> 
<dt>•</dt> 
<dd>column_count - number of columns</dd> 
<dt>•</dt> 
<dd>*column_keys - an array of column keys</dd> 
<dt>•</dt> 
<dd>*values - an array of values</dd>
</dl> <h3>Return value</h3>
<p>Returns ER_DYNCOL_OK on success, otherwise error.</p> <h3>Notes</h3>
<dl> 
<dt>•</dt> 
<dd>To delete a column, update its value to a “non-value” of type DYN_COL_NULL</dd>
</dl> <h3>See also</h3>
<dl> 
<dt>•</dt> 
<dd>mariadb_dyncol_create_many_num</dd> 
<dt>•</dt> 
<dd>mariadb_dyncol_update_many_named</dd> 
<dt>•</dt> 
<dd>Dynamic Column Error Codes</dd>
</dl>
