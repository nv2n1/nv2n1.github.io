---

title: "postalias(1)"
name: "postalias"
section: "1"
letter: "p"
url: "/docs/linux/man/1-postalias/"
description: "postalias – Postfix alias database maintenance"
---

<p>postalias – Postfix alias database maintenance</p> <h2>SYNOPSIS</h2>
<pre><code></code></pre><p>postalias [-Nfijnoprsuvw] [-c config_dir] [-d key] [-q key] [file_type:]file_name ...</p><h2>DESCRIPTION</h2><p>The <b><a href="/docs/linux/man/1-postalias/">postalias</a></b>(1) command creates or queries one or more Postfix alias databases, or updates an existing one. The input and output file formats are expected to be compatible with Sendmail version 8, and are expected to be suitable for use as NIS alias maps.</p>
<p>If the result files do not exist they will be created with the same group and other read permissions as their source file.</p>
<p>While a database update is in progress, signal delivery is postponed, and an exclusive, advisory, lock is placed on the entire database, in order to avoid surprises in spectator processes.</p>
<p>The format of Postfix alias input files is described in <b><a href="/docs/linux/man/5-aliases/">aliases</a></b>(5).</p>
<p>By default the lookup key is mapped to lowercase to make the lookups case insensitive; as of Postfix 2.3 this case folding happens only with tables whose lookup keys are fixed-case strings such as btree:, dbm: or hash:. With earlier versions, the lookup key is folded even with tables where a lookup field can match both upper and lower case text, such as regexp: and pcre:. This resulted in loss of information with $<i>number</i> substitutions.</p>
<p>Options:</p>
<dl> 
<dt><b>-c </b><i>config_dir</i></dt> 
<dd>Read the <b>main.cf</b> configuration file in the named directory instead of the default configuration directory.</dd> 
<dt><b>-d </b><i>key</i></dt> 
<dd>Search the specified maps for <i>key</i> and remove one entry per map. The exit status is zero when the requested information was found. <p>If a key value of <b>-</b> is specified, the program reads key values from the standard input stream. The exit status is zero when at least one of the requested keys was found.</p> </dd> 
<dt><b>-f</b></dt> 
<dd>Do not fold the lookup key to lower case while creating or querying a table. <p>With Postfix version 2.3 and later, this option has no effect for regular expression tables. There, case folding is controlled by appending a flag to a pattern.</p> </dd> 
<dt><b>-i</b></dt> 
<dd>Incremental mode. Read entries from standard input and do not truncate an existing database. By default, <b><a href="/docs/linux/man/1-postalias/">postalias</a></b>(1) creates a new database from the entries in <i>file_name</i>.</dd> 
<dt><b>-j</b></dt> 
<dd>JSON output. Format the output from <b>-q</b> and <b>-s</b> as one <b>{&quot;</b><i>key</i><b>&quot;: &quot;</b><i>value</i><b>&quot;}</b> object per line. <p>This feature is available in Postfix version 3.11 and later.</p> </dd> 
<dt><b>-N</b></dt> 
<dd>Include the terminating null character that terminates lookup keys and values. By default, <b><a href="/docs/linux/man/1-postalias/">postalias</a></b>(1) does whatever is the default for the host operating system.</dd> 
<dt><b>-n</b></dt> 
<dd>Don't include the terminating null character that terminates lookup keys and values. By default, <b><a href="/docs/linux/man/1-postalias/">postalias</a></b>(1) does whatever is the default for the host operating system.</dd> 
<dt><b>-o</b></dt> 
<dd>Do not release root privileges when processing a non-root input file. By default, <b><a href="/docs/linux/man/1-postalias/">postalias</a></b>(1) drops root privileges and runs as the source file owner instead.</dd> 
<dt><b>-p</b></dt> 
<dd>Do not inherit the file access permissions from the input file when creating a new file. Instead, create a new file with default access permissions (mode 0644).</dd> 
<dt><b>-q </b><i>key</i></dt> 
<dd>Search the specified maps for <i>key</i> and write the first value found to the standard output stream. The exit status is zero when the requested information was found. <p>Note: this performs a single query with the key as specified, and does not make iterative queries with substrings of the key as described in the <a href="/docs/linux/man/5-aliases/">aliases</a>(5) manual page.</p> <p>If a key value of <b>-</b> is specified, the program reads key values from the standard input stream and writes one line of <i>key: value</i> output for each key that was found. The exit status is zero when at least one of the requested keys was found.</p> </dd> 
<dt><b>-r</b></dt> 
<dd>When updating a table, do not complain about attempts to update existing entries, and make those updates anyway.</dd> 
<dt><b>-s</b></dt> 
<dd>Retrieve all database elements, and write one line of <i>key: value</i> output for each element. The elements are printed in database order, which is not necessarily the same as the original input order. This feature is available in Postfix version 2.2 and later, and is not available for all database types.</dd> 
<dt><b>-u</b></dt> 
<dd>Disable UTF-8 support. UTF-8 support is enabled by default when &quot;smtputf8_enable = yes&quot;. It requires that keys and values are valid UTF-8 strings.</dd> 
<dt><b>-v</b></dt> 
<dd>Enable verbose logging for debugging purposes. Multiple <b>-v</b> options make the software increasingly verbose.</dd> 
<dt><b>-w</b></dt> 
<dd>When updating a table, do not complain about attempts to update existing entries, and ignore those attempts.</dd>
</dl>
<p>Arguments:</p>
<dl> 
<dt><i>file_type</i></dt> 
<dd>The database type. To find out what types are supported, use the &quot;<b>postconf -m</b>&quot; command. <p>When no <i>file_type</i> is specified, the software uses the database type specified via the <b>default_database_type</b> configuration parameter. The default value for this parameter depends on the host environment.</p> <p>The <b><a href="/docs/linux/man/1-postalias/">postalias</a></b>(1) command can query any supported file type, but it can create only the following file types:</p> </dd>
</dl> <dl> 
<dt><b>btree</b></dt> 
<dd>The output is a btree file, named <i>file_name</i><b>.db</b>. This is available on systems with support for <b>db</b> databases.</dd> 
<dt><b>cdb</b></dt> 
<dd>The output is one file named <i>file_name</i><b>.cdb</b>. This is available on systems with support for <b>cdb</b> databases.</dd> 
<dt><b>dbm</b></dt> 
<dd>The output consists of two files, named <i>file_name</i><b>.pag</b> and <i>file_name</i><b>.dir</b>. This is available on systems with support for <b>dbm</b> databases.</dd> 
<dt><b>fail</b></dt> 
<dd>A table that reliably fails all requests. The lookup table name is used for logging only. This table exists to simplify Postfix error tests.</dd> 
<dt><b>hash</b></dt> 
<dd>The output is a hashed file, named <i>file_name</i><b>.db</b>. This is available on systems with support for <b>db</b> databases.</dd> 
<dt><b>lmdb</b></dt> 
<dd>The output is a btree-based file, named <i>file_name</i><b>.lmdb</b>. <b>lmdb</b> supports concurrent writes and reads from different processes, unlike other supported file-based tables. This is available on systems with support for <b>lmdb</b> databases.</dd> 
<dt><b>sdbm</b></dt> 
<dd>The output consists of two files, named <i>file_name</i><b>.pag</b> and <i>file_name</i><b>.dir</b>. This is available on systems with support for <b>sdbm</b> databases.</dd>
</dl> <dl> 
<dt><i>file_name</i></dt> 
<dd>The name of the alias database source file when creating a database.</dd>
</dl> <h2>DIAGNOSTICS</h2><p>Problems are logged to the standard error stream and to <b>syslogd</b>(8) or <b>postlogd</b>(8). No output means that no problems were detected. Duplicate entries are skipped and are flagged with a warning.</p>
<p><b><a href="/docs/linux/man/1-postalias/">postalias</a></b>(1) terminates with zero exit status in case of success (including successful &quot;<b>postalias -q</b>&quot; lookup) and terminates with non-zero exit status in case of failure.</p> <h2>ENVIRONMENT</h2>
<pre></pre>
<dl> 
<dt><b>MAIL_CONFIG</b></dt> 
<dd>Directory with Postfix configuration files.</dd> 
<dt><b>MAIL_VERBOSE</b></dt> 
<dd>Enable verbose logging for debugging purposes.</dd>
</dl> <h2>CONFIGURATION PARAMETERS</h2>
<pre></pre>
<p>The following <b>main.cf</b> parameters are especially relevant to this program.</p>
<p>The text below provides only a parameter summary. See <b><a href="/docs/linux/man/5-postconf/">postconf</a></b>(5) for more details including examples.</p>
<dl> 
<dt><b>alias_database (see 'postconf -d' output)</b></dt> 
<dd>The alias databases for <b><a href="/docs/linux/man/8-local/">local</a></b>(8) delivery that are updated with &quot;<b>newaliases</b>&quot; or with &quot;<b>sendmail -bi</b>&quot;.</dd> 
<dt><b>config_directory (see 'postconf -d' output)</b></dt> 
<dd>The default location of the Postfix main.cf and master.cf configuration files.</dd> 
<dt><b>berkeley_db_create_buffer_size (16777216)</b></dt> 
<dd>The per-table I/O buffer size for programs that create Berkeley DB hash or btree tables.</dd> 
<dt><b>berkeley_db_read_buffer_size (131072)</b></dt> 
<dd>The per-table I/O buffer size for programs that read Berkeley DB hash or btree tables.</dd> 
<dt><b>default_database_type (see 'postconf -d' output)</b></dt> 
<dd>The default database type for use in <b><a href="/docs/linux/man/1-newaliases/">newaliases</a></b>(1), <b><a href="/docs/linux/man/1-postalias/">postalias</a></b>(1) and <b><a href="/docs/linux/man/1-postmap/">postmap</a></b>(1) commands.</dd> 
<dt><b>import_environment (see 'postconf -d' output)</b></dt> 
<dd>The list of environment variables that a privileged Postfix process will import from a non-Postfix parent process, or name=value environment overrides.</dd> 
<dt><b>smtputf8_enable (yes)</b></dt> 
<dd>Enable preliminary SMTPUTF8 support for the protocols described in RFC 6531, RFC 6532, and RFC 6533.</dd> 
<dt><b>syslog_facility (mail)</b></dt> 
<dd>The syslog facility of Postfix logging.</dd> 
<dt><b>syslog_name (see 'postconf -d' output)</b></dt> 
<dd>A prefix that is prepended to the process name in syslog records, so that, for example, &quot;smtpd&quot; becomes &quot;prefix/smtpd&quot;.</dd>
</dl>
<p>Available in Postfix 2.11 and later:</p>
<dl> 
<dt><b>lmdb_map_size (16777216)</b></dt> 
<dd>The initial OpenLDAP LMDB database size limit in bytes.</dd>
</dl> <h2>STANDARDS</h2>
<pre>RFC 822 (ARPA Internet Text Messages)</pre> <h2>SEE ALSO</h2>
<pre>aliases(5), format of alias database input file.
local(8), Postfix local delivery agent.
postconf(1), supported database types
postconf(5), configuration parameters
postmap(1), create/update/query lookup tables
newaliases(1), Sendmail compatibility interface.
postlogd(8), Postfix logging
syslogd(8), system logging</pre> <h2>README FILES</h2>
<pre></pre>
<p>Use &quot;<b>postconf readme_directory</b>&quot; or &quot;<b>postconf html_directory</b>&quot; to locate this information.</p>
<pre>DATABASE_README, Postfix lookup table overview</pre> <h2>LICENSE</h2>
<pre></pre>
<p>The Secure Mailer license must be distributed with this software.</p> <h2>AUTHOR(S)</h2>
<pre>Wietse Venema
IBM T.J. Watson Research
P.O. Box 704
Yorktown Heights, NY 10598, USA
Wietse Venema
Google, Inc.
111 8th Avenue
New York, NY 10011, USA</pre>
