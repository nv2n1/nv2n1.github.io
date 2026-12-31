---

title: "db_hotbackup(1)"
name: "db_hotbackup"
section: "1"
letter: "d"
url: "/docs/linux/man/1-db_hotbackup/"
description: "db5.3_hotbackup – Create \"hot backup\" or \"hot failover\" snapshots"
---

<p>db5.3_hotbackup – Create &quot;hot backup&quot; or &quot;hot failover&quot; snapshots</p> <h2>SYNOPSIS</h2>
<pre><code>db5.3_hotbackup [-cDuVv] [-d data_dir ...] [-h home] [-l log_dir] [-P password] -b backup_dir</code></pre><h2>DESCRIPTION</h2>
<p>The db5.3_hotbackup utility creates &quot;hot backup&quot; or &quot;hot failover&quot; snapshots of Berkeley DB database environments.</p>
<p>The db5.3_hotbackup utility performs the following steps:</p> <dl> 
<dt>1.</dt> 
<dd>If the -c option is specified, checkpoint the source home database environment, and remove any unnecessary log files.</dd> 
<dt>2.</dt> 
<dd>If the target directory for the backup does not exist, it is created with mode read-write-execute for the owner. <p>If the target directory for the backup does exist and the -u option was specified, all log files in the target directory are removed; if the -u option was not specified, all files in the target directory are removed.</p> </dd> 
<dt>3.</dt> 
<dd>If the -u option was not specified, copy application-specific files found in the database environment home directory, or any directory specified using the -d option, into the target directory for the backup.</dd> 
<dt>4.</dt> 
<dd>Copy all log files found in the directory specified by the -l option (or in the database environment home directory, if no -l option was specified), into the target directory for the backup.</dd> 
<dt>5.</dt> 
<dd>Perform catastrophic recovery on the hot backup.</dd> 
<dt>6.</dt> 
<dd>Remove any unnecessary log files from the hot backup.</dd>
</dl> <p>The db5.3_hotbackup utility does not resolve pending transactions that are in the prepared state. Applications that use DB_TXN-&gt;prepare should specify DB_RECOVER_FATAL when opening the environment, and run DB_ENV-&gt;txn_recover to resolve any pending transactions, when failing over to the hot backup.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b></dt> 
<dd>Specify the target directory for the backup.</dd> 
<dt><b>-c</b></dt> 
<dd>Before performing the snapshot, checkpoint the source database environment and remove any log files that are no longer required in that environment. <b>To avoid making catastrophic failure impossible, log file removal</b> <b>must be integrated with log file archival.</b></dd> 
<dt><b>-d</b></dt> 
<dd>Specify one or more source directories that contain databases; if none is specified, the database environment home directory will be searched for database files. As database files are copied into a single backup directory, files named the same, stored in different source directories, could overwrite each other when copied into the backup directory.</dd> 
<dt><b>-h</b></dt> 
<dd>Specify the source directory for the backup, that is, the database environment home directory.</dd> 
<dt><b>-l</b></dt> 
<dd>Specify a source directory that contains log files; if none is specified, the database environment home directory will be searched for log files.</dd> 
<dt><b>-P</b></dt> 
<dd>Specify an environment password. Although Berkeley DB utilities overwrite password strings as soon as possible, be aware there may be a window of vulnerability on systems where unprivileged users can see command-line arguments or where utilities are not able to overwrite the memory containing the command-line arguments.</dd> 
<dt><b>-u</b></dt> 
<dd>Update a pre-existing hot backup snapshot by copying in new log files. If the <b>-u</b> option is specified, no databases will be copied into the target directory.</dd> 
<dt><b>-V</b></dt> 
<dd>Write the library version number to the standard output, and exit.</dd> 
<dt><b>-v</b></dt> 
<dd>Run in verbose mode, listing operations as they are done.</dd> 
<dt><b>-D</b></dt> 
<dd>Use the data directories listed in the DB_CONFIG configuration file in the source directory. This option has three effects: First, if they do not already exist, the specified data directories will be created relative to the target directory (with mode read-write-execute owner). Second, all files in the source data directories will be copied to the target data directories. If the DB_CONFIG file specifies one or more absolute pathnames, files in those source directories will be copied to the top-level target directory. Third, the DB_CONFIG configuration file will be copied from the +source directory to the target directory, and subsequently used for configuration if recovery is run in the target directory.</dd>
</dl>
<p>Care should be taken with the <b>-D</b> option and data directories which are named relative to the source directory but are not subdirectories (that is, the name includes the element &quot;..&quot;) Specifically, the constructed target directory names must be meaningful and distinct from the source directory names, otherwise running recovery in the target directory might corrupt the source data files.</p>
<p><b>It is an error to use absolute pathnames for data directories</b> <b>or the log directory in this mode, as the DB_CONFIG configuration</b> <b>file copied into the target directory would then point at the source</b> <b>directories and running recovery would corrupt the source data files.</b></p>
<p>The db5.3_hotbackup utility uses a Berkeley DB environment (as described for the <b>-h</b> option, the environment variable <b>DB_HOME</b>, or because the utility was run in a directory containing a Berkeley DB environment). In order to avoid environment corruption when using a Berkeley DB environment, db5.3_hotbackup should always be given the chance to detach from the environment and exit gracefully. To cause db5.3_hotbackup to release all environment resources and exit cleanly, send it an interrupt signal (SIGINT).</p>
<p>The db5.3_hotbackup utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DB_HOME</b></dt> 
<dd>If the <b>-h</b> option is not specified and the environment variable DB_HOME is set, it is used as the path of the database home, as described in DB_ENV-&gt;open.</dd>
</dl> <h2>AUTHORS</h2>
<p>Oracle Corporation. This manual page was created based on the HTML documentation for db_hotbackup from Sleepycat, by Thijs Kinkhorst &lt;thijs@kinkhorst.com&gt;, for the Debian system (but may be used by others).</p>
