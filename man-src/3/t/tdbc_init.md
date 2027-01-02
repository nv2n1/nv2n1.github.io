---
title: "Tdbc_Init(3)"
name: "tdbc_init"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tdbc_init/"
description: "Tdbc_Init, Tdbc_MapSqlState, Tdbc_TokenizeSql – C procedures to facilitate writing TDBC drivers"
---

<p>Tdbc_Init, Tdbc_MapSqlState, Tdbc_TokenizeSql – C procedures to facilitate writing TDBC drivers</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tdbc.h&gt;
int
Tdbc_Init(interp)
Tcl_Obj *
Tdbc_TokenizeSql(interp, sqlcode)
const char *
Tdbc_MapSqlState(state)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tcl_Interp <i>*interp</i> (in/out)</dt> 
<dd>Pointer to a Tcl interpreter.</dd> 
<dt>const char <i>*state</i> (in)</dt> 
<dd>Pointer to a character string containing a 'SQL state' from a database error.</dd> 
<dt>const char <i>*sqlcode</i> (in)</dt> 
<dd>Pointer to a character string containing a SQL statement.   </dd>
</dl> <h2>DESCRIPTION</h2>
<p>The TDBC library provides several C procedures that simplify writing a TDBC driver. They include a procedure that tokenizes a SQL statement, locating variables to be substituted, and a procedure that accepts a SQL state and returns an error class for the interpreter error information.</p>
<p><b>Tdbc_Init</b> must be invoked prior to any other TDBC call. It accepts a pointer to a Tcl interpreter, and arranges to load the TDBC library. It returns <b>TCL_OK</b> if the Tcl library was loaded successfully, and <b>TCL_ERROR</b> otherwise. If <b>TCL_ERROR</b> is returned, the interpreter's result contains the error message.</p>
<p><b>Tdbc_TokenizeSql</b> accepts a pointer to a Tcl interpreter, and a pointer to a character string containing one or more SQL statements. It tokenizes the SQL statements, and returns a pointer to a Tcl_Obj that contains a list of the tokens that make up the statement. Concatenating the tokens together will yield the original SQL code. The returned Tcl_Obj has a reference count of zero. The caller is responsible for managing the reference count as needed. See <b>TOKENS</b> below for a description of what may be in the returned list of tokens.</p>
<p><b>Tdbc_MapSqlState</b> accepts a pointer to a string, usually five characters long, that is the 'SQL state' that resulted from a database error. It returns a character string that is suitable for inclusion as the error class when constructing the error code for an error in a TDBC driver. (By convention, the error code is a list having at least four elements: &quot;<b>TDBC</b> <i>errorClass</i> <i>sqlstate</i> <i>driverName</i> <i>details...</i>&quot;.)</p> <h2>TOKENS</h2>
<p>Each token returned from <b>Tdbc_TokenizeSql</b> may be one of the following:</p>
<dl> 
<dt>[1]</dt> 
<dd>A bound variable, which begins with one of the characters '<b>:</b>', '<b>@</b>', or '<b>$</b>'. The remainder of the string is the variable name and will consist of alphanumeric characters and underscores. (The leading character will be be non-numeric.)</dd> 
<dt>[2]</dt> 
<dd>A semicolon that separates two SQL statements.</dd> 
<dt>[3]</dt> 
<dd>Something else in a SQL statement. The tokenizer does not attempt to parse SQL; it merely identifies bound variables (distinguishing them from similar strings appearing inside quotes or comments) and statement delimiters.</dd>
</dl> <h2>SEE ALSO</h2>
<p>tdbc(3tcl), tdbc::mapSqlState(3tcl), tdbc::tokenize(3tcl)</p> <h2>KEYWORDS</h2>
<p>TDBC, SQL, database, tokenize</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2009 by Kevin B. Kenny.</p>
