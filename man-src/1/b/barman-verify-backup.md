---
title: "barman-verify-backup(1)"
name: "barman-verify-backup"
section: "1"
letter: "b"
url: "/docs/linux/man/1-barman-verify-backup/"
description: "barman-verify-backup – Barman Sub-Commands"
---

<p>barman-verify-backup – Barman Sub-Commands</p> <h2>SYNOPSIS</h2>
<pre><code>verify-backup
    [ { -h | --help } ]
    SERVER_NAME BACKUP_ID</code></pre><h2>DESCRIPTION</h2>
<p>Runs <b>pg_verifybackup</b> on a backup manifest file (available since Postgres version 13). For rsync backups, it can be used after creating a manifest file using the <b>generate-manifest</b> command. Requires <b>pg_verifybackup</b> to be installed on the backup server. You can use a shortcut instead of <b>BACKUP_ID</b>.</p> <h2>PARAMETERS</h2> <dl> 
<dt><b><b>SERVER_NAME</b></b></dt> 
<dd>Name of the server in barman node</dd> 
<dt><b><b>BACKUP_ID</b></b></dt> 
<dd>Id of the backup in barman catalog.</dd> 
<dt><b><b>-h</b> / <b>--help</b></b></dt> 
<dd>Show a help message and exit. Provides information about command usage.</dd>
</dl><h2>SHORTCUTS</h2>
<p>For some commands, instead of using the timestamp backup ID, you can use the following shortcuts or aliases to identify a backup for a given server:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>Shortcut</b></td> <td><b>Description</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>first/oldest</b></td> <td>Oldest available backup for the server, in chronological order.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>last/latest</b></td> <td>Most recent available backup for the server, in chronological order.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>last-full/latest-full</b></td> <td>Most recent full backup taken with methods <b>rsync</b> or <b>postgres</b>.</td> </tr> <tr> <td style="border-right-style: solid;"><b>last-failed</b></td> <td>Most recent backup that failed, in chronological order.</td> </tr>
</table> <h2>Author</h2>
<p>EnterpriseDB</p> <h2>Copyright</h2>
<p>© Copyright EnterpriseDB UK Limited 2011-2025</p>
