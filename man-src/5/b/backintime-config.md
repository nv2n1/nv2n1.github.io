---
title: "backintime-config(5)"
name: "backintime-config"
section: "5"
letter: "b"
url: "/docs/linux/man/5-backintime-config/"
description: "config – BackInTime configuration files."
---

<p>config – BackInTime configuration files.</p> <h2>SYNOPSIS</h2>
<pre><code>~/.config/backintime/config
/etc/backintime/config</code></pre><h2>DESCRIPTION</h2>
<p>Back In Time was developed as pure GUI program and so most functions are only usable with backintime-qt. But it is possible to use Back In Time e.g. on a headless server. You have to create the configuration file (~/.config/backintime/config) manually. Look inside /usr/share/doc/backintime-common/examples/ for examples.</p>
<p>The configuration file has the following format: <br/> keyword=arguments</p>
<p>Arguments don't need to be quoted. All characters are allowed except '='.</p>
<p>Run 'backintime check-config' to verify the configfile, create the snapshot folder and crontab entries.</p> <h2>POSSIBLE KEYWORDS</h2>
<dl> 
<dt><i>global.hash_collision</i></dt> 

</dl>
<p>Type: int Allowed Values: 0-99999
<br/>
Internal value used to prevent hash collisions on mountpoints. Do not change this.</p><p>Default: 0</p> 
<dl> 
<dt><i>global.language</i></dt> 

</dl>
<p>Type: str Allowed Values: text
<br/>
Language code (ISO 639) used to translate the user interface. If empty the operating systems current local is used. If 'en' the translation is not active and the original English source strings are used. It is the same if the value is unknown.</p><p>Default: ''</p> 
<dl> 
<dt><i>global.use_flock</i></dt> 

</dl>
<p>Type: bool Allowed Values: true|false
<br/>
Prevent multiple snapshots (from different profiles or users) to be run at the same time</p><p>Default: false</p> 
<dl> 
<dt><i>profile&lt;N&gt;.name</i></dt> 

</dl>
<p>Type: str Allowed Values: text
<br/>
Name of this profile.</p><p>Default: Main profile</p> 
<dl> 
<dt><i>profile&lt;N&gt;.schedule.custom_time</i></dt> 

</dl>
<p>Type: str Allowed Values: comma separated int (8,12,18,23) or */3
<br/>
Custom hours for cronjob. Only valid for <i>profile&lt;N&gt;.schedule.mode</i> = 19</p><p>Default: 8,12,18,23</p> 
<dl> 
<dt><i>profile&lt;N&gt;.schedule.day</i></dt> 

</dl>
<p>Type: int Allowed Values: 1-28
<br/>
Which day of month the cronjob should run? Only valid for <i>profile&lt;N&gt;.schedule.mode</i> &gt;= 40</p><p>Default: 1</p> 
<dl> 
<dt><i>profile&lt;N&gt;.schedule.debug</i></dt> 

</dl>
<p>Type: bool Allowed Values: true|false
<br/>
Enable debug output to system log for schedule mode.</p><p>Default: false</p> 
<dl> 
<dt><i>profile&lt;N&gt;.schedule.mode</i></dt> 

</dl>
<p>Type: int Allowed Values: 0|1|2|4|7|10|12|14|16|18|19|20|25|27|30|40|80
<br/>
Which schedule used for crontab. The crontab entry will be generated with 'backintime check-config'.
<br/> 0 = Disabled
<br/> 1 = at every boot
<br/> 2 = every 5 minute
<br/> 4 = every 10 minute
<br/> 7 = every 30 minute
<br/>
10 = every hour
<br/>
12 = every 2 hours
<br/>
14 = every 4 hours
<br/>
16 = every 6 hours
<br/>
18 = every 12 hours
<br/>
19 = custom defined hours
<br/>
20 = every day
<br/>
25 = daily anacron
<br/>
27 = when drive get connected
<br/>
30 = every week
<br/>
40 = every month
<br/>
80 = every year</p><p>Default: 0</p> 
<dl> 
<dt><i>profile&lt;N&gt;.schedule.repeatedly.period</i></dt> 

