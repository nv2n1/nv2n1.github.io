---

title: "gdbmtool(1)"
name: "gdbmtool"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdbmtool/"
description: "gdbmtool – examine and modify a GDBM database"
---

<p>gdbmtool – examine and modify a GDBM database</p> <h2>SYNOPSIS</h2>
<p>gdbmtool [-lmNnqrs] [-b SIZE] [-c SIZE] [-f FILE] [--block-size=SIZE] [--cache-size=SIZE] [--file FILE] [--newdb] [--no-lock] [--no-mmap] [--norc] [--quiet] [--read-only] [--synchronize] [DBFILE] [COMMAND [; COMMAND...]]</p><p>gdbmtool [-Vh] [--help] [--usage] [--version]</p><h2>DESCRIPTION</h2>
<p>The <b>gdbmtool</b> utility allows you to view and modify an existing GDBM database or to create a new one.</p>
<p>The <i>DBFILE</i> argument supplies the name of the database to open. If not supplied, the default name <b>junk.gdbm</b> is used instead. If the named database does not exist, it will be created. An existing database can be cleared (i.e. all records removed from it) using the <b>--newdb</b> option (see below).</p>
<p>Unless the <b>-N</b> (<b>--norc</b>) option is given, after startup <b>gdbmtool</b> looks for file named <b>.gdbmtoolrc</b> first in the current working directory, and, if not found there, in the home directory of the user who started the program. If found, this file is read and interpreted as a list of <b>gdbmtool</b> commands.</p>
<p>Then <b>gdbmtool</b> starts a loop, in which it reads commands from the standard input, executes them and prints the results on the standard output. If the standard input is attached to a console, the program runs in interactive mode.</p>
<p>The program terminates when the <b>quit</b> command is given, or end-of-file is detected on its standard input.</p>
<p>Commands can also be specified in the command line, after the <i>DBFILE</i> argument. In this case, they will be interpreted without attempting to read more commands from the standard input.</p>
<p>If several commands are supplied, they must be separated by semicolons (properly escaped or quoted, in order to prevent them from being interpreted by the shell).</p>
<p>A <b>gdbmtool</b> command consists of a command verb, optionally followed by one or more arguments, separated by any amount of white space. A command verb can be entered either in full or in an abbreviated form, as long as that abbreviation does not match any other verb.</p>
<p>Any sequence of non-whitespace characters appearing after the command verb forms an argument. If the argument contains whitespace or unprintable characters it must be enclosed in double quotes. Within double quotes the usual escape sequences are understood, as shown in the table below:</p>

<pre>	Escape	Expansion
	\a	Audible bell character (ASCII 7)
	\b	Backspace character (ASCII 8)
	\f	Form-feed character (ASCII 12)
	\n	Newline character (ASCII 10)
	\r	Carriage return character (ASCII 13)
	\t	Horizontal tabulation character (ASCII 9)
	\v	Vertical tabulation character (ASCII 11)
	\\	Single slash
	</pre>
