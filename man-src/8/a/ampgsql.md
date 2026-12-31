---
title: "ampgsql(8)"
name: "ampgsql"
section: "8"
letter: "a"
url: "/docs/linux/man/8-ampgsql/"
description: "ampgsql – Amanda Application to interface with PostgreSQL"
---

<p>ampgsql – Amanda Application to interface with PostgreSQL</p> <h2>DESCRIPTION</h2>
<p>Ampgsql is an Amanda Application API script. It should not be run by users directly. It implements on-line backups of PostgreSQL databases in conjunction with WAL archiving.</p>

<p><br/>
<b>Note</b>
</p><p>Tablespaces are not currently supported.</p>
 
<p><br/>
<b>Note</b>
</p><p>On versions of PostgreSQL earlier than 8.2, if the database is quiet during a full backup, then the backup may not complete until enough database activity takes place to trigger the archiving of the current WAL file. Consider adjusting the PG-MAX-WAL-WAIT property from its default (60s) to compensate. Note that you will need to increase <b>dtimeout</b> on the server accordingly.</p>
 <h2>DISKLIST</h2>
<p>The <b>diskdevice</b> must be the cluster data directory, if it is &quot;/var/lib/pgsql/data&quot;:</p>
<pre>  HOST DISKNAME /var/lib/pgsql/data DUMPTYPE
or
  HOST /var/lib/pgsql/data DUMTYPE</pre> <h2>OPERATION</h2>
<p>This application implements the backup strategy described in http://www.postgresql.org/docs/current/static/continuous-archiving.html. For a level zero (full) backup, ampgsql:</p>

<p>•execute PG_START_BACKUP()</p>

<p>•dump the data directory</p>

<p>•execute PG_STOP_BACKUP()</p>

<p>•wait for the final WAL file to be archived</p>

<p>•back up the required WAL files</p>

