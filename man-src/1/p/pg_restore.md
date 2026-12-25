---

title: "pg_restore(1)"
name: "pg_restore"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pg_restore/"
description: "pg_restore – restore a PostgreSQL database from an archive file created by pg_dump"
---

<p>pg_restore – restore a PostgreSQL database from an archive file created by pg_dump</p> <h2>SYNOPSIS</h2>
<pre><code>pg_restore [connection-option...]
    [option...] [filename]</code></pre><h2>DESCRIPTION</h2>
<p>pg_restore is a utility for restoring a PostgreSQL database from an archive created by <b><a href="/docs/linux/man/1-pg_dump/">pg_dump</a></b>(1) in one of the non-plain-text formats. It will issue the commands necessary to reconstruct the database to the state it was in at the time it was saved. The archive files also allow pg_restore to be selective about what is restored, or even to reorder the items prior to being restored. The archive files are designed to be portable across architectures.</p>
<p>pg_restore can operate in two modes. If a database name is specified, pg_restore connects to that database and restores archive contents directly into the database. Otherwise, a script containing the SQL commands necessary to rebuild the database is created and written to a file or standard output. This script output is equivalent to the plain text output format of pg_dump. Some of the options controlling the output are therefore analogous to pg_dump options.</p>
<p>Obviously, pg_restore cannot restore information that is not present in the archive file. For instance, if the archive was made using the “dump data as <b>INSERT</b> commands” option, pg_restore will not be able to load the data using <b>COPY</b> statements.</p>

<p><br/>
<b>Warning</b>
</p><p>Restoring a dump causes the destination to execute arbitrary code of the source superusers' choice. Partial dumps and partial restores do not limit that. If the source superusers are not trusted, the dumped SQL statements must be inspected before restoring. Non-plain-text dumps can be inspected by using pg_restore's <b>--file</b> option. Note that the client running the dump and restore need not trust the source or destination superusers.</p>
 <h2>OPTIONS</h2>
