---
title: "mysql_change_user(3)"
name: "mysql_change_user"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql_change_user/"
description: "mysql_change_user – Changes the user and default database of the current connection."
---

<h3>Name</h3>
<p>mysql_change_user - changes user and default database</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
my_bool mysql_change_user(MYSQL * mysql,
                          const char * user,
                          const char * passwd,
                          const char * db);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>Changes the user and default database of the current connection.</p>
<p>In order to successfully change users a valid username and password parameters must be provided and that user must have sufficient permissions to access the desired database. If for any reason authorization fails, the current user authentication will remain.</p> <h3>Parameters</h3>
<dl> 
<dt>•</dt> 
<dd>mysql is a connection identifier, which was previously allocated by <b>mysql_init(3)</b> and connected by <b>mysql_real_connect(3)</b>.</dd> 
<dt>•</dt> 
<dd>user - the user name for server authentication</dd> 
<dt>•</dt> 
<dd>passwd - the password for server authentication</dd> 
<dt>•</dt> 
<dd>db - the default database. If desired, the NULL value may be passed resulting in only changing the user and not selecting a database. To select a database in this case use the <b>mysql_select_db(3)</b> function.</dd>
</dl> <h3>Notes</h3>
<dl> 
<dt>•</dt> 
<dd>mysql_change_user will always cause the current database connection to behave as if was a completely new database connection, regardless of if the operation was completed successfully. This reset includes performing a rollback on any active transactions, closing all temporary tables, and unlocking all locked tables.</dd> 
<dt>•</dt> 
<dd>To prevent denial of service and brute-force attacks the server will block the connection if mysql_change_user() failed three times in a row</dd>
</dl> <h3>Return value</h3>
<p>Returns zero on success, nonzero if an error occurred.</p> <h3>See also</h3>
<dl> 
<dt>•</dt> 
<dd><b>mysql_real_connect(3)</b></dd> 
<dt>•</dt> 
<dd><b>mysql_select_db(3)</b></dd>
</dl>
