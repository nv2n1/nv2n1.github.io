---

title: "mysql(1)"
name: "mysql"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mysql/"
description: "mariadb – the MariaDB command-line tool (mysql is now a symlink to mariadb)"
---

<p>mariadb – the MariaDB command-line tool (mysql is now a symlink to mariadb)</p> <h2>SYNOPSIS</h2>
<pre><code>mariadb [options] db_name</code></pre><h2>DESCRIPTION</h2>
<p><b>mariadb</b> is a simple SQL shell (with GNU readline capabilities). It supports interactive and non-interactive use. When used interactively, query results are presented in an ASCII-table format. When used non-interactively (for example, as a filter), the result is presented in tab-separated format. The output format can be changed using command options.</p>
<p>If you have problems due to insufficient memory for large result sets, use the <b>--quick</b> option. This forces <b>mariadb</b> to retrieve results from the server a row at a time rather than retrieving the entire result set and buffering it in memory before displaying it. This is done by returning the result set using the mariadb_use_result() C API function in the client/server library rather than mysql_store_result().</p>
<p>Using <b>mariadb</b> is very easy. Invoke it from the prompt of your command interpreter as follows:</p>
 <pre>shell&gt; <b>mariadb </b><b></b><i>db_name</i></pre> <p>Or:</p>
 <pre>shell&gt; <b>mariadb --user=</b><b></b><i>user_name</i><b> --password=</b><b></b><i>your_password</i><b> </b><b></b><i>db_name</i></pre> <p>Then type an SQL statement, end it with “;”, \g, or \G and press Enter.</p>
<p>Typing Control-C causes <b>mariadb</b> to attempt to kill the current statement. If this cannot be done, or Control-C is typed again before the statement is killed, <b>mariadb</b> exits.</p>
<p>You can execute SQL statements in a script file (batch file) like this:</p>
 <pre>shell&gt; <b>mariadb </b><b></b><i>db_name</i><b> &lt; </b><b></b><i>script.sql</i><b> &gt; </b><b></b><i>output.tab</i></pre> <h2>MARIADB OPTIONS</h2>
<p><b>mariadb</b> supports the following options, which can be specified on the command line or in the [mariadb], [client], [client-server] or [client-mariadb] option file groups. <b>mariadb</b> also supports the options for processing option files.</p>

