---
title: "mariadb_dyncol_check(3)"
name: "mariadb_dyncol_check"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mariadb_dyncol_check/"
description: "mariadb_dyncol_check – The function mariadb_dyncol_check() checks if a dynamic column has correct format."
---

<h3>Name</h3>
<p>mariadb_dyncol_check - Checks if a dynamic column has correct format</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mariadb_dyncol.h&gt;</b>
<b>enum</b> enum_dyncol_func_result
mariadb_dyncol_check(DYNAMIC_COLUMN *str);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>The function mariadb_dyncol_check() checks if a dynamic column has correct format. This can be used e.g. to check if a blob contains a dynamic column.</p> <h3>Parameter</h3>
<dl> 
<dt>•</dt> 
<dd>str- pointer to a DYNAMIC_COLUMN structure.</dd>
</dl> <h3>Return value</h3>
<p>Returns ER_DYNCOL_OK if the dynamic column has correct format, otherwise ER_DYNCOL_FORMAT.</p> <h3>See also</h3>
<dl> 
<dt>•</dt> 
<dd><b>mariadb_dyncol_count(3)</b></dd>
</dl>
