---
title: "tdbc_mapSqlState(3)"
name: "tdbc_mapsqlstate"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tdbc_mapsqlstate/"
description: "tdbc::mapSqlState – Map SQLSTATE to error class"
---

<p>tdbc::mapSqlState – Map SQLSTATE to error class</p> <h2>SYNOPSIS</h2>
<pre><code>package require tdbc 1.0
tdbc::mapSqlState sqlstate
</code></pre><h2>DESCRIPTION</h2>
<p>The <b>tdbc::mapSqlState</b> command accepts a string that is expected to be a five-character 'SQL state' as returned from a SQL database when an error occurs. It examines the first two characters of the string, and returns an error class as a human- and machine-readable name (for example, <b>FEATURE_NOT_SUPPORTED</b>, <b>DATA_EXCEPTION</b> or <b>INVALID_CURSOR_STATE</b>).</p>
<p>The TDBC specification requires database drivers to return a description of an error in the error code when an error occurs. The description is a string that has at least four elements: &quot;<b>TDBC</b> <i>errorClass</i> <i>sqlstate</i> <i>driverName</i> <i>details...</i>&quot;. The <b>tdbc::mapSqlState</b> command gives a convenient way for a TDBC driver to generate the <i>errorClass</i> element given the SQL state returned from a database.</p> <h2>SEE ALSO</h2>
<p>tdbc(3tcl), tdbc::tokenize, tdbc::connection(3tcl), tdbc::statement(3tcl), tdbc::resultset(3tcl)</p> <h2>KEYWORDS</h2>
<p>TDBC, SQL, database, state</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2009 by Kevin B. Kenny.</p>
