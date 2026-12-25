---
title: "pg_amcheck(1)"
name: "pg_amcheck"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pg_amcheck/"
description: "pg_amcheck – checks for corruption in one or more PostgreSQL databases"
---

<p>pg_amcheck – checks for corruption in one or more PostgreSQL databases</p> <h2>SYNOPSIS</h2>
<pre><code>pg_amcheck [option...] [dbname]</code></pre><h2>DESCRIPTION</h2>
<p>pg_amcheck supports running amcheck's corruption checking functions against one or more databases, with options to select which schemas, tables and indexes to check, which kinds of checking to perform, and whether to perform the checks in parallel, and if so, the number of parallel connections to establish and use.</p>
<p>Only ordinary and toast table relations, materialized views, sequences, and btree indexes are currently supported. Other relation types are silently skipped.</p>
<p>If dbname is specified, it should be the name of a single database to check, and no other database selection options should be present. Otherwise, if any database selection options are present, all matching databases will be checked. If no such options are present, the default database will be checked. Database selection options include <b>--all</b>, <b>--database</b> and <b>--exclude-database</b>. They also include <b>--relation</b>, <b>--exclude-relation</b>, <b>--table</b>, <b>--exclude-table</b>, <b>--index</b>, and <b>--exclude-index</b>, but only when such options are used with a three-part pattern (e.g. <b>mydb*.myschema*.myrel*</b>). Finally, they include <b>--schema</b> and <b>--exclude-schema</b> when such options are used with a two-part pattern (e.g. <b>mydb*.myschema*</b>).</p>
<p><i>dbname</i> can also be a connection string.</p> <h2>OPTIONS</h2>
<p>The following command-line options control what is checked:</p>
<p><b>-a</b> <br/> <b>--all</b></p>
<p>Check all databases, except for any excluded via <b>--exclude-database</b>.</p>
<p><b>-d </b><b></b><i>pattern</i> <br/> <b>--database=</b><b></b><i>pattern</i></p>
<p>Check databases matching the specified <i>pattern</i>, except for any excluded by <b>--exclude-database</b>. This option can be specified more than once.</p>
<p><b>-D </b><b></b><i>pattern</i> <br/> <b>--exclude-database=</b><b></b><i>pattern</i></p>
<p>Exclude databases matching the given <i>pattern</i>. This option can be specified more than once.</p>
<p><b>-i </b><b></b><i>pattern</i> <br/> <b>--index=</b><b></b><i>pattern</i></p>
<p>Check indexes matching the specified <i>pattern</i>, unless they are otherwise excluded. This option can be specified more than once.</p><p>This is similar to the <b>--relation</b> option, except that it applies only to indexes, not to other relation types.</p> <p><b>-I </b><b></b><i>pattern</i> <br/> <b>--exclude-index=</b><b></b><i>pattern</i></p>
<p>Exclude indexes matching the specified <i>pattern</i>. This option can be specified more than once.</p><p>This is similar to the <b>--exclude-relation</b> option, except that it applies only to indexes, not other relation types.</p> <p><b>-r </b><b></b><i>pattern</i> <br/> <b>--relation=</b><b></b><i>pattern</i></p>
<p>Check relations matching the specified <i>pattern</i>, unless they are otherwise excluded. This option can be specified more than once.</p><p>Patterns may be unqualified, e.g. myrel*, or they may be schema-qualified, e.g. myschema*.myrel* or database-qualified and schema-qualified, e.g. mydb*.myschema*.myrel*. A database-qualified pattern will add matching databases to the list of databases to be checked.</p> <p><b>-R </b><b></b><i>pattern</i> <br/> <b>--exclude-relation=</b><b></b><i>pattern</i></p>
<p>Exclude relations matching the specified <i>pattern</i>. This option can be specified more than once.</p><p>As with <b>--relation</b>, the <i>pattern</i> may be unqualified, schema-qualified, or database- and schema-qualified.</p> <p><b>-s </b><b></b><i>pattern</i> <br/> <b>--schema=</b><b></b><i>pattern</i></p>
<p>Check tables and indexes in schemas matching the specified <i>pattern</i>, unless they are otherwise excluded. This option can be specified more than once.</p><p>To select only tables in schemas matching a particular pattern, consider using something like --table=SCHEMAPAT.* --no-dependent-indexes. To select only indexes, consider using something like --index=SCHEMAPAT.*.</p>
<p>A schema pattern may be database-qualified. For example, you may write --schema=mydb*.myschema* to select schemas matching myschema* in databases matching mydb*.</p> <p><b>-S </b><b></b><i>pattern</i> <br/> <b>--exclude-schema=</b><b></b><i>pattern</i></p>
<p>Exclude tables and indexes in schemas matching the specified <i>pattern</i>. This option can be specified more than once.</p><p>As with <b>--schema</b>, the pattern may be database-qualified.</p> <p><b>-t </b><b></b><i>pattern</i> <br/> <b>--table=</b><b></b><i>pattern</i></p>
<p>Check tables matching the specified <i>pattern</i>, unless they are otherwise excluded. This option can be specified more than once.</p><p>This is similar to the <b>--relation</b> option, except that it applies only to tables, materialized views, and sequences, not to indexes.</p> <p><b>-T </b><b></b><i>pattern</i> <br/> <b>--exclude-table=</b><b></b><i>pattern</i></p>
<p>Exclude tables matching the specified <i>pattern</i>. This option can be specified more than once.</p><p>This is similar to the <b>--exclude-relation</b> option, except that it applies only to tables, materialized views, and sequences, not to indexes.</p> <p><b>--no-dependent-indexes</b></p>
<p>By default, if a table is checked, any btree indexes of that table will also be checked, even if they are not explicitly selected by an option such as --index or --relation. This option suppresses that behavior.</p>
<p><b>--no-dependent-toast</b></p>
<p>By default, if a table is checked, its toast table, if any, will also be checked, even if it is not explicitly selected by an option such as --table or --relation. This option suppresses that behavior.</p>
<p><b>--no-strict-names</b></p>
<p>By default, if an argument to --database, --table, --index, or --relation matches no objects, it is a fatal error. This option downgrades that error to a warning.</p>
<p>The following command-line options control checking of tables:</p>
<p><b>--exclude-toast-pointers</b></p>
<p>By default, whenever a toast pointer is encountered in a table, a lookup is performed to ensure that it references apparently-valid entries in the toast table. These checks can be quite slow, and this option can be used to skip them.</p>
<p><b>--on-error-stop</b></p>
<p>After reporting all corruptions on the first page of a table where corruption is found, stop processing that table relation and move on to the next table or index.</p><p>Note that index checking always stops after the first corrupt page. This option only has meaning relative to table relations.</p> <p><b>--skip=</b><b></b><i>option</i></p>
<p>If all-frozen is given, table corruption checks will skip over pages in all tables that are marked as all frozen.</p><p>If all-visible is given, table corruption checks will skip over pages in all tables that are marked as all visible.</p>
<p>By default, no pages are skipped. This can be specified as none, but since this is the default, it need not be mentioned.</p> <p><b>--startblock=</b><b></b><i>block</i></p>
<p>Start checking at the specified block number. An error will occur if the table relation being checked has fewer than this number of blocks. This option does not apply to indexes, and is probably only useful when checking a single table relation. See --endblock for further caveats.</p>
<p><b>--endblock=</b><b></b><i>block</i></p>
<p>End checking at the specified block number. An error will occur if the table relation being checked has fewer than this number of blocks. This option does not apply to indexes, and is probably only useful when checking a single table relation. If both a regular table and a toast table are checked, this option will apply to both, but higher-numbered toast blocks may still be accessed while validating toast pointers, unless that is suppressed using <b>--exclude-toast-pointers</b>.</p>
<p>The following command-line options control checking of B-tree indexes:</p>
<p><b>--checkunique</b></p>
<p>For each index with unique constraint checked, verify that no more than one among duplicate entries is visible in the index using amcheck's <b>checkunique</b> option.</p>
<p><b>--heapallindexed</b></p>
<p>For each index checked, verify the presence of all heap tuples as index tuples in the index using amcheck's <b>heapallindexed</b> option.</p>
<p><b>--parent-check</b></p>
<p>For each btree index checked, use amcheck's <b>bt_index_parent_check</b> function, which performs additional checks of parent/child relationships during index checking.</p><p>The default is to use amcheck's <b>bt_index_check</b> function, but note that use of the <b>--rootdescend</b> option implicitly selects <b>bt_index_parent_check</b>.</p> <p><b>--rootdescend</b></p>
<p>For each index checked, re-find tuples on the leaf level by performing a new search from the root page for each tuple using amcheck's <b>rootdescend</b> option.</p><p>Use of this option implicitly also selects the <b>--parent-check</b> option.</p>
<p>This form of verification was originally written to help in the development of btree index features. It may be of limited use or even of no use in helping detect the kinds of corruption that occur in practice. It may also cause corruption checking to take considerably longer and consume considerably more resources on the server.</p> 
<p><br/>
<b>Warning</b>
</p><p>The extra checks performed against B-tree indexes when the <b>--parent-check</b> option or the <b>--rootdescend</b> option is specified require relatively strong relation-level locks. These checks are the only checks that will block concurrent data modification from <b>INSERT</b>, <b>UPDATE</b>, and <b>DELETE</b> commands.</p>
 <p>The following command-line options control the connection to the server:</p>
