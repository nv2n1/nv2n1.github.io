---

title: "pg_dumpall(1)"
name: "pg_dumpall"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pg_dumpall/"
description: "pg_dumpall – extract a PostgreSQL database cluster into a script file"
---

<p>pg_dumpall – extract a PostgreSQL database cluster into a script file</p> <h2>SYNOPSIS</h2>
<pre><code>pg_dumpall [connection-option...]
    [option...]</code></pre><h2>DESCRIPTION</h2>
<p>pg_dumpall is a utility for writing out (“dumping”) all PostgreSQL databases of a cluster into one script file. The script file contains SQL commands that can be used as input to <b><a href="/docs/linux/man/1-psql/">psql</a></b>(1) to restore the databases. It does this by calling <b><a href="/docs/linux/man/1-pg_dump/">pg_dump</a></b>(1) for each database in the cluster. pg_dumpall also dumps global objects that are common to all databases, namely database roles, tablespaces, and privilege grants for configuration parameters. (pg_dump does not save these objects.)</p>
<p>Since pg_dumpall reads tables from all databases you will most likely have to connect as a database superuser in order to produce a complete dump. Also you will need superuser privileges to execute the saved script in order to be allowed to add roles and create databases.</p>
<p>The SQL script will be written to the standard output. Use the <b>-f</b>/<b>--file</b> option or shell operators to redirect it into a file.</p>
<p>pg_dumpall needs to connect several times to the PostgreSQL server (once per database). If you use password authentication it will ask for a password each time. It is convenient to have a ~/.pgpass file in such cases. See Section 32.16 for more information.</p>

<p><br/>
<b>Warning</b>
</p><p>Restoring a dump causes the destination to execute arbitrary code of the source superusers' choice. Partial dumps and partial restores do not limit that. If the source superusers are not trusted, the dumped SQL statements must be inspected before restoring. Note that the client running the dump and restore need not trust the source or destination superusers.</p>
 <h2>OPTIONS</h2>