</dl>
<p>Type: int Allowed Values: 0-99999
<br/>
How many units to wait between new snapshots with anacron? Only valid for <i>profile&lt;N&gt;.schedule.mode</i> = 25|27</p><p>Default: 1</p> 
<dl> 
<dt><i>profile&lt;N&gt;.schedule.repeatedly.unit</i></dt> 

</dl>
<p>Type: int Allowed Values: 10|20|30|40
<br/>
Units to wait between new snapshots with anacron.
<br/>
10 = hours
<br/>
20 = days
<br/>
30 = weeks
<br/>
40 = months
<br/>
Only valid for <i>profile&lt;N&gt;.schedule.mode</i> = 25|27</p><p>Default: 20</p> 
<dl> 
<dt><i>profile&lt;N&gt;.schedule.time</i></dt> 

</dl>
<p>Type: int Allowed Values: 0-2400
<br/>
Position-coded number with the format &quot;hhmm&quot; to specify the hour and minute the cronjob should start (eg. 2015 means a quarter past 8pm). Leading zeros can be omitted (eg. 30 = 0030). Only valid for <i>profile&lt;N&gt;.schedule.mode</i> = 20 (daily), 30 (weekly), 40 (monthly) and 80 (yearly)</p><p>Default: 0</p> 
<dl> 
<dt><i>profile&lt;N&gt;.schedule.weekday</i></dt> 

</dl>
<p>Type: int Allowed Values: 1 = monday - 7 = sunday
<br/>
Which day of week the cronjob should run? Only valid for <i>profile&lt;N&gt;.schedule.mode</i> = 30</p><p>Default: 7</p> 
<dl> 
<dt><i>profile&lt;N&gt;.snapshots.backup_on_restore.enabled</i></dt> 

</dl>
<p>Type: bool Allowed Values: true|false
<br/>
Rename existing files before restore into FILE.backup.YYYYMMDD</p><p>Default: true</p> 
<dl> 
<dt><i>profile&lt;N&gt;.snapshots.bwlimit.enabled</i></dt> 

</dl>
<p>Type: bool Allowed Values: true|false
<br/>
Limit rsync bandwidth usage over network. Use this with mode SSH. For mode Local you should rather use ionice.</p><p>Default: false</p> 
<dl> 
<dt><i>profile&lt;N&gt;.snapshots.bwlimit.value</i></dt> 

</dl>
<p>Type: int Allowed Values: 0-99999
<br/>
Bandwidth limit in KB/sec.</p><p>Default: 3000</p> 
<dl> 
<dt><i>profile&lt;N&gt;.snapshots.continue_on_errors</i></dt> 

</dl>
<p>Type: bool Allowed Values: true|false
<br/>
Continue on errors. This will keep incomplete snapshots rather than deleting and start over again.</p><p>Default: true</p> 
<dl> 
<dt><i>profile&lt;N&gt;.snapshots.copy_links</i></dt> 

</dl>
<p>Type: bool Allowed Values: true|false
<br/>
When symlinks are encountered, the item that they point to (the reference) is copied, rather than the symlink.</p><p>Default: false</p> 
<dl> 
<dt><i>profile&lt;N&gt;.snapshots.copy_unsafe_links</i></dt> 

</dl>
<p>Type: bool Allowed Values: true|false
<br/>
This tells rsync to copy the referent of symbolic links that point outside the copied tree. Absolute symlinks are also treated like ordinary files.</p><p>Default: false</p> 
<dl> 
<dt><i>profile&lt;N&gt;.snapshots.cron.ionice</i></dt> 

</dl>
<p>Type: bool Allowed Values: true|false
<br/>
Run cronjobs with 'ionice -c2 -n7'. This will give BackInTime the lowest IO bandwidth priority to not interrupt any other working process.</p><p>Default: true</p> 
<dl> 
<dt><i>profile&lt;N&gt;.snapshots.cron.nice</i></dt> 

</dl>
<p>Type: bool Allowed Values: true|false
<br/>
Run cronjobs with 'nice -n19'. This will give BackInTime the lowest CPU priority to not interrupt any other working process.</p><p>Default: true</p> 
<dl> 
<dt><i>profile&lt;N&gt;.snapshots.cron.redirect_stderr</i></dt> 