<p>In addition, a backslash immediately followed by the end-of-line character effectively removes that character, allowing to split long arguments over several input lines.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b>, <b>--block-size</b>=<i>SIZE</i></dt> 
<dd>Set block size.</dd> 
<dt><b>-c</b>, <b>--cache-size</b>=<i>SIZE</i></dt> 
<dd>Set cache size.</dd> 
<dt><b>-f</b>, <b>--file</b>=<i>FILE</i></dt> 
<dd>Read commands from <i>FILE</i>, instead of from the standard input.</dd> 
<dt><b>-l</b>, <b>--no-lock</b></dt> 
<dd>Disable file locking.</dd> 
<dt><b>-m</b>, <b>--no-mmap</b></dt> 
<dd>Do not use <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2).</dd> 
<dt><b>-n</b>, <b>--newdb</b></dt> 
<dd>Create the database, truncating it if it already exists.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Don't print initial banner.</dd> 
<dt><b>-r</b>, <b>--read-only</b></dt> 
<dd>Open database in read-only mode.</dd> 
<dt><b>-s</b>, <b>--synchronize</b></dt> 
<dd>Synchronize to disk after each write.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print a short usage summary.</dd> 
<dt><b>--usage</b></dt> 
<dd>Print a list of available options.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print program version</dd>
</dl> <h2>SHELL COMMANDS</h2>
<dl> 
<dt><b>avail</b></dt> 
<dd>Print the <b>avail list</b>.</dd> 
<dt><b>bucket</b> <i>NUM</i></dt> 
<dd>Print the bucket number <i>NUM</i> and set is as the current one.</dd> 
<dt><b>cache</b></dt> 
<dd>Print the bucket cache.</dd> 
<dt><b>close</b></dt> 
<dd>Close the currently open database.</dd> 
<dt><b>count</b></dt> 
<dd>Print the number of entries in the database.</dd> 
<dt><b>current</b></dt> 
<dd>Print the current bucket.</dd> 
<dt><b>delete</b> <i>KEY</i></dt> 
<dd>Delete record with the given <i>KEY</i>.</dd> 
<dt><b>dir</b></dt> 
<dd>Print hash directory.</dd> 
<dt><b>downgrade</b></dt> 
<dd>Downgrade the database from the extended <i>numsync</i> format to the standard format.</dd> 
<dt><b>export</b> <i>FILE-NAME</i> [<b>truncate</b>] [<b>binary</b>|<b>ascii</b>]</dt> 
<dd>Export the database to the flat file <i>FILE-NAME</i>. This is equivalent to <b><a href="/docs/linux/man/1-gdbm_dump/">gdbm_dump</a></b>(1).</dd>
<dd>This command will not overwrite an existing file, unless the <b>truncate</b> parameter is also given. Another optional parameter determines the type of the dump (*note Flat files::). By default, ASCII dump will be created.</dd></dl>
<dl> 
<dt><b>fetch</b> <i>KEY</i></dt> 
<dd>Fetch and display the record with the given <i>KEY</i>.</dd> 
<dt><b>first</b></dt> 
<dd>Fetch and display the first record in the database. Subsequent records can be fetched using the <b>next</b> command (see below).</dd> 
<dt><b>hash</b> <i>KEY</i></dt> 
<dd>Compute and display the hash value for the given <i>KEY</i>.</dd> 
<dt><b>header</b></dt> 
<dd>Print file header.</dd> 
<dt><b>help</b> or <b>?</b></dt> 
<dd>Print a concise command summary, showing each command letter and verb with its parameters and a short description of what it does. Optional arguments are enclosed in square brackets.</dd> 
<dt><b>history</b></dt> 
<dd>Shows the command history list with line numbers. This command is available only if the program was compiled with GNU Readline.</dd> 
<dt><b>history</b> <i>COUNT</i>.</dt> 
<dd>Shows <i>COUNT</i> latest commands from the command history.</dd> 
<dt><b>history</b> <i>N</i> <i>COUNT</i>.</dt> 
<dd>Shows <i>COUNT</i> commands from the command history starting with <i>N</i>th command.</dd> 
<dt><b>import</b> <i>FILE-NAME</i> [<b>replace</b>] [<b>nometa</b>]</dt> 
<dd>Import data from a flat dump file <i>FILE-NAME</i>. If the <b>replace</b> argument is given, any records with the same keys as the already existing ones will replace them. The <b>nometa</b> argument turns off restoring meta-information from the dump file.</dd> 
<dt><b>list</b></dt> 
<dd>List the contents of the database.</dd> 
<dt><b>next</b> [<i>KEY</i>]</dt> 
<dd>Sequential access: fetch and display the next record. If the <i>KEY</i> is given, the record following the one with this key will be fetched.</dd> 
<dt><b>open</b> <i>FILE</i></dt> 
<dd>Open the database file <i>FILE</i>. If successful, any previously open database is closed. Otherwise, if the operation fails, the currently opened database remains unchanged.</dd>
<dd>This command takes additional information from the variables <b>open</b>, <b>lock</b>, <b>mmap</b>, and <b>sync</b>. See the section <b>VARIABLES</b>, for a detailed description of these.</dd></dl>
<dl> 
<dt><b>quit</b></dt> 
<dd>Close the database and quit the utility.</dd> 
<dt><b>reorganize</b></dt> 
<dd>Reorganize the database.</dd> 
<dt><b>set</b> [<i>VAR</i>=<i>VALUE</i>...]</dt> 
<dd>Without arguments, lists variables and their values. If arguments are specified, sets variables. Boolean variables can be set by specifying variable name, optionally prefixed with <b>no</b>, to set it to <b>false</b>.</dd> 
<dt><b>snapshot</b> <i>FILE</i> <i>FILE</i></dt> 
<dd>Analyzes two database snapshots and selects the most recent of them. In case of error, prints a detailed diagnostics. Use this command to manually recover from a crash. For details, please refer to the chapter <b>Crash Tolerance</b> in the <b>GDBM manual</b>.</dd> 
<dt><b>source</b> <i>FILE</i></dt> 
<dd>Read commands from the given <i>FILE</i>.</dd> 
<dt><b>status</b></dt> 
<dd>Print current program status.</dd> 
<dt><b>store</b> <i>KEY</i> <i>DATA</i></dt> 
<dd>Store the <i>DATA</i> with the given <i>KEY</i> in the database. If the <i>KEY</i> already exists, its data will be replaced.</dd> 
<dt><b>sync</b></dt> 
<dd>Synchronize the database file with the disk storage.</dd> 
<dt><b>upgrade</b></dt> 
<dd>Upgrade the database from the standard to the extended <i>numsync</i> format.</dd> 
<dt><b>unset</b> <i>VARIABLE</i>...</dt> 
<dd>Unsets listed variables.</dd> 
<dt><b>version</b></dt> 
<dd>Print the version of <b>gdbm</b>.</dd>
</dl> <h2>PIPES</h2>
<p>A command can be followed by a pipe sign (<b>|</b>) and a shell command. The meaning is the same as in Bourne shell: the output of the <b>gdbmtool</b> command is connected to the input of a shell command specified on the right side of <b>|</b>. In this case pager is disabled.</p> <h2>DATA DEFINITIONS</h2>
<p>The <b>define</b> statement provides a mechanism for defining key or content structures. It is similar to the <b>C</b> <b>struct</b> declaration:</p>

