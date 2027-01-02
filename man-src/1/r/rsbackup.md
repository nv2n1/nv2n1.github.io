---
title: "rsbackup(1)"
name: "rsbackup"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rsbackup/"
description: "rsbackup – rsync-based backup utility"
---

<p>rsbackup – rsync-based backup utility</p> <h2>SYNOPSIS</h2>
<pre><code>rsbackup [OPTIONS] [--] [SELECTOR...]
rsbackup --retire [OPTIONS] [--] [SELECTOR...]
rsbackup --retire-device [OPTIONS] [--] DEVICE...</code></pre><h2>DESCRIPTION</h2>
<p><b>rsbackup</b> backs up files from one or more (remote) destinations to a single backup storage directory, preserving their contents, layout, ownership, permissions, timestamps and hardlink structure.</p>
<p>Incremental backups are achieved by hard-linking identical files within successive backups of the same files.</p>
<p>See <b>rsbackup</b>(5) for details of the configuration file.</p> <h2>OPTIONS</h2> <h3>Action Options</h3>
<p>At least one of these options must be specified. When multiple actions are specified, they are executed in the order shown below.</p>
<dl> 
<dt><b>--backup, <b>-b</b></b></dt> 
<dd>Make a backup of the selected volumes. At most one backup of a given volume will be made per day.</dd> 
<dt><b>--retire-device</b></dt> 
<dd>Retire the named devices. Retiring a device only means deleting the records of it. Files on the device itself are not touched.</dd>
<dd>If the device is still listed in the configuration file then you will be asked whether you really want to retire it; you can suppress this check with the <b>--force</b> option.</dd></dl>
<dl> 
<dt><b>--retire</b></dt> 
<dd>Retire the named hosts and volumes. Retiring a volume means deleting any available backups for the volume and the records of them. Records corresponding to backups on unavailable devices are not removed.</dd>
<dd>If you just want to remove backup records for retired volumes but want to keep the backups, also use the <b>--forget-only</b> option (see below).</dd> 
 
