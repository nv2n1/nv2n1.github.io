---
title: "storeBackupSearch(1)"
name: "storebackupsearch"
section: "1"
letter: "s"
url: "/docs/linux/man/1-storebackupsearch/"
description: "storeBackupSearch.pl – locates different versions of a file saved with storeBackup.pl."
---

<p>storeBackupSearch.pl – locates different versions of a file saved with storeBackup.pl.</p> <h2>SYNOPSIS</h2>
<pre><code>        storeBackupSearch.pl -g configFile
        storeBackupSearch.pl -b backupDirDir [-f configFile]
              [-s rule]  [--absPath] [-w file] [--parJobs number]
              [-d level] [--once] [--print] [-T tmpdir] [backupRoot . . .]</code></pre><h2>DESCRIPTION</h2>
<p>You need some basic understanding of linux and perl to use it.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--generate</b>, <b>-g</b></dt> 
<dd> <pre>    generate a config file
    </pre> </dd> 
<dt><b>--print</b></dt> 
<dd> <pre>    print configuration read from configuration file and stop
    </pre> </dd> 
<dt><b>--configFile</b>, <b>-f</b></dt> 
<dd> <pre>    configuration file (instead of or
    additionally to parameters)
    </pre> </dd> 
<dt><b>--backupDir</b> <b>-b</b></dt> 
<dd> <pre>                    top level directory of all backups
    </pre> </dd> 
<dt><b>--searchRule</b>, <b>-s</b></dt> 
<dd> <pre>                    rule for searching
                    see README: 'including / excluding files and directories'
    </pre> </dd> 
<dt><b>--absPath</b>, <b>-a</b></dt> 
<dd> <pre>    write result with absolute path names
    </pre> </dd> 
<dt><b>--writeToFile</b>, <b>-w</b></dt> 
<dd> <pre>    write search result also to file
    </pre> </dd> 
<dt><b>--parJobs</b>, <b>-p</b></dt> 
<dd> <pre>    number of parallel jobs, default = chosen automatically
    </pre> </dd> 
<dt><b>--debug</b>, <b>-d</b></dt> 
<dd> <pre>    debug level, possible values are 0, 1, 2, default = 0
    </pre> </dd> 
<dt><b>--once</b>, <b>-o</b></dt> 
<dd> <pre>    show every file found only once (depending on md5 sum)
    </pre> </dd> 
<dt><b>--tmpdir</b>, <b>-T</b></dt> 
<dd> <pre>    directory for temporary files, default is &lt;/tmp&gt;
    </pre> </dd> 
<dt>backupRoot</dt> 
<dd> <pre>    Root directories of backups where to search relative
    to backupDir. If no directories are specified, all
    backups below backupDir are chosen.
    </pre> </dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2008-2022 by Heinz-Josef Claes (see README). Published under the GNU General Public License v3 or any later version</p>