</dl>
<p>Type: bool Allowed Values: true|false
<br/>
redirect stderr to /dev/null in cronjobs</p><p>Default: False</p> 
<dl> 
<dt><i>profile&lt;N&gt;.snapshots.cron.redirect_stdout</i></dt> 

</dl>
<p>Type: bool Allowed Values: true|false
<br/>
redirect stdout to /dev/null in cronjobs</p><p>Default: true</p> 
<dl> 
<dt><i>profile&lt;N&gt;.snapshots.dont_remove_named_snapshots</i></dt> 

</dl>
<p>Type: bool Allowed Values: true|false
<br/>
Keep snapshots with names during smart_remove.</p><p>Default: true</p> 
<dl> 
<dt><i>profile&lt;N&gt;.snapshots.exclude.bysize.enabled</i></dt> 

</dl>
<p>Type: bool Allowed Values: true|false
<br/>
Enable exclude files by size.</p><p>Default: false</p> 
<dl> 
<dt><i>profile&lt;N&gt;.snapshots.exclude.bysize.value</i></dt> 

</dl>
<p>Type: int Allowed Values: 0-99999
<br/>
Exclude files bigger than value in MiB. With 'Full rsync mode' disabled this will only affect new files because for rsync this is a transfer option, not an exclude option. So big files that has been backed up before will remain in snapshots even if they had changed.</p><p>Default: 500</p> 
<dl> 
<dt><i>profile&lt;N&gt;.snapshots.exclude.&lt;I&gt;.value</i></dt> 

</dl>
<p>Type: str Allowed Values: file, folder or pattern (relative or absolute)
<br/>
Exclude this file or folder. &lt;I&gt; must be a counter starting with 1</p><p>Default: ''</p> 
<dl> 
<dt><i>profile&lt;N&gt;.snapshots.exclude.size</i></dt> 

</dl>
<p>Type: int Allowed Values: 0-99999
<br/>
Quantity of profile&lt;N&gt;.snapshots.exclude.&lt;I&gt; entries.</p><p>Default: -1</p> 
<dl> 
<dt><i>profile&lt;N&gt;.snapshots.include.&lt;I&gt;.type</i></dt> 

</dl>
<p>Type: int Allowed Values: 0|1
<br/>
Specify if <i>profile&lt;N&gt;.snapshots.include.&lt;I&gt;.value</i> is a folder (0) or a file (1).</p><p>Default: 0</p> 
<dl> 
<dt><i>profile&lt;N&gt;.snapshots.include.&lt;I&gt;.value</i></dt> 

</dl>
<p>Type: str Allowed Values: absolute path
<br/>
Include this file or folder. &lt;I&gt; must be a counter starting with 1</p><p>Default: ''</p> 
<dl> 
<dt><i>profile&lt;N&gt;.snapshots.include.size</i></dt> 

</dl>
<p>Type: int Allowed Values: 0-99999
<br/>
Quantity of profile&lt;N&gt;.snapshots.include.&lt;I&gt; entries.</p><p>Default: -1</p> 
<dl> 
<dt><i>profile&lt;N&gt;.snapshots.keep_only_one_snapshot.enabled</i></dt> 

</dl>
<p>Type: bool Allowed Values: true|false
<br/>
NOT YET IMPLEMENTED. Remove all snapshots but one.</p><p>Default: false</p> 
<dl> 
<dt><i>profile&lt;N&gt;.snapshots.local.nocache</i></dt> 

</dl>
<p>Type: bool Allowed Values: true|false
<br/>
Run rsync on local machine with 'nocache'. This will prevent files from being cached in memory.</p><p>Default: false</p> 
<dl> 
<dt><i>profile&lt;N&gt;.snapshots.local_encfs.path</i></dt> 

</dl>
<p>Type: str Allowed Values: absolute path
<br/>
Where to save snapshots in mode 'local_encfs'.</p><p>Default: ''</p> 
<dl> 
<dt><i>profile&lt;N&gt;.snapshots.log_level</i></dt> 

