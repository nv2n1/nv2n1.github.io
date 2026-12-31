---

title: "iusql(1)"
name: "iusql"
section: "1"
letter: "i"
url: "/docs/linux/man/1-iusql/"
description: "isql, iusql – unixODBC interactive SQL command-line tools"
---

<p>isql, iusql – unixODBC interactive SQL command-line tools</p>
 <h2>SYNOPSIS</h2>
<p>isql DSN [USER [PASSWORD]] [options]</p><p>iusql DSN [USER [PASSWORD]] [options]</p><p>iusql "ConnectionString" [options]</p><h2>DESCRIPTION</h2>
<p><b>isql</b> and <b>iusql</b> are command-line tools allowing users to execute SQL interactively or in batches.</p>
<p>The tools provide several useful features, including an option to generate output wrapped in an HTML table.</p>
<p><b>iusql</b> is the same as <b>isql</b> but includes built-in Unicode support. Some data sources only work with <b>iusql</b>. An important difference between the two tools is that <b>isql</b> connects using SQLConnect and <b>iusql</b> connects using SQLDriverConnect.</p>
 <h2>ARGUMENTS</h2>
<dl> 
<dt><b>DSN</b></dt> 
<dd>The Data Source Name (DSN) used to connect to the SQL database. unixODBC looks for the specified DSN in /etc/odbc.ini and $HOME/.odbc.ini, with the latter taking precedence. <p>When searching the configuration files, unixODBC looks for a bare name. If the DSN begins with a semicolon, it is treated as a connection string. The connection string can contain a DSN and/or other semicolon-separated parameters.</p>  </dd> 
<dt><b>USER</b></dt> 
<dd>Specifies the database user or role under which the connection should be made. <p>This parameter overrides any <b>UID</b> specified in the data source configuration files.</p>  </dd> 
<dt><b>PASSWORD</b></dt> 
<dd>Password required to access the database for the specified <b>USER</b>. <p>This parameter overrides any <b>PASSWORD</b> specified in the data source configuration files.</p> <p>When using <b>iusql</b>, passwords containing semicolons should be escaped with braces (curly brackets) and terminated with a semicolon. Refer to the Examples section below for syntax.</p>  </dd> 
<dt><b>&quot;ConnectionString&quot;</b></dt> 
<dd>A connection string starting with DSN=, DRIVER= or FILEDSN= will be passed unchanged to SQLDriverConnect. This option allows for the use of more complex syntax in a connection string than would otherwise be possible by just using DSN, UID and PWD. <p>It also (and this was the main reason for its inclusion) allows passwords to contain semicolons without having to add complex escape syntax to the existing code.</p>  </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b></dt> 
<dd>Run 'isql' in non-interactive batch mode. In this mode, 'isql' processes from standard input, expecting one SQL command per line.  </dd> 
<dt><b>-d</b><i>DELIMITER</i></dt> 
<dd>Delimit columns with the specified <i>delimiter</i>.  </dd> 
<dt><b>-x</b><i>HEX</i></dt> 
<dd>Delimit columns with the character represented in hexadecimal by <i>HEX</i>. The hexadecimal code must be in the format 0xNN (e.g. 0x09 for the TAB character).  </dd> 
<dt><b>-w</b></dt> 
<dd>Format the result as an HTML table.  </dd> 
<dt><b>-c</b></dt> 
<dd>Output the names of the columns on the first row. This option can only be used with the <b>-d</b> or <b>-x</b> options.  </dd> 
<dt><b>-m</b><i>NUM</i></dt> 
<dd>Limit the column display width to <i>NUM</i> characters.  </dd> 
<dt><b>-l</b><i>LOCALE</i></dt> 
<dd>Set the character locale to <i>LOCALE</i>.  </dd> 
<dt><b>-q</b></dt> 
<dd>Wrap the character fields in double quotes.  </dd> 
<dt><b>-3</b></dt> 
<dd>Use calls from ODBC version 3.  </dd> 
<dt><b>-n</b></dt> 
<dd>Process multiple lines of SQL, terminated with the GO command.  </dd> 
<dt><b>-e</b></dt> 
<dd>Use SQLExecDirect instead of Prepare.  </dd> 
<dt><b>-k</b></dt> 
<dd>Use SQLDriverConnect.  </dd> 
<dt><b>-v</b></dt> 
<dd>Enable verbose mode, fully describing all errors. This option is useful for debugging.  </dd> 
<dt><b>-i</b></dt> 
<dd>Enable noverbose mode, the help text gone but does not disable prompts like the -b option.  </dd> 
<dt><b>--version</b></dt> 
<dd>Display the program version.  </dd> 
<dt><b>-L</b><i>NUM</i></dt> 
<dd>Set the maximum number of characters displayed from a character field to <i>NUM</i>. The default value is 300 characters.  </dd>
</dl> <h2>COMMANDS</h2>
<p>This section briefly describes some <b>isql</b> and <b>iusql</b> run-time commands.</p>
<p><b>help</b></p>
<p>List all tables in the database.</p>
<p><b>help <i>table</i></b></p>
<p>List all columns in the <i>table</i>.</p>
<p><b>help help</b></p>
<p>List all help options.</p>
 <h2>EXAMPLES</h2>