<p>•<b>--help</b>, <b>-?</b>, <b>-I</b></p><p>Display a help message and exit.</p> 
<p>•<b>--abort-source-on-error</b></p><p>Abort 'source filename' operations in case of errors.</p> 
<p>•<b>--auto-rehash</b></p><p>Enable automatic rehashing. This option is on by default, which enables database, table, and column name completion. Use <b>--disable-auto-rehash</b>, <b>--no-auto-rehash</b>, or <b>--skip-auto-rehash</b> to disable rehashing. That causes <b>mariadb</b> to start faster, but you must issue the rehash command if you want to use name completion.</p>
<p>To complete a name, enter the first part and press Tab. If the name is unambiguous, <b>mariadb</b> completes it. Otherwise, you can press Tab again to see the possible names that begin with what you have typed so far. Completion does not occur if there is no default database.</p> 
<p>•<b>--auto-vertical-output</b></p><p>Automatically switch to vertical output mode if the result is wider than the terminal width.</p> 
<p>•<b>--batch</b>, <b>-B</b></p><p>Print results using tab as the column separator, with each row on a new line. With this option, <b>mariadb</b> does not use the history file.</p>
<p>Batch mode results in nontabular output format and escaping of special characters. Escaping may be disabled by using raw mode; see the description for the <b>--raw</b> option.</p> 
<p>•<b>--binary-mode</b></p><p>Binary mode allows certain character sequences to be processed as data that would otherwise be treated with a special meaning by the parser. Specifically, this switch turns off parsing of all client commands except \C and DELIMITER in non-interactive mode (i.e., when binary mode is combined with either 1) piped input, 2) the --batch mariadb option, or 3) the 'source' command). Also, in binary mode, occurrences of '\r\n' and ASCII '\0' are preserved within strings, whereas by default, '\r\n' is translated to '\n' and '\0' is disallowed in user input.</p> 
<p>•<b>--character-sets-dir=</b><b></b><i>path</i></p><p>The directory where character sets are installed.</p> 
<p>•<b>--column-names</b></p><p>Write column names in results.</p> 
<p>•<b>--column-type-info</b>, <b>-m</b></p><p>Display result set metadata.</p> 
<p>•<b>--comments</b>, <b>-c</b></p><p>Whether to preserve comments in statements sent to the server. The default is --skip-comments (discard comments), enable with --comments (preserve comments).</p> 
<p>•<b>--compress</b>, <b>-C</b></p><p>Compress all information sent between the client and the server if both support compression.</p> 
<p>•<b>--connect-timeout=</b><b></b><i>seconds</i></p><p>Set the number of seconds before connection timeout. (Default value is 0.)</p> 
<p>•<b>--database=</b><b></b><i>db_name</i>, <b>-D </b><b></b><i>db_name</i></p><p>The database to use.</p> 
<p>•<b>--debug[=</b><b></b><i>debug_options</i><b>]</b>, <b>-# [</b><b></b><i>debug_options</i><b>]</b></p><p>Write a debugging log. A typical <i>debug_options</i> string is 'd:t:o,<i>file_name</i>'. The default is 'd:t:o,/tmp/mysql.trace'.</p> 
<p>•<b>--debug-check</b></p><p>Print some debugging information when the program exits.</p> 
<p>•<b>--debug-info</b>, <b>-T</b></p><p>Prints debugging information and memory and CPU usage statistics when the program exits.</p> 
<p>•<b>--default-auth=</b><b></b><i>name</i></p><p>Default authentication client-side plugin to use.</p> 
<p>•<b>--default-character-set=</b><b></b><i>charset_name</i></p><p>Use <i>charset_name</i> as the default character set for the client and connection.</p>
<p>A common issue that can occur when the operating system uses utf8 or another multi-byte character set is that output from the <b>mariadb</b> client is formatted incorrectly, due to the fact that the MariaDB client uses the latin1 character set by default. You can usually fix such issues by using this option to force the client to use the system character set instead.</p> 
<p>•<b>--defaults-extra-file=</b><b></b><i>filename</i></p><p>Set <b></b><i>filename</i> as the file to read default options from after the global defaults files has been read. Must be given as first option.</p> 
<p>•<b>--defaults-file=</b><b></b><i>filename</i></p><p>Set <b></b><i>filename</i> as the file to read default options from, override global defaults files. Must be given as first option.</p> 
<p>•<b>--defaults-group-suffix=</b><b></b><i>suffix</i></p><p>In addition to the groups named on the command line, read groups that have the given suffix.</p> 
<p>•<b>--delimiter=</b><b></b><i>str</i></p><p>Set the statement delimiter. The default is the semicolon character (“;”).</p> 
<p>•<b>--disable-named-commands</b></p><p>Disable named commands. Use the \* form only, or use named commands only at the beginning of a line ending with a semicolon (“;”). <b>mariadb</b> starts with this option <i>enabled</i> by default. However, even with this option, long-format commands still work from the first line. See the section called “MARIADB COMMANDS”.</p> 
<p>•<b>--enable-cleartext-plugin</b></p><p>Obsolete option. Exists only for MySQL compatibility.</p> 
<p>•<b>--execute=</b><b></b><i>statement</i>, <b>-e </b><b></b><i>statement</i></p><p>Execute the statement and quit. Disables <b>--force</b> and history file. The default output format is like that produced with <b>--batch</b>.</p> 
<p>•<b>--force</b>, <b>-f</b></p><p>Continue even if an SQL error occurs. Sets <b>--abort-source-on-error</b> to 0.</p> 
<p>•<b>--host=</b><b></b><i>host_name</i>, <b>-h </b><b></b><i>host_name</i></p><p>Connect to the MariaDB server on the given host.</p> 
<p>•<b>--html</b>, <b>-H</b></p><p>Produce HTML output.</p> 
<p>•<b>--ignore-spaces</b>, <b>-i</b></p><p>Ignore spaces after function names. Allows one to have spaces (including tab characters and new line characters) between function name and '('. The drawback is that this causes built in functions to become reserved words.</p> 
<p>•<b>--init-command=</b><b></b><i>str</i></p><p>SQL Command to execute when connecting to the MariaDB server. Will automatically be re-executed when reconnecting.</p> 
<p>•<b>--line-numbers</b></p><p>Write line numbers for errors. Disable this with <b>--skip-line-numbers</b>.</p> 
<p>•<b>--local-infile[={0|1}]</b></p><p>Enable or disable LOCAL capability for LOAD DATA INFILE. With no value, the option enables LOCAL. The option may be given as <b>--local-infile=0</b> or <b>--local-infile=1</b> to explicitly disable or enable LOCAL. Enabling LOCAL has no effect if the server does not also support it.</p> 
<p>•<b>--max-allowed-packet=</b><b></b><i>num</i></p><p>Set the maximum packet length to send to or receive from the server. (Default value is 16MB, largest 1GB.)</p> 
<p>•<b>--max-join-size=</b><b></b><i>num</i></p><p>Set the automatic limit for rows in a join when using <b>--safe-updates</b>. (Default value is 1,000,000.)</p> 
<p>•<b>--named-commands</b>, <b>-G</b></p><p>Enable named <b>mariadb</b> commands. Long-format commands are allowed, not just short-format commands. For example, quit and \q both are recognized. Use <b>--skip-named-commands</b> to disable named commands. See the section called “MARIADB COMMANDS”. Disabled by default.</p> 
<p>••<b>--net-buffer-length=</b><b></b><i>size</i></p><p>Set the buffer size for TCP/IP and socket communication. (Default value is 16KB.)</p> 
<p>•<b>--no-auto-rehash</b>, <b>-A</b></p><p>This has the same effect as <b>--skip-auto-rehash</b>. See the description for <b>--auto-rehash</b>.</p> 
<p>•<b>--no-beep</b>, <b>-b</b></p><p>Do not beep when errors occur.</p> 
<p>•<b>--no-defaults</b></p><p>Do not read default options from any option file. This must be given as the first argument.</p> 
<p>•<b>--one-database</b>, <b>-o</b></p><p>Ignore statements except those those that occur while the default database is the one named on the command line. This filtering is limited, and based only on USE statements. This is useful for skipping updates to other databases in the binary log.</p> 
<p>•<b>--pager[=</b><b></b><i>command</i><b>]</b></p><p>Use the given command for paging query output. If the command is omitted, the default pager is the value of your PAGER environment variable. Valid pagers are <b>less</b>, <b>more</b>, <b>cat [&gt; filename]</b>, and so forth. This option works only on Unix and only in interactive mode. To disable paging, use <b>--skip-pager</b>. the section called “MARIADB COMMANDS”, discusses output paging further.</p> 
<p>•<b>--password[=</b><b></b><i>password</i><b>]</b>, <b>-p[</b><b></b><i>password</i><b>]</b></p><p>The password to use when connecting to the server. If you use the short option form (<b>-p</b>), you <i>cannot</i> have a space between the option and the password. If you omit the <i>password</i> value following the <b>--password</b> or <b>-p</b> option on the command line, <b>mariadb</b> prompts for one.</p>
<p>Specifying a password on the command line should be considered insecure. You can use an option file to avoid giving the password on the command line.</p> 
<p>•<b>--pipe</b>, <b>-W</b></p><p>On Windows, connect to the server via a named pipe. This option applies only if the server supports named-pipe connections.</p> 
<p>•<b>--plugin-dir=</b><i>dir_name</i></p><p>Directory for client-side plugins.</p> 
<p>•<b>--port=</b><b></b><i>port_num</i>, <b>-P </b><b></b><i>port_num</i></p><p>The TCP/IP port number to use for the connection or 0 for default to, in order of preference, my.cnf, $MYSQL_TCP_PORT, /etc/services, built-in default (3306). Forces --protocol=tcp when specified on the command line without other connection properties.</p> 
<p>•<b>--print-defaults</b></p><p>Print the program argument list and exit. This must be given as the first argument.</p> 
<p>•<b>--progress-reports</b></p><p>Get progress reports for long running commands (such as ALTER TABLE). (Defaults to on; use <b>--skip-progress-reports</b> to disable.)</p> 
<p>•<b>--prompt=</b><b></b><i>format_str</i></p><p>Set the prompt to the specified format. The special sequences that the prompt can contain are described in the section called “MARIADB COMMANDS”.</p> 
<p>•<b>--protocol={TCP|SOCKET|PIPE|MEMORY}</b></p><p>The connection protocol to use for connecting to the server. It is useful when the other connection parameters normally would cause a protocol to be used other than the one you want.</p> 
<p>•<b>--quick</b>, <b>-q</b></p><p>Do not cache each query result, print each row as it is received. This may slow down the server if the output is suspended. With this option, <b>mariadb</b> does not use the history file.</p> 
<p>•<b>--raw</b>, <b>-r</b></p><p>For tabular output, the “boxing” around columns enables one column value to be distinguished from another. For nontabular output (such as is produced in batch mode or when the <b>--batch</b> or <b>--silent</b> option is given), special characters are escaped in the output so they can be identified easily. Newline, tab, NUL, and backslash are written as \n, \t, \0, and \\. The <b>--raw</b> option disables this character escaping.</p>
<p>The following example demonstrates tabular versus nontabular output and the use of raw mode to disable escaping:</p>
 <pre>% <b>mariadb</b>
