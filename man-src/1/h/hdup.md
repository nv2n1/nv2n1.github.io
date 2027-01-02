---
title: "hdup(1)"
name: "hdup"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hdup/"
description: "hdup – harddisk duplicator/harddisk backupper - backup to harddisk"
---

<p>hdup – harddisk duplicator/harddisk backupper - backup to harddisk</p> <h2>SYNOPSIS</h2>
<pre><code>hdup [ OPTION ] SCHEME HOST [ @USER@REMOTEHOST ] (1st format)
hdup [ OPTION ] restore HOST DATE DIRECTORY [ @USER@REMOTEHOST ] (2nd format)</code></pre><h2>DESCRIPTION</h2>
<p><b>Hdup</b> is used to backup a filesystem. Features include:</p>
<dl> 
<dt><b>o</b></dt> 
<dd>incremental backups: monthly, weekly and daily dumps,</dd> 
<dt><b>o</b></dt> 
<dd>encryption of the archive (via <b>mcrypt</b> or <b>GPG</b>),</dd> 
<dt><b>o</b></dt> 
<dd>compression of the archive (bzip/gzip/lzop/none),</dd> 
<dt><b>o</b></dt> 
<dd>possibility to transfer the archive to a remote host,</dd> 
<dt><b>o</b></dt> 
<dd>possibility to restore the archive from a remote host,</dd> 
<dt><b>o</b></dt> 
<dd>ability to split up archives,</dd> 
<dt><b>o</b></dt> 
<dd>no obscure archive format (it is a normal compressed tar file), and</dd> 
<dt><b>o</b></dt> 
<dd>simple to use.</dd>
</dl>
<p>The behaviour of <b>hdup</b> is controlled by its configuration file (see <b>hdup.conf(5)</b>). Internally <b>hdup</b> uses <b>GNU tar</b> to actually create the backups.</p>
 <h3>First format</h3>
<p>When using the 1st format <b>hdup</b> performs a backup. Remember: <b>hdup</b> pushes a backup <i>from</i> the localhost <i>to</i> the remote host.</p>
<p>The sort of backup is specified by <i>SCHEME</i>:</p>
<dl> 
<dt><b>monthly</b></dt> 
<dd>Make a full (null) dump of the filesystem.</dd> 
<dt><b>weekly</b></dt> 
<dd>Make an incremental dump of the filesystem relative to the latest monthly dump. If <b>hdup</b> cannot find a monthly dump it will complain, unless <i>always backup</i> is on. Then a monthly dump will be performed.</dd> 
<dt><b>daily</b></dt> 
<dd>Make an incremental dump of the filesystem relative to the latest weekly dump. If <b>hdup</b> cannot find a weekly dump it will complain, unless <i>always backup</i> is on. Then a weekly dump will be performed.  </dd>
</dl>
<p><i>HOST</i> is the host of which <b>hdup</b> should perform the backup. This should match a '[HOST]' statement in the configuration file. The directories of that host (specified with 'dir = <i>dir1</i>, <i>dir2</i>', ...) will be backed up to the directory specified with 'archive dir = <i>dir</i>'. If <i>HOST</i> is not found no backup will be made.</p>

<p><i>@USER@REMOTEHOST</i> is the host to which the archive should be transfered. This must include the user name. E.g <i>@miekg@elektron.atoom.net.</i> <i>It is illegal to specify the colon ':'. </i><b>hdup</b> must be present on the remote host. The location of this remote <b>hdup</b> is specified using <i>remote hdup</i>.</p>
<p>Any program capable of transferring files can used for this purpose. Currently tested is <b>ssh</b>. Other programs like <b>rsync</b> (not tested) may also work. Any program with the following characteristics will do:</p>
<dl> 
<dt><b>o</b></dt> 
<dd>must be usable as a filter (read from stdin, write to stdout),</dd> 
<dt><b>o</b></dt> 
<dd>must support <i>user@remotehost</i> syntax.  </dd>
</dl> <h3>Second format</h3>
<p>When using the 2nd format a previous backed up filesystem is restored. Remember: <b>hdup</b> pushes a restore <i>from</i> the remote <i>to</i> the local host. This is opposite from the backup operation!</p>