<dl> 
<dt>A bare DSN:</dt> 
<dd>  <pre>$ iusql WebDB MyID MyPWD -w -b &lt; My.sql</pre> <p>Connects to the WebDB DSN as user MyID with password MyPWD, then executes the commands in the My.sql file and returns the results wrapped in an HTML table.</p> <p>Each line in My.sql must only contain one SQL command, except for the last line, which must be blank (unless the <b>-n</b> option is specified).</p>  </dd> 
<dt>A DSN in a connection string:</dt> 
<dd> <p>Note the leading semicolon on the connection string.</p>  <pre>$ iusql &quot;;DSN=WebDB&quot; MyID MyPWD -w -b &lt; My.sql</pre> <p>Options in the DSN may be overridden in the connection string:</p>  <pre>$ iusql &quot;;DSN=WebDB;Driver=PostgreSQL ODBC;UID=MyID;PASSWORD=secret;Debug=1;CommLog=1&quot; -v</pre>  </dd> 
<dt>A string DSN:</dt> 
<dd> <p>A string DSN may be provided in its entirety, with no file DSN reference at all:</p>  <pre>$ iusql &quot;;Driver=PostgreSQL Unicode;UID=MyID;PASSWORD=secret&quot; -v</pre>  </dd> 
<dt>A password containing a semicolon (<b>iusql</b>):</dt> 
<dd>  <pre>$ iusql WebDB MyID '{My;PWD};'</pre>  <pre>$ iusql 'DSN=WebDB;UID=MyID;PWD={My;PWD};'</pre>  </dd>
</dl> <h2>TROUBLESHOOTING</h2>
<dl> 
<dt>Cryptic error messages</dt> 
<dd> <p>Re-run <b>isql</b> or <b>iusql</b> with the <b>-v</b> flag to get more information from errors, and/or enable <b>Trace</b> mode in <b>odbcinst.ini</b>.</p>  </dd> 
<dt>Missing driver definition</dt> 
<dd> <p>Check that the driver name specified by the <b>Driver</b> entry in the <b>odbc.ini</b> data-source definition is present in <b>odbcinst.ini</b> and exactly matches the odbcinst.ini <i>[section name]</i>.</p>  </dd> 
<dt>Unloadable or incompatible driver</dt> 
<dd> <p>If the ODBC driver is properly specified for the data source, it is possible that the driver is not loadable. Check for mix-ups between Unicode and ANSI drivers, and verify the driver paths in the odbcinst.ini <i>[section name]</i>.</p>  </dd> 
<dt>Unicode data sources with ANSI clients</dt> 
<dd> <p>Some data sources are Unicode-only and require the use of <b>iusql</b>. If <b>isql</b> reports</p> <pre>  [IM002][unixODBC][Driver Manager]Data source name not found and no default driver specified
  [ISQL]ERROR: Could not SQLConnect</pre> but the data source and driver required are listed by <pre>  odbcinst -q -d</pre> and <pre>  odbcinst -q -s</pre> then try <b>iusql</b>.  </dd>
</dl> <h2>FILES</h2>
<p><i>/etc/odbc.ini</i></p>
<p>Configuration file containing system-wide Data Source Name (DSN) definitions. See <b><a href="/docs/linux/man/5-odbc-ini/">odbc.ini</a></b>(5) for more information.</p>
<p><i>$HOME/.odbc.ini</i></p>
<p>Configuration file containing user-specific Data Source Name (DSN) definitions. See <b><a href="/docs/linux/man/5-odbc-ini/">odbc.ini</a></b>(5) for more information.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-unixodbc/">unixODBC</a></b>(7), <b><a href="/docs/linux/man/1-odbcinst/">odbcinst</a></b>(1), <b><a href="/docs/linux/man/5-odbc-ini/">odbc.ini</a></b>(5)</p>
<p>&quot;The <i>unixODBC</i><b> Administrator Manual (HTML)</b>&quot;</p>
 <h2>AUTHORS</h2>
<p>The authors of unixODBC are Peter Harvey &lt;<i>pharvey@codebydesign.com</i>&gt; and Nick Gorham &lt;<i>nick@lurcher.org</i>&gt;.</p>
<p>For a full list of contributors, refer to the <i>AUTHORS</i> file.</p>
 <h2>COPYRIGHT</h2>
<p>unixODBC is licensed under the GNU Lesser General Public License. For details about the license, see the <i>COPYING</i> file.</p>
