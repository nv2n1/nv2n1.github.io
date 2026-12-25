---

title: "rsnapshot(1)"
name: "rsnapshot"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rsnapshot/"
description: "rsnapshot – remote filesystem snapshot utility"
---

<p>rsnapshot – remote filesystem snapshot utility</p> <h2>SYNOPSIS</h2>
<pre><code>rsnapshot [-vtxqVD] [-c cfgfile] [command]
    [args]</code></pre><h2>DESCRIPTION</h2>
<p><b>rsnapshot</b> is a filesystem snapshot utility. It can take incremental snapshots of local and remote filesystems for any number of machines.</p>
<p>Local filesystem snapshots are handled with <b><a href="/docs/linux/man/1-rsync/">rsync</a></b>(1). Secure remote connections are handled with rsync over <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1), while anonymous rsync connections simply use an rsync server. Both remote and local transfers depend on rsync.</p>
<p><b>rsnapshot</b> saves much more disk space than you might imagine. The amount of space required is roughly the size of one full backup, plus a copy of each additional file that is changed. <b>rsnapshot</b> makes extensive use of hard links, so if the file doesn't change, the next snapshot is simply a hard link to the exact same file.</p>
<p><b>rsnapshot</b> will typically be invoked as root by a cron job, or series of cron jobs. It is possible, however, to run as any arbitrary user with an alternate configuration file.</p>
<p>All important options are specified in a configuration file, which is located by default at <i>/etc/rsnapshot.conf</i>. An alternate file can be specified on the command line. There are also additional options which can be passed on the command line.</p>
<p>The command line options are as follows:</p>

<p><b>-v</b> verbose, show shell commands being executed</p><p><b>-t</b> test, show shell commands that would be executed</p>
<p><b>-c</b> path to alternate config file</p>
<p><b>-x</b> one filesystem, don't cross partitions within each backup point</p>
<p><b>-q</b> quiet, suppress non-fatal warnings</p>
<p><b>-V</b> same as -v, but with more detail</p>
<p><b>-D</b> a firehose of diagnostic information</p> <h2>CONFIGURATION</h2>
<p><i>/etc/rsnapshot.conf</i> is the default configuration file. All parameters in this file must be separated by tabs. <i>/usr/share/doc/rsnapshot/examples/rsnapshot.conf.default.gz</i> can be used as a reference.</p>
<p>It is recommended that you copy <i>/usr/share/doc/rsnapshot/examples/rsnapshot.conf.default.gz</i> to <i>/etc/rsnapshot.conf</i>, and then modify <i>/etc/rsnapshot.conf</i> to suit your needs.</p>
<p>Long lines may be split over several lines. &quot;Continuation&quot; lines <b>must</b> begin with a space or a tab character. Continuation lines will have all leading and trailing whitespace stripped off, and then be appended with an intervening tab character to the previous line when the configuration file is parsed.</p>
<p>Here is a list of allowed parameters:</p>

<p><b>config_version</b> Config file version (required). Default is 1.2</p><p><b>snapshot_root</b> Local filesystem path to save all snapshots</p>
<p><b>include_conf</b> Include another file in the configuration at this point.</p>

<p>This is recursive, but you may need to be careful about paths when specifying which file to include. We check to see if the file you have specified is readable, and will yell an error if it isn't. We recommend using a full path. As a special case, include_conf's value may be enclosed in `backticks` in which case it will be executed and whatever it spits to STDOUT will be included in the configuration. Note that shell meta-characters may be interpreted.</p> <p><b>no_create_root</b> If set to 1, rsnapshot won't create <b>snapshot_root</b> directory</p>
<p><b>cmd_rsync</b> Full path to &quot;rsync&quot; (required)</p>
<p><b>cmd_ssh</b> Full path to &quot;ssh&quot; (optional)</p>
<p><b>cmd_cp</b> Full path to &quot;cp&quot; (optional, but must be GNU version)</p>

<p>If you are using Linux, you should uncomment cmd_cp. If you are using a platform which does not have GNU cp, you should leave cmd_cp commented out.</p><p>With GNU cp, rsnapshot can take care of both normal files and special files (such as FIFOs, sockets, and block/character devices) in one pass.</p>
<p>If cmd_cp is disabled, rsnapshot will use its own built-in function, <b>native_cp_al()</b> to backup up regular files and directories. This will then be followed up by a separate call to rsync, to move the special files over (assuming there are any).</p> <p><b>cmd_rm</b> Full path to &quot;rm&quot; (optional)</p>
<p><b>cmd_logger</b> Full path to &quot;logger&quot; (optional, for syslog support)</p>
<p><b>cmd_du</b> Full path to &quot;du&quot; (optional, for disk usage reports)</p>
<p><b>cmd_rsnapshot_diff</b> Full path to &quot;rsnapshot-diff&quot; (optional)</p>
<p><b>cmd_preexec</b></p>