<p><i>HOST</i> is the host who's archives should be restored.</p>

<p><i>DATE</i> everything up to this date will be restored. <b>hdup</b> will look for the most recent monthly archive, then the most recent weekly and finally for the daily to pad up to date given. The <i>DATE</i> can either be specified as DD-MM-YYYY (date spec = default), as YYYY-MM-DD (date spec = iso) or as MM-DD-YYYY (date spec = american). This is controlled from the configuration file.</p>
<p>A special date is 'static' which instructs <b>hdup</b> to look in the 'static' directory. This is used when 'no history = yes'. This is dangerous to use because <b>hdup</b> will overwrite the old backup file with the new one. When your system crashes during the overwrite you have no backup at all! Only use this when you <i>really</i> don't have room for two monthly backups.</p>
<p>Another special date is 'today' which instructs <b>hdup</b> to use the current date.</p>

<p><i>DIRECTORY</i> tells <b>hdup</b> to which directory the archive should be untarred to. Be very careful when running <b>hdup</b> as root and specifying '/' as the directory. Version 1.4 and above refuses to restore to '/'. This can be overridden by specifying 'force = on/yes' in the configuration.</p>

<p><i>@USER@REMOTEHOST</i> is the host to which the archive should be restored. This must include the user name. E.g <i>@miekg@elektron.atoom.net.</i> <i>As as version 1.6.6 it is illegal to specify the colon ':'. On the remosthost</i> <i>and in </i><i>DIRECTORY</i> the archive is restored. <b>hdup</b> must be present on the remote host.</p>
 <h3>Status message</h3>
<p>When <b>hdup</b> is finished with its current operation it will print an overview message:</p>

<table> <tr> <td>Hdup version.: 1.6.6</td> </tr> <tr> </tr> <tr> <td>Host.........: elektron</td> </tr> <tr> <td>Date.........: 2003-02-02</td> </tr> <tr> <td>Scheme.......: monthly</td> </tr> <tr> <td>Archive......: elektron.2003-02-02.monthly.tar.gz</td> </tr> <tr> <td>Encryption...: no</td> </tr> <tr> <td>Archive size.: 257k</td> </tr> <tr> <td>Elapsed......: 0:01:27</td> </tr> <tr> <td>Status.......: successfully performed backup</td> </tr>
</table>
<p>Which can be mailed to you via cron.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-c, --config=</b><i>config</i></dt> 
<dd>Location of the configuration file. The default location of <b>hdup</b>'s configuration file is <i>/etc/hdup/hdup.conf</i>.</dd> 
<dt><b>-s, --specific=</b><i>file</i></dt> 
<dd>Restore a specific file from an archive. <i>file</i> must be the <b>full</b><i> path</i> <i>to the file, relative paths will not work.</i></dd> 
<dt><b>-i, --ignore-tar</b></dt> 
<dd>Ignore tar errors when restoring.</dd> 
<dt><b>-I, --ignore-conf</b></dt> 
<dd>Ignore errors in the configuration file.</dd> 
<dt><b>-P, --patched_tar</b></dt> 
<dd>Tar is patched so that it can handle <i>--no-recursion</i>, <i>--listed-incremental</i> and <i>--files-from</i> together. This options enables two things in hdup; 1) directory info is written to 'filelist' and 2) <i>--no-recursion</i> is given to <b>tar</b>. <p>This solves the bug whereby <b>hdup</b> wouldn't include directory information in the archives.</p> </dd> 
<dt><b>-d, --dryrun</b></dt> 
<dd>Do a dryrun - don't do anything with the filesystem</dd> 
<dt><b>-q, --quiet</b></dt> 
<dd>Suppress the output of the subprocesses (like 'tar' and 'ssh').</dd> 
<dt><b>-q -q, --quiet --quiet</b></dt> 
<dd>Suppress the logging output from <b>hdup</b>.</dd> 
<dt><b>-q -q -q, --quiet --quiet --quiet</b></dt> 
<dd>No logging at all. Even no overview message.</dd> 
<dt><b>-V</b></dt> 
<dd>Be more verbose.</dd> 
<dt><b>-V -V</b></dt> 
<dd>Be even more verbose. This will show which files are backed up by <b>hdup</b> IF you also supply the -D option.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>A help message.</dd> 
<dt><b>-v, --version</b></dt> 
<dd>Show the version of hdup.</dd> 
<dt><b>-D, --debug</b></dt> 
<dd>Show a lot of information which can aid debugging.  </dd>
</dl>
<p>The -V and -q options do <i>not</i> effect each other. A '-qqq -VV' option list will mean that <b>hdup</b> will show what is run, but nothing else (no overview message and no warning nor errors).</p>
 <h2>ENCRYPTION</h2>
