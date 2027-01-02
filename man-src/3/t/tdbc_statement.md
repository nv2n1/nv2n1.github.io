---
title: "tdbc_statement(3)"
name: "tdbc_statement"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tdbc_statement/"
description: "tdbc::statement – TDBC statement object"
---

<p>tdbc::statement – TDBC statement object</p> <h2>SYNOPSIS</h2>
<pre><code>package require tdbc 1.0
package require tdbc::driver version
tdbc::driver::connection create db ?-option value...?
set stmt [db prepare sql-code]
set stmt [db preparecall call]
$stmt params
$stmt paramtype ?direction? type ?precision? ?scale?
$stmt execute ?dict?
$stmt resultsets</code></pre><p>$stmt allrows ?-as lists|dicts? ?-columnsvariable name? ?--? ?dict $stmt foreach ?-as lists|dicts? ?-columnsvariable name? ?--? varName ?dict? script $stmt close</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>Every database driver for TDBC (Tcl DataBase Connectivity) implements a <i>statement</i> object that represents a SQL statement in a database. Instances of this object are created by executing the <b>prepare</b> or <b>preparecall</b> object command on a database connection.</p>
<p>The <b>prepare</b> object command against the connection accepts arbitrary SQL code to be executed against the database. The SQL code may contain <i>bound</i> <i>variables</i>, which are strings of alphanumeric characters or underscores (the first character of the string may not be numeric), prefixed with a colon (<b>:</b>). If a bound variable appears in the SQL statement, and is not in a string set off by single or double quotes, nor in a comment introduced by <b>--</b>, it becomes a value that is substituted when the statement is executed. A bound variable becomes a single value (string or numeric) in the resulting statement. <i>Drivers are responsible for ensuring that the mechanism</i> <i>for binding variables prevents SQL injection.</i></p>
<p>The <b>preparecall</b> object command against the connection accepts a stylized statement in the form:</p>
 <pre><i>procname</i> <b>(</b>?<b>:</b><i>varname</i>? ?<b>,:</b><i>varname</i>...?<b>)</b></pre> <p>or</p>
 <pre><i>varname</i> <b>=</b> <i>procname</i> <b>(</b>?<b>:</b><i>varname</i>? ?<b>,:</b><i>varname</i>...?<b>)</b></pre> <p>This statement represents a call to a stored procedure <i>procname</i> in the database. The variable name to the left of the equal sign (if present), and all variable names that are parameters inside parentheses, become bound variables.</p>
<p>The <b>params</b> method against a statement object enumerates the bound variables that appear in the statement. The result returned from the <b>params</b> method is a dictionary whose keys are the names of bound variables (listed in the order in which the variables first appear in the statement), and whose values are dictionaries. The subdictionaries include at least the following keys (database drivers may add additional keys that are not in this list).</p>
<dl> 
<dt><b>direction</b></dt> 
<dd>Contains one of the keywords, <b>in</b>, <b>out</b> or <b>inout</b> according to whether the variable is an input to or output from the statement. Only stored procedure calls will have <b>out</b> or <b>inout</b> parameters.</dd> 
<dt><b>type</b></dt> 
<dd>Contains the data type of the column, and will generally be chosen from the set, <b>bigint</b>, <b>binary</b>, <b>bit</b>, <b>char</b>, <b>date</b>, <b>decimal</b>, <b>double</b>, <b>float</b>, <b>integer</b>, <b>longvarbinary</b>, <b>longvarchar</b>, <b>numeric</b>, <b>real</b>, <b>time</b>, <b>timestamp</b>, <b>smallint</b>, <b>tinyint</b>, <b>varbinary</b>, and <b>varchar</b>. (If the variable has a type that cannot be represented as one of the above, <b>type</b> will contain a driver-dependent description of the type.)</dd> 
<dt><b>precision</b></dt> 
<dd>Contains the precision of the column in bits, decimal digits, or the width in characters, according to the type.</dd> 
<dt><b>scale</b></dt> 
<dd>Contains the scale of the column (the number of digits after the radix point), for types that support the concept.</dd> 
<dt><b>nullable</b></dt> 
<dd>Contains 1 if the column can contain NULL values, and 0 otherwise.</dd>
</dl>
<p>The <b>paramtype</b> object command allows the script to specify the type and direction of parameter transmission of a variable in a statement. (Some databases provide no method to determine this information automatically and place the burden on the caller to do so.) The <i>direction</i>, <i>type</i>, <i>precision</i>, <i>scale</i>, and <i>nullable</i> arguments have the same meaning as the corresponding dictionary values in the <b>params</b> object command.</p>
<p>The <b>execute</b> object command executes the statement. Prior to executing the statement, values are provided for the bound variables that appear in it. If the <i>dict</i> parameter is supplied, it is searched for a key whose name matches the name of the bound variable. If the key is present, its value becomes the substituted variable. If not, the value of the substituted variable becomes a SQL NULL. If the <i>dict</i> parameter is <i>not</i> supplied, the <b>execute</b> object command searches for a variable in the caller's scope whose name matches the name of the bound variable. If one is found, its value becomes the bound variable's value. If none is found, the bound variable is assigned a SQL NULL as its value. Once substitution is finished, the resulting statement is executed. The return value is a result set object (see <b>tdbc::resultset</b> for details).</p>
<p>The <b>resultsets</b> method returns a list of all the result sets that have been returned by executing the statement and have not yet been closed.</p>
<p>The <b>allrows</b> object command executes the statement as with the <b>execute</b> object command, accepting an optional <i>dict</i> parameter giving bind variables. After executing the statement, it uses the <i>allrows</i> object command on the result set (see <b>tdbc::resultset</b>) to construct a list of the results. Finally, the result set is closed. The return value is the list of results.</p>
<p>The <b>foreach</b> object command executes the statement as with the <b>execute</b> object command, accepting an optional <i>dict</i> parameter giving bind variables. After executing the statement, it uses the <i>foreach</i> object command on the result set (see <b>tdbc::resultset</b>) to evaluate the given <i>script</i> for each row of the results. Finally, the result set is closed, even if the given <i>script</i> results in a <b>return</b>, an error, or an unusual return code.</p>
<p>The <b>close</b> object command removes a statement and any result sets that it has created. All system resources associated with the objects are freed.</p> <h2>EXAMPLES</h2>
<p>The following code would look up a telephone number in a directory, assuming an appropriate SQL schema:</p>
 <pre>package require tdbc::sqlite3
tdbc::sqlite3::connection create db phonebook.sqlite3
set statement [db prepare {
    select phone_num from directory
    where first_name = :firstname and last_name = :lastname
}]
set firstname Fred
set lastname Flintstone
$statement foreach row {
    puts [dict get $row phone_num]
}
$statement close
db close</pre> <h2>SEE ALSO</h2>
<p>encoding(3tcl), tdbc(3tcl), tdbc::connection(3tcl), tdbc::resultset(3tcl), tdbc::tokenize(3tcl)</p> <h2>KEYWORDS</h2>
<p>TDBC, SQL, database, connectivity, connection, resultset, statement, bound variable, stored procedure, call</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2008 by Kevin B. Kenny.</p>
