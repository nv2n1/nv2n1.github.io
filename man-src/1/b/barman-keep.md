---
title: "barman-keep(1)"
name: "barman-keep"
section: "1"
letter: "b"
url: "/docs/linux/man/1-barman-keep/"
description: "barman-keep – Barman Sub-Commands"
---

<p>barman-keep – Barman Sub-Commands</p> <h2>SYNOPSIS</h2>
<pre><code>keep
    [ { -h | --help } ]
    { { -r | --release } | { -s | --status } | --target { full | standalone } }
    SERVER_NAME BACKUP_ID</code></pre><h2>DESCRIPTION</h2>
<p>Mark the specified backup with a <b>target</b> as an archival backup to be retained indefinitely, overriding any active retention policies. You can also check the keep <b>status</b> of a backup and <b>release</b> the keep mark from a backup. You can use a shortcut instead of <b>BACKUP_ID</b>.</p>
<p><b>Note:</b></p> <p>Incremental backups are not eligible for the <b>keep</b> command. This restriction exists because incremental backups rely on their parent backups and cannot be used on their own for recovery. Keeping an incremental without its base would serve no purpose, as it is unusable independently.</p><p>If you attempt to apply keep to an incremental backup, Barman will return an error indicating that incremental backups cannot be kept.</p>
<p><b>Only the full base backup —the one that starts the backup chain— can be marked with</b> <b>keep.</b></p>
<h2>PARAMETERS</h2> <dl> 
<dt><b><b>SERVER_NAME</b></b></dt> 
<dd>Name of the server in barman node</dd> 
<dt><b><b>BACKUP_ID</b></b></dt> 
<dd>Id of the backup in barman catalog.</dd> 
<dt><b><b>-h</b> / <b>--help</b></b></dt> 
<dd>Show a help message and exit. Provides information about command usage.</dd> 
<dt><b><b>-r</b> / <b>--release</b></b></dt> 
<dd>Release the keep mark from this backup. This will remove its archival status and make it available for deletion, either directly or by retention policy.</dd> 
<dt><b><b>-s</b> / <b>--status</b></b></dt> 
<dd>Report the archival status of the backup. The status will be either <b>full</b> or <b>standalone</b> for archival backups, or <b>nokeep</b> for backups that have not been designated as archival.</dd> 
<dt><b><b>--target</b></b></dt> 
<dd>Define the recovery target for the archival backup. The possible values are:</dd>
</dl> <ul> <li><b>full</b>: The backup can be used to recover to the most recent point in time. To support this, Barman will keep all necessary WALs to maintain the backup's consistency as well as any subsequent WALs.</li> <li><b>standalone</b>: The backup can only be used to restore the server to its state at the time of the backup. Barman will retain only the WALs required to ensure the backup's consistency.</li>
</ul>
<h2>SHORTCUTS</h2>
<p>Use shortcuts instead of <b>BACKUP_ID</b>.</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>Shortcut</b></td> <td><b>Description</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>first/oldest</b></td> <td>Oldest available backup for the server, in chronological order.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>last/latest</b></td> <td>Most recent available backup for the server, in chronological order.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>last-full/latest-full</b></td> <td>Most recent full backup taken with methods <b>rsync</b> or <b>postgres</b>.</td> </tr> <tr> <td style="border-right-style: solid;"><b>last-failed</b></td> <td>Most recent backup that failed, in chronological order.</td> </tr>
</table> <h2>Author</h2>
<p>EnterpriseDB</p> <h2>Copyright</h2>
<p>© Copyright EnterpriseDB UK Limited 2011-2025</p>
