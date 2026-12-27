---
title: "mysql_free_result(3)"
name: "mysql_free_result"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql_free_result/"
description: "mysql_free_result – Frees the memory associated with a result set."
---

<h3>Name</h3>
<p>mysql_free_result - Frees result set</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
void mysql_free_result(MYSQL_RES * result);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>Frees the memory associated with a result set. Returns void.</p> <h3>Parameters</h3>
<dl> 
<dt>•</dt> 
<dd>result - a result set identifier returned by <b>mysql_store_result(3)</b> or <b>mysql_use_result(3)</b>.</dd>
</dl> <h3>Notes</h3>
<dl> 
<dt>•</dt> 
<dd>You should always free your result set with mysql_free_result() as soon it’s not needed anymore</dd> 
<dt>•</dt> 
<dd>Row values obtained by a prior <b>mysql_fetch_row(3)</b> call will become invalid after calling mysql_free_result().</dd>
</dl> <h3>See also</h3>
<dl> 
<dt>•</dt> 
<dd><b>mysql_store_result(3)</b></dd> 
<dt>•</dt> 
<dd><b>mysql_use_result(3)</b></dd>
</dl>