<p>pg_restore accepts the following command line arguments.</p>
<p><i>filename</i></p>
<p>Specifies the location of the archive file (or directory, for a directory-format archive) to be restored. If not specified, the standard input is used.</p>
<p><b>-a</b> <br/> <b>--data-only</b></p>
<p>Restore only the data, not the schema (data definitions) or statistics. Table data, large objects, and sequence values are restored, if present in the archive.</p><p>This option is similar to, but for historical reasons not identical to, specifying <b>--section=data</b>.</p> <p><b>-c</b> <br/> <b>--clean</b></p>
<p>Before restoring database objects, issue commands to <b>DROP</b> all the objects that will be restored. This option is useful for overwriting an existing database. If any of the objects do not exist in the destination database, ignorable error messages will be reported, unless <b>--if-exists</b> is also specified.</p>
<p><b>-C</b> <br/> <b>--create</b></p>
<p>Create the database before restoring into it. If <b>--clean</b> is also specified, drop and recreate the target database before connecting to it.</p><p>With <b>--create</b>, pg_restore also restores the database's comment if any, and any configuration variable settings that are specific to this database, that is, any <b>ALTER DATABASE ... SET ...</b> and <b>ALTER ROLE ... IN DATABASE ... SET ...</b> commands that mention this database. Access privileges for the database itself are also restored, unless <b>--no-acl</b> is specified.</p>
<p>When this option is used, the database named with <b>-d</b> is used only to issue the initial <b>DROP DATABASE</b> and <b>CREATE DATABASE</b> commands. All data is restored into the database name that appears in the archive.</p> <p><b>-d </b><b></b><i>dbname</i> <br/> <b>--dbname=</b><b></b><i>dbname</i></p>
<p>Connect to database <i>dbname</i> and restore directly into the database. The <i>dbname</i> can be a connection string. If so, connection string parameters will override any conflicting command line options.</p>
<p><b>-e</b> <br/> <b>--exit-on-error</b></p>
<p>Exit if an error is encountered while sending SQL commands to the database. The default is to continue and to display a count of errors at the end of the restoration.</p>
<p><b>-f </b><b></b><i>filename</i> <br/> <b>--file=</b><b></b><i>filename</i></p>
<p>Specify output file for generated script, or for the listing when used with <b>-l</b>. Use - for stdout.</p>
<p><b>-F </b><b></b><i>format</i> <br/> <b>--format=</b><b></b><i>format</i></p>
<p>Specify format of the archive. It is not necessary to specify the format, since pg_restore will determine the format automatically. If specified, it can be one of the following:</p><p>c <br/> custom</p>
<p>The archive is in the custom format of pg_dump.</p>
<p>d <br/> directory</p>
<p>The archive is a directory archive.</p>
<p>t <br/> tar</p>
<p>The archive is a <b>tar</b> archive.</p> <p><b>-I </b><b></b><i>index</i> <br/> <b>--index=</b><b></b><i>index</i></p>
<p>Restore definition of named index only. Multiple indexes may be specified with multiple <b>-I</b> switches.</p>
<p><b>-j </b><b></b><i>number-of-jobs</i> <br/> <b>--jobs=</b><b></b><i>number-of-jobs</i></p>
<p>Run the most time-consuming steps of pg_restore — those that load data, create indexes, or create constraints — concurrently, using up to <i>number-of-jobs</i> concurrent sessions. This option can dramatically reduce the time to restore a large database to a server running on a multiprocessor machine. This option is ignored when emitting a script rather than connecting directly to a database server.</p><p>Each job is one process or one thread, depending on the operating system, and uses a separate connection to the server.</p>
<p>The optimal value for this option depends on the hardware setup of the server, of the client, and of the network. Factors include the number of CPU cores and the disk setup. A good place to start is the number of CPU cores on the server, but values larger than that can also lead to faster restore times in many cases. Of course, values that are too high will lead to decreased performance because of thrashing.</p>
<p>Only the custom and directory archive formats are supported with this option. The input must be a regular file or directory (not, for example, a pipe or standard input). Also, multiple jobs cannot be used together with the option <b>--single-transaction</b>.</p> <p><b>-l</b> <br/> <b>--list</b></p>
<p>List the table of contents of the archive. The output of this operation can be used as input to the <b>-L</b> option. Note that if filtering switches such as <b>-n</b> or <b>-t</b> are used with <b>-l</b>, they will restrict the items listed.</p>
<p><b>-L </b><b></b><i>list-file</i> <br/> <b>--use-list=</b><b></b><i>list-file</i></p>
<p>Restore only those archive elements that are listed in <i>list-file</i>, and restore them in the order they appear in the file. Note that if filtering switches such as <b>-n</b> or <b>-t</b> are used with <b>-L</b>, they will further restrict the items restored.</p><p><i>list-file</i> is normally created by editing the output of a previous <b>-l</b> operation. Lines can be moved or removed, and can also be commented out by placing a semicolon (;) at the start of the line. See below for examples.</p> <p><b>-n </b><b></b><i>schema</i> <br/> <b>--schema=</b><b></b><i>schema</i></p>
<p>Restore only objects that are in the named schema. Multiple schemas may be specified with multiple <b>-n</b> switches. This can be combined with the <b>-t</b> option to restore just a specific table.</p>
<p><b>-N </b><b></b><i>schema</i> <br/> <b>--exclude-schema=</b><b></b><i>schema</i></p>
<p>Do not restore objects that are in the named schema. Multiple schemas to be excluded may be specified with multiple <b>-N</b> switches.</p><p>When both <b>-n</b> and <b>-N</b> are given for the same schema name, the <b>-N</b> switch wins and the schema is excluded.</p> <p><b>-O</b> <br/> <b>--no-owner</b></p>
<p>Do not output commands to set ownership of objects to match the original database. By default, pg_restore issues <b>ALTER OWNER</b> or <b>SET SESSION AUTHORIZATION</b> statements to set ownership of created schema elements. These statements will fail unless the initial connection to the database is made by a superuser (or the same user that owns all of the objects in the script). With <b>-O</b>, any user name can be used for the initial connection, and this user will own all the created objects.</p>
<p><b>-P </b><b></b><i>function-name(argtype [, ...])</i> <br/> <b>--function=</b><b></b><i>function-name(argtype [, ...])</i></p>
<p>Restore the named function only. Be careful to spell the function name and arguments exactly as they appear in the dump file's table of contents. Multiple functions may be specified with multiple <b>-P</b> switches.</p>
<p><b>-R</b> <br/> <b>--no-reconnect</b></p>
<p>This option is obsolete but still accepted for backwards compatibility.</p>
<p><b>-s</b> <br/> <b>--schema-only</b></p>
<p>Restore only the schema (data definitions), not data, to the extent that schema entries are present in the archive.</p><p>This option cannot be used with <b>--data-only</b> or <b>--statistics-only</b>. It is similar to, but for historical reasons not identical to, specifying <b>--section=pre-data --section=post-data --no-statistics</b>.</p>
<p>(Do not confuse this with the <b>--schema</b> option, which uses the word “schema” in a different meaning.)</p> <p><b>-S </b><b></b><i>username</i> <br/> <b>--superuser=</b><b></b><i>username</i></p>
<p>Specify the superuser user name to use when disabling triggers. This is relevant only if <b>--disable-triggers</b> is used.</p>
<p><b>-t </b><b></b><i>table</i> <br/> <b>--table=</b><b></b><i>table</i></p>
<p>Restore definition and/or data of only the named table. For this purpose, “table” includes views, materialized views, sequences, and foreign tables. Multiple tables can be selected by writing multiple <b>-t</b> switches. This option can be combined with the <b>-n</b> option to specify table(s) in a particular schema.</p>
<p><br/>
<b>Note</b>
<br/>
When <b>-t</b> is specified, pg_restore makes no attempt to restore any other database objects that the selected table(s) might depend upon. Therefore, there is no guarantee that a specific-table restore into a clean database will succeed.</p> 
<p><br/>
<b>Note</b>
<br/>
This flag does not behave identically to the <b>-t</b> flag of pg_dump. There is not currently any provision for wild-card matching in pg_restore, nor can you include a schema name within its <b>-t</b>. And, while pg_dump's <b>-t</b> flag will also dump subsidiary objects (such as indexes) of the selected table(s), pg_restore's <b>-t</b> flag does not include such subsidiary objects.</p> 
<p><br/>
<b>Note</b>
<br/>
In versions prior to PostgreSQL 9.6, this flag matched only tables, not any other type of relation.</p> <p><b>-T </b><b></b><i>trigger</i> <br/> <b>--trigger=</b><b></b><i>trigger</i></p>
<p>Restore named trigger only. Multiple triggers may be specified with multiple <b>-T</b> switches.</p>
<p><b>-v</b> <br/> <b>--verbose</b></p>
<p>Specifies verbose mode. This will cause pg_restore to output detailed object comments and start/stop times to the output file, and progress messages to standard error. Repeating the option causes additional debug-level messages to appear on standard error.</p>
<p><b>-V</b> <br/> <b>--version</b></p>
<p>Print the pg_restore version and exit.</p>
<p><b>-x</b> <br/> <b>--no-privileges</b> <br/> <b>--no-acl</b></p>
<p>Prevent restoration of access privileges (grant/revoke commands).</p>
<p><b>-1</b> <br/> <b>--single-transaction</b></p>
<p>Execute the restore as a single transaction (that is, wrap the emitted commands in <b>BEGIN</b>/<b>COMMIT</b>). This ensures that either all the commands complete successfully, or no changes are applied. This option implies <b>--exit-on-error</b>.</p>
<p><b>--disable-triggers</b></p>
<p>This option is relevant only when performing a restore without schema. It instructs pg_restore to execute commands to temporarily disable triggers on the target tables while the data is restored. Use this if you have referential integrity checks or other triggers on the tables that you do not want to invoke during data restore.</p><p>Presently, the commands emitted for <b>--disable-triggers</b> must be done as superuser. So you should also specify a superuser name with <b>-S</b> or, preferably, run pg_restore as a PostgreSQL superuser.</p> <p><b>--enable-row-security</b></p>
<p>This option is relevant only when restoring the contents of a table which has row security. By default, pg_restore will set row_security to off, to ensure that all data is restored in to the table. If the user does not have sufficient privileges to bypass row security, then an error is thrown. This parameter instructs pg_restore to set row_security to on instead, allowing the user to attempt to restore the contents of the table with row security enabled. This might still fail if the user does not have the right to insert the rows from the dump into the table.</p><p>Note that this option currently also requires the dump be in <b>INSERT</b> format, as <b>COPY FROM</b> does not support row security.</p> <p><b>--filter=</b><b></b><i>filename</i></p>
<p>Specify a filename from which to read patterns for objects excluded or included from restore. The patterns are interpreted according to the same rules as <b>-n</b>/<b>--schema</b> for including objects in schemas, <b>-N</b>/<b>--exclude-schema</b> for excluding objects in schemas, <b>-P</b>/<b>--function</b> for restoring named functions, <b>-I</b>/<b>--index</b> for restoring named indexes, <b>-t</b>/<b>--table</b> for restoring named tables or <b>-T</b>/<b>--trigger</b> for restoring triggers. To read from STDIN, use - as the filename. The <b>--filter</b> option can be specified in conjunction with the above listed options for including or excluding objects, and can also be specified more than once for multiple filter files.</p><p>The file lists one database pattern per row, with the following format:</p>
 <pre>{ include | exclude } { function | index | schema | table | trigger } <i>PATTERN</i></pre> <p>The first keyword specifies whether the objects matched by the pattern are to be included or excluded. The second keyword specifies the type of object to be filtered using the pattern:</p>

