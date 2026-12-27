---
title: "mariadb_dyncol_list_num(3)"
name: "mariadb_dyncol_list_num"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mariadb_dyncol_list_num/"
description: "mariadb_dyncol_list_num – Lists the column numbers inside a dynamic column."
---

<h3>Name</h3>
<p>mariadb_dyncol_list_num - Lists numeric column keys in dynamic column</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mariadb_dyncol.h&gt;</b>
<b>enum</b> enum_dyncol_func_result
mariadb_dyncol_list_named(DYNAMIC_COLUMN *str,
                          uint *column_count,
                          uint **column_numbers);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>Lists the column numbers inside a dynamic column.</p> <h3>Parameter</h3>
<dl> 
<dt>•</dt> 
<dd>*str - Dynamic column</dd> 
<dt>•</dt> 
<dd>*column_count - A pointer to an unsigned integer which stores the number of columns</dd> 
<dt>•</dt> 
<dd>**column_numbers - A pointer to an array of column numbers, which stores the numbers</dd>
</dl> <h3>Return value</h3>
<p>Returns ER_DYNCOL_OK on success, otherwise error.</p> <h3>Notes</h3>
<dl> 
<dt>•</dt> 
<dd>The application program needs to free the allocated memory for column_count and column_numbers parameter.</dd>
</dl> <h3>See also</h3>
<dl> 
<dt>•</dt> 
<dd>mariadb_dyncol_list_named</dd> 
<dt>•</dt> 
<dd>mariadb_dyncol_list_json</dd>
</dl>
