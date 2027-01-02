---
title: "storeBackup_du(1)"
name: "storebackup_du"
section: "1"
letter: "s"
url: "/docs/linux/man/1-storebackup_du/"
description: "storeBackup_du.pl – evaluates the disk usage in one or more backup directories."
---

<p>storeBackup_du.pl – evaluates the disk usage in one or more backup directories.</p> <h2>SYNOPSIS</h2>
<pre><code>    storeBackup_du.pl [-v] [-l] backupdirs ...</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>--verbose</b>, <b>-v</b></dt> 
<dd> <pre>    Print accumulated values for multiple versions (days)
    of backuped files. Shows the steps when calculating the
    space used by the specified backups
    </pre> </dd> 
<dt><b>--links</b>, <b>-l</b></dt> 
<dd> <pre>    Also print statistic about how many links the files have
    and how much space this saves.
    </pre> </dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2002-2022 by Heinz-Josef Claes (see README). Published under the GNU General Public License v3 or any later version</p>
