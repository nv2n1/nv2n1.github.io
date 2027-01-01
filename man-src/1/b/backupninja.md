---

title: "backupninja(1)"
name: "backupninja"
section: "1"
letter: "b"
url: "/docs/linux/man/1-backupninja/"
description: "BACKUPNINJA – A lightweight, extensible meta-backup system \"a silent flower blossom death strike to lost data.\""
---

<p>BACKUPNINJA – A lightweight, extensible meta-backup system <br/> <i>&quot;a silent flower blossom death strike to lost data.&quot;</i></p> <h2>SYNOPSIS</h2>
<pre><code>backupninja [ -h ] [ -v ] [ -d ] [ -n ] [ -t ] [ -f filename ] [ --run filename ]</code></pre><h2>DESCRIPTION</h2>
<p><b>Backupninja</b> allows you to coordinate system backups by dropping a few simple configuration files into /etc/backup.d/. Most programs you might use for making backups don't have their own configuration file format. Backupninja provides a centralized way to configure and coordinate many different backup utilities.</p> <h2>FEATURES</h2>
<dl> 
<dt>-</dt> 
<dd>easy to read ini style configuration files.</dd> 
<dt>-</dt> 
<dd>you can drop in scripts to handle new types of backups.</dd> 
<dt>-</dt> 
<dd>backup actions can be scheduled.</dd> 
<dt>-</dt> 
<dd>you can choose when status report emails are mailed to you (always, on warning, on error, never).</dd> 
<dt>-</dt> 
<dd>console-based wizard (ninjahelper) makes it easy to create backup action configuration files.</dd> 
<dt>-</dt> 
<dd>passwords are never sent via the command line to helper programs.</dd> 
<dt>-</dt> 
<dd>in order to backup a db or sql database, you cannot simply copy database files. backupninja helps you safely export the data to a format which you can backup. <p><b>Backup types include:</b></p> </dd> 
<dt>-</dt> 
<dd>secure, remote, incremental filesystem backup (via rdiff-backup). incremental data is compressed. permissions are retained even with an unpriviledged backup user.</dd> 
<dt>-</dt> 
<dd>basic system and hardware information.</dd> 
<dt>-</dt> 
<dd>encrypted remote backups (via duplicity).</dd> 
<dt>-</dt> 
<dd>safe backup of MySQL, PostgreSQL, OpenLDAP, and subversion databases.</dd> 
<dt>-</dt> 
<dd>burn CD/DVDs or create ISOs.   </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show summary of options</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Show backupninja version number</dd> 
<dt><b>-d, --debug</b></dt> 
<dd>Run in debug mode, where all log messages are output to the current shell.</dd> 
<dt><b>-f, --conffile CONF_FILE</b></dt> 
<dd>Use CONF_FILE for the main configuration instead of /etc/backupninja.conf</dd> 
<dt><b>-t, --test</b></dt> 
<dd>Run in test mode, no actions are actually taken.</dd> 
<dt><b>-n, --now</b></dt> 
<dd>Perform actions now, instead of when they might be scheduled.</dd> 
<dt><b>--run ACTION_FILE</b></dt> 
<dd>Runs the action configuration ACTION_FILE and exits.  </dd>
</dl> <h2>CONFIGURATION</h2>
<p>General settings are configured in /etc/backupninja.conf. In this file you can set the log level and change the default directory locations. See <b><a href="/docs/linux/man/5-backupninja-conf/">backupninja.conf</a>(5)</b>.</p>
<p>To preform the actual backup actions, backupninja processes each action configuration file in /etc/backup.d according to the file's suffix. See <b><a href="/docs/linux/man/5-backup-d/">backup.d</a>(5)</b>.</p>
 <h2>EXAMPLE USAGE</h2>
<dl> 
<dt>Backupninja can be used to implement whatever backup strategy you choose. It is intended, however, to be used like so:</dt> 
 
<dt>First, databases are safely copied or exported to /var/backups. Often, you cannot make a file backup of a database while it is in use, hence the need to use special tools to make a safe copy or export into /var/backups.</dt> 
 
<dt>Then, vital parts of the file system, including /var/backups, are nightly pushed to a remote, off-site, hard disk (using rdiff-backup). The local user is root, but the remote user is not privileged. Hopefully, the remote filesystem is encrypted.</dt> 
 
<dt>In order for this to work (ie for diff-backup to run unattended), you must create ssh keys on the source server and copy the public key to the remote user's authorized keys file. For example:</dt> 
<dd>root@srchost# ssh-keygen -t rsa -b 4096 <br/> root@srchost# ssh-copy-id -i /root/.ssh/id_dsa.pub backup@desthost</dd> 
<dt>Now, you should be able to ssh from user 'root' on srchost to user 'backup' on desthost without specifying a password. When prompted for a password by ssh-keygen, just leave it blank by hitting return. The &quot;wizard&quot; <b><a href="/docs/linux/man/1-ninjahelper/">ninjahelper</a>(1)</b> will walk you through these steps.</dt> 

</dl> <h2>EXIT VALUES</h2>
<p><b>0</b> success <br/> <b>1</b> errors or warnings emitted during backup <br/> <b>2</b> one or more backup actions failed <br/> <b>3</b> syntax or usage error</p>
 <h2>FILES</h2>
<p><b>/usr/sbin/backupninja</b> main script <br/> <b>/etc/backupninja.conf</b> main configuration file; general options <br/> <b>/etc/cron.d/backupninja</b> runs main script hourly <br/> <b>/etc/logrotate.d/backupninja</b> rotates backupninja.log <br/> <b>/etc/backup.d</b> directory for configuration files <br/> <b>/usr/share/backupninja</b> directory for handler scripts <br/> <b>/usr/share/doc/backupninja/examples</b> example action configuration files.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ninjahelper/">ninjahelper</a></b>(1), <b><a href="/docs/linux/man/5-backupninja-conf/">backupninja.conf</a></b>(5), <b><a href="/docs/linux/man/5-backup-d/">backup.d</a></b>(5),</p> <h2>AUTHOR</h2>
<p>BACKUPNINJA was written by the riseup.net collective.</p>