mariadb&gt; SELECT CHAR(92);
+----------+
| CHAR(92) |
+----------+
| \        |
+----------+
% <b>mariadb -s</b>
mariadb&gt; SELECT CHAR(92);
CHAR(92)
\\
% <b>mariadb -s -r</b>
mariadb&gt; SELECT CHAR(92);
CHAR(92)
\</pre> 
<p>•<b>--reconnect</b></p><p>If the connection to the server is lost, automatically try to reconnect. A single reconnect attempt is made each time the connection is lost. Enabled by default, to disable use <b>--skip-reconnect</b> or <b>--disable-reconnect</b>.</p> 
<p>•<b>--safe-updates</b>, <b>--i-am-a-dummy</b>, <b>-U</b></p><p>Allow only those UPDATE and DELETE statements that specify which rows to modify by using key values. If you have set this option in an option file, you can override it by using <b>--safe-updates</b> on the command line. See the section called “MARIADB TIPS”, for more information about this option.</p> 
<p>•<b>--secure-auth</b></p><p>Do not send passwords to the server in old (pre-4.1.1) format. This prevents connections except for servers that use the newer password format.</p> 
<p>•<b>--select-limit=</b><b></b><i>limit</i></p><p>Set automatic limit for SELECT when using <b>--safe-updates</b>. (Default value is 1,000.)</p> 
<p>•<b>--server-arg=</b><b></b><i>name</i></p><p>Send <b></b><i>name</i> as a parameter to the embedded server.</p> 
<p>•<b>--show-warnings</b></p><p>Cause warnings to be shown after each statement if there are any. This option applies to interactive and batch mode.</p> 
<p>•<b>--sigint-ignore</b></p><p>Ignore SIGINT signals (typically the result of typing Control-C).</p> 
<p>•<b>--silent</b>, <b>-s</b></p><p>Silent mode. Produce less output. This option can be given multiple times to produce less and less output.</p>
<p>This option results in nontabular output format and escaping of special characters. Escaping may be disabled by using raw mode; see the description for the <b>--raw</b> option.</p> 
<p>•<b>--skip-auto-rehash</b></p><p>Disable automatic rehashing. Synonym for <b>--disable-auto-rehash</b>.</p> 
<p>•<b>--skip-column-names</b>, <b>-N</b></p><p>Do not write column names in results.</p> 
<p>•<b>--skip-line-numbers</b>, <b>-L</b></p><p>Do not write line numbers for errors. Useful when you want to compare result files that include error messages.</p> 
<p>•<b>--socket=</b><b></b><i>path</i>, <b>-S </b><b></b><i>path</i></p><p>For connections to localhost, the Unix socket file to use, or, on Windows, the name of the named pipe to use. Forces --protocol=socket when specified on the command line without other connection properties; on Windows, forces --protocol=pipe.</p> 
<p>•<b>--ssl</b></p><p>Enable SSL for connection (automatically enabled with other flags). Disable with <b>--skip-ssl</b>.</p> 
<p>•<b>--ssl-ca=</b><i>name</i></p><p>CA file in PEM format (check OpenSSL docs, implies <b>--ssl</b>).</p> 
<p>•<b>--ssl-capath=</b><i>name</i></p><p>CA directory (check OpenSSL docs, implies <b>--ssl</b>).</p> 
<p>•<b>--ssl-cert=</b><i>name</i></p><p>X509 cert in PEM format (check OpenSSL docs, implies <b>--ssl</b>).</p> 
<p>•<b>--ssl-cipher=</b><i>name</i></p><p>SSL cipher to use (check OpenSSL docs, implies <b>--ssl</b>).</p> 
<p>•<b>--ssl-key=</b><i>name</i></p><p>X509 key in PEM format (check OpenSSL docs, implies <b>--ssl</b>).</p> 
<p>•<b>--ssl-crl=</b><i>name</i></p><p>Certificate revocation list (check OpenSSL docs, implies <b>--ssl</b>).</p> 
<p>•<b>--ssl-crlpath=</b><i>name</i></p><p>Certificate revocation list path (check OpenSSL docs, implies <b>--ssl</b>).</p> 
<p>•<b>--ssl-verify-server-cert</b></p><p>Verify server's &quot;Common Name&quot; in its cert against hostname used when connecting. This option is disabled by default.</p> 
<p>•<b>--table</b>, <b>-t</b></p><p>Display output in table format. This is the default for interactive use, but can be used to produce table output in batch mode.</p> 
<p>•<b>--tee=</b><b></b><i>file_name</i></p><p>Append a copy of output to the given file. This option works only in interactive mode. the section called “MARIADB COMMANDS”, discusses tee files further.</p> 
<p>•<b>--unbuffered</b>, <b>-n</b></p><p>Flush the buffer after each query.</p> 
<p>•<b>--user=</b><b></b><i>user_name</i>, <b>-u </b><b></b><i>user_name</i></p><p>The MariaDB user name to use when connecting to the server.</p> 
<p>•<b>--verbose</b>, <b>-v</b></p><p>Verbose mode. Produce more output about what the program does. This option can be given multiple times to produce more and more output. (For example, <b>-v -v -v</b> produces table output format even in batch mode.)</p> 
<p>•<b>--version</b>, <b>-V</b></p><p>Display version information and exit.</p> 
<p>•<b>--vertical</b>, <b>-E</b></p><p>Print query output rows vertically (one line per column value). Without this option, you can specify vertical output for individual statements by terminating them with \G.</p> 
<p>•<b>--wait</b>, <b>-w</b></p><p>If the connection cannot be established, wait and retry instead of aborting.</p> 
<p>•<b>--xml</b>, <b>-X</b></p><p>Produce XML output. The output when <b>--xml</b> is used with <b>mariadb</b> matches that of <b>mariadb-dump </b><b></b><b>--xml</b>. See <b><a href="/docs/linux/man/1-mariadb-dump/">mariadb-dump</a></b>(1) for details.</p>
<p>The XML output also uses an XML namespace, as shown here:</p>
 <pre>shell&gt; <b>mariadb --xml -uroot -e &quot;SHOW VARIABLES LIKE 'version%'&quot;</b>
