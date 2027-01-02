---
title: "tdbc(3)"
name: "tdbc"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tdbc/"
description: "tdbc – Tcl Database Connectivity"
---

<p>tdbc – Tcl Database Connectivity</p> <h2>SYNOPSIS</h2>
<pre><code>package require tdbc 1.0
package require tdbc::driver version
tdbc::driver::connection create db ?-option value...?
</code></pre><h2>DESCRIPTION</h2>
<p>Tcl Database Connectivity (TDBC) is a common interface for Tcl programs to access SQL databases. It is implemented by a series of database <i>drivers</i>: separate modules, each of which adapts Tcl to the interface of one particular database system. All of the drivers implement a common series of commands for manipulating the database. These commands are all named dynamically, since they all represent objects in the database system. They include <b>connections,</b> which represent connections to a database; <b>statements,</b> which represent SQL statements, and <b>result sets,</b> which represent the sets of rows that result from executing statements. All of these have manual pages of their own, listed under <b>SEE ALSO</b>.</p>
<p>In addition, TDBC itself has a few service procedures that are chiefly of interest to driver writers. <b>SEE ALSO</b> also enumerates them.</p> <h2>SEE ALSO</h2>
<p>Tdbc_Init(3), tdbc::connection(3tcl), tdbc::mapSqlState(3tcl), tdbc::resultset(3tcl), tdbc::statement(3tcl), tdbc::tokenize(3tcl), tdbc::mysql(3tcl), tdbc::odbc(3tcl), tdbc::postgres(3tcl), tdbc::sqlite3(3tcl)</p> <h2>KEYWORDS</h2>
<p>TDBC, SQL, database, connectivity, connection, resultset, statement</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2008 by Kevin B. Kenny.</p>
