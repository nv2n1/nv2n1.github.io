---
title: "reindex(7)"
name: "reindex"
section: "7"
letter: "r"
url: "/docs/linux/man/7-reindex/"
description: "reindex – rebuild indexes"
---

<p>REINDEX – rebuild indexes</p> <h2>SYNOPSIS</h2>
<pre><code>REINDEX [ ( option [, ...] ) ] { INDEX | TABLE | SCHEMA } [ CONCURRENTLY ] name
REINDEX [ ( option [, ...] ) ] { DATABASE | SYSTEM } [ CONCURRENTLY ] [ name ]
where option can be one of:
    CONCURRENTLY [ boolean ]
    TABLESPACE new_tablespace
    VERBOSE [ boolean ]</code></pre><h2>DESCRIPTION</h2>
<p><b>REINDEX</b> rebuilds an index using the data stored in the index's table, replacing the old copy of the index. There are several scenarios in which to use <b>REINDEX</b>:</p>

<p>•An index has become corrupted, and no longer contains valid data. Although in theory this should never happen, in practice indexes can become corrupted due to software bugs or hardware failures. <b>REINDEX</b> provides a recovery method.</p>

<p>•An index has become “bloated”, that is it contains many empty or nearly-empty pages. This can occur with B-tree indexes in PostgreSQL under certain uncommon access patterns. <b>REINDEX</b> provides a way to reduce the space consumption of the index by writing a new version of the index without the dead pages. See Section 24.2 for more information.</p>

<p>•You have altered a storage parameter (such as fillfactor) for an index, and wish to ensure that the change has taken full effect.</p>

