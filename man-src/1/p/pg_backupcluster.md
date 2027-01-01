---
title: "pg_backupcluster(1)"
name: "pg_backupcluster"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pg_backupcluster/"
description: "pg_backupcluster – simple pg_basebackup and pg_dump front-end"
---

<p>pg_backupcluster – simple pg_basebackup and pg_dump front-end</p> <h2>SYNOPSIS</h2>
<pre><code>pg_backupcluster [options] version cluster action</code></pre><h2>DESCRIPTION</h2>
<p><b>pg_backupcluster</b> provides a simple interface to create PostgreSQL cluster backups using <b><a href="/docs/linux/man/1-pg_basebackup/">pg_basebackup</a></b>(1) and <b><a href="/docs/linux/man/1-pg_dump/">pg_dump</a></b>(1).</p>
<p>To ease integration with <b>systemd</b> operation, the alternative syntax &quot;<b>pg_basebackup</b> <i>version</i><b>-</b><i>cluster</i> <i>action</i>&quot; is also supported.</p> <h2>ACTIONS</h2>
<dl> 
<dt><b>createdirectory</b></dt> 
<dd>Create /var/backups/postgresql and /var/backups/postgresql/<i>version</i>-<i>cluster</i>. This action can be run as root to create the directories required for backups. All other actions will also attempt to create the directories when missing, but can of course only do that when running as root. They will switch to the cluster owner after this step.</dd> 
<dt><b>basebackup</b></dt> 
<dd>Backup using <b><a href="/docs/linux/man/1-pg_basebackup/">pg_basebackup</a></b>(1). The resulting basebackup contains the WAL files required to run recovery on startup.</dd> 
<dt><b>dump</b></dt> 
<dd>Backup using <b><a href="/docs/linux/man/1-pg_dump/">pg_dump</a></b>(1). Global objects (users, tablespaces) are dumped using <b><a href="/docs/linux/man/1-pg_dumpall/">pg_dumpall</a></b>(1) <b>--globals-only</b>. Individual databases are dumped into PostgreSQL's custom format.</dd> 
<dt><b>expirebasebackups</b> <i>N</i></dt> 
<dd>Remove all but last the <i>N</i> basebackups.</dd> 
<dt><b>expiredumps</b> <i>N</i></dt> 
<dd>Remove all but last the <i>N</i> dumps.</dd> 
<dt><b>deletebroken</b></dt> 
<dd>Remove all broken backups.</dd> 
<dt><b>receivewal</b></dt> 
<dd>Launch pg_receivewal. WAL files are gzip-compressed in PG 10+.</dd> 
<dt><b>compresswal</b></dt> 
<dd>Compress WAL files in archive.</dd> 
<dt><b>archivecleanup</b></dt> 
<dd>Remove obsolete WAL files from archive using <b><a href="/docs/linux/man/1-pg_archivecleanup/">pg_archivecleanup</a></b>(1).</dd> 
<dt><b>list</b></dt> 
<dd>Show dumps, basebackups, and WAL, with size.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c --checkpoint=spread|fast</b></dt> 
<dd>Passed to <b>pg_basebackup</b>. Default is <b>spread</b>.</dd> 
<dt><b>-k --keep-on-error</b></dt> 
<dd>Keep broken backup directory on error. By default backups are deleted on error. Broken backups can be cleaned up using the <b>deletebroken</b> action.</dd> 
<dt><b>-v --verbose</b></dt> 
<dd>Verbose output, even when not running on a terminal.</dd> 
<dt><b>-Z</b> <i>level</i> <b>--compress=</b><i>level</i></dt> 
<dd>Passed to <b>pg_dump</b>, <b>pg_basebackup</b> and <b>pg_receivewal</b>. Default is pg_dump's default compression, <b>gzip</b> for pg_basebackup, and <b>5</b> for pg_receivewal.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/var/backups/postgresql</dt> 
<dd>Default root directory for cluster backup directories.</dd> 
<dt>/var/backups/postgresql/<i>version</i>-<i>cluster</i></dt> 
<dd>Default directory for cluster backups.</dd> 
<dt>/var/backups/postgresql/<i>version</i>-<i>cluster</i>/<i>timestamp</i><b>.basebackup</b></dt> 
<dd>Backup from <b>pg_backupcluster ... basebackup</b>.</dd>
</dl> <dl> 
<dt>config.tar.gz</dt> 
<dd>Tarball of cluster configuration directory (postgresql.conf, pg_hba.conf, ...) in /etc/postgresql.</dd> 
<dt><i>tablespace</i>.tar.gz, pg_wal.tar.gz, backup_manifest</dt> 
<dd>Tablespace and WAL tarballs and backup info written by <b>pg_basebackup</b>.</dd> 
<dt>status</dt> 
<dd>Completion timestamp of backup run.</dd>
</dl> 
<dl> 
<dt>/var/backups/postgresql/<i>version</i>-<i>cluster</i>/<i>timestamp</i><b>.dump</b></dt> 
<dd>Backup from <b>pg_backupcluster ... dump</b>.</dd>
</dl> <dl> 
<dt>config.tar.gz</dt> 
<dd>Tarball of cluster configuration directory (postgresql.conf, pg_hba.conf, ...) in /etc/postgresql.</dd> 
<dt>createcluster.opts</dt> 
<dd>Options (encoding, locale, data checksums) to be passed to <b>pg_createcluster</b> for restoring this cluster.</dd> 
<dt>globals.sql</dt> 
<dd>Global objects (roles, tablespaces) from <b>pg_dumpall --globals-only</b>.</dd> 
<dt>databases.sql</dt> 
<dd>SQL commands to create databases and restore database-level options.</dd> 
<dt><i>database</i>.dump</dt> 
<dd>Database dumps from <b>pg_dump --format=custom</b>.</dd> 
<dt>status</dt> 
<dd>Completion timestamp of backup run.</dd>
</dl> 
<dl> 
<dt>/var/backups/postgresql/<i>version</i>-<i>cluster</i>/<b>wal</b></dt> 
<dd>WAL files from <b>pg_receivewal</b>.</dd>
</dl> <h2>CAVEATS</h2>
<p>For dump-style backups, not all properties of the original cluster are preserved:</p>
<ul> <li>In PostgreSQL 10 and earlier, ALTER ROLE ... IN DATABASE is not supported.</li> <li>Not all <b>initdb</b> options are carried over. Currently supported are <b>--encoding</b>, <b>--lc-collate</b>, <b>--lc-collate</b>, and <b>-k --data-checksums</b>.</li>
</ul>
<p>The earliest PostgreSQL version supported for dumps is 9.3. For basebackups, the earliest supported version is 9.1. <b>receivewal</b> (and hence archive recovery) are supported in 9.5 and later.</p> <h2>SEE ALSO</h2>
<p><b>pg_restorecluster</b>(1), <b><a href="/docs/linux/man/1-pg_dump/">pg_dump</a></b>(1), <b><a href="/docs/linux/man/1-pg_dumpall/">pg_dumpall</a></b>(1), <b><a href="/docs/linux/man/1-pg_basebackup/">pg_basebackup</a></b>(1), <b><a href="/docs/linux/man/1-pg_receivewal/">pg_receivewal</a></b>(1), <b><a href="/docs/linux/man/1-pg_archivecleanup/">pg_archivecleanup</a></b>(1).</p> <h2>AUTHOR</h2>
<p>Christoph Berg &lt;myon@debian.org&gt;</p>
