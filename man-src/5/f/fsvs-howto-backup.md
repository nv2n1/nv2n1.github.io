---
title: "fsvs-howto-backup(5)"
name: "fsvs-howto-backup"
section: "5"
letter: "f"
url: "/docs/linux/man/5-fsvs-howto-backup/"
description: "HOWTO: Backup –"
---

<p>HOWTO: Backup –</p>
<p>This document is a step-by-step explanation how to do backups using FSVS. This document is a step-by-step explanation how to do backups using FSVS.</p>
 <h2>Preparation</h2>
<p>If you're going to back up your system, you have to decide what you want to have stored in your backup, and what should be left out.</p>
<p>Depending on your system usage and environment you first have to decide:</p>

<dl> 
<dt>•</dt> 
<dd>Do you only want to backup your data in /home?  </dd>
</dl>
<dl> 
<dt> •</dt> 
<dd>Less storage requirements</dd> 
<dt> •</dt> 
<dd>In case of hardware crash the OS must be set up again</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>Do you want to keep track of your configuration in /etc?  </dd>
</dl>
<dl> 
<dt> •</dt> 
<dd>Very small storage overhead</dd> 
<dt> •</dt> 
<dd>Not much use for backup/restore, but shows what has been changed</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>Or do you want to backup your whole installation, from / on?  </dd>
</dl>
<dl> 
<dt> •</dt> 
<dd>Whole system versioned, restore is only a few commands</dd> 
<dt> •</dt> 
<dd>Much more storage space needed - typically you'd need at least a few GB free space.</dd>
</dl>
<p>The next few moments should be spent thinking about the storage space for the repository - will it be on the system harddisk, a secondary or an external harddisk, or even off-site?</p>
<p><b>Note:</b></p>
<p>If you just created a fresh repository, you probably should create the 'default' directory structure for subversion - trunk<b>, branches</b>, tags<b>; this layout might be useful for your backups.</b>
<br/>
<b> The URL you'd use in fsvs would go to trunk</b>.</p>
<p>Possibly you'll have to take the available bandwidth into your considerations; a single home directory may be backed up on a 56k modem, but a complete system installation would likely need at least some kind of DSL or LAN.</p>
<p><b>Note:</b></p>
<p>If this is a production box with sparse, small changes, you could take the initial backup on a local harddisk, transfer the directory with some media to the target machine, and switch the URLs.</p>
<p>A fair bit of time should go to a small investigation which file patterns and paths you <b>not</b> want to back-up.</p>

<ul> <li>Backup files like *<b>.bak, *~</b>, *<b>.tmp, and similar</b></li> <li>History files: .sh-history<b> and similar in the home-directories</b></li> <li>Cache directories: your favourite browser might store many MB of cached data in you home-directories</li> <li>Virtual system directories, like /proc<b> and /sys</b>, /dev/shmfs<b>.</b></li>
</ul> <h2>Telling FSVS what to do</h2>
<p>Given $WC<b> as the </b><i>working directory</i><b> - the base of the data you'd like backed up (/</b><i>, /home</i><b>), and $URL</b><i> as a valid subversion URL to your (already created) repository path.</i></p>
<p>Independent of all these details the first steps look like these:</p>

<pre>         cd $WC
         fsvs urls $URL
</pre>
<p> <br/> Now you have to say what should be ignored - that'll differ depending on your needs/wishes.</p>

<pre>         fsvs ignore './**~' './**.tmp' './**.bak'
         fsvs ignore ./proc/ ./sys/ ./tmp/
         fsvs ignore ./var/tmp/ ./var/spool/lpd/
         fsvs ignore './var/log/*.gz'
         fsvs ignore ./var/run/ /dev/pts/
         fsvs ignore './etc/*.dpkg-dist' './etc/*.dpkg-new'
         fsvs ignore './etc/*.dpkg-old' './etc/*.dpkg-bak'
</pre>
<p><b>Note:</b></p>
<p>/var/run<b> is for transient files; I've heard reports that </b><b>reverting</b><b> files there can cause problems with running programs.</b>
<br/>
<b> Similar for /dev/pts</b><b> - if that's a devpts</b><b> filesystem, you'll run into problems on </b><b>update</b><b> or </b><b>revert</b><b> - as FSVS won't be allowed to create entries in this directory.</b></p>
<p>Now you may find that you'd like to have some files encrypted in your backup - like /etc/shadow<b>, or your </b>.ssh/id_* files. So you tell fsvs to en/decrypt these files:</p>

<pre>         fsvs propset fsvs:commit-pipe 'gpg -er {your backup key}' /etc/shadow /etc/gshadow
         fsvs propset fsvs:update-pipe 'gpg -d' /etc/shadow /etc/gshadow
</pre>
<p><b>Note:</b></p>
<p>This are just examples. You'll probably have to exclude some other paths and patterns from your backup, and mark some others as to-be-filtered.</p> <h2>The first backup</h2>
<pre>        fsvs commit -m 'First commit.'</pre>
<p> <br/> That's all there is to it!</p> <h2>Further use and maintenance</h2>
<p>The further usage is more or less the commit<b> command from the last section.</b> <br/> <b> When do you have to do some manual work?</b></p>

<dl> 
<dt>•</dt> 
<dd>When ignore patterns change.  </dd>
</dl>
<dl> 
<dt> •</dt> 
<dd>New filesystems that should be ignored, or would be ignored but shouldn't</dd> 
<dt> •</dt> 
<dd>You find that your favorite word-processor leaves many *.segv files behind, and similar things</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>If you get an error message from fsvs, check the arguments and retry. In desperate cases (or just because it's quicker than debugging yourself) ask on dev [at] fsvs.tigris.org<b>.</b></dd>
</dl> <h2>Restoration in a working system</h2>
<p>Depending on the circumstances you can take different ways to restore data from your repository.</p>

<ul> <li> 'fsvs export'<b> allows you to just dump some repository data into your filesystem - eg. into a temporary directory to sort things out.</b></li> <li>Using 'fsvs revert'<b> you can get older revisions of a given file, directory or directory tree inplace.</b>  </li> <li>Or you can do a fresh checkout - set an URL in an (empty) directory, and update to the needed revision.</li> <li>If everything else fails (no backup media with fsvs on it), you can use subversion commands (eg. export<b>) to restore needed parts, and update the rest with fsvs.</b></li>
</ul> <h2>Recovery for a non-booting system</h2>
<p>In case of a real emergency, when your harddisks crashed or your filesystem was eaten and you have to re-partition or re-format, you should get your system working again by</p>

<ul> <li>booting from a knoppix or some other Live-CD (with FSVS on it),</li> <li>partition/format as needed,</li> <li>mount your harddisk partitions below eg. /mnt<b>,</b></li> <li>and then recovering by</li>
</ul>

<pre>      $ cd /mnt
        $ export FSVS_CONF=/etc/fsvs                    # if non-standard
        $ export FSVS_WAA=/var/spool/fsvs           # if non-standard
        $ fsvs checkout -o softroot=/mnt</pre>
<p>If somebody asks really nice I'd possibly even create a recovery<b> command that deduces the softroot</b> parameter from the current working directory.</p>
<p>For more information please take a look at <b>Using an alternate root directory</b>.</p> <h2>Feedback</h2>
<p>If you've got any questions, ideas, wishes or other feedback, please tell us in the mailing list users [at] fsvs.tigris.org<b>.</b></p>
<p>Thank you!</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for fsvs from the source code.</p>
