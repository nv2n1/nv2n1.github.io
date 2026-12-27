---
title: "mariadb_dyncol_exists_named(3)"
name: "mariadb_dyncol_exists_named"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mariadb_dyncol_exists_named/"
description: "mariadb_dyncol_exists_named – Checks if a column with the specified column key exists."
---

<h3>Name</h3>
<p>mariadb_dyncol_exists_named - Check if column with given name exists.</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre><b>enum</b> enum_dyncol_func_result
mariadb_dyncol_exists_named(DYNAMIC_COLUMN *str, 
                            MYSQL_LEX_STRING *column_key);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>Checks if a column with the specified column key exists.</p> <h3>Parameter</h3>
<dl> 
<dt>•</dt> 
<dd>*str - Dynamic column</dd> 
<dt>•</dt> 
<dd>*column_key - The column key to search for</dd>
</dl> <h3>Return value</h3>
<p>Returns ER_DYNCOL_YES if a column with given key exists, ER_DYNCOL_NO if no column exists or error.</p> <h3>See also</h3>
<dl> 
<dt>•</dt> 
<dd>mariadb_dyncol_exists_num</dd> 
<dt>•</dt> 
<dd>Dynamic Column Error Codes</dd>
</dl>
