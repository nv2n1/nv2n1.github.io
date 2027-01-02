---
title: "pgcopydb(1)"
name: "pgcopydb"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pgcopydb/"
description: "pgcopydb – pgcopydb"
---

<p>pgcopydb – pgcopydb</p>
<p>pgcopydb - copy an entire Postgres database from source to target</p> <h2>SYNOPSIS</h2>
<p>pgcopydb provides the following commands</p><pre><code>pgcopydb: pgcopydb tool
usage: pgcopydb [ --verbose --quiet ]
Available commands:
  pgcopydb
    clone     Clone an entire database from source to target
    fork      Clone an entire database from source to target
    follow    Replay changes from the source database to the target database
    snapshot  Create and export a snapshot on the source database
  + compare   Compare source and target databases
  + copy      Implement the data section of the database copy
  + dump      Dump database objects from a Postgres instance
  + restore   Restore database objects into a Postgres instance
  + list      List database objects from a Postgres instance
  + stream    Stream changes from the source database
    ping      Attempt to connect to the source and target instances
    help      Print help message
    version   Print pgcopydb version</code></pre><h2>DESCRIPTION</h2>
<p>The pgcopydb command implements a full migration of an entire Postgres database from a source instance to a target instance. Both the Postgres instances must be available for the entire duration of the command.</p>
<p>The pgcopydb command also implements a full Logical Decoding &lt;https://www.postgresql.org/docs/current/logicaldecoding.html&gt; client for Postgres, allowing Change Data Capture to replay data changes (DML) happening on the source database after the base copy snapshot. The pgcopydb logical decoding client code is compatible with both test_decoding &lt;https://www.postgresql.org/docs/current/test-decoding.html&gt; and wal2json &lt;https://github.com/eulerto/wal2json/&gt; output plugins, and defaults to using test_decoding.</p> <h2>PGCOPYDB HELP</h2>
<p>The <b>pgcopydb help</b> command lists all the supported sub-commands:</p> 
<pre>pgcopydb
  clone     Clone an entire database from source to target
  fork      Clone an entire database from source to target
  follow    Replay changes from the source database to the target database
  snapshot  Create and export a snapshot on the source database
+ compare   Compare source and target databases
+ copy      Implement the data section of the database copy
+ dump      Dump database objects from a Postgres instance
+ restore   Restore database objects into a Postgres instance
+ list      List database objects from a Postgres instance
+ stream    Stream changes from the source database
  ping      Attempt to connect to the source and target instances
  help      Print help message
  version   Print pgcopydb version
pgcopydb compare
  schema  Compare source and target schema
  data    Compare source and target data
pgcopydb copy
  db           Copy an entire database from source to target
  roles        Copy the roles from the source instance to the target instance
  extensions   Copy the extensions from the source instance to the target instance
  schema       Copy the database schema from source to target
  data         Copy the data section from source to target
  table-data   Copy the data from all tables in database from source to target
  blobs        Copy the blob data from the source database to the target
  sequences    Copy the current value from all sequences in database from source to target
  indexes      Create all the indexes found in the source database in the target
  constraints  Create all the constraints found in the source database in the target
pgcopydb dump
  schema  Dump source database schema as custom files in work directory
  roles   Dump source database roles as custome file in work directory
pgcopydb restore
  schema      Restore a database schema from custom files to target database
  pre-data    Restore a database pre-data schema from custom file to target database
  post-data   Restore a database post-data schema from custom file to target database
  roles       Restore database roles from SQL file to target database
  parse-list  Parse pg_restore --list output from custom file
pgcopydb list
  databases    List databases
  extensions   List all the source extensions to copy
  collations   List all the source collations to copy
  tables       List all the source tables to copy data from
  table-parts  List a source table copy partitions
  sequences    List all the source sequences to copy data from
  indexes      List all the indexes to create again after copying the data
  depends      List all the dependencies to filter-out
  schema       List the schema to migrate, formatted in JSON
  progress     List the progress
pgcopydb stream
  setup     Setup source and target systems for logical decoding
  cleanup   Cleanup source and target systems for logical decoding
  prune     Remove already-applied CDC files from disk to reclaim disk space
  prefetch  Stream changes from the source database into the SQLite CDC store
  catchup   Transform and apply prefetched changes from the SQLite CDC store to the target
  replay    Replay changes from the source to the target database, live
+ sentinel  Maintain a sentinel table
  receive   Stream changes from the source database
  apply     Apply changes from the replayDB to the target database, or stdout
pgcopydb stream sentinel
  setup  Setup the sentinel table
  get    Get the sentinel table values
+ set    Set the sentinel table values
pgcopydb stream sentinel set
  startpos  Set the sentinel start position LSN
  endpos    Set the sentinel end position LSN
  apply     Set the sentinel apply mode
  prefetch  Set the sentinel prefetch mode
</pre>
<h2>PGCOPYDB VERSION</h2>
<p>The <b>pgcopydb version</b> command outputs the version string of the version of pgcopydb used, and can do that in the JSON format when using the <b>--json</b> option.</p> 
<pre>$ pgcopydb version
pgcopydb version 0.13.1.g868ad77
compiled with PostgreSQL 13.11 (Debian 13.11-0+deb11u1) on x86_64-pc-linux-gnu, compiled by gcc (Debian 10.2.1-6) 10.2.1 20210110, 64-bit
compatible with Postgres 14, 15, 16, 17, and 18
</pre>
<p>In JSON:</p> 
<pre>$ pgcopydb version --json
{
    &quot;pgcopydb&quot;: &quot;0.13.1.g868ad77&quot;,
    &quot;pg_major&quot;: &quot;13&quot;,
    &quot;pg_version&quot;: &quot;13.11 (Debian 13.11-0+deb11u1)&quot;,
    &quot;pg_version_str&quot;: &quot;PostgreSQL 13.11 (Debian 13.11-0+deb11u1) on x86_64-pc-linux-gnu, compiled by gcc (Debian 10.2.1-6) 10.2.1 20210110, 64-bit&quot;,
    &quot;pg_version_num&quot;: 130011
}
</pre>
<p>The details about the Postgres version applies to the version that's been used to build pgcopydb from sources, so that's the version of the client library <b>libpq</b> really.</p> <h2>PGCOPYDB PING</h2>
<p>The <b>pgcopydb ping</b> command attempts to connect to both the source and the target Postgres databases, concurrently.</p> 
<pre>pgcopydb ping: Attempt to connect to the source and target instances
usage: pgcopydb ping  --source ... --target ...
  --source              Postgres URI to the source database
  --target              Postgres URI to the target database
</pre>
<p>An example output looks like the following:</p> 
<pre>$ pgcopydb ping
18:04:48 84679 INFO   Running pgcopydb version 0.10.31.g7e5fbb8.dirty from &quot;/Users/dim/dev/PostgreSQL/pgcopydb/src/bin/pgcopydb/pgcopydb&quot;
18:04:48 84683 INFO   Successfully could connect to target database at &quot;postgres://@:/plop?&quot;
18:04:48 84682 INFO   Successfully could connect to source database at &quot;postgres://@:/pagila?&quot;
</pre>
<p>This command implements a retry policy (named <i>Decorrelated Jitter</i>) and can be used in automation to make sure that the databases are ready to accept connections.</p> <h2>Author</h2>
<p>Dimitri Fontaine</p> <h2>Copyright</h2>
<p>2022-2024, Dimitri Fontaine</p>