<dd>Since this command deletes backups, you will be prompted to confirm it. You can suppress this check with the <b>--force</b> option.</dd></dl>
<dl> 
<dt><b>--forget-only</b></dt> 
<dd>With <b>--retire</b>, suppresses deletion of backups, and instead just drops database records for the hosts and volumes affected.</dd> 
<dt><b>--prune, <b>-p</b></b></dt> 
<dd>Prune old backups of selected volumes. See <b>rsbackup</b>(5) for details how how pruning is controlled.</dd> 
<dt><b>--prune-incomplete,</b><b>-P</b></dt> 
<dd>Prune incomplete backups of selected volumes. Any backups that failed before completion will be removed.</dd> 
<dt><b>--html <i>PATH</i>, <b>-H </b><i>PATH</i></b></dt> 
<dd>Write an HTML report to <i>PATH</i>. The report covers all volumes, not just selected ones. <i>PATH</i> can be <b>-</b> to write to standard output.</dd> 
<dt><b>--text <i>PATH</i>, <b>-T </b><i>PATH</i></b></dt> 
<dd>Write a plain text report to <i>PATH</i>. The report covers all volumes, not just selected ones. <i>PATH</i> can be <b>-</b> to write to standard output.</dd> 
<dt><b>--email <i>ADDRESS</i>, <b>-e </b><i>ADDRESS</i></b></dt> 
<dd>Email a report to <i>ADDRESS</i>. The contents is equivalent to the output of <b>--text</b> and <b>--html</b>.</dd> 
<dt><b>--check-unexpected</b></dt> 
<dd>List unexpected files on backup devices to standard output. Must not be combined with any other action option.</dd>
<dd>Note that this option does not verify that the backups are good. It just detects unexpected files on currently-mounted backup devices.</dd></dl>
<dl> 
<dt><b>--latest</b></dt> 
<dd>Prints out the path to the latest complete backup for each selected volume.</dd> 
<dt><b>--dump-config</b></dt> 
<dd>Writes the parsed configuration file to standard output. Must not be combined with any other action option.</dd>
<dd>With <b>--verbose</b>, the configuration file is annotated with descriptive comments.</dd></dl> <h3>General Options</h3>
<dl> 
<dt><b>--config <i>PATH</i>, <b>-c </b><i>PATH</i></b></dt> 
<dd>The path to the configuration file. The default is <i>/etc/rsbackup/config</i>.</dd> 
<dt><b>--store <i>PATH</i>, <b>-s </b><i>PATH</i></b></dt> 
<dd>Specify the destination directory to back up to. Using this option (possibly more than once) is equivalent to removing the <b>store</b> directives from the configuration file and replacing them with the paths give in <b>--store</b> options.</dd>
<dd>This option implicitly enables the <b>--warn-store</b> option.</dd></dl>
<dl> 
<dt><b>--unmounted-store <i>PATH</i></b></dt> 
<dd>Equivalent to <b>--store</b> except that the store does not have to be a mount point.</dd> 
<dt><b>--verbose, <b>-v</b></b></dt> 
<dd>Enable verbose mode. Various messages will be displayed to report progress and the rsync <b>--quiet</b> option is suppressed.</dd> 
<dt><b>--dry-run, <b>-n</b></b></dt> 
<dd>Enable dry-run mode. Commands will be displayed but nothing will actually be done.</dd> 
<dt><b>--force, <b>-f</b></b></dt> 
<dd>Suppress checks made when retiring devices and volumes, and overrides backup policies.</dd> 
<dt><b>--null, <b>-0</b></b></dt> 
<dd>For the --check-unexpected option, terminate filenames with a null, rather than newline.</dd> 
<dt><b>--wait, <b>-w</b></b></dt> 
<dd>Waits rather than giving up if another copy of <b>rsbackup</b> is running.</dd> 
<dt><b>--database, <b>-D </b><i>PATH</i></b></dt> 
<dd>Override the path to the backup database.</dd> 
<dt><b>--help, <b>-h</b></b></dt> 
<dd>Display a usage message.</dd> 
<dt><b>--version, <b>-V</b></b></dt> 
<dd>Display the version number.</dd>
</dl> <h3>Report Verbosity</h3>
<dl> 
<dt><b>--logs <i>VERBOSITY</i></b></dt> 
<dd>Controls which logfiles for a given volume/device pair to include in the report. The possible values of <i>VERBOSITY</i> are:</dd>
</dl> <dl> 
<dt><b>all</b></dt> 
<dd>Includes all nonempty logfiles, even if the backup succeeded.</dd> 
<dt><b>errors</b></dt> 
<dd>Includes all error logfiles.</dd> 
<dt><b>recent</b></dt> 
<dd>Includes only the most recent error logfile.</dd> 
<dt><b>latest</b></dt> 
<dd>Includes only the latest logfile, even if the backup succeeded.</dd> 
<dt><b>failed</b></dt> 
<dd>Includes only the most recent logfile but only if that attempt failed. This is the default.</dd>
</dl> <h3>Warning Options</h3>
<dl> 
<dt><b>--warn-unknown</b></dt> 
<dd>Display warnings for unknown devices, hosts and volumes. (Warnings will always be included in the report, this refers to runtime error output.)</dd> 
<dt><b>--warn-store</b></dt> 
<dd>Display warnings for unsuitable store directories and unavailable devices.</dd> 
<dt><b>--warn-unreachable</b></dt> 
<dd>Display warnings for unreachable hosts.</dd> 
<dt><b>--no-warn-partial</b></dt> 
<dd>Suppress warnings for rsync &quot;partial transfer&quot; diagnostics (which are on by default).</dd> 
<dt><b>--warn-all, <b>-W</b></b></dt> 
<dd>Enable all <b>--warn-</b> options.</dd> 
<dt><b>--no-errors</b></dt> 
<dd>Suppress display of errors from rsync.</dd>
</dl> <h3>Volume Selection</h3>
<p>The list of selectors on the command line determines what subset of the known volumes are backed up, pruned or retired. The following selectors are possible:</p>
<dl> 
<dt><i>HOST</i></dt> 
<dd>Select all volumes for the host.</dd> 
<dt><i>HOST</i>:<i>VOLUME</i></dt> 
<dd>Select the volume.</dd> 
<dt><b>-</b><i>HOST</i></dt> 
<dd>Deselect all volumes for the host.</dd> 
<dt><b>-</b><i>HOST</i><b>:</b><i>VOLUME</i></dt> 
<dd>Deselect the volume.</dd> 
<dt><b>*</b></dt> 
<dd>Select all volumes.</dd>
</dl>
<p>If no hosts or volumes are specified on the command line then all volumes are selected for backing up or pruning. For retiring, you must explicitly select hosts or volumes to retire and only positive selections are possible.</p> <h2>BACKUP LIFECYCLE</h2> <h3>Adding A New Host</h3>
<p>To add a new host create a <b>host</b> entry for it in the configuration file.</p>
<p>To back up the local host, specify <b>hostname localhost</b>. Otherwise you can usually omit <b>hostname</b>.</p>
<p>You may want to set host-wide values for <b>prune-parameter prune-age</b>, <b>max-age</b> and <b>prune-parameter min-backups</b>.</p>
<p>A host with no volumes has no effect.</p> <h3>Adding A New Volume</h3>
<p>To add a new volume create a <b>volume</b> entry for it in the relevant <b>host</b> section of the configuration file.</p>
<p>Add <b>exclude</b> options to skip files you don't want to back up. This might include temporary files and the contents of &quot;trash&quot; directories.</p>
<p>If the volume contains mount points, and you want to back up the contents of the subsiduary filesystems, then be sure to include the <b>traverse</b> option.</p>
<p>You may want to set per-volume values for <b>prune-parameter prune-age</b>, <b>max-age</b> and <b>prune-parameter min-backups</b>.</p> <h3>Adding A New Device</h3>
<p>To add a new device:</p>
<dl> 
<dt>1.</dt> 
<dd>Format and mount it.</dd> 
<dt>2.</dt> 
<dd>chown it to root.</dd> 
<dt>3.</dt> 
<dd>chmod it to mode 0700.</dd> 
<dt>4.</dt> 
<dd>Create a <i>device-id</i> file containing its name in its top-level directory.</dd> 
<dt>5.</dt> 
<dd>Add a <b>device</b> entry for it in the configuration file,</dd> 
<dt>6.</dt> 
<dd>If you do not use <b>store-pattern</b>, add a <b>store</b> entry in the configuration file mentioning its usual mount point.</dd>
</dl> <h3>Making Backups</h3>
<p>To backup up all available volumes to all available devices:</p>

