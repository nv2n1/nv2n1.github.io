---
title: "storeBackupSetupIsolatedMode(1)"
name: "storebackupsetupisolatedmode"
section: "1"
letter: "s"
url: "/docs/linux/man/1-storebackupsetupisolatedmode/"
description: "storeBackupSetupIsolatedMode.pl – copy last storeBackup meta data of a series to eg. a stick"
---

<p>storeBackupSetupIsolatedMode.pl – copy last storeBackup meta data of a series to eg. a stick</p> <h2>DESCRIPTION</h2>
<p>copies the meta data of a backup to another filesystem (eg. a memory stick); optinoally generates a customised version of the storeBackup configuration file This can be used to generate incremental backup eg. during travel. These can be integrated into the full backup via storeBackupMergeIsolatedBackup.pl and storeBackupUpdateBackup.pl</p> <h2>SYNOPSIS</h2>
<p>based on configuration file:</p><pre><code>    storeBackupSetupIsolatedMode.pl -f configFile -t targetDir
                                [-S series] [-g newConfigFile]
                                [-e explicitBackup] [-v] [-F]</code></pre><p>no configuration file:</p><pre><code>    storeBackupSetupIsolatedMode.pl -b backupDir -t targetDir
                                [-S series] [-e explicitBackup] [-v] [-F]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>--configFile</b>, <b>-f</b></dt> 
<dd> <pre>    (original, non-isolated mode) configuration file to copy for
    isolated mode also used to get value for backupDir and series.
    You can also use an already generated configuration file to
    repeat the set up with the same configuration as in the past.
    </pre> </dd> 
<dt><b>--targetDir</b>, <b>-t</b></dt> 
<dd> <pre>    directory where to write the new configuration file for
    isolated mode. Also, the series directory is created in
    targetDir and the meta data from the last backup in
    backupDir is copied to targetDir/series
    </pre> </dd> 
<dt><b>--generate</b>, <b>-g</b></dt> 
<dd> <pre>    (path and) file name of the configuration file to generate.
    Default is isolate-&lt;name specified at --configFile&gt; in
    the same directory as configFile
    </pre> </dd> 
<dt><b>--backupDir</b>, <b>-b</b></dt> 
<dd> <pre>    backup directory from which meta data have to be
    copied eg. on an usb stick.
    If more than one series exists in this backup,
    you have to specify option series also
    </pre> </dd> 
<dt><b>--series</b>, <b>-S</b></dt> 
<dd> <pre>    series of which meta data have to be copied to targetDir.
    Has to be specified if more than one series exist
    in backupDir
    </pre> </dd> 
<dt><b>--explicitBackup</b>, <b>-e</b></dt> 
<dd> <pre>    explicit Backup which has to be copied
    default is the last backup of the specified series
    </pre> </dd> 
<dt><b>--verbose</b>, <b>-v</b></dt> 
<dd> <pre>    generate verbose messages
    </pre> </dd> 
<dt><b>--force</b>, <b>-F</b></dt> 
<dd> <pre>    force usage of last backup (with lateLinks), even it if has
    not been completed with storeBackupUpdateBackup.pl
    </pre> </dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2012-2022 by Heinz-Josef Claes (see README). Published under the GNU General Public License v3 or any later version</p>
