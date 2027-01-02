---
title: "linkToDirs(1)"
name: "linktodirs"
section: "1"
letter: "l"
url: "/docs/linux/man/1-linktodirs/"
description: "linkToDirs.pl – hard links files in directories with others"
---

<p>linkToDirs.pl – hard links files in directories with others</p> <h2>SYNOPSIS</h2>
<pre><code>        linkToDirs.pl [--linkWith copyBackupDir] [--linkWith ...]
                      --targetDir targetForSourceDir
                      [--progressReport number[,timeframe]] 
                       [--printDepth] [--dontLinkSymlinks]
                      [--ignoreErrors] [--saveRAM] [-T tmpdir]
                      [--createSparseFiles [--blockSize]]
                      [--maxHardLinks]
                      sourceDir ...</code></pre><h2>DESCRIPTION</h2>
<p>Make a de-duplicated copy of files in one directory to another location. Utilizes hard links to the full extent possible to avoid wasting storage space.</p>
<p>Usage note: whereas many file copy utilities have just two primary parameters (the source and destination), linkToDirs.pl allows three primary parameters: <br/> * source (sourceDir) <br/> * destination (targetDir) <br/> * and a reference location (linkWith [optional]) The reference location is the place to look for existing content which can be hard linked to. Files with the same contents in sourceDir are hard linked always in targetDir.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--linkWith</b>, <b>-w</b></dt> 
<dd> <pre>    linkWith target; the backups where other backups have to be
    linked to use this parameter multiple times for multiple
    directories
    if you do not use this option, the program will just copy and
    link 'sourceDir'
    </pre> </dd> 
<dt><b>--targetDir</b>, <b>-t</b></dt> 
<dd> <pre>    path(s) to directory where backups specified by
    --sourceDir should be placed
    </pre> </dd> 
<dt><b>--progressReport</b>, <b>-P</b></dt> 
<dd> <pre>    print progress report after each 'number' files
    additional you may add a time frame after which a message is
    printed
    if you want to print a report each 1000 files and after
    one minute and 10 seconds, use: -P 1000,1m10s
    </pre> </dd> 
<dt><b>--printDepth</b>, <b>-D</b></dt> 
<dd> <pre>    print depth of actual read directory during backup
    </pre> </dd> 
<dt><b>--dontLinkSymlinks</b></dt> 
<dd> <pre>    do not hard link identical symbolic links
    </pre> </dd> 
<dt><b>--ignoreErrors</b>, <b>-i</b></dt> 
<dd> <pre>    if set, don't stop in case of errors when copying
    </pre> </dd> 
<dt><b>--saveRAM</b></dt> 
<dd> <pre>    write temporary dbm files in --tmpdir
    use this if you do not have enough RAM
    </pre> </dd> 
<dt><b>--tmpdir</b>, <b>-T</b></dt> 
<dd> <pre>    directory for temporary files, default is &lt;/tmp&gt;
    </pre> </dd> 
<dt><b>--createSparseFiles</b>, <b>-s</b></dt> 
<dd> <pre>    if a file is indicated as a sparse file and that file has to be
    copied, then external program 'cp' is called to copy that file
    (gnucp / linux does some inspection about sparse files, if your
    OS related version of cp does not support this functionality,
    then this option will not work for you)
    </pre> </dd> 
<dt><b>--blockSize</b></dt> 
<dd> <pre>    block size used to check if a file is / may be a sparse file
    default is 512 bytes (which should be fine for most file systems)
    </pre> </dd> 
<dt><b>sourceDir</b></dt> 
<dd> <pre>    path(s) to directories which have to be linked to other backups
    use this parameter multiple times for multiple directories
    </pre> </dd> 
<dt><b>--maxHardLinks</b></dt> 
<dd> <pre>    maximum number of hard links to use
    zero (default) means limit depends on file system used only
    </pre> </dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2012-2022 by Heinz-Josef Claes (see README). Published under the GNU General Public License v3 or any later version</p>