<p>•function: functions, works like the <b>-P</b>/<b>--function</b> option. This keyword can only be used with the include keyword.</p>

<p>•index: indexes, works like the <b>-I</b>/<b>--index</b> option. This keyword can only be used with the include keyword.</p>

<p>•schema: schemas, works like the <b>-n</b>/<b>--schema</b> and <b>-N</b>/<b>--exclude-schema</b> options.</p>

<p>•table: tables, works like the <b>-t</b>/<b>--table</b> option. This keyword can only be used with the include keyword.</p>

<p>•trigger: triggers, works like the <b>-T</b>/<b>--trigger</b> option. This keyword can only be used with the include keyword.</p>
<p>Lines starting with # are considered comments and ignored. Comments can be placed after an object pattern row as well. Blank lines are also ignored. See Patterns for how to perform quoting in patterns.</p> <p><b>--if-exists</b></p>
<p>Use DROP ... IF EXISTS commands to drop objects in <b>--clean</b> mode. This suppresses “does not exist” errors that might otherwise be reported. This option is not valid unless <b>--clean</b> is also specified.</p>
<p><b>--no-comments</b></p>
<p>Do not output commands to restore comments, even if the archive contains them.</p>
<p><b>--no-data</b></p>
<p>Do not output commands to restore data, even if the archive contains them.</p>
<p><b>--no-data-for-failed-tables</b></p>
<p>By default, table data is restored even if the creation command for the table failed (e.g., because it already exists). With this option, data for such a table is skipped. This behavior is useful if the target database already contains the desired table contents. For example, auxiliary tables for PostgreSQL extensions such as PostGIS might already be loaded in the target database; specifying this option prevents duplicate or obsolete data from being loaded into them.</p><p>This option is effective only when restoring directly into a database, not when producing SQL script output.</p> <p><b>--no-policies</b></p>
<p>Do not output commands to restore row security policies, even if the archive contains them.</p>
<p><b>--no-publications</b></p>
<p>Do not output commands to restore publications, even if the archive contains them.</p>
<p><b>--no-schema</b></p>
<p>Do not output commands to restore schema (data definitions), even if the archive contains them.</p>
<p><b>--no-security-labels</b></p>
<p>Do not output commands to restore security labels, even if the archive contains them.</p>
<p><b>--no-statistics</b></p>
<p>Do not output commands to restore statistics, even if the archive contains them.</p>
<p><b>--no-subscriptions</b></p>
<p>Do not output commands to restore subscriptions, even if the archive contains them.</p>
<p><b>--no-table-access-method</b></p>
<p>Do not output commands to select table access methods. With this option, all objects will be created with whichever table access method is the default during restore.</p>
<p><b>--no-tablespaces</b></p>
<p>Do not output commands to select tablespaces. With this option, all objects will be created in whichever tablespace is the default during restore.</p>
<p><b>--restrict-key=</b><b></b><i>restrict_key</i></p>
<p>Use the provided string as the psql <b>\restrict</b> key in the dump output. This can only be specified for SQL script output, i.e., when the <b>--file</b> option is used. If no restrict key is specified, pg_restore will generate a random one as needed. Keys may contain only alphanumeric characters.</p><p>This option is primarily intended for testing purposes and other scenarios that require repeatable output (e.g., comparing dump files). It is not recommended for general use, as a malicious server with advance knowledge of the key may be able to inject arbitrary code that will be executed on the machine that runs psql with the dump output.</p> <p><b>--section=</b><b></b><i>sectionname</i></p>
<p>Only restore the named section. The section name can be <b>pre-data</b>, <b>data</b>, or <b>post-data</b>. This option can be specified more than once to select multiple sections. The default is to restore all sections.</p><p>The data section contains actual table data as well as large-object definitions. Post-data items consist of definitions of indexes, triggers, rules and constraints other than validated check constraints. Pre-data items consist of all other data definition items.</p> <p><b>--statistics</b></p>
<p>Output commands to restore statistics, if the archive contains them. This is the default.</p>
<p><b>--statistics-only</b></p>
<p>Restore only the statistics, not schema (data definitions) or data.</p>
<p><b>--strict-names</b></p>
<p>Require that each schema (<b>-n</b>/<b>--schema</b>) and table (<b>-t</b>/<b>--table</b>) qualifier match at least one schema/table in the file to be restored.</p>
<p><b>--transaction-size=</b><b></b><i>N</i></p>
<p>Execute the restore as a series of transactions, each processing up to <i>N</i> database objects. This option implies <b>--exit-on-error</b>.</p><p><b>--transaction-size</b> offers an intermediate choice between the default behavior (one transaction per SQL command) and <b>-1</b>/<b>--single-transaction</b> (one transaction for all restored objects). While <b>--single-transaction</b> has the least overhead, it may be impractical for large databases because the transaction will take a lock on each restored object, possibly exhausting the server's lock table space. Using <b>--transaction-size</b> with a size of a few thousand objects offers nearly the same performance benefits while capping the amount of lock table space needed.</p> <p><b>--use-set-session-authorization</b></p>
<p>Output SQL-standard <b>SET SESSION AUTHORIZATION</b> commands instead of <b>ALTER OWNER</b> commands to determine object ownership. This makes the dump more standards-compatible, but depending on the history of the objects in the dump, might not restore properly.</p>
<p><b>-?</b> <br/> <b>--help</b></p>
<p>Show help about pg_restore command line arguments, and exit.</p>
<p>pg_restore also accepts the following command line arguments for connection parameters:</p>
<p><b>-h </b><b></b><i>host</i> <br/> <b>--host=</b><b></b><i>host</i></p>
<p>Specifies the host name of the machine on which the server is running. If the value begins with a slash, it is used as the directory for the Unix domain socket. The default is taken from the <b>PGHOST</b> environment variable, if set, else a Unix domain socket connection is attempted.</p>
<p><b>-p </b><b></b><i>port</i> <br/> <b>--port=</b><b></b><i>port</i></p>
<p>Specifies the TCP port or local Unix domain socket file extension on which the server is listening for connections. Defaults to the <b>PGPORT</b> environment variable, if set, or a compiled-in default.</p>
<p><b>-U </b><b></b><i>username</i> <br/> <b>--username=</b><b></b><i>username</i></p>
<p>User name to connect as.</p>
<p><b>-w</b> <br/> <b>--no-password</b></p>
<p>Never issue a password prompt. If the server requires password authentication and a password is not available by other means such as a .pgpass file, the connection attempt will fail. This option can be useful in batch jobs and scripts where no user is present to enter a password.</p>
<p><b>-W</b> <br/> <b>--password</b></p>
<p>Force pg_restore to prompt for a password before connecting to a database.</p><p>This option is never essential, since pg_restore will automatically prompt for a password if the server demands password authentication. However, pg_restore will waste a connection attempt finding out that the server wants a password. In some cases it is worth typing <b>-W</b> to avoid the extra connection attempt.</p> <p><b>--role=</b><b></b><i>rolename</i></p>
<p>Specifies a role name to be used to perform the restore. This option causes pg_restore to issue a <b>SET ROLE</b> <i>rolename</i> command after connecting to the database. It is useful when the authenticated user (specified by <b>-U</b>) lacks privileges needed by pg_restore, but can switch to a role with the required rights. Some installations have a policy against logging in directly as a superuser, and use of this option allows restores to be performed without violating the policy.</p> <h2>ENVIRONMENT</h2>
<p><b>PGHOST</b> <br/> <b>PGOPTIONS</b> <br/> <b>PGPORT</b> <br/> <b>PGUSER</b></p>
<p>Default connection parameters</p>
<p><b>PG_COLOR</b></p>
<p>Specifies whether to use color in diagnostic messages. Possible values are always, auto and never.</p>
<p>This utility, like most other PostgreSQL utilities, also uses the environment variables supported by libpq (see Section 32.15). However, it does not read <b>PGDATABASE</b> when a database name is not supplied.</p> <h2>DIAGNOSTICS</h2>
<p>When a direct database connection is specified using the <b>-d</b> option, pg_restore internally executes SQL statements. If you have problems running pg_restore, make sure you are able to select information from the database using, for example, <b><a href="/docs/linux/man/1-psql/">psql</a></b>(1). Also, any default connection settings and environment variables used by the libpq front-end library will apply.</p> <h2>NOTES</h2>
<p>If your installation has any local additions to the template1 database, be careful to load the output of pg_restore into a truly empty database; otherwise you are likely to get errors due to duplicate definitions of the added objects. To make an empty database without any local additions, copy from template0 not template1, for example:</p>
 <pre>CREATE DATABASE foo WITH TEMPLATE template0;</pre> <p>The limitations of pg_restore are detailed below.</p>