<p>Full path (plus any arguments) to preexec script (optional). This script will run immediately before each backup operation (but not any rotations). If the execution fails, rsnapshot will stop immediately.</p> <p><b>cmd_postexec</b></p>

<p>Full path (plus any arguments) to postexec script (optional). This script will run immediately after each backup operation (but not any rotations). If the execution fails, rsnapshot will stop immediately.</p> <p><b>linux_lvm_cmd_lvcreate</b></p>
<p><b>linux_lvm_cmd_lvremove</b></p>
<p><b>linux_lvm_cmd_mount</b></p>
<p><b>linux_lvm_cmd_umount</b></p>

<p>Paths to lvcreate, lvremove, mount and umount commands, for use with Linux LVMs. You may include options to the commands also. The lvcreate, lvremove, mount and umount commands are required for managing snapshots of LVM volumes and are otherwise optional.</p> <p><b>retain</b> [name] [number]</p>

<p>&quot;name&quot; refers to the name of this backup level (e.g., alpha, beta, so also called the 'interval'). &quot;number&quot; is the number of snapshots for this type of interval that will be retained. The value of &quot;name&quot; will be the command passed to <b>rsnapshot</b> to perform this type of backup.</p><p>A deprecated alias for 'retain' is 'interval'.</p>
<p>Example: <b>retain alpha 6</b></p>
<p>[root@localhost]# <b>rsnapshot alpha</b></p>
<p>For this example, every time this is run, the following will happen:</p>
<p>&lt;snapshot_root&gt;/alpha.5/ will be deleted, if it exists.</p>
<p>&lt;snapshot_root&gt;/alpha.{1,2,3,4} will all be rotated +1, if they exist.</p>
<p>&lt;snapshot_root&gt;/alpha.0/ will be copied to &lt;snapshot_root&gt;/alpha.1/ using hard links.</p>
<p>Each backup point (explained below) will then be rsynced to the corresponding directories in &lt;snapshot_root&gt;/alpha.0/</p>
<p>Backup levels must be specified in the config file in order, from most frequent to least frequent. The first entry is the one which will be synced with the backup points. The subsequent backup levels (e.g., beta, gamma, etc) simply rotate, with each higher backup level pulling from the one below it for its .0 directory.</p>
<p>Example:</p>

<p><b>retain alpha 6</b></p><p><b>retain beta 7</b></p>
<p><b>retain gamma 4</b></p> <p>beta.0/ will be moved from alpha.5/, and gamma.0/ will be moved from beta.6/</p>
<p>alpha.0/ will be rsynced directly from the filesystem.</p> <p><b>link_dest 1</b></p>

<p>If your version of rsync supports --link-dest (2.5.7 or newer), you can enable this to let rsync handle some things that GNU cp or the built-in subroutines would otherwise do. Enabling this makes rsnapshot take a slightly more complicated code branch, but it's the best way to support special files on non-Linux systems.</p> <p><b>sync_first 1</b></p>

<p>sync_first changes the behaviour of rsnapshot. When this is enabled, all calls to rsnapshot with various backup levels simply rotate files. All backups are handled by calling rsnapshot with the &quot;sync&quot; argument. The synced files are stored in a &quot;.sync&quot; directory under the snapshot_root.</p><p>This allows better recovery in the event that rsnapshot is interrupted in the middle of a sync operation, since the sync step and rotation steps are separated. This also means that you can easily run &quot;rsnapshot sync&quot; on the command line without fear of forcing all the other directories to rotate up. This benefit comes at the cost of one more snapshot worth of disk space. The default is 0 (off).</p> <p><b>verbose 2</b></p>

<p>The amount of information to print out when the program is run. Allowed values are 1 through 5. The default is 2.</p>
<pre>    1        Quiet            Show fatal errors only
    2        Default          Show warnings and errors
    3        Verbose          Show equivalent shell commands being executed
    4        Extra Verbose    Same as verbose, but with more detail
    5        Debug            All kinds of information
</pre> <p><b>loglevel 3</b></p>

<p>This number means the same thing as <b>verbose</b> above, but it determines how much data is written to the logfile, if one is being written.</p> <p><b>logfile /var/log/rsnapshot</b></p>

<p>Full filesystem path to the rsnapshot log file. If this is defined, a log file will be written, with the amount of data being controlled by <b>loglevel</b>. If this is commented out, no log file will be written.</p> <p><b>include [file-name-pattern]</b></p>

<p>This gets passed directly to rsync using the --include directive. This parameter can be specified as many times as needed, with one pattern defined per line. See the <b><a href="/docs/linux/man/1-rsync/">rsync</a></b>(1) man page for the syntax.</p> <p><b>exclude [file-name-pattern]</b></p>

