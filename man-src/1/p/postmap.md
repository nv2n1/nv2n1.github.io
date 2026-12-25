---

title: "postmap(1)"
name: "postmap"
section: "1"
letter: "p"
url: "/docs/linux/man/1-postmap/"
description: "postmap – Postfix lookup table management"
---

<p>postmap – Postfix lookup table management</p> <h2>SYNOPSIS</h2>
<pre><code></code></pre><p>postmap [-bfFhijmnNoprsuUvw] [-c config_dir] [-d key] [-q key] [file_type:]file_name ...</p><h2>DESCRIPTION</h2><p>The <b><a href="/docs/linux/man/1-postmap/">postmap</a></b>(1) command creates or queries one or more Postfix lookup tables, or updates an existing one.</p>
<p>If the result files do not exist they will be created with the same group and other read permissions as their source file.</p>
<p>While the table update is in progress, signal delivery is postponed, and an exclusive, advisory, lock is placed on the entire table, in order to avoid surprises in spectator processes.</p> <h2>INPUT FILE FORMAT</h2>
<pre></pre>
<p>The format of a lookup table input file is as follows:</p>
<ul> <li>A table entry has the form  <pre>     <i>key</i> whitespace <i>value</i></pre> </li> <li>Empty lines and whitespace-only lines are ignored, as are lines whose first non-whitespace character is a `#'.</li> <li>A logical line starts with non-whitespace text. A line that starts with whitespace continues a logical line.</li>
</ul>
<p>The <i>key</i> and <i>value</i> are processed as is, except that surrounding white space is stripped off. Whitespace in lookup keys is supported in Postfix 3.2 and later, by surrounding the key with double quote characters `&quot;'. Within the double quotes, double quote `&quot;' and backslash `\' characters can be included by quoting them with a preceding backslash.</p>
<p>When the <b>-F</b> option is given, the <i>value</i> must specify one or more filenames separated by comma and/or whitespace; <b><a href="/docs/linux/man/1-postmap/">postmap</a></b>(1) will concatenate the file content (with a newline character inserted between files) and will store the base64-encoded result instead of the <i>value</i>.</p>
<p>When the <i>key</i> specifies email address information, the localpart should be enclosed with double quotes if required by RFC 5322. For example, an address localpart that contains &quot;;&quot;, or a localpart that starts or ends with &quot;.&quot;.</p>
<p>By default the lookup key is mapped to lowercase to make the lookups case insensitive; as of Postfix 2.3 this case folding happens only with tables whose lookup keys are fixed-case strings such as btree:, dbm: or hash:. With earlier versions, the lookup key is folded even with tables where a lookup field can match both upper and lower case text, such as regexp: and pcre:. This resulted in loss of information with $<i>number</i> substitutions.</p> <h2>COMMAND-LINE ARGUMENTS</h2>
<pre></pre>
<dl> 
<dt><b>-b</b></dt> 
<dd>Enable message body query mode. When reading lookup keys from standard input with &quot;<b>-q -</b>&quot;, process the input as if it is an email message in RFC 5322 format. Each line of body content becomes one lookup key. <p>By default, the <b>-b</b> option starts generating lookup keys at the first non-header line, and stops when the end of the message is reached. To simulate <b><a href="/docs/linux/man/5-body_checks/">body_checks</a></b>(5) processing, enable MIME parsing with <b>-m</b>. With this, the <b>-b</b> option generates no body-style lookup keys for attachment MIME headers and for attached message/* headers.</p> <p>NOTE: with &quot;smtputf8_enable = yes&quot;, the <b>-b</b> option disables UTF-8 syntax checks on query keys and lookup results. Specify the <b>-U</b> option to force UTF-8 syntax checks anyway.</p> <p>This feature is available in Postfix version 2.6 and later.</p> </dd> 
<dt><b>-c </b><i>config_dir</i></dt> 
<dd>Read the <b>main.cf</b> configuration file in the named directory instead of the default configuration directory.</dd> 
<dt><b>-d </b><i>key</i></dt> 
<dd>Search the specified maps for <i>key</i> and remove one entry per map. The exit status is zero when the requested information was found. <p>If a key value of <b>-</b> is specified, the program reads key values from the standard input stream. The exit status is zero when at least one of the requested keys was found.</p> </dd> 
<dt><b>-f</b></dt> 
<dd>Do not fold the lookup key to lower case while creating or querying a table. <p>With Postfix version 2.3 and later, this option has no effect for regular expression tables. There, case folding is controlled by appending a flag to a pattern.</p> </dd> 
<dt><b>-F</b></dt> 
<dd>When querying a map, or listing a map, base64-decode each value. When creating a map from source file, process each value as a list of filenames, concatenate the content of those files, and store the base64-encoded result instead of the value (see INPUT FILE FORMAT for details). <p>This feature is available in Postfix version 3.4 and later.</p> </dd> 
<dt><b>-h</b></dt> 
<dd>Enable message header query mode. When reading lookup keys from standard input with &quot;<b>-q -</b>&quot;, process the input as if it is an email message in RFC 5322 format. Each logical header line becomes one lookup key. A multi-line header becomes one lookup key with one or more embedded newline characters. <p>By default, the <b>-h</b> option generates lookup keys until the first non-header line is reached. To simulate <b><a href="/docs/linux/man/5-header_checks/">header_checks</a></b>(5) processing, enable MIME parsing with <b>-m</b>. With this, the <b>-h</b> option also generates header-style lookup keys for attachment MIME headers and for attached message/* headers.</p> <p>NOTE: with &quot;smtputf8_enable = yes&quot;, the <b>-h</b> option option disables UTF-8 syntax checks on query keys and lookup results. Specify the <b>-U</b> option to force UTF-8 syntax checks anyway.</p> <p>This feature is available in Postfix version 2.6 and later.</p> </dd> 
<dt><b>-i</b></dt> 
<dd>Incremental mode. Read entries from standard input and do not truncate an existing database. By default, <b><a href="/docs/linux/man/1-postmap/">postmap</a></b>(1) creates a new database from the entries in <b>file_name</b>.</dd> 
<dt><b>-j</b></dt> 
<dd>JSON output. Format the output from <b>-q</b> and <b>-s</b> as one <b>{&quot;</b><i>key</i><b>&quot;: &quot;</b><i>value</i><b>&quot;}</b> object per line. <p>This feature is available in Postfix version 3.11 and later.</p> </dd> 
<dt><b>-m</b></dt> 
<dd>Enable MIME parsing with &quot;<b>-b</b>&quot; and &quot;<b>-h</b>&quot;. <p>This feature is available in Postfix version 2.6 and later.</p> </dd> 
<dt><b>-N</b></dt> 
<dd>Include the terminating null character that terminates lookup keys and values. By default, <b><a href="/docs/linux/man/1-postmap/">postmap</a></b>(1) does whatever is the default for the host operating system.</dd> 
<dt><b>-n</b></dt> 
<dd>Don't include the terminating null character that terminates lookup keys and values. By default, <b><a href="/docs/linux/man/1-postmap/">postmap</a></b>(1) does whatever is the default for the host operating system.</dd> 
<dt><b>-o</b></dt> 
<dd>Do not release root privileges when processing a non-root input file. By default, <b><a href="/docs/linux/man/1-postmap/">postmap</a></b>(1) drops root privileges and runs as the source file owner instead.</dd> 
<dt><b>-p</b></dt> 
<dd>Do not inherit the file access permissions from the input file when creating a new file. Instead, create a new file with default access permissions (mode 0644).</dd> 
<dt><b>-q </b><i>key</i></dt> 
<dd>Search the specified maps for <i>key</i> and write the first value found to the standard output stream. The exit status is zero when the requested information was found. <p>Note: this performs a single query with the key as specified, and does not make iterative queries with substrings of the key as described for <a href="/docs/linux/man/5-access/">access</a>(5), <a href="/docs/linux/man/5-canonical/">canonical</a>(5), <a href="/docs/linux/man/5-transport/">transport</a>(5), <a href="/docs/linux/man/5-virtual/">virtual</a>(5) and other Postfix table-driven features.</p> <p>If a key value of <b>-</b> is specified, the program reads key values from the standard input stream and writes one line of <i>key value</i> output for each key that was found. The exit status is zero when at least one of the requested keys was found.</p> </dd> 
<dt><b>-r</b></dt> 
<dd>When updating a table, do not complain about attempts to update existing entries, and make those updates anyway.</dd> 
<dt><b>-s</b></dt> 
<dd>Retrieve all database elements, and write one line of <i>key value</i> output for each element. The elements are printed in database order, which is not necessarily the same as the original input order. <p>This feature is available in Postfix version 2.2 and later, and is not available for all database types.</p> </dd> 
<dt><b>-u</b></dt> 
<dd>Disable UTF-8 support. UTF-8 support is enabled by default when &quot;smtputf8_enable = yes&quot;. It requires that keys and values are valid UTF-8 strings.</dd> 
<dt><b>-U</b></dt> 
<dd>With &quot;smtputf8_enable = yes&quot;, force UTF-8 syntax checks with the <b>-b</b> and <b>-h</b> options.</dd> 
<dt><b>-v</b></dt> 
<dd>Enable verbose logging for debugging purposes. Multiple <b>-v</b> options make the software increasingly verbose.</dd> 
<dt><b>-w</b></dt> 
<dd>When updating a table, do not complain about attempts to update existing entries, and ignore those attempts.</dd>
</dl>
<p>Arguments:</p>
<dl> 
<dt><i>file_type</i></dt> 
<dd>The database type. To find out what types are supported, use the &quot;<b>postconf -m</b>&quot; command. <p>When no <i>file_type</i> is specified, the software uses the database type specified via the <b>default_database_type</b> configuration parameter. The default value for this parameter depends on the host environment.</p> <p>The <b><a href="/docs/linux/man/1-postmap/">postmap</a></b>(1) command can query any supported file type, but it can create only the following file types:</p> </dd>
</dl> <dl> 
<dt><b>btree</b></dt> 
<dd>The output file is a btree file, named <i>file_name</i><b>.db</b>. This is available on systems with support for <b>db</b> databases.</dd> 
<dt><b>cdb</b></dt> 
<dd>The output consists of one file, named <i>file_name</i><b>.cdb</b>. This is available on systems with support for <b>cdb</b> databases.</dd> 
<dt><b>dbm</b></dt> 
<dd>The output consists of two files, named <i>file_name</i><b>.pag</b> and <i>file_name</i><b>.dir</b>. This is available on systems with support for <b>dbm</b> databases.</dd> 
<dt><b>fail</b></dt> 
<dd>A table that reliably fails all requests. The lookup table name is used for logging only. This table exists to simplify Postfix error tests.</dd> 
<dt><b>hash</b></dt> 
<dd>The output file is a hashed file, named <i>file_name</i><b>.db</b>. This is available on systems with support for <b>db</b> databases.</dd> 
<dt><b>lmdb</b></dt> 
<dd>The output is a btree-based file, named <i>file_name</i><b>.lmdb</b>. <b>lmdb</b> supports concurrent writes and reads from different processes, unlike other supported file-based tables. This is available on systems with support for <b>lmdb</b> databases.</dd> 
<dt><b>sdbm</b></dt> 
<dd>The output consists of two files, named <i>file_name</i><b>.pag</b> and <i>file_name</i><b>.dir</b>. This is available on systems with support for <b>sdbm</b> databases.</dd>
</dl> <dl> 
<dt><i>file_name</i></dt> 
<dd>The name of the lookup table source file when rebuilding a database.</dd>
</dl> <h2>DIAGNOSTICS</h2><p>Problems are logged to the standard error stream and to <b>syslogd</b>(8) or <b>postlogd</b>(8). No output means that no problems were detected. Duplicate entries are skipped and are flagged with a warning.</p>
<p><b><a href="/docs/linux/man/1-postmap/">postmap</a></b>(1) terminates with zero exit status in case of success (including successful &quot;<b>postmap -q</b>&quot; lookup) and terminates with non-zero exit status in case of failure.</p> <h2>ENVIRONMENT</h2>
<pre></pre>
<dl> 
<dt><b>MAIL_CONFIG</b></dt> 
<dd>Directory with Postfix configuration files.</dd> 
<dt><b>MAIL_VERBOSE</b></dt> 
<dd>Enable verbose logging for debugging purposes.</dd>
</dl> <h2>CONFIGURATION PARAMETERS</h2>
<pre></pre>
<p>The following <b>main.cf</b> parameters are especially relevant to this program. The text below provides only a parameter summary. See <b><a href="/docs/linux/man/5-postconf/">postconf</a></b>(5) for more details including examples.</p>
<dl> 
<dt><b>berkeley_db_create_buffer_size (16777216)</b></dt> 
<dd>The per-table I/O buffer size for programs that create Berkeley DB hash or btree tables.</dd> 
<dt><b>berkeley_db_read_buffer_size (131072)</b></dt> 
<dd>The per-table I/O buffer size for programs that read Berkeley DB hash or btree tables.</dd> 
<dt><b>config_directory (see 'postconf -d' output)</b></dt> 
<dd>The default location of the Postfix main.cf and master.cf configuration files.</dd> 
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
</dl> <h2>SEE ALSO</h2>
<pre>postalias(1), create/update/query alias database
postconf(1), supported database types
postconf(5), configuration parameters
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