&lt;?xml version=&quot;1.0&quot;?&gt;
&lt;resultset statement=&quot;SHOW VARIABLES LIKE 'version%'&quot; xmlns:xsi=&quot;http://www.w3.org/2001/XMLSchema-instance&quot;&gt;
&lt;row&gt;
&lt;field name=&quot;Variable_name&quot;&gt;version&lt;/field&gt;
&lt;field name=&quot;Value&quot;&gt;5.0.40-debug&lt;/field&gt;
&lt;/row&gt;
&lt;row&gt;
&lt;field name=&quot;Variable_name&quot;&gt;version_comment&lt;/field&gt;
&lt;field name=&quot;Value&quot;&gt;Source distribution&lt;/field&gt;
&lt;/row&gt;
&lt;row&gt;
&lt;field name=&quot;Variable_name&quot;&gt;version_compile_machine&lt;/field&gt;
&lt;field name=&quot;Value&quot;&gt;i686&lt;/field&gt;
&lt;/row&gt;
&lt;row&gt;
&lt;field name=&quot;Variable_name&quot;&gt;version_compile_os&lt;/field&gt;
&lt;field name=&quot;Value&quot;&gt;suse-linux-gnu&lt;/field&gt;
&lt;/row&gt;
&lt;/resultset&gt;</pre> <p>You can also set the following variables by using <b>--</b><b></b><i>var_name</i><b>=</b><b></b><i>value</i>.</p>

<p>•connect_timeout</p><p>The number of seconds before connection timeout. (Default value is 0.)</p> 
<p>•max_allowed_packet</p><p>The maximum packet length to send to or receive from the server. (Default value is 16MB.)</p> 
<p>•max_join_size</p><p>The automatic limit for rows in a join when using <b>--safe-updates</b>. (Default value is 1,000,000.)</p> 
<p>•net_buffer_length</p><p>The buffer size for TCP/IP and socket communication. (Default value is 16KB.)</p> 
<p>•select_limit</p><p>The automatic limit for SELECT statements when using <b>--safe-updates</b>. (Default value is 1,000.)</p> <p>On Unix, the <b>mariadb</b> client writes a record of executed statements to a history file. By default, this file is named .mariadb_history and is created in your home directory. For backwards compatibility .mariadb_history will be used if present and .mariadb_history is missing. To specify a different file, set the value of the MARIADB_HISTFILE environment variable. The environment variable MYSQL_HISTFILE will be used if MARIADB_HISTFILE isn't present.</p>
<p>The .mariadb_history should be protected with a restrictive access mode because sensitive information might be written to it, such as the text of SQL statements that contain passwords.</p>
<p>If you do not want to maintain a history file, first remove .mariadb_history if it exists, and then use either of the following techniques:</p>

<p>•Set the MARIADB_HISTFILE variable to /dev/null. To cause this setting to take effect each time you log in, put the setting in one of your shell's startup files.</p>

<p>•Create .mariadb_history as a symbolic link to /dev/null:</p> <pre>shell&gt; <b>ln -s /dev/null $HOME/.mariadb_history</b></pre> <p>You need do this only once.</p> <h2>MARIADB COMMANDS</h2>
<p><b>mariadb</b> sends each SQL statement that you issue to the server to be executed. There is also a set of commands that <b>mariadb</b> itself interprets. For a list of these commands, type help or \h at the mariadb&gt; prompt:</p>
 <pre>mariadb&gt; <b>help</b>