<p>The following command-line options control the content and format of the output.</p>
<p><b>-a</b> <br/> <b>--data-only</b></p>
<p>Dump only the data, not the schema (data definitions) or statistics.</p>
<p><b>-c</b> <br/> <b>--clean</b></p>
<p>Emit SQL commands to <b>DROP</b> all the dumped databases, roles, and tablespaces before recreating them. This option is useful when the restore is to overwrite an existing cluster. If any of the objects do not exist in the destination cluster, ignorable error messages will be reported during restore, unless <b>--if-exists</b> is also specified.</p>
<p><b>-E </b><b></b><i>encoding</i> <br/> <b>--encoding=</b><b></b><i>encoding</i></p>
<p>Create the dump in the specified character set encoding. By default, the dump is created in the database encoding. (Another way to get the same result is to set the <b>PGCLIENTENCODING</b> environment variable to the desired dump encoding.)</p>
<p><b>-f </b><b></b><i>filename</i> <br/> <b>--file=</b><b></b><i>filename</i></p>
<p>Send output to the specified file. If this is omitted, the standard output is used.</p>
<p><b>-g</b> <br/> <b>--globals-only</b></p>
<p>Dump only global objects (roles and tablespaces), no databases.</p>
<p><b>-O</b> <br/> <b>--no-owner</b></p>
<p>Do not output commands to set ownership of objects to match the original database. By default, pg_dumpall issues <b>ALTER OWNER</b> or <b>SET SESSION AUTHORIZATION</b> statements to set ownership of created schema elements. These statements will fail when the script is run unless it is started by a superuser (or the same user that owns all of the objects in the script). To make a script that can be restored by any user, but will give that user ownership of all the objects, specify <b>-O</b>.</p>
<p><b>-r</b> <br/> <b>--roles-only</b></p>
<p>Dump only roles, no databases or tablespaces.</p>
<p><b>-s</b> <br/> <b>--schema-only</b></p>
<p>Dump only the object definitions (schema), not data.</p>
<p><b>-S </b><b></b><i>username</i> <br/> <b>--superuser=</b><b></b><i>username</i></p>
<p>Specify the superuser user name to use when disabling triggers. This is relevant only if <b>--disable-triggers</b> is used. (Usually, it's better to leave this out, and instead start the resulting script as superuser.)</p>
<p><b>-t</b> <br/> <b>--tablespaces-only</b></p>
<p>Dump only tablespaces, no databases or roles.</p>
<p><b>-v</b> <br/> <b>--verbose</b></p>
<p>Specifies verbose mode. This will cause pg_dumpall to output start/stop times to the dump file, and progress messages to standard error. Repeating the option causes additional debug-level messages to appear on standard error. The option is also passed down to pg_dump.</p>
<p><b>-V</b> <br/> <b>--version</b></p>
<p>Print the pg_dumpall version and exit.</p>
<p><b>-x</b> <br/> <b>--no-privileges</b> <br/> <b>--no-acl</b></p>
<p>Prevent dumping of access privileges (grant/revoke commands).</p>
<p><b>--binary-upgrade</b></p>
<p>This option is for use by in-place upgrade utilities. Its use for other purposes is not recommended or supported. The behavior of the option may change in future releases without notice.</p>
<p><b>--column-inserts</b> <br/> <b>--attribute-inserts</b></p>
<p>Dump data as <b>INSERT</b> commands with explicit column names (INSERT INTO <i>table</i> (<i>column</i>, ...) VALUES ...). This will make restoration very slow; it is mainly useful for making dumps that can be loaded into non-PostgreSQL databases.</p>
<p><b>--disable-dollar-quoting</b></p>
<p>This option disables the use of dollar quoting for function bodies, and forces them to be quoted using SQL standard string syntax.</p>
<p><b>--disable-triggers</b></p>
<p>This option is relevant only when creating a dump with data and without schema. It instructs pg_dumpall to include commands to temporarily disable triggers on the target tables while the data is restored. Use this if you have referential integrity checks or other triggers on the tables that you do not want to invoke during data restore.</p><p>Presently, the commands emitted for <b>--disable-triggers</b> must be done as superuser. So, you should also specify a superuser name with <b>-S</b>, or preferably be careful to start the resulting script as a superuser.</p> <p><b>--exclude-database=</b><b></b><i>pattern</i></p>
<p>Do not dump databases whose name matches <i>pattern</i>. Multiple patterns can be excluded by writing multiple <b>--exclude-database</b> switches. The <i>pattern</i> parameter is interpreted as a pattern according to the same rules used by psql's \d commands (see Patterns), so multiple databases can also be excluded by writing wildcard characters in the pattern. When using wildcards, be careful to quote the pattern if needed to prevent shell wildcard expansion.</p>
<p><b>--extra-float-digits=</b><b></b><i>ndigits</i></p>
<p>Use the specified value of extra_float_digits when dumping floating-point data, instead of the maximum available precision. Routine dumps made for backup purposes should not use this option.</p>
<p><b>--filter=</b><b></b><i>filename</i></p>
<p>Specify a filename from which to read patterns for databases excluded from the dump. The patterns are interpreted according to the same rules as <b>--exclude-database</b>. To read from STDIN, use - as the filename. The <b>--filter</b> option can be specified in conjunction with <b>--exclude-database</b> for excluding databases, and can also be specified more than once for multiple filter files.</p><p>The file lists one database pattern per row, with the following format:</p>
 <pre>exclude database <i>PATTERN</i></pre> <p>Lines starting with # are considered comments and ignored. Comments can be placed after an object pattern row as well. Blank lines are also ignored. See Patterns for how to perform quoting in patterns.</p> <p><b>--if-exists</b></p>
<p>Use DROP ... IF EXISTS commands to drop objects in <b>--clean</b> mode. This suppresses “does not exist” errors that might otherwise be reported. This option is not valid unless <b>--clean</b> is also specified.</p>
<p><b>--inserts</b></p>
<p>Dump data as <b>INSERT</b> commands (rather than <b>COPY</b>). This will make restoration very slow; it is mainly useful for making dumps that can be loaded into non-PostgreSQL databases. Note that the restore might fail altogether if you have rearranged column order. The <b>--column-inserts</b> option is safer, though even slower.</p>
<p><b>--load-via-partition-root</b></p>
<p>When dumping data for a table partition, make the <b>COPY</b> or <b>INSERT</b> statements target the root of the partitioning hierarchy that contains it, rather than the partition itself. This causes the appropriate partition to be re-determined for each row when the data is loaded. This may be useful when restoring data on a server where rows do not always fall into the same partitions as they did on the original server. That could happen, for example, if the partitioning column is of type text and the two systems have different definitions of the collation used to sort the partitioning column.</p>
<p><b>--lock-wait-timeout=</b><b></b><i>timeout</i></p>
<p>Do not wait forever to acquire shared table locks at the beginning of the dump. Instead, fail if unable to lock a table within the specified <i>timeout</i>. The timeout may be specified in any of the formats accepted by <b>SET statement_timeout</b>.</p>
<p><b>--no-comments</b></p>
<p>Do not dump <b>COMMENT</b> commands.</p>
<p><b>--no-data</b></p>
<p>Do not dump data.</p>
<p><b>--no-policies</b></p>
<p>Do not dump row security policies.</p>
<p><b>--no-publications</b></p>
<p>Do not dump publications.</p>
<p><b>--no-role-passwords</b></p>
<p>Do not dump passwords for roles. When restored, roles will have a null password, and password authentication will always fail until the password is set. Since password values aren't needed when this option is specified, the role information is read from the catalog view pg_roles instead of pg_authid. Therefore, this option also helps if access to pg_authid is restricted by some security policy.</p>
<p><b>--no-schema</b></p>
<p>Do not dump schema (data definitions).</p>
<p><b>--no-security-labels</b></p>
<p>Do not dump security labels.</p>
<p><b>--no-statistics</b></p>
<p>Do not dump statistics. This is the default.</p>
<p><b>--no-subscriptions</b></p>
<p>Do not dump subscriptions.</p>
<p><b>--no-sync</b></p>
<p>By default, <b>pg_dumpall</b> will wait for all files to be written safely to disk. This option causes <b>pg_dumpall</b> to return without waiting, which is faster, but means that a subsequent operating system crash can leave the dump corrupt. Generally, this option is useful for testing but should not be used when dumping data from production installation.</p>
<p><b>--no-table-access-method</b></p>
<p>Do not output commands to select table access methods. With this option, all objects will be created with whichever table access method is the default during restore.</p>
<p><b>--no-tablespaces</b></p>
<p>Do not output commands to create tablespaces nor select tablespaces for objects. With this option, all objects will be created in whichever tablespace is the default during restore.</p>
<p><b>--no-toast-compression</b></p>
<p>Do not output commands to set TOAST compression methods. With this option, all columns will be restored with the default compression setting.</p>
<p><b>--no-unlogged-table-data</b></p>
<p>Do not dump the contents of unlogged tables. This option has no effect on whether or not the table definitions (schema) are dumped; it only suppresses dumping the table data.</p>
<p><b>--on-conflict-do-nothing</b></p>
<p>Add ON CONFLICT DO NOTHING to <b>INSERT</b> commands. This option is not valid unless <b>--inserts</b> or <b>--column-inserts</b> is also specified.</p>
<p><b>--quote-all-identifiers</b></p>
<p>Force quoting of all identifiers. This option is recommended when dumping a database from a server whose PostgreSQL major version is different from pg_dumpall's, or when the output is intended to be loaded into a server of a different major version. By default, pg_dumpall quotes only identifiers that are reserved words in its own major version. This sometimes results in compatibility issues when dealing with servers of other versions that may have slightly different sets of reserved words. Using <b>--quote-all-identifiers</b> prevents such issues, at the price of a harder-to-read dump script.</p>
<p><b>--restrict-key=</b><b></b><i>restrict_key</i></p>
<p>Use the provided string as the psql <b>\restrict</b> key in the dump output. If no restrict key is specified, pg_dumpall will generate a random one as needed. Keys may contain only alphanumeric characters.</p><p>This option is primarily intended for testing purposes and other scenarios that require repeatable output (e.g., comparing dump files). It is not recommended for general use, as a malicious server with advance knowledge of the key may be able to inject arbitrary code that will be executed on the machine that runs psql with the dump output.</p> <p><b>--rows-per-insert=</b><b></b><i>nrows</i></p>
<p>Dump data as <b>INSERT</b> commands (rather than <b>COPY</b>). Controls the maximum number of rows per <b>INSERT</b> command. The value specified must be a number greater than zero. Any error during restoring will cause only rows that are part of the problematic <b>INSERT</b> to be lost, rather than the entire table contents.</p>
<p><b>--statistics</b></p>
<p>Dump optimizer statistics.</p>
<p><b>--statistics-only</b></p>
<p>Dump only the statistics, not the schema (data definitions) or data. Optimizer statistics for tables, materialized views, foreign tables, and indexes are dumped.</p>
<p><b>--sequence-data</b></p>
<p>Include sequence data in the dump. This is the default behavior except when <b>--no-data</b>, <b>--schema-only</b>, or <b>--statistics-only</b> is specified.</p>
<p><b>--use-set-session-authorization</b></p>
<p>Output SQL-standard <b>SET SESSION AUTHORIZATION</b> commands instead of <b>ALTER OWNER</b> commands to determine object ownership. This makes the dump more standards compatible, but depending on the history of the objects in the dump, might not restore properly.</p>
<p><b>-?</b> <br/> <b>--help</b></p>
<p>Show help about pg_dumpall command line arguments, and exit.</p>
<p>The following command-line options control the database connection parameters.</p>
<p><b>-d </b><b></b><i>connstr</i> <br/> <b>--dbname=</b><b></b><i>connstr</i></p>
<p>Specifies parameters used to connect to the server, as a connection string; these will override any conflicting command line options.</p><p>The option is called --dbname for consistency with other client applications, but because pg_dumpall needs to connect to many databases, the database name in the connection string will be ignored. Use the -l option to specify the name of the database used for the initial connection, which will dump global objects and discover what other databases should be dumped.</p> <p><b>-h </b><b></b><i>host</i> <br/> <b>--host=</b><b></b><i>host</i></p>
<p>Specifies the host name of the machine on which the database server is running. If the value begins with a slash, it is used as the directory for the Unix domain socket. The default is taken from the <b>PGHOST</b> environment variable, if set, else a Unix domain socket connection is attempted.</p>
<p><b>-l </b><b></b><i>dbname</i> <br/> <b>--database=</b><b></b><i>dbname</i></p>
<p>Specifies the name of the database to connect to for dumping global objects and discovering what other databases should be dumped. If not specified, the postgres database will be used, and if that does not exist, template1 will be used.</p>
<p><b>-p </b><b></b><i>port</i> <br/> <b>--port=</b><b></b><i>port</i></p>
<p>Specifies the TCP port or local Unix domain socket file extension on which the server is listening for connections. Defaults to the <b>PGPORT</b> environment variable, if set, or a compiled-in default.</p>
<p><b>-U </b><b></b><i>username</i> <br/> <b>--username=</b><b></b><i>username</i></p>
<p>User name to connect as.</p>
<p><b>-w</b> <br/> <b>--no-password</b></p>
<p>Never issue a password prompt. If the server requires password authentication and a password is not available by other means such as a .pgpass file, the connection attempt will fail. This option can be useful in batch jobs and scripts where no user is present to enter a password.</p>
<p><b>-W</b> <br/> <b>--password</b></p>
<p>Force pg_dumpall to prompt for a password before connecting to a database.</p><p>This option is never essential, since pg_dumpall will automatically prompt for a password if the server demands password authentication. However, pg_dumpall will waste a connection attempt finding out that the server wants a password. In some cases it is worth typing <b>-W</b> to avoid the extra connection attempt.</p>
<p>Note that the password prompt will occur again for each database to be dumped. Usually, it's better to set up a ~/.pgpass file than to rely on manual password entry.</p> <p><b>--role=</b><b></b><i>rolename</i></p>
<p>Specifies a role name to be used to create the dump. This option causes pg_dumpall to issue a <b>SET ROLE</b> <i>rolename</i> command after connecting to the database. It is useful when the authenticated user (specified by <b>-U</b>) lacks privileges needed by pg_dumpall, but can switch to a role with the required rights. Some installations have a policy against logging in directly as a superuser, and use of this option allows dumps to be made without violating the policy.</p> <h2>ENVIRONMENT</h2>
<p><b>PGHOST</b> <br/> <b>PGOPTIONS</b> <br/> <b>PGPORT</b> <br/> <b>PGUSER</b></p>
<p>Default connection parameters</p>
<p><b>PG_COLOR</b></p>
<p>Specifies whether to use color in diagnostic messages. Possible values are always, auto and never.</p>
<p>This utility, like most other PostgreSQL utilities, also uses the environment variables supported by libpq (see Section 32.15).</p> <h2>NOTES</h2>
<p>Since pg_dumpall calls pg_dump internally, some diagnostic messages will refer to pg_dump.</p>
<p>The <b>--clean</b> option can be useful even when your intention is to restore the dump script into a fresh cluster. Use of <b>--clean</b> authorizes the script to drop and re-create the built-in postgres and template1 databases, ensuring that those databases will retain the same properties (for instance, locale and encoding) that they had in the source cluster. Without the option, those databases will retain their existing database-level properties, as well as any pre-existing contents.</p>
<p>When <b>--statistics</b> is specified, <b>pg_dumpall</b> will include most optimizer statistics in the resulting dump file. This does not include all statistics, such as those created explicitly with CREATE STATISTICS (<b>CREATE_STATISTICS</b>(7)), custom statistics added by an extension, or statistics collected by the cumulative statistics system. Therefore, it may still be useful to run <b>ANALYZE</b> on each database after restoring from a dump file to ensure optimal performance. You can also run <b>vacuumdb -a -z</b> to analyze all databases.</p>
<p>The dump script should not be expected to run completely without errors. In particular, because the script will issue <b>CREATE ROLE</b> for every role existing in the source cluster, it is certain to get a “role already exists” error for the bootstrap superuser, unless the destination cluster was initialized with a different bootstrap superuser name. This error is harmless and should be ignored. Use of the <b>--clean</b> option is likely to produce additional harmless error messages about non-existent objects, although you can minimize those by adding <b>--if-exists</b>.</p>
<p>pg_dumpall requires all needed tablespace directories to exist before the restore; otherwise, database creation will fail for databases in non-default locations.</p>
<p>It is generally recommended to use the <b>-X</b> (<b>--no-psqlrc</b>) option when restoring a database from a pg_dumpall script to ensure a clean restore process and prevent potential conflicts with non-default psql configurations. Additionally, because the pg_dumpall script may include psql meta-commands, it may be incompatible with clients other than psql.</p> <h2>EXAMPLES</h2>
<p>To dump all databases:</p>
 <pre>$ <b>pg_dumpall &gt; db.out</b></pre> <p>To restore database(s) from this file, you can use:</p>
 <pre>$ <b>psql -X -f db.out -d postgres</b></pre> <p>It is not important which database you connect to here since the script file created by pg_dumpall will contain the appropriate commands to create and connect to the saved databases. An exception is that if you specified <b>--clean</b>, you must connect to the postgres database initially; the script will attempt to drop other databases immediately, and that will fail for the database you are connected to.</p> <h2>SEE ALSO</h2>
<p>Check <b><a href="/docs/linux/man/1-pg_dump/">pg_dump</a></b>(1) for details on possible error conditions.</p>