<pre><b>define</b> <b>key</b>|<b>content</b> <b>{</b> <i>defnlist</i> <b>}</b>
</pre>
<p>The <i>defnlist</i> is a comma-separated list of member declarations. Within <i>defnlist</i> the newline character looses its special meaning as the command terminator, so each declaration can appear on a separate line and arbitrary number of comments can be inserted to document the definition.</p>
<p>Each declaration has one of the following formats</p>

<pre><i>type</i> <i>name</i>
<i>type</i> <i>name</i> <b>[</b><i>N</i><b>]</b>
</pre>
<p>where <i>type</i> is a data type and <i>name</i> is the member name. The second format defines the member <i>name</i> as an array of <i>N</i> elements of <i>type</i>.</p>
<p>The supported types are:</p>

<pre>	type	meaning
	char	single byte (signed)
	short	signed short integer
	ushort	unsigned short integer
	int	signed integer
	unsigned	unsigned integer
	uint	ditto
	long	signed long integer
	ulong	unsigned long integer
	llong	signed long long integer
	ullong	unsigned long long integer
	float	a floating point number
	double	double-precision floating point number
	string	array of characters (see the <b>NOTE</b> below)
	stringz	null-terminated string of characters</pre>
<p>The following alignment declarations can be used within <i>defnlist</i>:</p>
<dl> 
<dt><b>offset</b> <i>N</i></dt> 
<dd>The next member begins at offset <i>N</i>.</dd> 
<dt><b>pad</b> <i>N</i></dt> 
<dd>Add <i>N</i> bytes of padding to the previous member.</dd>
</dl>
<p>For example:</p>

<pre><b>define content {</b>
<b>	int status,</b>
<b>	pad 8,</b>
<b>	char id[3],</b>
<b>	stringz name</b>
<b>}</b></pre>
<p>To define data consisting of a single data member, the following simplified construct can be used:</p>

