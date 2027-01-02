---
title: "raidfile-config(8)"
name: "raidfile-config"
section: "8"
letter: "r"
url: "/docs/linux/man/8-raidfile-config/"
description: "raidfile-config – Configure Box Backup's RAID files"
---

<p>raidfile-config – Configure Box Backup's RAID files</p> <h2>SYNOPSIS</h2>
<pre><code>raidfile-config config-dir blocksize dir1 [dir2 [dir3]]</code></pre><h2>DESCRIPTION</h2>
<p>raidfile-config creates a raidfile.conf file for Box Backup. This file holds information about the directories used to store backups in. Box Backup supports userland RAID, in a restricted RAID5 configuration, where 3 and only 3 'drives' are supported. You can read more about RAID5 (and other RAID-levels) <i>here</i>[1].</p> <h3>Parameters</h3>
<p>The parameters are as follows:</p>
<p><i>config-dir</i></p>
<p>The directory path where configuration files are located. Usually this is <i>/etc/box</i>. <i>raidfile.conf</i> will be written in this directory.</p>
<p><i>blocksize</i></p>
<p>The block size used for file storage in the system, in bytes. Using a multiple of the file system block size is a good strategy. Depending on the size of the files you will be backing up, this multiple varies. Of course it also depends on the native block size of your file system.</p>
<p><i>dir1</i></p>
<p>The first directory in the built-in RAID array.</p>
<p><i>dir2</i></p>
<p>The second directory in the built-in RAID array. If you are not using the built-in RAID functionality, this field should be ignored. You should not use the built-in RAID if you have a hardware RAID solution or if you're using another type of software RAID (like md on Linux).</p>
<p><i>dir3</i></p>
<p>The third directory in the built-in RAID array. The same notes that apply to <i>dir2</i> also apply to <i>dir3</i>.</p>
<p>Note that there are currently no way to add multiple disk sets to the raidfile.conf file using command line tools, etc. See <b>raidfile.conf</b>(5) for details on adding more disks.</p> <h2>BUGS</h2>
<p>If you find a bug in Box Backup, and you want to let us know about it, join the <i>mailing list</i>[2], and send a description of the problem there.</p>
<p>To report a bug, give us at least the following information:</p>

<p>•The version of Box Backup you are running</p>

<p>•The platform you are running on (hardware and OS), for both client and server.</p>

<p>•If possible attach your config files (bbstored.conf, bbackupd.conf) to the bug report.</p>

<p>•Also attach any log file output that helps shed light on the problem you are seeing.</p>

<p>•And last but certainly not least, a description of what you are seeing, in as much detail as possible.</p> <h2>FILES</h2>
<p><b>raidfile-config</b> generates the <b>raidfile.conf</b>(5) file.</p> <h2>SEE ALSO</h2>
<p><b>bbstored-config</b>(8), <b>bbstored.conf</b>(5), <b>raidfile.conf</b>(5)</p> <h2>AUTHORS</h2>
<p>Ben Summers</p>
<p>Per Thomsen</p>
<p>James O'Gorman</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>here</dd>
</dl>
<p>http://en.wikipedia.org/wiki/Redundant_array_of_independent_disks#RAID_5</p>
<dl> 
<dt> 2.</dt> 
<dd>mailing list</dd>
</dl>
<p>http://lists.warhead.org.uk/mailman/listinfo/boxbackup</p>
