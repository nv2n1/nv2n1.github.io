---
title: "mariadb_dyncol_column_cmp_named(3)"
name: "mariadb_dyncol_column_cmp_named"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mariadb_dyncol_column_cmp_named/"
description: "mariadb_dyncol_column_cmp_named – Compares two dynamic column keys represented as a pointer to a MYSQL_LEX_STRING structure."
---

<h3>Name</h3>
<p>mariadb_dyncol_column_cmp_named - Compare two column names</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mariadb_dyncol.h&gt;</b>
int mariadb_dyncol_column_cmp_named(const MYSQL_LEX_STRING *s1,
                                    const MYSQL_LEX_STRING *s2);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>Compares two dynamic column keys represented as a pointer to a MYSQL_LEX_STRING structure.</p> <h3>Parameter</h3>
<dl> 
<dt>•</dt> 
<dd>s1 - First key</dd> 
<dt>•</dt> 
<dd>s2 - Second key</dd>
</dl> <h3>Return value</h3>
<p>Returns an integer less than, equal to, or greater than zero if the first bytes of s1 is found, respectively, to be less than, to match, or be greater than the first bytes of s2.</p>