</dl>
<p>Type: int Allowed Values: 1-3
<br/>
Log level used during takeSnapshot.
<br/>
1 = Error
<br/>
2 = Changes
<br/>
3 = Info</p><p>Default: 3</p> 
<dl> 
<dt><i>profile&lt;N&gt;.snapshots.min_free_inodes.enabled</i></dt> 

</dl>
<p>Type: bool Allowed Values: true|false
<br/>
Remove snapshots until <i>profile&lt;N&gt;.snapshots.min_free_inodes.value</i> free inodes in % is reached.</p><p>Default: false</p> 
<dl> 
<dt><i>profile&lt;N&gt;.snapshots.min_free_inodes.value</i></dt> 

</dl>
<p>Type: int Allowed Values: 1-15
<br/>
Keep at least value % free inodes.</p><p>Default: 2</p> 
<dl> 
<dt><i>profile&lt;N&gt;.snapshots.min_free_space.enabled</i></dt> 

</dl>
<p>Type: bool Allowed Values: true|false
<br/>
Remove snapshots until <i>profile&lt;N&gt;.snapshots.min_free_space.value</i> free space is reached.</p><p>Default: false</p> 
<dl> 
<dt><i>profile&lt;N&gt;.snapshots.min_free_space.unit</i></dt> 

</dl>
<p>Type: int Allowed Values: 10|20
<br/>
10 = MB
<br/>
20 = GB</p><p>Default: 20</p> 
<dl> 
<dt><i>profile&lt;N&gt;.snapshots.min_free_space.value</i></dt> 

</dl>
<p>Type: int Allowed Values: 1-99999
<br/>
Keep at least value + unit free space.</p><p>Default: 1</p> 
<dl> 
<dt><i>profile&lt;N&gt;.snapshots.mode</i></dt> 

</dl>
<p>Type: str Allowed Values: local|local_encfs|ssh|ssh_encfs
<br/> Use mode (or backend) for this snapshot. Look at 'man backintime' section 'Modes'.</p><p>Default: local</p> 
<dl> 
<dt><i>profile&lt;N&gt;.snapshots.&lt;MODE&gt;.password.save</i></dt> 

</dl>
<p>Type: bool Allowed Values: true|false
<br/>
Save password to system keyring (gnome-keyring or kwallet). &lt;MODE&gt; must be the same as <i>profile&lt;N&gt;.snapshots.mode</i></p><p>Default: false</p> 
<dl> 
<dt><i>profile&lt;N&gt;.snapshots.&lt;MODE&gt;.password.use_cache</i></dt> 

</dl>
<p>Type: bool Allowed Values: true|false
<br/>
Cache password in RAM so it can be read by cronjobs. Security issue: root might be able to read that password, too. &lt;MODE&gt; must be the same as <i>profile&lt;N&gt;.snapshots.mode</i></p><p>Default: true if home is not encrypted</p> 
<dl> 
<dt><i>profile&lt;N&gt;.snapshots.no_on_battery</i></dt> 

</dl>
<p>Type: bool Allowed Values: true|false
<br/>
Don't take snapshots if the Computer runs on battery.</p><p>Default: false</p> 
<dl> 
<dt><i>profile&lt;N&gt;.snapshots.notify.enabled</i></dt> 

</dl>
<p>Type: bool Allowed Values: true|false
<br/>
Display notifications (errors, warnings) through libnotify.</p><p>Default: true</p> 
<dl> 
<dt><i>profile&lt;N&gt;.snapshots.one_file_system</i></dt> 

</dl>
<p>Type: bool Allowed Values: true|false
<br/>
Use rsync's &quot;--one-file-system&quot; to avoid crossing filesystem boundaries when recursing.</p><p>Default: false</p> 
<dl> 
<dt><i>profile&lt;N&gt;.snapshots.path</i></dt> 

</dl>
<p>Type: str Allowed Values: absolute path
<br/>
Where to save snapshots in mode 'local'. This path must contain a folderstructure like 'backintime/&lt;HOST&gt;/&lt;USER&gt;/&lt;PROFILE_ID&gt;'</p><p>Default: ''</p> 
<dl> 
<dt><i>profile&lt;N&gt;.snapshots.path.host</i></dt> 