<p>•optionally delete WAL files that are no longer necessary</p>
<p>The two dumps are made with GNU Tar, to data_dir.tar and archive_dir, respectively. They are then combined into a single tar file.</p>
<p>A level N backup creates a single tar file containing all WAL files since the previous level N-1 backup.</p> <h2>PROPERTIES</h2>
<p>This section lists the <b><a href="/docs/linux/man/5-amanda-conf/">amanda.conf</a></b>(5) properties that control ampsql's functionality. See <b><a href="/docs/linux/man/7-amanda-applications/">amanda-applications</a></b>(7) for information on application properties and how they are configured.</p>
<p>ARCHIVEDIR</p>
<p>Directory that WAL segment files are archived to, as specified by the archive_command in PosgreSQL's postgresql.conf. The amanda user on the client must have at least read and execute permission on this directory, and preferably write. Without write permission, Amanda cannot clean up expired WAL and backup files.</p>
<p>CLEANUPWAL</p>
<p>Whether or not to remove old WAL segment files during base backups. Defaults to yes.</p>
<p>DB</p>
<p>Database to connect to. Defaults to &quot;template1&quot; (which exists by default).</p>
<p>DIRECTORY</p>
<p>For restore command only, the data is recoved in that directory. Must be a unix path.</p>
<p>FULL-WAL</p>
<p>Which WAL files to archive when doing a full backup.</p><p>FULL</p>
<p>Backup all WAL files since the previous full backup.</p>
<p>INCR</p>
<p>Backup all WAL files since the previous backup (incr or full).</p>
<p>NO</p>
<p>Backup all WAL files required for that full backup</p>
<p>The default is &quot;INCR&quot;.</p> <p>GNUTAR-PATH</p>
<p>Path to the GNU tar executable. This option only has an effect during restore. The default is set when Amanda is built by the --with-gnutar configure option.</p>
<p>HOST</p>
<p>Host to connect to. If it starts with &quot;/&quot; it will be interepreted as a directory that holds the socket file. PostgreSQL defaults to /tmp.</p>
<p>INCREMENTAL</p>
<p>Default: NO. If set to &quot;YES&quot;, then backup only the WAL files since the previous backup.</p><p>It reduce the size of the backup, but amanda will not be able to restore all incrementals, the restore must be done manually.It is easier to set the dumptype bump* parameter to force a bump at every backup.</p> <p>MAX-WAL-WAIT</p>
<p>The maximum amount of time to wait for PG_STOP_BACKUP to archive a WAL file. In versions of PostgreSQL before 8.2, PG_STOP_BACKUP does not automatically archive the latest WAL file, so a quiet database may wait a very long time before archiving the WAL file. Default: 60 seconds. Set to 0 to wait forever.</p>
<p>PASSFILE</p>
<p>Connect using the creditials in this file. Each line should have the format &quot;hostname:port:database:username:password&quot;. The permissions must permit it to be read only by the user, or the file will not be used. Only usable with Postgres 8.1 and up.</p>
<p>PORT</p>
<p>The TCP port to connect to, or the suffix of the socket file. PostgreSQL defaults to 5432.</p>
<p>PSQL-PATH</p>
<p>Path to the psql binary. If not specified, the PATH environment variable will be searched.</p>
<p>REMOVE-FULL-WAL</p>
<p>Default: YES. Remove all WAL files included in the full backup.</p>
<p>REMOVE-INCREMENTAL-WAL</p>
<p>Default: NO. If set to &quot;YES&quot; then remove all WAL files included in the incremental backup.</p>
<p>STATEDIR</p>
<p>Directory for saving state about backups already made. The default is set when Amanda is built by the --with-gnutar-listdir configure option.</p>
<p>TMPDIR</p>
<p>Directory to use for temporary files during the backup process. It should have enough space to store a complete copy of the database. The default is set when Amanda is built by the --with-tmpdir configure option.</p>
<p>USER</p>
<p>User to connect as. It must be a superuser.</p>
<p>VERBOSE</p>
<p>Do not use the --quiet output of psql.</p> <h2>CLIENT PROPERTIES</h2>
<p>Client properties are deprecated. All properties should be set in the dumptype.</p>
<p>This section lists the <b><a href="/docs/linux/man/5-amanda-client-conf/">amanda-client.conf</a></b>(5) properties that control ampsql's functionality. If a property is prefixed with the diskname and an underscore, then it will be used when that diskname is being backed up. For example, if the properties PG-DATADIR and foo-PG-DATADIR are set, the value of PG-DATADIR will be used when bar and baz are being backed up, but foo-PG-DATADIR will be used when foo is being backed up. Disknames are specified in the <b><a href="/docs/linux/man/5-disklist/">disklist</a></b>(5).</p>
<p>PG-ARCHIVEDIR</p> <p>Directory that WAL segment files are archived to, as specified by the archive_command in PosgreSQL's postgresql.conf. The amanda user on the client must have at least read and execute permission on this directory, and preferably write. Without write permission, Amanda cannot clean up expired WAL and backup files.</p> <p>PG-CLEANUPWAL</p> <p>Whether or not to remove old WAL segment files during base backups. Defaults to yes.</p> <p>PG-DATADIR</p> <p>Cluster data directory</p> <p>PG-DB</p> <p>Database to connect to. Defaults to &quot;template1&quot; (which exists by default).</p> <p>PG-HOST</p> <p>Host to connect to. If it starts with &quot;/&quot; it will be interepreted as a directory that holds the socket file. PostgreSQL defaults to /tmp.</p> <p>PG-MAX-WAL-WAIT</p>
<p>The maximum amount of time to wait for PG_STOP_BACKUP to archive a WAL file. In versions of PostgreSQL before 8.2, PG_STOP_BACKUP does not automatically archive the latest WAL file, so a quiet database may wait a very long time before archiving the WAL file. Default: 60 seconds. Set to 0 to wait forever.</p>
<p>PG-PASSFILE</p> <p>Connect using the creditials in this file. Each line should have the format &quot;hostname:port:database:username:password&quot;. The permissions must permit it to be read only by the user, or the file will not be used. Only usable with Postgres 8.1 and up.</p> <p>PG-PASSWORD</p> <p>Password to use when connecting. Deprecated in favor of passfiles.</p> <p>PG-PORT</p> <p>The TCP port to connect to, or the suffix of the socket file. PostgreSQL defaults to 5432.</p> <p>PG-USER</p> <p>User to connect as. It must be a superuser.</p> <p>PSQL-PATH</p> <p>Path to the psql binary. If not specified, the PATH environment variable will be searched.</p> <h2>RECOVERY</h2>
<p>Read the postgres documentation carefully before attempting a recovery. This section is only a rough guide to the process.</p>
<p>The data recovered from a postgres backup consists of a data tarball and one or more archive tarballs. The data contains the state of the database at the time the full backup was performed, and the archive tarballs contain postgres WAL files that must be re-run to generate a consistent state.</p>
<p>Ensure that the database server is shut down, and move the existing data directory aside. Untar the data tarball over this directory, and verify that ownership and permissions are correct. Untar all of the archive tarballs into a single directory - the archive directory. Create a recovery.conf in the data directory, owned by the proper user and with proper permissions. Add a <b>restore_command</b> to it, e.g.,</p>
<pre>restore_command = 'cp /path/to/archive_dir/%f &quot;%p&quot;'</pre>
<p>Start the database server, and examine the logs to track the process of the recovery. When the recovery is complete, the server will transition into a running state, and will move the recovery.conf file aside so that it will not attempt a recovery on the next invocation.</p> <h2>EXAMPLE</h2>
<p>In amanda.conf:</p>
<pre>define application app_ampgsql {
  plugin &quot;ampgsql&quot;
  property &quot;HOST&quot; &quot;localhost&quot;
  property &quot;ARCHIVEDIR&quot; &quot;/tmp/archivedir&quot;
  property &quot;PASSFILE&quot; &quot;/etc/amanda/ampgsql.passwd&quot;
}
define dumptype dump_ampgsql {
  global
  program &quot;APPLICATION&quot;
  application app_ampgsql
}</pre>

<p>The disklist file:</p>
<pre>  localhost /var/lib/pgsql/data dump_ampgsql
or
  localhost postgres /var/lib/pgsql/data dump_ampgsql</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-amanda/">amanda</a></b>(8), <b><a href="/docs/linux/man/5-amanda-conf/">amanda.conf</a></b>(5), <b><a href="/docs/linux/man/5-amanda-client-conf/">amanda-client.conf</a></b>(5), <b><a href="/docs/linux/man/7-amanda-applications/">amanda-applications</a></b>(7)</p>
<p>The Amanda Wiki: : http://wiki.zmanda.com/</p> <h2>AUTHOR</h2>
<p><b>Nikolas Coukouma</b> &lt;atrus@zmanda.com&gt;</p>
<p>Zmanda, Inc. (http://www.zmanda.com)</p>
