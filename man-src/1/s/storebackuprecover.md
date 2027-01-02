---
title: "storeBackupRecover(1)"
name: "storebackuprecover"
section: "1"
letter: "s"
url: "/docs/linux/man/1-storebackuprecover/"
description: "storeBackupRecover.pl – recovers files saved with storeBackup.pl."
---

<p>storeBackupRecover.pl – recovers files saved with storeBackup.pl.</p> <h2>SYNOPSIS</h2>
<pre><code>        storeBackupRecover.pl -r restore [-b root] -t targetDir [--flat]
                [-o] [--tmpdir] [--noHardLinks] [-p number] [-v] [-n]
                [--cpIsGnu] [--noGnuCp] [-s]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>--restoreTree</b>, <b>-r</b></dt> 
<dd> <pre>    file or (part of) the tree to restore
    when restoring a file, the file name in the backup has
    to be used (eg. with compression suffix)
    </pre> </dd> 
<dt><b>--backupRoot</b>, <b>-b</b></dt> 
<dd> <pre>    root of storeBackup tree, normally not needed
    </pre> </dd> 
<dt><b>--targetDir</b>, <b>-t</b></dt> 
<dd> <pre>    directory for unpacking
    </pre> </dd> 
<dt><b>--flat</b></dt> 
<dd> <pre>    do not create subdirectories
    </pre> </dd> 
<dt><b>--overwrite</b>, <b>-o</b></dt> 
<dd> <pre>    overwrite existing files
    </pre> </dd> 
<dt><b>--tmpdir</b>, <b>-T</b></dt> 
<dd> <pre>    directory for temporary file, default is &lt;$tmpdir&gt;
    </pre> </dd> 
<dt><b>--noHardLinks</b></dt> 
<dd> <pre>    do not reconstruct hard links in restore tree
    </pre> </dd> 
<dt><b>--noRestoreParallel</b>, <b>-p</b></dt> 
<dd> <pre>    max no of paralell programs to unpack, default is 12
    reduce this number if you are restoring blocked files
    and the system has insufficient RAM
    </pre> </dd> 
<dt><b>--verbose</b>, <b>-v</b></dt> 
<dd> <pre>    print verbose messages
    </pre> </dd> 
<dt><b>--noRestored</b>, <b>-n</b></dt> 
<dd> <pre>    print number of restored dirs, hardlinks, symlinks, files, ...
    </pre> </dd> 
<dt><b>--noGnuCp</b></dt> 
<dd> <pre>    overwrite information in backup: you do not have gnucp
    installed
    (only relevant for sockets, block and character devices)
    </pre> </dd> 
<dt><b>--createSparseFiles</b>, <b>-s</b></dt> 
<dd> <pre>    creates sparse file from blocked files if full blockes
    are filled with zeros
    </pre> </dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2002-2022 by Heinz-Josef Claes (see README). Published under the GNU General Public License v3 or any later version</p>