<pre><b>define</b> <b>key</b>|<b>content</b> <i>type</i></pre>
<p>where <i>type</i> is one of the types discussed above.</p>
<p><b>NOTE</b>: The <b>string</b> type can reasonably be used only if it is the last or the only member of the data structure. That's because it provides no information about the number of elements in the array, so it is interpreted to contain all bytes up to the end of the datum.</p> <h2>VARIABLES</h2>
<dl> 
<dt><b>confirm</b>, boolean</dt> 
<dd>Whether to ask for confirmation before certain destructive operations, such as truncating the existing database. Default is <b>true</b>.</dd> 
<dt><b>ps1</b>, string</dt> 
<dd>Primary prompt string. Its value can contain <i>conversion</i> <i>specifiers</i>, consisting of the <b>%</b> character followed by another character. These specifiers are expanded in the resulting prompt as follows:  <pre>	Sequence	Expansion
	<b>%f</b>	name of the db file
	<b>%p</b>	program name
	<b>%P</b>	package name (<b>gdbm</b>)
	<b>%_</b>	horizontal space (<b>ASCII</b> 32)
	<b>%v</b>	program version
	<b>%%</b>	<b>%</b></pre> <p>The default prompt is <b>%p&gt;%_</b>.</p> </dd> 
<dt><b>ps2</b>, string</dt> 
<dd>Secondary prompt. See <b>ps1</b> for a description of its value. This prompt is displayed before reading the second and subsequent lines of a multi-line command.</dd>
<dd>The default value is <b>%_&gt;%_</b>.</dd></dl>
<dl> 
<dt><b>delim1</b>, string</dt> 
<dd>A string used to delimit fields of a structured datum on output (see the section <b>DATA DEFINITIONS</b>).</dd>
<dd>Default is <b>,</b> (a comma). This variable cannot be unset.</dd></dl>
<dl> 
<dt><b>delim2</b>, string</dt> 
<dd>A string used to delimit array items when printing a structured datum.</dd>
<dd>Default is <b>,</b> (a comma). This variable cannot be unset.</dd></dl>
<dl> 
<dt><b>pager</b>, string</dt> 
<dd>The name and command line of the pager program to pipe output to. This program is used in interactive mode when the estimated number of output lines is greater then the number of lines on your screen.</dd>
<dd>The default value is inherited from the environment variable <b>PAGER</b>. Unsetting this variable disables paging.</dd></dl>
<dl> 
<dt><b>quiet</b>, boolean</dt> 
<dd>Whether to display welcome banner at startup. This variable should be set in a startup script file.</dd>
</dl>
<p>The following variables control how the database is opened:</p>
<dl> 
<dt><b>cachesize</b>, numeric</dt> 
<dd>Sets the cache size. By default this variable is not set.</dd> 
<dt><b>blocksize</b>, numeric</dt> 
<dd>Sets the block size. Unset by default.</dd> 
<dt><b>open</b>, string</dt> 
<dd>Open mode. The following values are allowed:</dd>
</dl> <dl> 
<dt><b>newdb</b></dt> 
<dd>Truncate the database if it exists or create a new one. Open it in read-write mode.</dd> 
<dt><b>wrcreat</b> or <b>rw</b></dt> 
<dd>Open the database in read-write mode. Create it if it does not exist. This is the default.</dd> 
<dt><b>reader</b> or <b>readonly</b></dt> 
<dd>Open the database in read-only mode. Signal an error if it does not exist.</dd>
</dl> <dl> 
<dt><b>filemode</b>, octal</dt> 
<dd>Sets the file mode for newly created database files. Default is 0644.</dd> 
<dt><b>lock</b>, boolean</dt> 
<dd>Lock the database. This is the default.</dd> 
<dt><b>mmap</b>, boolean</dt> 
<dd>Use memory mapping. This is the default.</dd> 
<dt><b>coalesce</b>, boolean</dt> 
<dd>When set, this option causes adjacent free blocks to be merged which allows for more efficient memory management at the expense of a certain increase in CPU usage.</dd> 
<dt><b>centfree</b>, boolean</dt> 
<dd>Enables central free block pool. This causes all free blocks of space to be placed in the global pool, thereby speeding up the allocation of data space.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gdbm_dump/">gdbm_dump</a></b>(1), <b><a href="/docs/linux/man/1-gdbm_load/">gdbm_load</a></b>(1), <b><a href="/docs/linux/man/3-gdbm/">gdbm</a></b>(3).</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-gdbm@gnu.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2013-2025 Free Software Foundation, Inc <br/> License GPLv3+: GNU GPL version 3 or later &lt;http://gnu.org/licenses/gpl.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
