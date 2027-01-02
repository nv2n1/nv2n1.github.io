---
title: "storeBackupVersions(1)"
name: "storebackupversions"
section: "1"
letter: "s"
url: "/docs/linux/man/1-storebackupversions/"
description: "storeBackupVersions.pl – locates different versions of a file saved with storeBackup.pl."
---

<p>storeBackupVersions.pl – locates different versions of a file saved with storeBackup.pl.</p> <h2>SYNOPSIS</h2>
<pre><code>        storeBackupVersions.pl -f file [-b root]  [-v]
         [-l [-a | [-s] [-u] [-g] [-M] [-c] [-m]]]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>--file</b>, <b>-f</b></dt> 
<dd> <pre>    file name (name in the backup, probably with suffix
    from compression)
    </pre> </dd> 
<dt><b>--backupRoot</b> <b>-b</b></dt> 
<dd> <pre>    root of storeBackup tree, normally not needed
    </pre> </dd> 
<dt><b>--verbose</b>, <b>-v</b></dt> 
<dd> <pre>    print verbose messages
    </pre> </dd> 
<dt><b>--locateSame</b>, <b>-l</b></dt> 
<dd> <pre>    locate same file with other names
    </pre> </dd> 
<dt><b>--showAll</b>, <b>-A</b></dt> 
<dd> <pre>    same as: [-s -u -g -M -c -m]
    </pre> </dd> 
<dt><b>--size</b>, <b>-s</b></dt> 
<dd> <pre>    show size (human readable) of source file
    </pre> </dd> 
<dt><b>--uid</b>, <b>-u</b></dt> 
<dd> <pre>    show uid of source file
    </pre> </dd> 
<dt><b>--gid</b>, <b>-g</b></dt> 
<dd> <pre>    show gid of source file
    </pre> </dd> 
<dt><b>--mode</b>, <b>-M</b></dt> 
<dd> <pre>    show permissions of source file
    </pre> </dd> 
<dt><b>--ctime</b>, <b>-c</b></dt> 
<dd> <pre>    show creation time of source file
    </pre> </dd> 
<dt><b>--mtime</b>, <b>-m</b></dt> 
<dd> <pre>    show modify time of source file
    </pre> </dd> 
<dt><b>--atime</b>, <b>-a</b></dt> 
<dd> <pre>    show access time of source file
    </pre> </dd>
</dl>
<p>It does not always work correctly when a file is saved blocked *and* non-blocked in different backups. In such cases, use option <b>--locateSame</b>.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2002-2022 by Heinz-Josef Claes (see README) Published under the GNU General Public License v3 or any later version</p>
