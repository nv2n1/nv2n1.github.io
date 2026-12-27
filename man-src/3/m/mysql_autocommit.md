---
title: "mysql_autocommit(3)"
name: "mysql_autocommit"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql_autocommit/"
description: "mysql_autocommit – Toggles autocommit mode on or off for the current database connection."
---

<h3>Name</h3>
<p>mysql_autocommit - Toggles autocommit mode</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
my_bool mysql_autocommit(MYSQL * mysql, my_bool auto_mode);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>Toggles autocommit mode on or off for the current database connection. Autocommit mode will be set if mode=1 or unset if mode=0.</p> <h3>Parameters:</h3>
<dl> 
<dt>•</dt> 
<dd>mysql is a connection identifier, which was previously allocated by <b>mysql_init(3)</b> and connected by <b>mysql_real_connect(3)</b>.</dd> 
<dt>•</dt> 
<dd>auto_mode - whether to turn autocommit on or not.</dd>
</dl> <h3>Notes</h3>
<dl> 
<dt>•</dt> 
<dd>Autocommit mode only affects operations on transactional table types. To determine the current state of autocommit mode use the SQL command SELECT @@autocommit or check the server status (see example below).</dd> 
<dt>•</dt> 
<dd>Be aware: the [mysql_rollback()}(mysql_rollback() function will not work if autocommit mode is switched on.</dd>
</dl> <h3>Examples</h3> <h3>SQL</h3>
<dl> 
 
<dd> <pre># Turn <b>off</b> autocommit
<b>SET</b> AUTOCOMMIT=0;
# Retrieve autocommit
<b>SELECT</b> @@autocommit;
+<i>--------------+</i>
| @@autocommit |
+<i>--------------+</i>
|            0 |
+<i>--------------+</i>
    </pre> </dd>
</dl> <h3>MariaDB Connector/C</h3>
<dl> 
 
<dd> <pre>static int test_autocommit(MYSQL *mysql)
{
  int rc;
  unsigned int server_status;
  
  <i>/* Turn autocommit off */</i>
  rc= mysql_autocommit(mysql, 0);
  <b>if</b> (rc)
    <b>return</b> rc; <i>/* Error */</i>
  <i>/* If autocommit = 0 succeeded, the last OK packet updated the server status */</i>
  rc= mariadb_get_infov(mysql, MARIADB_CONNECTION_SERVER_STATUS, &amp;server_status);
  <b>if</b> (rc)
    <b>return</b> rc; <i>/* Error */</i>
  <b>if</b> (server_status &amp; SERVER_STATUS_AUTOCOMMIT)
  {
    printf(&quot;Error: autocommit is on\n&quot;);
    <b>return</b> 1;
  }
  printf(&quot;OK: autocommit is off\n&quot;);
  <b>return</b> 0;
}
    </pre> </dd>
</dl>
