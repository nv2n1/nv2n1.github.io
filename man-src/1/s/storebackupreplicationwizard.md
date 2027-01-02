---
title: "storeBackupReplicationWizard(1)"
name: "storebackupreplicationwizard"
section: "1"
letter: "s"
url: "/docs/linux/man/1-storebackupreplicationwizard/"
description: "storeBackupReplicationWizard.pl – creates configuration files for replication"
---

<p>storeBackupReplicationWizard.pl – creates configuration files for replication</p> <h2>SYNOPSIS</h2>
<pre><code>    storeBackupReplicationWizard.pl [-m masterBackupDir]
          [-c backupCopyDir] [-d deltaCacheDir] [-S series] [-T tmpdir]</code></pre><h2>DESCRIPTION</h2>
<p>If you do not specify one of the directories, they will be asked interactive. This &quot;wizard&quot; can be used for simple configurations only. It allows to create configuration files for *one* replication of multiple series to eg. *one* external disk.</p>
<p>If the directories specified do not exist, it will ask whether you want to create them</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--masterBackupDir</b>, <b>-m</b></dt> 
<dd> <pre>    top level directory of the master backup
    </pre> </dd> 
<dt><b>--backupCopyDir</b>, <b>-c</b></dt> 
<dd> <pre>    top level directory of the backup copy (eg. external disk)
    </pre> </dd> 
<dt><b>--deltaCacheDir</b>, <b>-d</b></dt> 
<dd> <pre>    top level directory of the delta cache
    </pre> </dd> 
<dt><b>--series</b>, <b>-S</b></dt> 
<dd> <pre>    series to be replicated
    use this parameter multiple times for multiple series
    </pre> </dd> 
<dt><b>--tmpdir</b>, <b>-T</b></dt> 
<dd> <pre>    directory for temporary files, default is &lt;/tmp&gt;
    </pre> </dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2012-2022 by Heinz-Josef Claes (see README). Published under the GNU General Public License v3 or any later version</p>