<p><b>-h </b><b></b><i>hostname</i> <br/> <b>--host=</b><b></b><i>hostname</i></p>
<p>Specifies the host name of the machine on which the server is running. If the value begins with a slash, it is used as the directory for the Unix domain socket.</p>
<p><b>-p </b><b></b><i>port</i> <br/> <b>--port=</b><b></b><i>port</i></p>
<p>Specifies the TCP port or local Unix domain socket file extension on which the server is listening for connections.</p>
<p><b>-U</b> <br/> <b>--username=</b><b></b><i>username</i></p>
<p>User name to connect as.</p>
<p><b>-w</b> <br/> <b>--no-password</b></p>
<p>Never issue a password prompt. If the server requires password authentication and a password is not available by other means such as a .pgpass file, the connection attempt will fail. This option can be useful in batch jobs and scripts where no user is present to enter a password.</p>
<p><b>-W</b> <br/> <b>--password</b></p>
<p>Force pg_amcheck to prompt for a password before connecting to a database.</p><p>This option is never essential, since pg_amcheck will automatically prompt for a password if the server demands password authentication. However, pg_amcheck will waste a connection attempt finding out that the server wants a password. In some cases it is worth typing <b>-W</b> to avoid the extra connection attempt.</p> <p><b>--maintenance-db=</b><b></b><i>dbname</i></p>
<p>Specifies a database or connection string to be used to discover the list of databases to be checked. If neither <b>--all</b> nor any option including a database pattern is used, no such connection is required and this option does nothing. Otherwise, any connection string parameters other than the database name which are included in the value for this option will also be used when connecting to the databases being checked. If this option is omitted, the default is postgres or, if that fails, template1.</p>
<p>Other options are also available:</p>
<p><b>-e</b> <br/> <b>--echo</b></p>
<p>Echo to stdout all SQL sent to the server.</p>
<p><b>-j </b><b></b><i>num</i> <br/> <b>--jobs=</b><b></b><i>num</i></p>
<p>Use <i>num</i> concurrent connections to the server, or one per object to be checked, whichever is less.</p><p>The default is to use a single connection.</p> <p><b>-P</b> <br/> <b>--progress</b></p>
<p>Show progress information. Progress information includes the number of relations for which checking has been completed, and the total size of those relations. It also includes the total number of relations that will eventually be checked, and the estimated size of those relations.</p>
<p><b>-v</b> <br/> <b>--verbose</b></p>
<p>Print more messages. In particular, this will print a message for each relation being checked, and will increase the level of detail shown for server errors.</p>
<p><b>-V</b> <br/> <b>--version</b></p>
<p>Print the pg_amcheck version and exit.</p>
<p><b>--install-missing</b> <br/> <b>--install-missing=</b><b></b><i>schema</i></p>
<p>Install any missing extensions that are required to check the database(s). If not yet installed, each extension's objects will be installed into the given <i>schema</i>, or if not specified into schema pg_catalog.</p><p>At present, the only required extension is amcheck.</p> <p><b>-?</b> <br/> <b>--help</b></p>
<p>Show help about pg_amcheck command line arguments, and exit.</p> <h2>ENVIRONMENT</h2>
<p><b>pg_amcheck</b>, like most other PostgreSQL utilities, also uses the environment variables supported by libpq (see Section 32.15).</p>
<p>The environment variable <b>PG_COLOR</b> specifies whether to use color in diagnostic messages. Possible values are always, auto and never.</p> <h2>NOTES</h2>
<p>pg_amcheck is designed to work with PostgreSQL 14.0 and later.</p> <h2>SEE ALSO</h2>
<p>amcheck</p>
