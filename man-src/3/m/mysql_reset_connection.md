---
title: "mysql_reset_connection(3)"
name: "mysql_reset_connection"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql_reset_connection/"
description: "mysql_reset_connection – Resets the current connection and clears session state."
---

<h3>Name</h3>
<p>mysql_reset_connection - Resets connection and clears session state</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
int mysql_reset_connection(MYSQL * mysql);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>Resets the current connection and clears session state. Similar to <b>mysql_change_user(3)</b> or <b>mariadb_reconnect(3)</b>, mysql_reset_connection() resets session status, but without disconnecting, opening, or reauthenticating.</p>
<p>On client side mysql_reset_connection() * clears pending or unprocessed result sets * clears status like affected_rows, info or last_insert_id * invalidates active prepared statements</p>
<p>On server side mysql_reset_connection() * drops temporary table(s) * rollbacks active transaction * resets autocommit mode * releases table locks * initializes session variables (and sets them to the value of corresponding global variables) * closes active prepared statements * clears user variables</p> <h3>Parameter</h3>
<dl> 
<dt>•</dt> 
<dd>mysql - a mysql handle, which was previously allocated by <b>mysql_init(3)</b> and connected by <b>mysql_real_connect(3)</b>.</dd>
</dl> <h3>Return value</h3>
<p>Returns zero on success, non zero if an error occurred.</p> <h3>History</h3>
<p>This function was added in MariaDB Connector/C 3.0.0.</p> <h3>See also</h3>
<dl> 
<dt>•</dt> 
<dd><b>mariadb_cancel(3)</b></dd> 
<dt>•</dt> 
<dd><b>mysql_kill(3)</b></dd>
</dl>