<p>•If an index build fails with the CONCURRENTLY option, this index is left as “invalid”. Such indexes are useless but it can be convenient to use <b>REINDEX</b> to rebuild them. Note that only <b>REINDEX INDEX</b> is able to perform a concurrent build on an invalid index.</p> <h2>PARAMETERS</h2>
<p>INDEX</p>
<p>Recreate the specified index. This form of <b>REINDEX</b> cannot be executed inside a transaction block when used with a partitioned index.</p>
<p>TABLE</p>
<p>Recreate all indexes of the specified table. If the table has a secondary “TOAST” table, that is reindexed as well. This form of <b>REINDEX</b> cannot be executed inside a transaction block when used with a partitioned table.</p>
<p>SCHEMA</p>
<p>Recreate all indexes of the specified schema. If a table of this schema has a secondary “TOAST” table, that is reindexed as well. Indexes on shared system catalogs are also processed. This form of <b>REINDEX</b> cannot be executed inside a transaction block.</p>
<p>DATABASE</p>
<p>Recreate all indexes within the current database, except system catalogs. Indexes on system catalogs are not processed. This form of <b>REINDEX</b> cannot be executed inside a transaction block.</p>
<p>SYSTEM</p>
<p>Recreate all indexes on system catalogs within the current database. Indexes on shared system catalogs are included. Indexes on user tables are not processed. This form of <b>REINDEX</b> cannot be executed inside a transaction block.</p>
<p><i>name</i></p>
<p>The name of the specific index, table, or database to be reindexed. Index and table names can be schema-qualified. Presently, <b>REINDEX DATABASE</b> and <b>REINDEX SYSTEM</b> can only reindex the current database. Their parameter is optional, and it must match the current database's name.</p>
<p>CONCURRENTLY</p>
<p>When this option is used, PostgreSQL will rebuild the index without taking any locks that prevent concurrent inserts, updates, or deletes on the table; whereas a standard index rebuild locks out writes (but not reads) on the table until it's done. There are several caveats to be aware of when using this option — see Rebuilding Indexes Concurrently below.</p><p>For temporary tables, <b>REINDEX</b> is always non-concurrent, as no other session can access them, and non-concurrent reindex is cheaper.</p> <p>TABLESPACE</p>
<p>Specifies that indexes will be rebuilt on a new tablespace.</p>
<p>VERBOSE</p>
<p>Prints a progress report as each index is reindexed at INFO level.</p>
<p><i>boolean</i></p>
<p>Specifies whether the selected option should be turned on or off. You can write TRUE, ON, or 1 to enable the option, and FALSE, OFF, or 0 to disable it. The <i>boolean</i> value can also be omitted, in which case TRUE is assumed.</p>
<p><i>new_tablespace</i></p>
<p>The tablespace where indexes will be rebuilt.</p> <h2>NOTES</h2>
<p>If you suspect corruption of an index on a user table, you can simply rebuild that index, or all indexes on the table, using <b>REINDEX INDEX</b> or <b>REINDEX TABLE</b>.</p>
<p>Things are more difficult if you need to recover from corruption of an index on a system table. In this case it's important for the system to not have used any of the suspect indexes itself. (Indeed, in this sort of scenario you might find that server processes are crashing immediately at start-up, due to reliance on the corrupted indexes.) To recover safely, the server must be started with the <b>-P</b> option, which prevents it from using indexes for system catalog lookups.</p>
<p>One way to do this is to shut down the server and start a single-user PostgreSQL server with the <b>-P</b> option included on its command line. Then, <b>REINDEX DATABASE</b>, <b>REINDEX SYSTEM</b>, <b>REINDEX TABLE</b>, or <b>REINDEX INDEX</b> can be issued, depending on how much you want to reconstruct. If in doubt, use <b>REINDEX SYSTEM</b> to select reconstruction of all system indexes in the database. Then quit the single-user server session and restart the regular server. See the <b><a href="/docs/linux/man/1-postgres/">postgres</a></b>(1) reference page for more information about how to interact with the single-user server interface.</p>
<p>Alternatively, a regular server session can be started with <b>-P</b> included in its command line options. The method for doing this varies across clients, but in all libpq-based clients, it is possible to set the <b>PGOPTIONS</b> environment variable to -P before starting the client. Note that while this method does not require locking out other clients, it might still be wise to prevent other users from connecting to the damaged database until repairs have been completed.</p>
<p><b>REINDEX</b> is similar to a drop and recreate of the index in that the index contents are rebuilt from scratch. However, the locking considerations are rather different. <b>REINDEX</b> locks out writes but not reads of the index's parent table. It also takes an ACCESS EXCLUSIVE lock on the specific index being processed, which will block reads that attempt to use that index. In particular, the query planner tries to take an ACCESS SHARE lock on every index of the table, regardless of the query, and so <b>REINDEX</b> blocks virtually any queries except for some prepared queries whose plan has been cached and which don't use this very index. In contrast, <b>DROP INDEX</b> momentarily takes an ACCESS EXCLUSIVE lock on the parent table, blocking both writes and reads. The subsequent <b>CREATE INDEX</b> locks out writes but not reads; since the index is not there, no read will attempt to use it, meaning that there will be no blocking but reads might be forced into expensive sequential scans.</p>
<p>While <b>REINDEX</b> is running, the search_path is temporarily changed to pg_catalog, pg_temp.</p>
<p>Reindexing a single index or table requires having the MAINTAIN privilege on the table. Note that while <b>REINDEX</b> on a partitioned index or table requires having the MAINTAIN privilege on the partitioned table, such commands skip the privilege checks when processing the individual partitions. Reindexing a schema or database requires being the owner of that schema or database or having privileges of the pg_maintain role. Note specifically that it's thus possible for non-superusers to rebuild indexes of tables owned by other users. However, as a special exception, <b>REINDEX DATABASE</b>, <b>REINDEX SCHEMA</b>, and <b>REINDEX SYSTEM</b> will skip indexes on shared catalogs unless the user has the MAINTAIN privilege on the catalog.</p>
<p>Reindexing partitioned indexes or partitioned tables is supported with <b>REINDEX INDEX</b> or <b>REINDEX TABLE</b>, respectively. Each partition of the specified partitioned relation is reindexed in a separate transaction. Those commands cannot be used inside a transaction block when working on a partitioned table or index.</p>
<p>When using the TABLESPACE clause with <b>REINDEX</b> on a partitioned index or table, only the tablespace references of the leaf partitions are updated. As partitioned indexes are not updated, it is recommended to separately use <b>ALTER TABLE ONLY</b> on them so as any new partitions attached inherit the new tablespace. On failure, it may not have moved all the indexes to the new tablespace. Re-running the command will rebuild all the leaf partitions and move previously-unprocessed indexes to the new tablespace.</p>
<p>If SCHEMA, DATABASE or SYSTEM is used with TABLESPACE, system relations are skipped and a single WARNING will be generated. Indexes on TOAST tables are rebuilt, but not moved to the new tablespace.</p> <h3>Rebuilding Indexes Concurrently</h3>
<p>Rebuilding an index can interfere with regular operation of a database. Normally PostgreSQL locks the table whose index is rebuilt against writes and performs the entire index build with a single scan of the table. Other transactions can still read the table, but if they try to insert, update, or delete rows in the table they will block until the index rebuild is finished. This could have a severe effect if the system is a live production database. Very large tables can take many hours to be indexed, and even for smaller tables, an index rebuild can lock out writers for periods that are unacceptably long for a production system.</p>
<p>PostgreSQL supports rebuilding indexes with minimum locking of writes. This method is invoked by specifying the CONCURRENTLY option of <b>REINDEX</b>. When this option is used, PostgreSQL must perform two scans of the table for each index that needs to be rebuilt and wait for termination of all existing transactions that could potentially use the index. This method requires more total work than a standard index rebuild and takes significantly longer to complete as it needs to wait for unfinished transactions that might modify the index. However, since it allows normal operations to continue while the index is being rebuilt, this method is useful for rebuilding indexes in a production environment. Of course, the extra CPU, memory and I/O load imposed by the index rebuild may slow down other operations.</p>
<p>The following steps occur in a concurrent reindex. Each step is run in a separate transaction. If there are multiple indexes to be rebuilt, then each step loops through all the indexes before moving to the next step.</p>