<p>•When restoring data to a pre-existing table and the option <b>--disable-triggers</b> is used, pg_restore emits commands to disable triggers on user tables before inserting the data, then emits commands to re-enable them after the data has been inserted. If the restore is stopped in the middle, the system catalogs might be left in the wrong state.</p>

<p>•pg_restore cannot restore large objects selectively; for instance, only those for a specific table. If an archive contains large objects, then all large objects will be restored, or none of them if they are excluded via <b>-L</b>, <b>-t</b>, or other options.</p>
<p>See also the <b><a href="/docs/linux/man/1-pg_dump/">pg_dump</a></b>(1) documentation for details on limitations of pg_dump.</p>
<p>By default, <b>pg_restore</b> will restore optimizer statistics if included in the dump file. If not all statistics were restored, it may be useful to run <b>ANALYZE</b> on each restored table so the optimizer has useful statistics; see Section 24.1.3 and Section 24.1.6 for more information.</p> <h2>EXAMPLES</h2>
<p>Assume we have dumped a database called mydb into a custom-format dump file:</p>
 <pre>$ <b>pg_dump -Fc mydb &gt; db.dump</b></pre> <p>To drop the database and recreate it from the dump:</p>
 <pre>$ <b>dropdb mydb</b>
$ <b>pg_restore -C -d postgres db.dump</b></pre> <p>The database named in the <b>-d</b> switch can be any database existing in the cluster; pg_restore only uses it to issue the <b>CREATE DATABASE</b> command for mydb. With <b>-C</b>, data is always restored into the database name that appears in the dump file.</p>
<p>To restore the dump into a new database called newdb:</p>
 <pre>$ <b>createdb -T template0 newdb</b>
