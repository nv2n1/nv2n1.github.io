---
title: "storeBackupls(1)"
name: "storebackupls"
section: "1"
letter: "s"
url: "/docs/linux/man/1-storebackupls/"
description: "storeBackupls.pl – Lists backup directories generated with storeBackup.pl with week day.unshift @INC, \"$req\"; _"
---

<p>storeBackupls.pl – Lists backup directories generated with storeBackup.pl with week day.unshift @INC, &quot;$req&quot;; _</p> <h2>SYNOPSIS</h2>
<pre><code>    storeBackupls.pl -f configFile [--print] [storeBackup-dir]
    storeBackupls.pl [-v] [--print] storeBackup-dir</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>--verbose</b>, <b>-v</b></dt> 
<dd> <pre>    additional information about the backup directories
    </pre> </dd> 
<dt><b>--print</b></dt> 
<dd> <pre>    print configuration read from configuration file and stop
    </pre> </dd> 
<dt><b>--file</b>, <b>-f</b></dt> 
<dd> <pre>    configuration file; analyse backups depending on
    keep parameters in configuration file
    </pre> </dd> 
<dt><i>storeBackup-dir</i></dt> 
<dd> <pre>    directory where the storeBackup directories are
    overwrites the path in the config file if used with -f
    </pre> </dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2002-2022 by Heinz-Josef Claes (see README). Published under the GNU General Public License v3 or any later version</p>
