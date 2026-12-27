---
title: "mariadb_dyncol_free(3)"
name: "mariadb_dyncol_free"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mariadb_dyncol_free/"
description: "mariadb_dyncol_free – Frees memory associated by the specified dynamic column"
---

<h3>Name</h3>
<p>mariadb_dyncol_free - Free memory inside packed blob</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mariadb_dyncol.h&gt;</b>
void mariadb_dyncol_free(DYNAMIC_COLUMN *str)
    </pre> </dd>
</dl> <h3>Description</h3>
<p>Frees memory associated by the specified dynamic column</p> <h3>Parameter</h3>
<dl> 
<dt>•</dt> 
<dd>*str - A pointer to a DYNAMIC_COLUMN structure</dd>
</dl> <h3>Notes</h3>
<dl> 
<dt>•</dt> 
<dd>mariadb_dyncol_free() doesn’t free the memory of the passed DYNAMIC_COLUMN structure but all memory of stored columns.</dd>
</dl> <h3>See also</h3>
<dl> 
<dt>•</dt> 
<dd><b>mariadb_dyncol_init(3)</b></dd>
</dl>