$ <b>pg_restore -d newdb db.dump</b></pre> <p>Notice we don't use <b>-C</b>, and instead connect directly to the database to be restored into. Also note that we clone the new database from template0 not template1, to ensure it is initially empty.</p>
<p>To reorder database items, it is first necessary to dump the table of contents of the archive:</p>
 <pre>$ <b>pg_restore -l db.dump &gt; db.list</b></pre> <p>The listing file consists of a header and one line for each item, e.g.:</p>
 <pre>;
; Archive created at Mon Sep 14 13:55:39 2009
;     dbname: DBDEMOS
;     TOC Entries: 81
;     Compression: 9
;     Dump Version: 1.10-0
;     Format: CUSTOM
;     Integer: 4 bytes
;     Offset: 8 bytes
;     Dumped from database version: 8.3.5
;     Dumped by pg_dump version: 8.3.8
;
;
; Selected TOC Entries:
;
3; 2615 2200 SCHEMA - public pasha
1861; 0 0 COMMENT - SCHEMA public pasha
1862; 0 0 ACL - public pasha
317; 1247 17715 TYPE public composite pasha
319; 1247 25899 DOMAIN public domain0 pasha</pre> <p>Semicolons start a comment, and the numbers at the start of lines refer to the internal archive ID assigned to each item.</p>
<p>Lines in the file can be commented out, deleted, and reordered. For example:</p>
 <pre>10; 145433 TABLE map_resolutions postgres
;2; 145344 TABLE species postgres
;4; 145359 TABLE nt_header postgres
6; 145402 TABLE species_records postgres
;8; 145416 TABLE ss_old postgres</pre> <p>could be used as input to pg_restore and would only restore items 10 and 6, in that order:</p>
 <pre>$ <b>pg_restore -L db.list db.dump</b></pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pg_dump/">pg_dump</a></b>(1), <b><a href="/docs/linux/man/1-pg_dumpall/">pg_dumpall</a></b>(1), <b><a href="/docs/linux/man/1-psql/">psql</a></b>(1)</p>