<p><b>hdup</b> can encrypt the archives, <b>mcrypt</b> is used for the actual encryption. As of version 1.6.25 <b>GPG</b> can also be used to encrypt the archive. Note that currently remotely restoring a GPG encrypted archives is not working.</p>
 <h3>mcrypt</h3>
<p>With <b>mcrypt --list</b> you get a list of the algorithms mcrypt supports:</p>

<table> <tr> </tr> <tr> <td><i>serpent</i> (32): cbc cfb ctr ecb ncfb ofb nofb </td> </tr> <tr> <td><i>wake</i> (32): stream </td> </tr> <tr> <td><i>loki97</i> (32): cbc cfb ctr ecb ncfb ofb nofb </td> </tr> <tr> <td><i>rijndael-128</i> (32): cbc cfb ctr ecb ncfb ofb nofb </td> </tr> <tr> <td><i>rijndael-192</i> (32): cbc cfb ctr ecb ncfb ofb nofb </td> </tr>
</table>
<p>If you want to use <i>loki97</i> you specify <b>algorithm = loki97</b> in hdup.conf. The same goes for all the other algorithms.</p>
 <h3>GPG</h3>
<p>To use <b>GPG</b> the following is needed. Set <b>algorithm = gpg</b> and <b>key = user ID of key</b>. In my case I've created a GPG key with user ID of 'miekg' so I use: <br/> <b>algorithm = gpg</b> <br/> <b>key = miekg</b> <br/> The <b>key</b> is supplied to <b>gpg</b> with the <i>-r</i> argument. See the manpage of <b>gpg</b> for more details.</p>
<p>When restoring a GPG encrypted archive you will be prompted to unlock your private key.</p>
 <h2>AUTHOR</h2>
<p>Written by Miek Gieben. Wouter van Gils helped a lot with testing pre-release versions. User feedback is appreciated.</p>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;hdup-user@miek.nl&gt;.</p>
 <h2>BUGS</h2>
<p>The %a expansion is not always the same in the prerun and postrun scripts (when using encryption).</p>
 <h2>LIMITATIONS</h2>
<p>Under Linux kernel version 2.2 the archive size cannot exceed two (2) Gigabyte. If you need larger archives sizes you should upgrade your kernel. You can however solve this by using <i>chunk size</i>. Just define your maximum allowed size, something like <i>chunk size = 1800M</i> and you're set.</p>
<p>If you encrypt archives and want to restore them, you are forced to use one encryption scheme for all the backups. <b>hdup</b> does not store the key and algorithm with the archive, thus it is impossible to restore archives that use different keys and algorithms.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001-2005 Miek Gieben. This is free software. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
 <h2>SEE ALSO</h2>
<p><b>hdup.conf(5)</b> for information about <b>hdup</b>'s configuration file.</p>