</dl>
<p>Type: str Allowed Values: text
<br/>
Set Host for snapshot path</p><p>Default: local hostname</p> 
<dl> 
<dt><i>profile&lt;N&gt;.snapshots.path.profile</i></dt> 

</dl>
<p>Type: str Allowed Values: 1-99999
<br/>
Set Profile-ID for snapshot path</p><p>Default: current Profile-ID</p> 
<dl> 
<dt><i>profile&lt;N&gt;.snapshots.path.user</i></dt> 

</dl>
<p>Type: str Allowed Values: text
<br/>
Set User for snapshot path</p><p>Default: local username</p> 
<dl> 
<dt><i>profile&lt;N&gt;.snapshots.path.uuid</i></dt> 

</dl>
<p>Type: str Allowed Values: text
<br/>
Devices uuid used to automatically set up udev rule if the drive is not connected.</p><p>Default: ''</p> 
<dl> 
<dt><i>profile&lt;N&gt;.snapshots.preserve_acl</i></dt> 

</dl>
<p>Type: bool Allowed Values: true|false
<br/>
Preserve ACL. The source and destination systems must have compatible ACL entries for this option to work properly.</p><p>Default: false</p> 
<dl> 
<dt><i>profile&lt;N&gt;.snapshots.preserve_xattr</i></dt> 

</dl>
<p>Type: bool Allowed Values: true|false
<br/>
Preserve extended attributes (xattr).</p><p>Default: false</p> 
<dl> 
<dt><i>profile&lt;N&gt;.snapshots.remove_old_snapshots.enabled</i></dt> 

</dl>
<p>Type: bool Allowed Values: true|false
<br/>
Remove all snapshots older than value + unit</p><p>Default: true</p> 
<dl> 
<dt><i>profile&lt;N&gt;.snapshots.remove_old_snapshots.unit</i></dt> 

</dl>
<p>Type: int Allowed Values: 20|30|80
<br/>
20 = days
<br/>
30 = weeks
<br/>
80 = years</p><p>Default: 80</p> 
<dl> 
<dt><i>profile&lt;N&gt;.snapshots.remove_old_snapshots.value</i></dt> 

</dl>
<p>Type: int Allowed Values: 0-99999
<br/>
Snapshots older than this times units will be removed</p><p>Default: 10</p> 
<dl> 
<dt><i>profile&lt;N&gt;.snapshots.rsync_options.enabled</i></dt> 

</dl>
<p>Type: bool Allowed Values: true|false
<br/>
Past additional options to rsync</p><p>Default: false</p> 
<dl> 
<dt><i>profile&lt;N&gt;.snapshots.rsync_options.value</i></dt> 

</dl>
<p>Type: str Allowed Values: text
<br/>
rsync options. Options must be quoted e.g. --exclude-from=&quot;/path/to/my exclude file&quot;</p><p>Default: ''</p> 
<dl> 
<dt><i>profile&lt;N&gt;.snapshots.smart_remove</i></dt> 

</dl>
<p>Type: bool Allowed Values: true|false
<br/>
Run smart_remove to clean up old snapshots after a new snapshot was created.</p><p>Default: false</p> 
<dl> 
<dt><i>profile&lt;N&gt;.snapshots.smart_remove.keep_all</i></dt> 

</dl>
<p>Type: int Allowed Values: 0-99999
<br/>
Keep all snapshots for X days.</p><p>Default: 2</p> 
<dl> 
<dt><i>profile&lt;N&gt;.snapshots.smart_remove.keep_one_per_day</i></dt> 

</dl>
<p>Type: int Allowed Values: 0-99999
<br/>
Keep one snapshot per day for X days.</p><p>Default: 7</p> 
<dl> 
<dt><i>profile&lt;N&gt;.snapshots.smart_remove.keep_one_per_month</i></dt> 

