---
title: "pg_restorecluster(1)"
name: "pg_restorecluster"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pg_restorecluster/"
description: "pg_restorecluster – Restore from a pg_backupcluster backup"
---

<p>pg_restorecluster – Restore from a pg_backupcluster backup</p> <h2>SYNOPSIS</h2>
<pre><code>pg_restorecluster [options] version cluster backup</code></pre><h2>DESCRIPTION</h2>
<p><b>pg_restorecluster</b> restores a PostgreSQL cluster from a backup created by <b>pg_backupcluster</b>. The cluster will be newly created in the system using the name provided on the command line; this allows renaming a cluster on restore. The restored cluster configuration will be updated to reflect the new name and location.</p>
<p>The <i>backup</i> name passed must end in either <b>.basebackup</b> or <b>.dump</b>; usually this will be the full path to a backup directory in /var/backups/postgresql/version-cluster/ as reported by <b>pg_backupcluster ... list</b>.</p>
<p>Basebackups are restored as-is. For dumps, <b>pg_createcluster</b> is used to create a new cluster, and schema and data are restored via <b>pg_restore</b>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d --datadir</b> <i>DIR</i></dt> 
<dd>Use <i>DIR</i> as data directory for the restored cluster (default per createcluster.conf, by default /var/lib/postgresql/<i>version</i>/<i>cluster</i>).</dd> 
<dt><b>-p --port</b> <i>N</i></dt> 
<dd>Use port <i>N</i> for restored cluster (default is next free port).</dd> 
<dt><b>-s --start</b></dt> 
<dd>Start cluster after restoring (default for restore from dump; off for basebackup restores). <p>After the cluster has been started, <b>ANALYZE</b> is run on all databases.</p> </dd> 
<dt><b>--archive</b></dt> 
<dd>Configure cluster for recovery from WAL archive. This sets <b>restore_command</b> to retrieve WAL files from <i>backup</i><b>/../wal</b>.</dd> 
<dt><b>--pitr</b> <i>TIMESTAMP</i></dt> 
 
<dt><b>--recovery-target-time</b> <i>TIMESTAMP</i></dt> 
<dd>Additionally to setting <b>restore_command</b>, set <b>recovery_target_time</b> to <i>TIMESTAMP</i> for point-in-time recovery. Also sets <b>recovery_target_action='promote'</b>.</dd> 
<dt><b>--wal-archive</b> <i>DIR</i></dt> 
<dd>For archive recovery, read WAL from archive <i>DIR</i> (default is <i>backup</i><b>/../wal</b>).</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/var/backups</dt> 
<dd>Default root directory for cluster backup directories.</dd>
</dl>
<p>See <b>pg_backupcluster</b>(1) for a description of files.</p> <h2>SEE ALSO</h2>
<p><b>pg_backupcluster</b>(1), <b><a href="/docs/linux/man/1-pg_restore/">pg_restore</a></b>(1), <b><a href="/docs/linux/man/1-vacuumdb/">vacuumdb</a></b>(1).</p> <h2>AUTHOR</h2>
<p>Christoph Berg &lt;myon@debian.org&gt;</p>