<pre>rsbackup --backup
</pre><p>You will probably want to automate this. To only back up a limited set of volumes specify selection arguments on the command line.</p> <h3>Pruning Backups</h3>
<p>To prune old backups:</p>

<pre>rsbackup --prune --prune-incomplete
</pre><p>You will probably want to automate this.</p>
<p>An &quot;incomplete backup&quot; occurs when a backup of a volume fails or is interrupted before completion. They are not immediately deleted because <b>rsync</b> may be able to use the files already transferred to save effort on subsequent backups on the same day, or (if there are no complete backups to use for this purpose) later days.</p> <h3>Retiring A Host</h3>
<p>Retiring a host means removing all backups for it. The suggested approach is to remove configuration for it and then use <b>rsbackup --retire </b><i>HOST</i> to remove its backups too. You can do this the other way around but you will be prompted to check you really meant to remove backups for a host still listed in the configuration file.</p>
<p>If any of the backups for the host are on a retired device you should retire that device first.</p> <h3>Retiring A Volume</h3>
<p>Retiring a volume means removing all backups for it. It is almost the same as retiring a whole host but the command is <b>rsbackup --retire </b><i>HOST</i><b>:</b><i>VOLUME</i>.</p>
<p>You can retire multiple hosts and volumes in a single command.</p> <h3>Retiring A Device</h3>
<p>Retiring a device just means removing the records for it. Use <b>rsbackup --retire-device </b><i>DEVICE</i> to do this. The contents of the device are not modified; if you want that you must do it manually.</p>
<p>You can retire multiple devices in a single command.</p> <h2>RESTORING</h2>
<p>Restore costs extra l-)</p> <h3>Manual Restore</h3>
<p>The backup has the same layout, permissions etc as the original system, so it's perfectly possible to simply copy files from a backup directory to their proper location.</p>
<p>Be careful to get file ownership right. The backup is stored with the same numeric user and group ID as the original system used.</p>
<p>Until a backup is completed, or while one is being pruned, a corresponding <b>.incomplete</b> file will exist. Check for such a file before restoring any given backup.</p> <h3>Restoring With rsync</h3>
<p>Supposing that host <b>chymax</b> has a volume called <b>users</b> in which user home directories are backed up, and user <b>rjk</b> wants their entire home directory to be restored, an example restore command might be:</p>