</dl>
<p>Type: int Allowed Values: 0-99999
<br/>
Keep one snapshot per month for X month.</p><p>Default: 24</p> 
<dl> 
<dt><i>profile&lt;N&gt;.snapshots.smart_remove.keep_one_per_week</i></dt> 

</dl>
<p>Type: int Allowed Values: 0-99999
<br/>
Keep one snapshot per week for X weeks.</p><p>Default: 4</p> 
<dl> 
<dt><i>profile&lt;N&gt;.snapshots.smart_remove.run_remote_in_background</i></dt> 

</dl>
<p>Type: bool Allowed Values: true|false
<br/>
If using mode SSH or SSH-encrypted, run smart_remove in background on remote machine</p><p>Default: false</p> 
<dl> 
<dt><i>profile&lt;N&gt;.snapshots.ssh.check_commands</i></dt> 

</dl>
<p>Type: bool Allowed Values: true|false
<br/>
Check if all commands (used during takeSnapshot) work like expected on the remote host.</p><p>Default: true</p> 
<dl> 
<dt><i>profile&lt;N&gt;.snapshots.ssh.check_ping</i></dt> 

</dl>
<p>Type: bool Allowed Values: true|false
<br/>
Check if the remote host is available before trying to mount.</p><p>Default: true</p> 
<dl> 
<dt><i>profile&lt;N&gt;.snapshots.ssh.cipher</i></dt> 

</dl>
<p>Type: str Allowed Values: default | aes192-cbc | aes256-cbc | aes128-ctr | aes192-ctr | aes256-ctr | arcfour | arcfour256 | arcfour128 | aes128-cbc | 3des-cbc | blowfish-cbc | cast128-cbc
<br/>
Cipher that is used for encrypting the SSH tunnel. Depending on the environment (network bandwidth, cpu and hdd performance) a different cipher might be faster.</p><p>Default: default</p> 
<dl> 
<dt><i>profile&lt;N&gt;.snapshots.ssh.host</i></dt> 

</dl>
<p>Type: str Allowed Values: IP or domain address
<br/>
Remote host used for mode 'ssh' and 'ssh_encfs'.</p><p>Default: ''</p> 
<dl> 
<dt><i>profile&lt;N&gt;.snapshots.ssh.ionice</i></dt> 

</dl>
<p>Type: bool Allowed Values: true|false
<br/>
Run rsync and other commands on remote host with 'ionice -c2 -n7'</p><p>Default: false</p> 
<dl> 
<dt><i>profile&lt;N&gt;.snapshots.ssh.max_arg_length</i></dt> 

</dl>
<p>Type: int Allowed Values: 0, &gt;700
<br/>
Maximum command length of commands run on remote host. This can be tested for all ssh profiles in the configuration with 'python3 /usr/share/backintime/common/sshMaxArg.py LENGTH'.
<br/>
0 = unlimited</p><p>Default: 0</p> 
<dl> 
<dt><i>profile&lt;N&gt;.snapshots.ssh.nice</i></dt> 

</dl>
<p>Type: bool Allowed Values: true|false
<br/>
Run rsync and other commands on remote host with 'nice -n19'</p><p>Default: false</p> 
<dl> 
<dt><i>profile&lt;N&gt;.snapshots.ssh.nocache</i></dt> 

</dl>
<p>Type: bool Allowed Values: true|false
<br/>
Run rsync on remote host with 'nocache'. This will prevent files from being cached in memory.</p><p>Default: false</p> 
<dl> 
<dt><i>profile&lt;N&gt;.snapshots.ssh.path</i></dt> 

</dl>
<p>Type: str Allowed Values: absolute or relative path
<br/>
Snapshot path on remote host. If the path is relative (no leading '/') it will start from remote Users homedir. An empty path will be replaced with './'.</p><p>Default: ''</p> 
<dl> 
<dt><i>profile&lt;N&gt;.snapshots.ssh.port</i></dt> 

</dl>
<p>Type: int Allowed Values: 0-65535
<br/>
SSH Port on remote host.</p><p>Default: 22</p> 
<dl> 
<dt><i>profile&lt;N&gt;.snapshots.ssh.prefix.enabled</i></dt> 