<p>This gets passed directly to rsync using the --exclude directive. This parameter can be specified as many times as needed, with one pattern defined per line. See the <b><a href="/docs/linux/man/1-rsync/">rsync</a></b>(1) man page for the syntax.</p> <p><b>include_file /path/to/include/file</b></p>

<p>This gets passed directly to rsync using the --include-from directive. See the <b><a href="/docs/linux/man/1-rsync/">rsync</a></b>(1) man page for the syntax.</p> <p><b>exclude_file /path/to/exclude/file</b></p>

<p>This gets passed directly to rsync using the --exclude-from directive. See the <b><a href="/docs/linux/man/1-rsync/">rsync</a></b>(1) man page for the syntax.</p> <p><b>rsync_short_args -a</b></p>

<p>List of short arguments to pass to rsync. If not specified, &quot;-a&quot; is the default. Please note that these must be all next to each other. For example, &quot;-az&quot; is valid, while &quot;-a -z&quot; is not.</p><p>&quot;-a&quot; is rsync's &quot;archive mode&quot; which tells it to copy as much of the filesystem metadata as it can for each file. This specifically does *not* include information about hard links, as that would greatly increase rsync's memory usage and slow it down. If you need to preserve hard links in your backups, then add &quot;H&quot; to this.</p> <p><b>rsync_long_args --delete --numeric-ids --relative --delete-excluded</b></p>

