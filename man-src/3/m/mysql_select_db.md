---
title: "mysql_select_db(3)"
name: "mysql_select_db"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql_select_db/"
description: "mysql_select_db – Selects a database as default."
---

<h3>Name</h3>
<p>mysql_select_db - selects a database as default</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
int mysql_select_db(MYSQL * mysql,
                    const char * db);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>Selects a database as default. Returns zero on success, non-zero on failure</p> <h3>Parameters</h3>
<dl> 
<dt>•</dt> 
<dd>mysql is a connection identifier, which was previously allocated by <b>mysql_init(3)</b> and connected by <b>mysql_real_connect(3)</b>.</dd> 
<dt>•</dt> 
<dd>db - the default database name</dd>
</dl> <h3>Notes</h3>
<dl> 
<dt>•</dt> 
<dd>To retrieve the name of the default database either execute the SQL command SELECT DATABASE() or retrieve the value via <b>mariadb_get_infov(3)</b> API function.</dd> 
<dt>•</dt> 
<dd>The default database can also be set by the db parameter in <b>mysql_real_connect(3)</b>.</dd>
</dl> <h3>Examples</h3> <h3>SQL</h3>
<dl> 
 
<dd> <pre># <b>switch</b> <b>to</b> <b>default</b> <b>database</b> test
<b>USE</b> test;
# <b>check</b> <b>default</b> <b>database</b>
<b>SELECT</b> <b>DATABASE</b>();
+<i>------------+</i>
| <b>database</b>() |
+<i>------------+</i>
| test       |
+<i>------------+</i>
    </pre> </dd>
</dl> <h3>MariadDB Connector/C</h3>
<dl> 
 
<dd> <pre>static int set_default_db(MYSQL *mysql)
{
  int rc;
  char *default_db;
  <i>/* change default database to test */</i>
  rc= mysql_select_db(mysql, &quot;test&quot;);
  <b>if</b> (rc)
    <b>return</b> rc;  <i>/* Error */</i>
  <i>/* get the default database */</i>
  rc= mariadb_get_infov(mysql, MARIADB_CONNECTION_SCHEMA, &amp;default_db);
  <b>if</b> (rc)
    <b>return</b> rc; <i>/* Error */</i>
  <b>if</b> (strcmp(&quot;test&quot;, default_db) != NULL)
  {
    printf(&quot;Wrong default database\n&quot;);
    <b>return</b> 1;
  }
  printf(&quot;Default database: %s&quot;, default_db);
  <b>return</b> 0;
}
    </pre> </dd>
</dl> <h3>See also</h3>
<p><b>mysql_real_connect(3)</b></p>
