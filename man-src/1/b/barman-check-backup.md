---
title: "barman-check-backup(1)"
name: "barman-check-backup"
section: "1"
letter: "b"
url: "/docs/linux/man/1-barman-check-backup/"
description: "barman-check-backup – Barman Sub-Commands"
---

<p>barman-check-backup – Barman Sub-Commands</p> <h2>SYNOPSIS</h2>
<pre><code>check-backup
    [ { -h | --help } ]
    SERVER_NAME BACKUP_ID</code></pre><h2>DESCRIPTION</h2>
<p>Check that all necessary WAL files for verifying the consistency of a physical backup are properly archived. This command is automatically executed by the cron job and at the end of each backup operation. You can use a shortcut instead of <b>BACKUP_ID</b>.</p> <h2>PARAMETERS</h2> <dl> 
<dt><b><b>SERVER_NAME</b></b></dt> 
<dd>Name of the server in barman node.</dd> 
<dt><b><b>BACKUP_ID</b></b></dt> 
<dd>Id of the backup in barman catalog.</dd> 
<dt><b><b>-h</b> / <b>--help</b></b></dt> 
<dd>Show a help message and exit. Provides information about command usage.</dd>
</dl><h2>SHORTCUTS</h2>
<p>Use shortcuts instead of <b>BACKUP_ID</b>.</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>Shortcut</b></td> <td><b>Description</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>first/oldest</b></td> <td>Oldest available backup for the server, in chronological order.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>last/latest</b></td> <td>Most recent available backup for the server, in chronological order.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>last-full/latest-full</b></td> <td>Most recent full backup taken with methods <b>rsync</b> or <b>postgres</b>.</td> </tr> <tr> <td style="border-right-style: solid;"><b>last-failed</b></td> <td>Most recent backup that failed, in chronological order.</td> </tr>
</table> <h2>Author</h2>
<p>EnterpriseDB</p> <h2>Copyright</h2>
<p>© Copyright EnterpriseDB UK Limited 2011-2025</p>