<p>List of long arguments to pass to rsync. The default values are
<br/> --delete --numeric-ids --relative --delete-excluded This means that the directory structure in each backup point destination will match that in the backup point source.</p><p>Quotes are permitted in <b>rsync_long_args</b>, eg &quot;--rsync-path='sudo /usr/bin/rsync'&quot;. You may use either single (') or double (&quot;) quotes, but nested quotes (including mixed nested quotes) are not permitted. Similar quoting is also allowed in per-backup-point <b>rsync_long_args</b>.</p> <p><b>rsync_numtries 0</b></p>

<p>Number of additional attempts for running rsync for each given backup source. Whenever the rsync operation for a source finishes with a non-zero exitcode, rsnapshot will repeat this operation until the configured number of &quot;rsync_numtries&quot; is reached or rsync finishes successfully. By default no repeated attempts are performed (&quot;rsync_numtries 0&quot;).</p> <p><b>rsync_wait_between_tries 0</b></p>

<p>Wait between tries in seconds. Specify the duration in seconds to wait between retries of the rsync operation. The number of retries should be defined in rsync_numtries. The default wait time is 0 seconds.</p> <p><b>ssh_args -p 22</b></p>

<p>Arguments to be passed to ssh. If not specified, the default is none.</p> <p><b>du_args -csh</b></p>

<p>Arguments to be passed to du. If not specified, the default is -csh. GNU du supports -csh, BSD du supports -csk, Solaris du doesn't support -c at all. The GNU version is recommended, since it offers the most features.</p> <p><b>lockfile /var/run/rsnapshot.pid</b></p>
<p><b>stop_on_stale_lockfile	0</b></p>

<p>Lockfile to use when rsnapshot is run. This prevents a second invocation from clobbering the first one. If not specified, no lock file is used. Make sure to use a directory that is not world writeable for security reasons. Use of a lock file is strongly recommended.</p><p>If a lockfile exists when rsnapshot starts, it will try to read the file and stop with an error if it can't. If it *can* read the file, it sees if a process exists with the PID noted in the file. If it does, rsnapshot stops with an error message. If there is no process with that PID, then we assume that the lockfile is stale and ignore it *unless* stop_on_stale_lockfile is set to 1 in which case we stop.</p>
<p>stop_on_stale_lockfile defaults to 0.</p> <p><b>one_fs 1</b></p>

<p>Prevents rsync from crossing filesystem partitions. Setting this to a value of 1 enables this feature. 0 turns it off. This parameter is optional. The default is 0 (off).</p> <p><b>use_lazy_deletes 1</b></p>

<p>Changes default behavior of rsnapshot and does not initially remove the oldest snapshot. Instead it moves that directory to _delete.[processid] and continues as normal. Once the backup has been completed, the lockfile will be removed before rsnapshot starts deleting the directory.</p><p>Enabling this means that snapshots get taken sooner (since the delete doesn't come first), and any other rsnapshot processes are allowed to start while the final delete is happening. This benefit comes at the cost of using more disk space. The default is 0 (off).</p>
<p>The details of how this works have changed in rsnapshot version 1.3.1. Originally you could only ever have one .delete directory per backup level. Now you can have many, so if your next (eg) alpha backup kicks off while the previous one is still doing a lazy delete you may temporarily have extra _delete directories hanging around.</p> <p><b>linux_lvm_snapshotsize 2G</b></p>

<p>LVM snapshot(s) size (lvcreate --size option).</p> <p><b>linux_lvm_snapshotname rsnapshot</b></p>

<p>Name to be used when creating the LVM logical volume snapshot(s) (lvcreate --name option).</p> <p><b>linux_lvm_vgpath		/dev</b></p>

<p>Path to the LVM Volume Groups.</p> <p><b>linux_lvm_mountpath		/mnt/lvm-snapshot</b></p>

<p>Mount point to use to temporarily mount the snapshot(s).</p> <p><b>backup</b> /etc/ localhost/</p>
<p><b>backup</b> root@example.com:/etc/ example.com/</p>
<p><b>backup</b> rsync://example.com/path2/ example.com/</p>
<p><b>backup</b> /var/ localhost/ one_fs=1</p>
<p><b>backup</b> lvm://vg0/home/path2/ lvm-vg0/</p>
<p><b>backup_script</b> /usr/local/bin/backup_pgsql.sh pgsql_backup/</p>

<p>Examples:</p><p><b>backup /etc/ localhost/</b></p>

<p>Backs up /etc/ to &lt;snapshot_root&gt;/&lt;retain&gt;.0/localhost/etc/ using rsync on the local filesystem</p> <p><b>backup /usr/local/ localhost/</b></p>

<p>Backs up /usr/local/ to &lt;snapshot_root&gt;/&lt;retain&gt;.0/localhost/usr/local/ using rsync on the local filesystem</p> <p><b>backup root@example.com:/etc/ example.com/</b></p>

<p>Backs up root@example.com:/etc/ to &lt;snapshot_root&gt;/&lt;retain&gt;.0/example.com/etc/ using rsync over ssh</p> <p><b>backup example.com:/etc/ example.com/</b></p>

<p>Same thing but let ssh choose the remote username (as specified in ~/.ssh/config, otherwise the same as the local username)</p> <p><b>backup root@example.com:/usr/local/ example.com/</b></p>

<p>Backs up root@example.com:/usr/local/ to &lt;snapshot_root&gt;/&lt;retain&gt;.0/example.com/usr/local/ using rsync over ssh</p> <p><b>backup rsync://example.com/pub/ example.com/pub/</b></p>

<p>Backs up rsync://example.com/pub/ to &lt;snapshot_root&gt;/&lt;retain&gt;.0/example.com/pub/ using an anonymous rsync server. Please note that unlike backing up local paths and using rsync over ssh, rsync servers have &quot;modules&quot;, which are top level directories that are exported. Therefore, the module should also be specified in the destination path, as shown in the example above (the pub/ directory at the end).</p> <p><b>backup /var/ localhost/ one_fs=1</b></p>

<p>This is the same as the other examples, but notice the fourth column. This is how you specify per-backup-point options to override global settings. This extra parameter can take several options, separated by <b>commas</b>.</p><p>It is most useful when specifying per-backup rsync excludes thus:</p>
<p><b>backup root@somehost:/ somehost +rsync_long_args=--exclude=/var/spool/</b></p>
<p>Note the + sign. That tells rsync_long_args to <i>add</i> to the list of arguments to pass to rsync instead of replacing the list. The + sign is only supported for rsnapshot's rsync_long_args and rsync_short_args.</p> <p><b>backup lvm://vg0/home/path2/ lvm-vg0/</b></p>

<p>Backs up the LVM logical volume called home, of volume group vg0, to &lt;snapshot_root&gt;/&lt;retain&gt;.0/lvm-vg0/. Will create, mount, backup, unmount and remove an LVM snapshot for each lvm:// entry.</p> <p><b>backup_script /usr/local/bin/backup_database.sh db_backup/</b></p>

<p>In this example, we specify a script or program to run. This script should simply create files and/or directories in its current working directory. rsnapshot will then take that output and move it into the directory specified in the third column.</p><p>Please note that whatever is in the destination directory will be completely deleted and recreated. For this reason, rsnapshot prevents you from specifying a destination directory for a backup_script that will clobber other backups.</p>
<p>So in this example, say the backup_database.sh script simply runs a command like:</p>

<pre>    #!/bin/sh
    mysqldump -uusername mydatabase &gt; mydatabase.sql
    chmod u=r,go= mydatabase.sql        # r-------- (0400)
</pre>
<p>rsnapshot will take the generated &quot;mydatabase.sql&quot; file and move it into the &lt;snapshot_root&gt;/&lt;retain&gt;.0/db_backup/ directory. On subsequent runs, rsnapshot checks the differences between the files created against the previous files. If the backup script generates the same output on the next run, the files will be hard linked against the previous ones, and no additional disk space will be taken up.</p> <p><b>backup_exec ssh root@1.2.3.4 &quot;du -sh /.offsite_backup&quot; optional</b></p>
<p><b>backup_exec rsync -az /.snapshots/daily.0 root@1.2.3.4:/.offsite_backup/ required</b></p>
<p><b>backup_exec /bin/true/</b></p>

<p><b>backup_exec</b> simply runs the command listed. The second argument is not required and defaults to a value of 'optional'. It specifies the importance that the command return 0. Valid values are 'optional' and 'required'. If the command is specified as optional, a non-zero exit status from the command will result in a warning message being output. If the command is specified as 'required', a non-zero exit status from the command will result in an error message being output and rsnapshot itself will exit with a non-zero exit status.</p>  <p>Remember that tabs must separate all elements, and that there must be a trailing slash on the end of every directory.</p>
<p>A hash mark (#) on the beginning of a line is treated as a comment.</p>
<p>Putting it all together (an example file):</p>

<pre>    # THIS IS A COMMENT, REMEMBER TABS MUST SEPARATE ALL ELEMENTS
    config_version  1.2
    snapshot_root   /.snapshots/
    cmd_rsync           /usr/bin/rsync
    cmd_ssh             /usr/bin/ssh
    #cmd_cp             /bin/cp
    cmd_rm              /bin/rm
    cmd_logger          /usr/bin/logger
    cmd_du              /usr/bin/du
    linux_lvm_cmd_lvcreate        /sbin/lvcreate
    linux_lvm_cmd_lvremove        /sbin/lvremove
    linux_lvm_cmd_mount           /bin/mount
    linux_lvm_cmd_umount          /bin/umount
    linux_lvm_snapshotsize    2G
    linux_lvm_snapshotname    rsnapshot
    linux_lvm_vgpath          /dev
    linux_lvm_mountpath       /mnt/lvm-snapshot
    retain              alpha  6
    retain              beta   7
    retain              gamma  7
    retain              delta 3
    backup              /etc/                     localhost/
    backup              /home/                    localhost/
    backup_script       /usr/local/bin/backup_mysql.sh  mysql_backup/
    backup              root@foo.com:/etc/        foo.com/
    backup              root@foo.com:/home/       foo.com/
    backup              root@mail.foo.com:/home/  mail.foo.com/
    backup              rsync://example.com/pub/  example.com/pub/
    backup              lvm://vg0/xen-home/       lvm-vg0/xen-home/
    backup_exec         echo &quot;backup finished!&quot;
</pre>  <h2>USAGE</h2>
<p><b>rsnapshot</b> can be used by any user, but for system-wide backups you will probably want to run it as root.</p>
<p>Since backups usually get neglected if human intervention is required, the preferred way is to run it from cron.</p>
<p>When you are first setting up your backups, you will probably also want to run it from the command line once or twice to get a feel for what it's doing.</p>
<p>Here is an example crontab entry, assuming that backup levels <b>alpha</b>, <b>beta</b>, <b>gamma</b> and <b>delta</b> have been defined in <i>/etc/rsnapshot.conf</i></p>

<p><b>0 */4 * * * /usr/local/bin/rsnapshot alpha</b></p><p><b>50 23 * * * /usr/local/bin/rsnapshot beta</b></p>
<p><b>40 23 * * 6 /usr/local/bin/rsnapshot gamma</b></p>
<p><b>30 23 1 * * /usr/local/bin/rsnapshot delta</b></p> <p>This example will do the following:</p>

<p>6 alpha backups a day (once every 4 hours, at 0,4,8,12,16,20)</p><p>1 beta backup every day, at 11:50PM</p>
<p>1 gamma backup every week, at 11:40PM, on Saturdays (6th day of week)</p>
<p>1 delta backup every month, at 11:30PM on the 1st day of the month</p> <p>It is usually a good idea to schedule the larger backup levels to run a bit before the lower ones. For example, in the crontab above, notice that &quot;beta&quot; runs 10 minutes before &quot;alpha&quot;. The main reason for this is that the beta rotate will pull out the oldest alpha and make that the youngest beta (which means that the next alpha rotate will not need to delete the oldest alpha), which is more efficient. A secondary reason is that it is harder to predict how long the lowest backup level will take, since it needs to actually do an rsync of the source as well as the rotate that all backups do.</p>
<p>If rsnapshot takes longer than 10 minutes to do the &quot;beta&quot; rotate (which usually includes deleting the oldest beta snapshot), then you should increase the time between the backup levels. Otherwise (assuming you have set the <b>lockfile</b> parameter, as is recommended) your alpha snapshot will fail sometimes because the beta still has the lock.</p>
<p>Remember that these are just the times that the program runs. To set the number of backups stored, set the <b>retain</b> numbers in <i>/etc/rsnapshot.conf</i></p>
<p>To check the disk space used by rsnapshot, you can call it with the &quot;du&quot; argument.</p>
<p>For example:</p>

<p><b>rsnapshot du</b></p>
<p>This will show you exactly how much disk space is taken up in the snapshot root. This feature requires the UNIX <b>du</b> command to be installed on your system, for it to support the &quot;-csh&quot; command line arguments, and to be in your path. You can also override your path settings and the flags passed to du using the cmd_du and du_args parameters.</p>
<p>It is also possible to pass a relative file path as a second argument, to get a report on a particular file or subdirectory.</p>

<p><b>rsnapshot du localhost/home/</b></p>
<p>The GNU version of &quot;du&quot; is preferred. The BSD version works well also, but does not support the -h flag (use -k instead, to see the totals in kilobytes). Other versions of &quot;du&quot;, such as Solaris, may not work at all.</p>
<p>To check the differences between two directories, call rsnapshot with the &quot;diff&quot; argument, followed by two backup levels or directory paths.</p>
<p>For example:</p>

<p><b>rsnapshot diff beta.0 beta.1</b></p><p><b>rsnapshot diff beta.0/localhost/etc beta.1/localhost/etc</b></p>
<p><b>rsnapshot diff /.snapshots/beta.0 /.snapshots/beta.1</b></p> <p>This will call the &quot;rsnapshot-diff&quot; program, which will scan both directories looking for differences (based on hard links).</p>
<p><b>rsnapshot sync</b></p>

<p>When <b>sync_first</b> is enabled, rsnapshot must first be called with the <b>sync</b> argument, followed by the other usual cron entries. The sync should happen as the lowest, most frequent backup level, and right before. For example:</p>
<p><b>0 */4 * * * /usr/local/bin/rsnapshot sync &amp;&amp; /usr/local/bin/rsnapshot alpha</b></p><p><b>50 23 * * * /usr/local/bin/rsnapshot beta</b></p>
<p><b>40 23 1,8,15,22 * * /usr/local/bin/rsnapshot gamma</b></p>
<p><b>30 23 1 * * /usr/local/bin/rsnapshot delta</b></p> <p>The sync operation simply runs rsync and all backup scripts. In this scenario, all calls simply rotate directories, even the lowest backup level.</p>
<p>Please note, that the above &quot;rsnapshot sync &amp;&amp; rsnapshot alpha&quot; command will skip rotation, whenever rsnapshot finishes its sync operation &quot;with warnings&quot; (e.g. some files vanished, while rsync was running). If you want to ensure rotation even in case of warnings, then the following command may be suitable for your cron job:</p>

<p><b>0 */4 * * * /usr/local/bin/rsnapshot sync || [ $? -eq 2 ] &amp;&amp; /usr/local/bin/rsnapshot alpha</b></p> 
<p><b>rsnapshot sync [dest]</b></p>

<p>When <b>sync_first</b> is enabled, all sync behaviour happens during an additional sync step (see above). When using the sync argument, it is also possible to specify a backup point destination as an optional parameter. If this is done, only backup points sharing that destination path will be synced.</p><p>For example, let's say that example.com is a destination path shared by one or more of your backup points.</p>

<p>rsnapshot sync example.com</p> <p>This command will only sync the files that normally get backed up into example.com. It will NOT get any other backup points with slightly different values (like example.com/etc/, for example). In order to sync example.com/etc, you would need to run rsnapshot again, using example.com/etc as the optional parameter.</p> <p><b>rsnapshot configtest</b></p>

<p>Do a quick sanity check to make sure everything is ready to go.</p> <h2>EXIT VALUES</h2>
<p><b>0</b> All operations completed successfully</p><p><b>1</b> A fatal error occurred</p>
<p><b>2</b> Some warnings occurred, but the backup still finished</p> <h2>FILES</h2>
<p>/etc/rsnapshot.conf</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-rsync/">rsync</a></b>(1), <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1), <b><a href="/docs/linux/man/1-logger/">logger</a></b>(1), <b>sshd</b>(1), <b><a href="/docs/linux/man/1-ssh-keygen/">ssh-keygen</a></b>(1), <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b><a href="/docs/linux/man/1-cp/">cp</a></b>(1), <b><a href="/docs/linux/man/1-du/">du</a></b>(1), <b><a href="/docs/linux/man/1-crontab/">crontab</a></b>(1)</p> <h2>DIAGNOSTICS</h2>
<p>Use the <b>-t</b> flag to see what commands would have been executed. This will show you the commands rsnapshot would try to run. There are a few minor differences (for example, not showing an attempt to remove the lockfile because it wasn't really created in the test), but should give you a very good idea what will happen.</p>
<p>Using the <b>-v</b>, <b>-V</b>, and <b>-D</b> flags will print increasingly more information to STDOUT.</p>
<p>Make sure you don't have spaces in the config file that you think are actually tabs.</p>
<p>Much other weird behavior can probably be attributed to plain old file system permissions and ssh authentication issues.</p> <h2>BUGS</h2>
<p>Please report bugs (and other comments) to the rsnapshot-discuss mailing list:</p>
<p><b>http://lists.sourceforge.net/lists/listinfo/rsnapshot-discuss</b></p> <h2>NOTES</h2>
<p>Make sure your <i>/etc/rsnapshot.conf</i> file has all elements separated by tabs. See <i>/usr/share/doc/rsnapshot/examples/rsnapshot.conf.default.gz</i> for a working example file.</p>
<p>Make sure you put a trailing slash on the end of all directory references. If you don't, you may have extra directories created in your snapshots. For more information on how the trailing slash is handled, see the <b><a href="/docs/linux/man/1-rsync/">rsync</a></b>(1) manpage.</p>
<p>Make sure to make the snapshot directory chmod 700 and owned by root (assuming backups are made by the root user). If the snapshot directory is readable by other users, they will be able to modify the snapshots containing their files, thus destroying the integrity of the snapshots.</p>
<p>If you would like regular users to be able to restore their own backups, there are a number of ways this can be accomplished. One such scenario would be:</p>
<p>Set <b>snapshot_root</b> to <b>/.private/.snapshots</b> in <i>/etc/rsnapshot.conf</i></p>
<p>Set the file permissions on these directories as follows:</p>

<pre>    drwx------    /.private
    drwxr-xr-x    /.private/.snapshots
</pre>
<p>Export the /.private/.snapshots directory over read-only NFS, a read-only Samba share, etc.</p>
<p>See the rsnapshot HOWTO for more information on making backups accessible to non-privileged users.</p>
<p>For ssh to work unattended through cron, you will probably want to use public key logins. Create an ssh key with no passphrase for root, and install the public key on each machine you want to backup. If you are backing up system files from remote machines, this probably means unattended root logins. Another possibility is to create a second user on the machine just for backups. Give the user a different name such as &quot;rsnapshot&quot;, but keep the UID and GID set to 0, to give root privileges. However, make logins more restrictive, either through ssh configuration, or using an alternate shell.</p>
<p>BE CAREFUL! If the private key is obtained by an attacker, they will have free run of all the systems involved. If you are unclear on how to do this, see <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1), <b>sshd</b>(1), and <b><a href="/docs/linux/man/1-ssh-keygen/">ssh-keygen</a></b>(1).</p>
<p>Backup scripts are run as the same user that rsnapshot is running as. Typically this is root. Make sure that all of your backup scripts are only writable by root, and that they don't call any other programs that aren't owned by root. If you fail to do this, anyone who can write to the backup script or any program it calls can fully take over the machine. Of course, this is not a situation unique to rsnapshot.</p>
<p>By default, rsync transfers are done using the --numeric-ids option. This means that user names and group names are ignored during transfers, but the UID/GID information is kept intact. The assumption is that the backups will be restored in the same environment they came from. Without this option, restoring backups for multiple heterogeneous servers would be unmanageable. If you are archiving snapshots with GNU tar, you may want to use the --numeric-owner parameter. Also, keep a copy of the archived system's <i>/etc/passwd</i> and <i>/etc/group</i> files handy for the UID/GID to name mapping.</p>
<p>If you remove backup points in the config file, the previously archived files under those points will permanently stay in the snapshots directory unless you remove the files yourself. If you want to conserve disk space, you will need to go into the &lt;snapshot_root&gt; directory and manually remove the files from the smallest backup level's &quot;.0&quot; directory.</p>
<p>For example, if you were previously backing up /home/ with a destination of localhost/, and alpha is your smallest backup level, you would need to do the following to reclaim that disk space:</p>

<pre>    rm -rf &lt;snapshot_root&gt;/alpha.0/localhost/home/
</pre>
<p>Please note that the other snapshots previously made of /home/ will still be using that disk space, but since the files are flushed out of alpha.0/, they will no longer be copied to the subsequent directories, and will thus be removed in due time as the rotations happen.</p> <h2>AUTHORS</h2>
<p>Mike Rubel - <b>http://www.mikerubel.org/computers/rsync_snapshots/</b></p>
<dl> 
<dt>- Created the original shell scripts on which this project is based</dt> 

</dl>
<p>Nathan Rosenquist (<b>nathan@rsnapshot.org</b>)</p>
<dl> 
<dt>- Primary author and original maintainer of rsnapshot.</dt> 

</dl>
<p>David Cantrell (<b>david@cantrell.org.uk</b>)</p>
<dl> 
<dt>- Previous maintainer of rsnapshot</dt> 
 
<dt>- Wrote the &quot;rsnapshot-diff&quot; utility</dt> 
 
<dt>- Improved how use_lazy_deletes work so slow deletes don't screw up the next backup at that backup level.</dt> 

</dl>
<p>David Keegel &lt;djk@cybersource.com.au&gt;</p>
<dl> 
<dt>- Previous rsnapshot maintainer</dt> 
 
<dt>- Fixed race condition in lock file creation, improved error reporting</dt> 
 
<dt>- Allowed remote ssh directory paths starting with &quot;~/&quot; as well as &quot;/&quot;</dt> 
 
<dt>- Fixed a number of other bugs and buglets</dt> 

</dl>
<p>Benedikt Heine &lt;bebe@bebehei.de&gt;</p>
<dl> 
<dt>- ex-maintainer of rsnapshot (2015-2017)</dt> 

</dl>
<p>Carl Wilhelm Soderstrom (<b>chrome@real-time.com</b>)</p>
<dl> 
<dt>- Created the RPM .spec file which allowed the RPM package to be built, among other things.</dt> 

</dl>
<p>Ted Zlatanov (<b>tzz@lifelogs.com</b>)</p>
<dl> 
<dt>- Added the one_fs feature, autoconf support, good advice, and much more.</dt> 

</dl>
<p>Ralf van Dooren (<b>r.vdooren@snow.nl</b>)</p>
<dl> 
<dt>- Added and maintains the rsnapshot entry in the FreeBSD ports tree.</dt> 

</dl>
<p>SlapAyoda</p>
<dl> 
<dt>- Provided access to his computer museum for software testing.</dt> 

</dl>
<p>Carl Boe (<b>boe@demog.berkeley.edu</b>)</p>
<dl> 
<dt>- Found several subtle bugs and provided fixes for them.</dt> 

</dl>
<p>Shane Leibling (<b>shane@cryptio.net</b>)</p>
<dl> 
<dt>- Fixed a compatibility bug in utils/backup_smb_share.sh</dt> 

</dl>
<p>Christoph Wegscheider (<b>christoph.wegscheider@wegi.net</b>)</p>
<dl> 
<dt>- Added (and previously maintained) the Debian rsnapshot package.</dt> 

</dl>
<p>Bharat Mediratta (<b>bharat@menalto.com</b>)</p>
<dl> 
<dt>- Improved the exclusion rules to avoid backing up the snapshot root (among other things).</dt> 

</dl>
<p>Peter Palfrader (<b>weasel@debian.org</b>)</p>
<dl> 
<dt>- Enhanced error reporting to include command line options.</dt> 

</dl>
<p>Nicolas Kaiser (<b>nikai@nikai.net</b>)</p>
<dl> 
<dt>- Fixed typos in program and man page</dt> 

</dl>
<p>Chris Petersen - (<b>http://www.forevermore.net/</b>)</p>

<p>Added cwrsync permanent-share support</p>
<p>Robert Jackson (<b>RobertJ@promedicalinc.com</b>)</p>

<p>Added use_lazy_deletes feature</p>
<p>Justin Grote (<b>justin@grote.name</b>)</p>

<p>Improved rsync error reporting code</p>
<p>Anthony Ettinger (<b>apwebdesign@yahoo.com</b>)</p>

<p>Wrote the &quot;utils/mysqlbackup.pl&quot; script</p>
<p>Sherman Boyd</p>

<p>Wrote &quot;utils/random_file_verify.sh&quot; script</p>
<p>William Bear (<b>bear@umn.edu</b>)</p>

<p>Wrote the &quot;utils/rsnapreport.pl&quot; script (pretty summary of rsync stats)</p>
<p>Eric Anderson (<b>anderson@centtech.com</b>)</p>

<p>Improvements to &quot;utils/rsnapreport.pl&quot;.</p>
<p>Alan Batie (<b>alan@batie.org</b>)</p>

<p>Bug fixes for include_conf</p>
<p>Dieter Bloms (<b>dieter@bloms.de</b>)</p>

<p>Multi-line configuration options</p>
<p>Henning Moll (<b>newsScott@gmx.de</b>)</p>

<p>stop_on_stale_lockfile</p>
<p>Ben Low (<b>ben@bdlow.net</b>)</p>

<p>Linux LVM snapshot support</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2003-2005 Nathan Rosenquist</p>
<p>Portions Copyright (C) 2002-2007 Mike Rubel, Carl Wilhelm Soderstrom, Ted Zlatanov, Carl Boe, Shane Liebling, Bharat Mediratta, Peter Palfrader, Nicolas Kaiser, David Cantrell, Chris Petersen, Robert Jackson, Justin Grote, David Keegel, Alan Batie, Dieter Bloms, Henning Moll, Ben Low, Anthony Ettinger</p>
<p>This man page is distributed under the same license as rsnapshot: the GPL (see below).</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p>
