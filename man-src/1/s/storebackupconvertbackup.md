---
title: "storeBackupConvertBackup(1)"
name: "storebackupconvertbackup"
section: "1"
letter: "s"
url: "/docs/linux/man/1-storebackupconvertbackup/"
description: "storeBackupConvertBackup.pl – converts old backups created with storeBackup.pl to the newest version,"
---

<p>storeBackupConvertBackup.pl – converts old backups created with storeBackup.pl to the newest version,</p> <h2>SYNOPSIS</h2>
<pre><code>storeBackupConvertBackup.pl storeBackup-dir</code></pre><h2>DESCRIPTION</h2>
<p>This program converts old backups created with storeBackup.pl to the newest version, currently version 1.3. you can see the version by typing:</p>
<p>head -1 &lt; ...&lt;storeBackupDir&gt;/date_time/.md5CheckSums.info</p>
<p>or if that file does not exist:</p>
<p>bzip2 -d &lt; ...&lt;storeBackupDir&gt;/date_time/.md5CheckSums.bz2 | head -1</p>
<p>(if you do not see '###version=...', it is version 1.0</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2002-2022 by Heinz-Josef Claes (see README) Published under the GNU General Public License v3 or any later version</p>