</dl>
<p>Type: bool Allowed Values: true|false
<br/>
Add prefix to every command which run through SSH on remote host.</p><p>Default: false</p> 
<dl> 
<dt><i>profile&lt;N&gt;.snapshots.ssh.prefix.value</i></dt> 

</dl>
<p>Type: str Allowed Values: text
<br/>
Prefix to run before every command on remote host. Variables need to be escaped with \$FOO. This doesn't touch rsync. So to add a prefix for rsync use <i>profile&lt;N&gt;.snapshots.rsync_options.value</i> with --rsync-path=&quot;FOO=bar:\$FOO /usr/bin/rsync&quot;</p><p>Default: 'PATH=/opt/bin:/opt/sbin:\$PATH'</p> 
<dl> 
<dt><i>profile&lt;N&gt;.snapshots.ssh.private_key_file</i></dt> 

</dl>
<p>Type: str Allowed Values: absolute path to private key file
<br/>
Private key file used for password-less authentication on remote host.</p><p>Default: ~/.ssh/id_dsa</p> 
<dl> 
<dt><i>profile&lt;N&gt;.snapshots.ssh.proxy_host</i></dt> 

</dl>
<p>Type: str Allowed Values: text
<br/>
Proxy host used to connect to remote host.</p><p>Default: IP or domain address</p> 
<dl> 
<dt><i>profile&lt;N&gt;.snapshots.ssh.proxy_host_port</i></dt> 

</dl>
<p>Type: int Allowed Values: 0-65535
<br/>
Proxy host port used to connect to remote host.</p><p>Default: 22</p> 
<dl> 
<dt><i>profile&lt;N&gt;.snapshots.ssh.proxy_user</i></dt> 

</dl>
<p>Type: str Allowed Values: text
<br/>
Remote SSH user</p><p>Default: the local users name</p> 
<dl> 
<dt><i>profile&lt;N&gt;.snapshots.ssh.user</i></dt> 

</dl>
<p>Type: str Allowed Values: text
<br/>
Remote SSH user</p><p>Default: local users name</p> 
<dl> 
<dt><i>profile&lt;N&gt;.snapshots.take_snapshot_regardless_of_changes</i></dt> 

</dl>
<p>Type: bool Allowed Values: true|false
<br/>
Create a new snapshot regardless if there were changes or not.</p><p>Default: false</p> 
<dl> 
<dt><i>profile&lt;N&gt;.snapshots.use_checksum</i></dt> 

</dl>
<p>Type: bool Allowed Values: true|false
<br/>
Use checksum to detect changes rather than size + time.</p><p>Default: false</p> 
<dl> 
<dt><i>profile&lt;N&gt;.snapshots.user_backup.ionice</i></dt> 

</dl>
<p>Type: bool Allowed Values: true|false
<br/>
Run BackInTime with 'ionice -c2 -n7' when taking a manual snapshot. This will give BackInTime the lowest IO bandwidth priority to not interrupt any other working process.</p><p>Default: false</p> 
<dl> 
<dt><i>profile&lt;N&gt;.user_callback.no_logging</i></dt> 

</dl>
<p>Type: bool Allowed Values: true|false
<br/>
Do not catch std{out|err} from user-callback script. The script will only write to current TTY. Default is to catch std{out|err} and write it to syslog and TTY again.</p><p>Default: false</p> 
<dl> 
<dt><i>profiles</i></dt> 

</dl>
<p>Type: str Allowed Values: int separated by colon (e.g. 1:3:4)
<br/>
All active Profiles (&lt;N&gt; in profile&lt;N&gt;.snapshots...).</p><p>Default: 1</p> 
<dl> 
<dt><i>profiles.version</i></dt> 

</dl>
<p>Type: int Allowed Values: 1
<br/>
Internal version of profiles config.</p><p>Default: 1</p> <h2>SEE ALSO</h2>
<p>backintime, backintime-qt.</p>
<p>Back In Time also has a website: https://github.com/bit-team/backintime</p> <h2>AUTHOR</h2>
<p>This manual page was written by BIT Team(&lt;bit-dev@python.org&gt;).</p>
