---
title: "mariadb_dyncol_exists_num(3)"
name: "mariadb_dyncol_exists_num"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mariadb_dyncol_exists_num/"
description: "mariadb_dyncol_exists_num – Checks if a column with the specified column key exists."
---

<h3>Name</h3>
<p>mariadb_dyncol_exists_num - Check if column with given number exists.</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre><b>enum</b> enum_dyncol_func_result
mariadb_dyncol_exists_num(DYNAMIC_COLUMN *str, 
                          uint column_number);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>Checks if a column with the specified column key exists.</p> <h3>Parameter</h3>
<dl> 
<dt>•</dt> 
<dd>*str - Dynamic column</dd> 
<dt>•</dt> 
<dd>column_number - The column number to search for</dd>
</dl> <h3>Return value</h3>
<p>Returns ER_DYNCOL_YES if a column with given number exists, ER_DYNCOL_NO if no column exists or error.</p> <h3>See also</h3>
<dl> 
<dt>•</dt> 
<dd>mariadb_dyncol_exists_named</dd> 
<dt>•</dt> 
<dd>Dynamic Column Error Codes</dd>
</dl>
