---
title: "mysql_info(3)"
name: "mysql_info"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql_info/"
description: "mysql_info – The mysql_info() function returns a string providing information about the last statement executed."
---

<h3>Name</h3>
<p>mysql_info - provides information about the last executed statement</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
const char * mysql_info(MYSQL * mysql);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>The mysql_info() function returns a string providing information about the last statement executed.</p> <h3>Parameter</h3>
<dl> 
<dt>•</dt> 
<dd>mysql - a connection identifier, which was previously allocated by <b>mysql_init(3)</b> and connected by <b>mysql_real_connect(3)</b>.</dd>
</dl> <h3>Notes</h3>
<p>Statements which do not fall into one of the preceding formats are not supported (e.g. SELECT). In these situations mysql_info() will return an empty string.</p> <h3>Return value</h3>
<p>Zero terminated information string. The information depends on statement type:</p>

<table> <tr style="border-bottom-style: solid;"> <td>Query type</td> <td>Example result string</td> </tr> <tr> <td>INSERT INTO...SELECT...</td> <td>Records: 100 Duplicates: 0 Warnings: 0</td> </tr> <tr> <td>INSERT INTO...VALUES (...),(...),(...)</td> <td>Records: 3 Duplicates: 0 Warnings: 0</td> </tr> <tr> <td>LOAD DATA INFILE</td> <td>Records: 1 Deleted: 0 Skipped: 0 Warnings: 0</td> </tr> <tr> <td>ALTER TABLE ...</td> <td>Records: 3 Duplicates: 0 Warnings: 0</td> </tr> <tr> <td>UPDATE ...</td> <td>Rows matched: 40 Changed: 40 Warnings: 0</td> </tr>
</table> <h3>See also</h3>
<dl> 
<dt>•</dt> 
<dd><b>mysql_affected_rows(3)</b></dd> 
<dt>•</dt> 
<dd><b>mysql_warning_count(3)</b></dd>
</dl>