List of all MariaDB commands:
Note that all text commands must be first on line and end with ';'
?         (\?) Synonym for 'help'.
clear     (\c) Clear command.
connect   (\r) Reconnect to the server. Optional arguments are db and host.
delimiter (\d) Set statement delimiter.
edit      (\e) Edit command with $EDITOR.
ego       (\G) Send command to mariadb server, display result vertically.
exit      (\q) Exit mariadb. Same as quit.
go        (\g) Send command to mariadb server.
help      (\h) Display this help.
nopager   (\n) Disable pager, print to stdout.
notee     (\t) Don't write into outfile.
pager     (\P) Set PAGER [to_pager]. Print the query results via PAGER.
print     (\p) Print current command.
prompt    (\R) Change your mariadb prompt.
quit      (\q) Quit mariadb.
rehash    (\#) Rebuild completion hash.
source    (\.) Execute an SQL script file. Takes a file name as an argument.
status    (\s) Get status information from the server.
system    (\!) Execute a system shell command.
tee       (\T) Set outfile [to_outfile]. Append everything into given
               outfile.
use       (\u) Use another database. Takes database name as argument.
charset   (\C) Switch to another charset. Might be needed for processing
               binlog with multi-byte charsets.
warnings  (\W) Show warnings after every statement.
nowarning (\w) Don't show warnings after every statement.
For server side help, type 'help contents'</pre> <p>Each command has both a long and short form. The long form is not case sensitive; the short form is. The long form can be followed by an optional semicolon terminator, but the short form should not.</p>
<p>The use of short-form commands within multi-line /* ... */ comments is not supported.</p>

<p>•<b>help [</b><b></b><i>arg</i><b>]</b>, <b>\h [</b><b></b><i>arg</i><b>]</b>, <b>\? [</b><b></b><i>arg</i><b>]</b>, <b>? [</b><b></b><i>arg</i><b>]</b></p><p>Display a help message listing the available <b>mariadb</b> commands.</p>
<p>If you provide an argument to the help command, <b>mariadb</b> uses it as a search string to access server-side help. For more information, see the section called “MARIADB SERVER-SIDE HELP”.</p> 
<p>•<b>charset </b><b></b><i>charset_name</i>, <b>\C </b><b></b><i>charset_name</i></p><p>Change the default character set and issue a SET NAMES statement. This enables the character set to remain synchronized on the client and server if <b>mariadb</b> is run with auto-reconnect enabled (which is not recommended), because the specified character set is used for reconnects.</p> 
<p>•<b>clear</b>, <b>\c</b></p><p>Clear the current input. Use this if you change your mind about executing the statement that you are entering.</p> 
<p>•<b>connect [</b><b></b><i>db_name</i><b> </b><b></b><i>host_name</i><b>]]</b>, <b>\r [</b><b></b><i>db_name</i><b> </b><b></b><i>host_name</i><b>]]</b></p><p>Reconnect to the server. The optional database name and host name arguments may be given to specify the default database or the host where the server is running. If omitted, the current values are used.</p> 
<p>•<b>delimiter </b><b></b><i>str</i>, <b>\d </b><b></b><i>str</i></p><p>Change the string that <b>mariadb</b> interprets as the separator between SQL statements. The default is the semicolon character (“;”).</p>
<p>The delimiter can be specified as an unquoted or quoted argument. Quoting can be done with either single quote (') or douple quote (&quot;) characters. To include a quote within a quoted string, either quote the string with the other quote character or escape the quote with a backslash (“\”) character. Backslash should be avoided outside of quoted strings because it is the escape character for MariaDB. For an unquoted argument, the delmiter is read up to the first space or end of line. For a quoted argument, the delimiter is read up to the matching quote on the line.</p>
<p>When the delimiter recognized by <b>mariadb</b> is set to something other than the default of “;”, instances of that character are sent to the server without interpretation. However, the server itself still interprets “;” as a statement delimiter and processes statements accordingly. This behavior on the server side comes into play for multiple-statement execution, and for parsing the body of stored procedures and functions, triggers, and events.</p> 
<p>•<b>edit</b>, <b>\e</b></p><p>Edit the current input statement. <b>mariadb</b> checks the values of the EDITOR and VISUAL environment variables to determine which editor to use. The default editor is <b>vi</b> if neither variable is set.</p>
<p>The <b>edit</b> command works only in Unix.</p> 
<p>•<b>ego</b>, <b>\G</b></p><p>Send the current statement to the server to be executed and display the result using vertical format.</p> 
<p>•<b>exit</b>, <b>\q</b></p><p>Exit <b>mariadb</b>.</p> 
<p>•<b>go</b>, <b>\g</b></p><p>Send the current statement to the server to be executed.</p> 
<p>•<b>nopager</b>, <b>\n</b></p><p>Disable output paging. See the description for <b>pager</b>.</p>
<p>The <b>nopager</b> command works only in Unix.</p> 
<p>•<b>notee</b>, <b>\t</b></p><p>Disable output copying to the tee file. See the description for <b>tee</b>.</p> 
<p>•<b>nowarning</b>, <b>\w</b></p><p>Enable display of warnings after each statement.</p> 
<p>•<b>pager [</b><b></b><i>command</i><b>]</b>, <b>\P [</b><b></b><i>command</i><b>]</b></p><p>Enable output paging. By using the <b>--pager</b> option when you invoke <b>mariadb</b>, it is possible to browse or search query results in interactive mode with Unix programs such as <b>less</b>, <b>more</b>, or any other similar program. If you specify no value for the option, <b>mariadb</b> checks the value of the PAGER environment variable and sets the pager to that. Pager functionality works only in interactive mode.</p>
<p>Output paging can be enabled interactively with the <b>pager</b> command and disabled with <b>nopager</b>. The command takes an optional argument; if given, the paging program is set to that. With no argument, the pager is set to the pager that was set on the command line, or stdout if no pager was specified.</p>
<p>Output paging works only in Unix because it uses the popen() function, which does not exist on Windows. For Windows, the <b>tee</b> option can be used instead to save query output, although it is not as convenient as <b>pager</b> for browsing output in some situations.</p> 
<p>•<b>print</b>, <b>\p</b></p><p>Print the current input statement without executing it.</p> 
<p>•<b>prompt [</b><b></b><i>str</i><b>]</b>, <b>\R [</b><b></b><i>str</i><b>]</b></p><p>Reconfigure the <b>mariadb</b> prompt to the given string. The special character sequences that can be used in the prompt are described later in this section.</p>
<p>If you specify the prompt command with no argument, <b>mariadb</b> resets the prompt to the default of mariadb&gt;.</p> 
<p>•<b>quit</b>, <b>\q</b></p><p>Exit <b>mariadb</b>.</p> 
<p>•<b>rehash</b>, <b>\#</b></p><p>Rebuild the completion hash that enables database, table, and column name completion while you are entering statements. (See the description for the <b>--auto-rehash</b> option.)</p> 
<p>•<b>source </b><b></b><i>file_name</i>, <b>\. </b><b></b><i>file_name</i></p><p>Read the named file and executes the statements contained therein. On Windows, you can specify path name separators as / or \\.</p> 
<p>•<b>status</b>, <b>\s</b></p><p>Provide status information about the connection and the server you are using. If you are running in <b>--safe-updates</b> mode, status also prints the values for the <b>mariadb</b> variables that affect your queries.</p> 
<p>•<b>system </b><b></b><i>command</i>, <b>\! </b><b></b><i>command</i></p><p>Execute the given command using your default command interpreter.</p>
<p>The <b>system</b> command works only in Unix.</p> 
<p>•<b>tee [</b><b></b><i>file_name</i><b>]</b>, <b>\T [</b><b></b><i>file_name</i><b>]</b></p><p>By using the <b>--tee</b> option when you invoke <b>mariadb</b>, you can log statements and their output. All the data displayed on the screen is appended into a given file. This can be very useful for debugging purposes also. <b>mariadb</b> flushes results to the file after each statement, just before it prints its next prompt. Tee functionality works only in interactive mode.</p>
<p>You can enable this feature interactively with the <b>tee</b> command. Without a parameter, the previous file is used. The <b>tee</b> file can be disabled with the <b>notee</b> command. Executing <b>tee</b> again re-enables logging.</p> 
<p>•<b>use </b><b></b><i>db_name</i>, <b>\u </b><b></b><i>db_name</i></p><p>Use <i>db_name</i> as the default database.</p> 
<p>•<b>warnings</b>, <b>\W</b></p><p>Enable display of warnings after each statement (if there are any).</p> <p>Here are a few tips about the <b>pager</b> command:</p>

<p>•You can use it to write to a file and the results go only to the file:</p> <pre>mariadb&gt; <b>pager cat &gt; /tmp/log.txt</b></pre> <p>You can also pass any options for the program that you want to use as your pager:</p>
 <pre>mariadb&gt; <b>pager less -n -i -S</b></pre> 
<p>•In the preceding example, note the <b>-S</b> option. You may find it very useful for browsing wide query results. Sometimes a very wide result set is difficult to read on the screen. The <b>-S</b> option to <b>less</b> can make the result set much more readable because you can scroll it horizontally using the left-arrow and right-arrow keys. You can also use <b>-S</b> interactively within <b>less</b> to switch the horizontal-browse mode on and off. For more information, read the <b>less</b> manual page:</p> <pre>shell&gt; <b>man less</b></pre> 
<p>•The <b>-F</b> and <b>-X</b> options may be used with <b>less</b> to cause it to exit if output fits on one screen, which is convenient when no scrolling is necessary:</p> <pre>mariadb&gt; <b>pager less -n -i -S -F -X</b></pre> 
<p>•You can specify very complex pager commands for handling query output:</p> <pre>mariadb&gt; <b>pager cat | tee /dr1/tmp/res.txt \</b>
          <b>| tee /dr2/tmp/res2.txt | less -n -i -S</b></pre> <p>In this example, the command would send query results to two files in two different directories on two different file systems mounted on /dr1 and /dr2, yet still display the results onscreen via <b>less</b>.</p> <p>You can also combine the <b>tee</b> and <b>pager</b> functions. Have a <b>tee</b> file enabled and <b>pager</b> set to <b>less</b>, and you are able to browse the results using the <b>less</b> program and still have everything appended into a file the same time. The difference between the Unix <b>tee</b> used with the <b>pager</b> command and the <b>mariadb</b> built-in <b>tee</b> command is that the built-in <b>tee</b> works even if you do not have the Unix <b>tee</b> available. The built-in <b>tee</b> also logs everything that is printed on the screen, whereas the Unix <b>tee</b> used with <b>pager</b> does not log quite that much. Additionally, <b>tee</b> file logging can be turned on and off interactively from within <b>mariadb</b>. This is useful when you want to log some queries to a file, but not others.</p>
<p>The <b>prompt</b> command reconfigures the default mariadb&gt; prompt. The string for defining the prompt can contain the following special sequences.</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Option</b></td> <td><b>Description</b></td> </tr> <tr> <td>\c</td> <td>A counter that increments for each statement you issue</td> </tr> <tr> <td>\D</td> <td>The full current date</td> </tr> <tr> <td>\d</td> <td>The default database</td> </tr> <tr> <td>\h</td> <td>The server host</td> </tr> <tr> <td>\l</td> <td>The current delimiter (new in 5.1.12)</td> </tr> <tr> <td>\m</td> <td>Minutes of the current time</td> </tr> <tr> <td>\n</td> <td>A newline character</td> </tr> <tr> <td>\O</td> <td>The current month in three-letter format (Jan, Feb, ...)</td> </tr> <tr> <td>\o</td> <td>The current month in numeric format</td> </tr> <tr> <td>\P</td> <td>am/pm</td> </tr> <tr> <td>\p</td> <td>The current TCP/IP port or socket file</td> </tr> <tr> <td>\R</td> <td>The current time, in 24-hour military time (0–23)</td> </tr> <tr> <td>\r</td> <td>The current time, standard 12-hour time (1–12)</td> </tr> <tr> <td>\S</td> <td>Semicolon</td> </tr> <tr> <td>\s</td> <td>Seconds of the current time</td> </tr> <tr> <td>\t</td> <td>A tab character</td> </tr> <tr> <td>\U</td> <td> Your full <i>user_name</i>@<i>host_name</i> account name</td> </tr> <tr> <td>\u</td> <td>Your user name</td> </tr> <tr> <td>\v</td> <td>The server version</td> </tr> <tr> <td>\w</td> <td>The current day of the week in three-letter format (Mon, Tue, ...)</td> </tr> <tr> <td>\Y</td> <td>The current year, four digits</td> </tr> <tr> <td>\y</td> <td>The current year, two digits</td> </tr> <tr> <td>\_</td> <td>A space</td> </tr> <tr> <td>\ </td> <td>A space (a space follows the backslash)</td> </tr> <tr> <td>\'</td> <td>Single quote</td> </tr> <tr> <td>\&quot;</td> <td>Double quote</td> </tr> <tr> <td>\\</td> <td>A literal “\” backslash character</td> </tr> <tr> <td>\<i>x</i></td> <td> <i>x</i>, for any “<i>x</i>” not listed above</td> </tr>
</table>

<p>You can set the prompt in several ways:</p>

<p>•<i>Use an environment variable.</i> You can set the MYSQL_PS1 environment variable to a prompt string. For example:</p> <pre>shell&gt; <b>export MYSQL_PS1=&quot;(\u@\h) [\d]&gt; &quot;</b></pre> 
<p>•<i>Use a command-line option.</i> You can set the <b>--prompt</b> option on the command line to <b>mariadb</b>. For example:</p> <pre>shell&gt; <b>mariadb --prompt=&quot;(\u@\h) [\d]&gt; &quot;</b>
(user@host) [database]&gt;</pre> 
<p>•<i>Use an option file.</i> You can set the prompt option in the [mariadb] group of any MariaDB option file, such as /etc/my.cnf or the .my.cnf file in your home directory. For example:</p> <pre>[mariadb]
prompt=(\\u@\\h) [\\d]&gt;\\_</pre> <p>In this example, note that the backslashes are doubled. If you set the prompt using the prompt option in an option file, it is advisable to double the backslashes when using the special prompt options. There is some overlap in the set of allowable prompt options and the set of special escape sequences that are recognized in option files. The overlap may cause you problems if you use single backslashes. For example, \s is interpreted as a space rather than as the current seconds value. The following example shows how to define a prompt within an option file to include the current time in HH:MM:SS&gt; format:</p>
 <pre>[mariadb]
prompt=&quot;\\r:\\m:\\s&gt; &quot;</pre> 
<p>•<i>Set the prompt interactively.</i> You can change your prompt interactively by using the prompt (or \R) command. For example:</p> <pre>mariadb&gt; <b>prompt (\u@\h) [\d]&gt;\_</b>
PROMPT set to '(\u@\h) [\d]&gt;\_'
(<i>user</i>@<i>host</i>) [<i>database</i>]&gt;
(<i>user</i>@<i>host</i>) [<i>database</i>]&gt; prompt
Returning to default PROMPT of mariadb&gt;
mariadb&gt;</pre> <h2>MARIADB SERVER-SIDE HELP</h2> <pre>mariadb&gt; <b>help </b><b></b><i>search_string</i></pre> <p>If you provide an argument to the help command, <b>mariadb</b> uses it as a search string to access server-side help. The proper operation of this command requires that the help tables in the mysql database be initialized with help topic information.</p>
<p>If there is no match for the search string, the search fails:</p>
 <pre>mariadb&gt; <b>help me</b>
Nothing found
Please try to run 'help contents' for a list of all accessible topics</pre> <p>Use <b>help contents</b> to see a list of the help categories:</p>
 <pre>mariadb&gt; <b>help contents</b>
You asked for help about help category: &quot;Contents&quot;
For more information, type 'help &lt;item&gt;', where &lt;item&gt; is one of the
following categories:
   Account Management
   Administration
   Data Definition
   Data Manipulation
   Data Types
   Functions
   Functions and Modifiers for Use with GROUP BY
   Geographic Features
   Language Structure
   Plugins
   Storage Engines
   Stored Routines
   Table Maintenance
   Transactions
   Triggers</pre> <p>If the search string matches multiple items, <b>mariadb</b> shows a list of matching topics:</p>
 <pre>mariadb&gt; <b>help logs</b>
Many help items for your request exist.
To make a more specific request, please type 'help &lt;item&gt;',
where &lt;item&gt; is one of the following topics:
   SHOW
   SHOW BINARY LOGS
   SHOW ENGINE
   SHOW LOGS</pre> <p>Use a topic as the search string to see the help entry for that topic:</p>
 <pre>mariadb&gt; <b>help show binary logs</b>
Name: 'SHOW BINARY LOGS'
Description:
Syntax:
SHOW BINARY LOGS
SHOW MASTER LOGS
Lists the binary log files on the server. This statement is used as
part of the procedure described in [purge-binary-logs], that shows how
to determine which logs can be purged.
mariadb&gt; SHOW BINARY LOGS;
+---------------+-----------+
| Log_name      | File_size |
+---------------+-----------+
| binlog.000015 |    724935 |
| binlog.000016 |    733481 |
+---------------+-----------+</pre> <h2>EXECUTING SQL STATEMENTS FROM A TEXT FILE</h2>
<p>The <b>mariadb</b> client typically is used interactively, like this:</p>
 <pre>shell&gt; <b>mariadb </b><b></b><i>db_name</i></pre> <p>However, it is also possible to put your SQL statements in a file and then tell <b>mariadb</b> to read its input from that file. To do so, create a text file <i>text_file</i> that contains the statements you wish to execute. Then invoke <b>mariadb</b> as shown here:</p>
 <pre>shell&gt; <b>mariadb </b><b></b><i>db_name</i><b> &lt; </b><b></b><i>text_file</i></pre> <p>If you place a USE <i>db_name</i> statement as the first statement in the file, it is unnecessary to specify the database name on the command line:</p>
 <pre>shell&gt; <b>mariadb &lt; text_file</b></pre> <p>If you are already running <b>mariadb</b>, you can execute an SQL script file using the source command or \. command:</p>
 <pre>mariadb&gt; <b>source </b><b></b><i>file_name</i>
mariadb&gt; <b>\. </b><b></b><i>file_name</i></pre> <p>Sometimes you may want your script to display progress information to the user. For this you can insert statements like this:</p>
 <pre>SELECT '&lt;info_to_display&gt;' AS ' ';</pre> <p>The statement shown outputs &lt;info_to_display&gt;.</p>
<p>You can also invoke <b>mariadb</b> with the <b>--verbose</b> option, which causes each statement to be displayed before the result that it produces.</p>
<p><b>mariadb</b> ignores Unicode byte order mark (BOM) characters at the beginning of input files. Presence of a BOM does not cause <b>mariadb</b> to change its default character set. To do that, invoke <b>mariadb</b> with an option such as <b>--default-character-set=utf8</b>.</p> <h2>MARIADB TIPS</h2>
<p>This section describes some techniques that can help you use <b>mariadb</b> more effectively.</p> <h3>Displaying Query Results Vertically</h3>
<p>Some query results are much more readable when displayed vertically, instead of in the usual horizontal table format. Queries can be displayed vertically by terminating the query with \G instead of a semicolon. For example, longer text values that include newlines often are much easier to read with vertical output:</p>
 <pre>mariadb&gt; <b>SELECT * FROM mails WHERE LENGTH(txt) &lt; 300 LIMIT 300,1\G</b>
*************************** 1. row ***************************
  msg_nro: 3068
     date: 2000-03-01 23:29:50
time_zone: +0200
mail_from: Monty
    reply: monty@no.spam.com
  mail_to: &quot;Thimble Smith&quot; &lt;tim@no.spam.com&gt;
      sbj: UTF-8
      txt: &gt;&gt;&gt;&gt;&gt; &quot;Thimble&quot; == Thimble Smith writes:
Thimble&gt; Hi.  I think this is a good idea.  Is anyone familiar
Thimble&gt; with UTF-8 or Unicode? Otherwise, I'll put this on my
Thimble&gt; TODO list and see what happens.
Yes, please do that.
Regards,
Monty
     file: inbox-jani-1
     hash: 190402944
1 row in set (0.09 sec)</pre> <h3>Using the --safe-updates Option</h3>
<p>For beginners, a useful startup option is <b>--safe-updates</b> (or <b>--i-am-a-dummy</b>, which has the same effect). It is helpful for cases when you might have issued a DELETE FROM <i>tbl_name</i> statement but forgotten the WHERE clause. Normally, such a statement deletes all rows from the table. With <b>--safe-updates</b>, you can delete rows only by specifying the key values that identify them. This helps prevent accidents.</p>
<p>When you use the <b>--safe-updates</b> option, <b>mariadb</b> issues the following statement when it connects to the MariaDB server:</p>
 <pre>SET sql_safe_updates=1, sql_select_limit=1000, sql_max_join_size=1000000;</pre> <p>The SET statement has the following effects:</p>

<p>•You are not allowed to execute an UPDATE or DELETE statement unless you specify a key constraint in the WHERE clause or provide a LIMIT clause (or both). For example:</p> <pre>UPDATE <i>tbl_name</i> SET <i>not_key_column</i>=<i>val</i> WHERE <i>key_column</i>=<i>val</i>;
UPDATE <i>tbl_name</i> SET <i>not_key_column</i>=<i>val</i> LIMIT 1;</pre> 
<p>•The server limits all large SELECT results to 1,000 rows unless the statement includes a LIMIT clause.</p>

<p>•The server aborts multiple-table SELECT statements that probably need to examine more than 1,000,000 row combinations.</p>
<p>To specify limits different from 1,000 and 1,000,000, you can override the defaults by using the <b>--select-limit</b> and <b>--max-join-size</b> options:</p>
 <pre>shell&gt; <b>mariadb --safe-updates --select-limit=500 --max-join-size=10000</b></pre> <h3>Disabling mariadb Auto-Reconnect</h3>
<p>If the <b>mariadb</b> client loses its connection to the server while sending a statement, it immediately and automatically tries to reconnect once to the server and send the statement again. However, even if <b>mariadb</b> succeeds in reconnecting, your first connection has ended and all your previous session objects and settings are lost: temporary tables, the autocommit mode, and user-defined and session variables. Also, any current transaction rolls back. This behavior may be dangerous for you, as in the following example where the server was shut down and restarted between the first and second statements without you knowing it:</p>
 <pre>mariadb&gt; <b>SET @a=1;</b>
Query OK, 0 rows affected (0.05 sec)
mariadb&gt; <b>INSERT INTO t VALUES(@a);</b>
ERROR 2006: MariaDB server has gone away
No connection. Trying to reconnect...
Connection id:    1
Current database: test
Query OK, 1 row affected (1.30 sec)
mariadb&gt; <b>SELECT * FROM t;</b>
+------+
| a    |
+------+
| NULL |
+------+
1 row in set (0.05 sec)</pre> <p>The @a user variable has been lost with the connection, and after the reconnection it is undefined. If it is important to have <b>mariadb</b> terminate with an error if the connection has been lost, you can start the <b>mariadb</b> client with the <b>--skip-reconnect</b> option.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2007-2008 MySQL AB, 2008-2010 Sun Microsystems, Inc., 2010-2025 MariaDB Foundation</p>
<p>This documentation is free software; you can redistribute it and/or modify it only under the terms of the GNU General Public License as published by the Free Software Foundation; version 2 of the License.</p>
<p>This documentation is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with the program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1335 USA or see http://www.gnu.org/licenses/.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Bug#25946</dd>
</dl>
<p>http://bugs.mysql.com/bug.php?id=25946</p> <h2>SEE ALSO</h2>
<p>For more information, please refer to the MariaDB Documentation, available online at https://mariadb.com/docs/</p> <h2>AUTHOR</h2>
<p>MariaDB Foundation (http://www.mariadb.org/).</p>