<p>1.A new transient index definition is added to the catalog pg_index. This definition will be used to replace the old index. A SHARE UPDATE EXCLUSIVE lock at session level is taken on the indexes being reindexed as well as their associated tables to prevent any schema modification while processing.</p>

<p>2.A first pass to build the index is done for each new index. Once the index is built, its flag pg_index.indisready is switched to “true” to make it ready for inserts, making it visible to other sessions once the transaction that performed the build is finished. This step is done in a separate transaction for each index.</p>

<p>3.Then a second pass is performed to add tuples that were added while the first pass was running. This step is also done in a separate transaction for each index.</p>

<p>4.All the constraints that refer to the index are changed to refer to the new index definition, and the names of the indexes are changed. At this point, pg_index.indisvalid is switched to “true” for the new index and to “false” for the old, and a cache invalidation is done causing all sessions that referenced the old index to be invalidated.</p>

<p>5.The old indexes have pg_index.indisready switched to “false” to prevent any new tuple insertions, after waiting for running queries that might reference the old index to complete.</p>

<p>6.The old indexes are dropped. The SHARE UPDATE EXCLUSIVE session locks for the indexes and the table are released.</p>
<p>If a problem arises while rebuilding the indexes, such as a uniqueness violation in a unique index, the <b>REINDEX</b> command will fail but leave behind an “invalid” new index in addition to the pre-existing one. This index will be ignored for querying purposes because it might be incomplete; however it will still consume update overhead. The psql <b>\d</b> command will report such an index as INVALID:</p>
 <pre>postgres=# \d tab
       Table &quot;public.tab&quot;
 Column |  Type   | Modifiers
--------+---------+-----------
 col    | integer |
Indexes:
    &quot;idx&quot; btree (col)
    &quot;idx_ccnew&quot; btree (col) INVALID</pre> <p>If the index marked INVALID is suffixed _ccnew, then it corresponds to the transient index created during the concurrent operation, and the recommended recovery method is to drop it using DROP INDEX, then attempt <b>REINDEX CONCURRENTLY</b> again. If the invalid index is instead suffixed _ccold, it corresponds to the original index which could not be dropped; the recommended recovery method is to just drop said index, since the rebuild proper has been successful. A nonzero number may be appended to the suffix of the invalid index names to keep them unique, like _ccnew1, _ccold2, etc.</p>
<p>Regular index builds permit other regular index builds on the same table to occur simultaneously, but only one concurrent index build can occur on a table at a time. In both cases, no other types of schema modification on the table are allowed meanwhile. Another difference is that a regular <b>REINDEX TABLE</b> or <b>REINDEX INDEX</b> command can be performed within a transaction block, but <b>REINDEX CONCURRENTLY</b> cannot.</p>
<p>Like any long-running transaction, <b>REINDEX</b> on a table can affect which tuples can be removed by concurrent <b>VACUUM</b> on any other table.</p>
<p><b>REINDEX SYSTEM</b> does not support <b>CONCURRENTLY</b> since system catalogs cannot be reindexed concurrently.</p>
<p>Furthermore, indexes for exclusion constraints cannot be reindexed concurrently. If such an index is named directly in this command, an error is raised. If a table or database with exclusion constraint indexes is reindexed concurrently, those indexes will be skipped. (It is possible to reindex such indexes without the <b>CONCURRENTLY</b> option.)</p>
<p>Each backend running <b>REINDEX</b> will report its progress in the pg_stat_progress_create_index view. See Section 27.4.4 for details.</p> <h2>EXAMPLES</h2>
<p>Rebuild a single index:</p>
 <pre>REINDEX INDEX my_index;</pre> <p>Rebuild all the indexes on the table my_table:</p>
 <pre>REINDEX TABLE my_table;</pre> <p>Rebuild all indexes in a particular database, without trusting the system indexes to be valid already:</p>
 <pre>$ <b>export PGOPTIONS=&quot;-P&quot;</b>
$ <b>psql broken_db</b>
...
broken_db=&gt; REINDEX DATABASE broken_db;
broken_db=&gt; \q</pre> <p>Rebuild indexes for a table, without blocking read and write operations on involved relations while reindexing is in progress:</p>
 <pre>REINDEX TABLE CONCURRENTLY my_broken_table;</pre> <h2>COMPATIBILITY</h2>
<p>There is no <b>REINDEX</b> command in the SQL standard.</p> <h2>SEE ALSO</h2>
<p>CREATE INDEX (<b><a href="/docs/linux/man/7-create_index/">CREATE_INDEX</a></b>(7)), DROP INDEX (<b><a href="/docs/linux/man/7-drop_index/">DROP_INDEX</a></b>(7)), <b><a href="/docs/linux/man/1-reindexdb/">reindexdb</a></b>(1), Section 27.4.4</p>
