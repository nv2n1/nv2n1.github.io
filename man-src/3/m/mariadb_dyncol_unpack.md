---
title: "mariadb_dyncol_unpack(3)"
name: "mariadb_dyncol_unpack"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mariadb_dyncol_unpack/"
description: "mariadb_dyncol_unpack – The mariadb_dyncol_unpack() function extracts all keys and values of a dynamic column."
---

<h3>Name</h3>
<p>mariadb_dyncol_unpack - extracts keys and values of all columns</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mariadb_dyncol.h&gt;</b>
<b>enum</b> enum_dyncol_func_result
mariadb_dyncol_unpack(DYNAMIC_COLUMN *str,
                      uint *column_count,
                      MYSQL_LEX_STRING **column_keys,
                      DYNAMIC_COLUMN_VALUE **values);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>The mariadb_dyncol_unpack() function extracts all keys and values of a dynamic column.</p> <h3>Parameter</h3>
<dl> 
<dt>•</dt> 
<dd>str - Pointer to a DYNAMIC_COLUMN structure</dd> 
<dt>•</dt> 
<dd>column count - Pointer to an unsigned integer which will receive the number of columns</dd> 
<dt>•</dt> 
<dd>column_keys - Pointer of an array of MYSQL_LEX_STRING structures, which will contain the column keys</dd> 
<dt>•</dt> 
<dd>values - Pointer of an array of DYNAMIC_COLUMN_VALUE structures, which will contain the values.</dd>
</dl> <h3>Return value</h3>
<p>Returns ER_DYNCOL_OK on success, otherwise an error.</p> <h3>Notes</h3>
<dl> 
<dt>•</dt> 
<dd>The column_keys and values arrays will be allocated by mariadb_dyncol_unpack() and must be freed by application.</dd>
</dl> <h3>See also</h3>
<dl> 
<dt>•</dt> 
<dd><b>mariadb_dyncol_get(3)</b></dd> 
<dt>•</dt> 
<dd><b>mariadb_dyncol_list(3)</b></dd>
</dl>