<pre>rsync -aSHAXz --numeric-ids /store/chymax/users/2010-04-01/rjk/. chymax:~rjk/.
</pre><p>You could add the <b>--delete</b> option if you wanted to restore to exactly the status quo ante, or at the opposite extreme <b>--existing</b> if you only wanted to restore files that had been deleted.</p>
<p>You might prefer to rsync back into a staging area and then pick files out manually.</p> <h3>Restoring with tar</h3>
<p>You could tar up a backup directory (or a subset of it) and then untar it on the target. Remember to use the <b>--numeric-owner</b> option to tar.</p> <h2>STORE VALIDITY</h2>
<p>A store may be in the following states:</p>
<dl> 
<dt><b>available</b></dt> 
<dd>The store can be used for a backup.</dd> 
<dt><b>unavailable</b></dt> 
<dd>The store cannot be used for a backup. Normally this does not generate an error but <b>--warn-store</b> can be used to report warnings for all unavailable stores, and if no store is available then the problems with the unavailable stores are described.</dd> 
<dt><b>bad</b></dt> 
<dd>The store cannot be used for a backup. This always generates an error message, but does not prevent backups to other stores taking place.</dd> 
<dt><b>fatally broken</b></dt> 
<dd>The store cannot be used for a backup. The program will be terminated.</dd>
</dl>
<p>The states are recognized using the following tests (in this order):</p>
<ul> <li>If the store path does not exist, the store is bad.</li> <li>If the store does not have a <b>device-id</b> file then it is unavailable. If it has one but reading it raises an error then it is bad.</li> <li>If the store's <b>device-id</b> file contains an unknown device name then it is bad.</li> <li>If the store's <b>device-id</b> file names the same device as some other store then it is fatally broken.</li> <li>If the store is not owned by <b>root</b> then it is bad. This check can be overridden with the <b>public</b> directive.</li> <li>If the store can be read or written by group or world then it is bad. This check can be overridden with the <b>public</b> directive.</li>
</ul> <h2>LINK TARGETS</h2>
<p>In order to minimize storage requirements, when a backup is made, <b>rsbackup</b> selects recent backups to use as link targets. Where possible, <b>rsync</b> will create hardlinks between the new backup and the link target, instead of making a new copy of an unchanged file.</p>
<p>At present up to two backups may be selected as link targets, according to the following rules:</p>
<ul> <li>If the <b>.nolink</b> file exists for the volume (see below) then no link target is used, overriding the rules below.</li> <li>The most recent complete backup, if there is one, is used.</li> <li>If the most recent backup is incomplete, that is used.</li>
</ul> <h2>FILES</h2>
<dl> 
<dt><i>/etc/rsbackup/config</i></dt> 
<dd>Configuration file. See <b>rsbackup</b>(5)</dd> 
<dt><i>LOGS/backups.db</i></dt> 
<dd>The backup records. See <b>SCHEMA</b> below.</dd> 
<dt><i>STORE/HOST/VOLUME/YYYY-MM-DD</i></dt> 
<dd>One backup for a volume.</dd> 
<dt><i>STORE/HOST/VOLUME.nolink</i></dt> 
<dd>If this file exists then no existing backup will be considered as a hardlink target until a new backup has succeeded (at which point it is deleted).</dd> 
<dt><i>STORE/HOST/VOLUME/YYYY-MM-DD.incomplete</i></dt> 
<dd>Flag file for an incomplete backup.</dd>
</dl> <h2>SCHEMA</h2>
<p><i>backups.db</i> is a SQLite database. It contains a single table with the following definition: <br/>
</p>
<pre>CREATE TABLE backup (
  host TEXT,
  volume TEXT,
  device TEXT,
  id TEXT,
  time INTEGER,
  pruned INTEGER,
  rc INTEGER,
  status INTEGER,
  log BLOB,
  PRIMARY KEY (host,volume,device,id)
)
</pre><p>Each row represents a backup. The meanings of the fields are as follows:</p>
<dl> 
<dt><b>host</b></dt> 
<dd>The name of the host the backup was taken from.</dd> 
<dt><b>volume</b></dt> 
<dd>The name of the volume the backup was taken from.</dd> 
<dt><b>device</b></dt> 
<dd>The name of the device the backup was written to.</dd> 
<dt><b>id</b></dt> 
<dd>The unique identifier for the backup. Currently this is the date the backup was made, in the format YYYY-MM-DD but this may be changed in the future.</dd> 
<dt><b>time</b></dt> 
<dd>The time that the backup was started, as a <b>time_t</b>.</dd> 
<dt><b>pruned</b></dt> 
<dd>The time that backup pruning started (if it is underway) or finished (if it is complete), as a <b>time_t</b>.</dd> 
<dt><b>rc</b></dt> 
<dd>The exit status of the backup process. 0 means success.</dd> 
<dt><b>status</b></dt> 
<dd>Status of this backup. See below.</dd> 
<dt><b>log</b></dt> 
<dd>The log output of <b><a href="/docs/linux/man/1-rsync/">rsync</a></b>(1) and hooks. If the backup status is pruning or pruned (see below) then this contains the reason for the pruning.</dd>
</dl>
<p>Possible status values are:</p>
<dl> 
<dt><b>0</b></dt> 
<dd>Unknown status. Not normally seen.</dd> 
<dt><b>1</b></dt> 
<dd>The backup is underway, or <b>rsbackup</b> was interrupted.</dd> 
<dt><b>2</b></dt> 
<dd>Backup is complete.</dd> 
<dt><b>3</b></dt> 
<dd>Backup has failed.</dd> 
<dt><b>4</b></dt> 
<dd>Pruning has started.</dd> 
<dt><b>5</b></dt> 
<dd>Pruning has completed.</dd>
</dl>
<p><b>rsbackup</b> is not designed with concurrent access to this table in mind. Therefore it is recommended that you only modify its contents when the program is not running.</p> <h2>HISTORICAL BEHAVIOR</h2>
<p>Older versions of <b>rsbackup</b> stored the logs for each backup in a separate file. If such files are encountered then <b>rsbackup</b> will automatically populate <i>backups.db</i> from them and then delete them.</p>
<p>Older versions of <b>rsbackup</b> logged pruning information to a pruning logfile. These files will be deleted at the same rate as records of pruned backups in the database. They are not included in the report.</p> <h2>SEE ALSO</h2>
<p><b>rsbackup-graph</b>(1), <b>rsbackup.cron</b>(1), <b>rsbackup-mount</b>(1), <b>rsbackup-snapshot-hook</b>(1), <b><a href="/docs/linux/man/1-rsync/">rsync</a></b>(1), <b>rsbackup</b>(5)</p> <h2>AUTHOR</h2>
<p>Richard Kettlewell &lt;rjk@greenend.org.uk&gt;</p>
