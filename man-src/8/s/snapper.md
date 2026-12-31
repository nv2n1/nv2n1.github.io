---
title: "snapper(8)"
name: "snapper"
section: "8"
letter: "s"
url: "/docs/linux/man/8-snapper/"
description: "snapper – Command-line program for filesystem snapshot management"
---

<p>snapper – Command-line program for filesystem snapshot management</p> <h2>SYNOPSIS</h2>
<p>snapper [--global-opts] command [--command-opts] [command-arguments]</p><p>snapper {--help}</p><h2>DESCRIPTION</h2>
<p>Snapper is a command-line program for filesystem snapshot management. It can create, delete and compare snapshots and undo changes done between snapshots.</p>
<p>Snapper never modifies the content of snapshots. Thus snapper creates read-only snapshots if supported by the kernel. Supported filesystems are btrfs and ext4 (discontinued) as well as snapshots of LVM logical volumes with thin-provisioning. Some filesystems might not be supported depending on your installation.</p> <h2>CONCEPTS</h2> <h3>Configurations</h3>
<p>For each filesystem or subvolume that should be snapshotted by snapper, a configuration file is required, see <b><a href="/docs/linux/man/5-snapper-configs/">snapper-configs</a></b>(5). The setup can be done with the create-config command.</p> <h3>Snapshots</h3>
<p>Snapper distinguishes three types of snapshots.</p>
<p>pre</p>
<p>Pre snapshots should always have a corresponding post snapshot. The intention of pre/post snapshot pairs is to snapshot the filesystem before and after a modification.</p>
<p>post</p>
<p>See pre type.</p>
<p>single</p>
<p>These snapshots have no special relationship to other snapshots.</p>
<p>Note that filesystem-wise all three types are the same.</p> <h3>Snapshot Description and Userdata</h3>
<p>With each snapshot a description and some userdata can be associated. The description is a string. The userdata is a list of key-value pairs where the keys and values are strings.</p>
<p>Do not use non-ASCII characters for the snapshot description, userdata or any other strings, unless you always use the UTF-8 character encoding.</p> <h3>Automatic Snapshot Creation</h3>
<p>Next to manual snapshot creation, snapshots are also created automatically.</p>

<p>•A cronjob or systemd timer creates hourly snapshots, if TIMELINE_CREATE is enabled for a config.</p>

<p>•Certain programs like YaST and zypper create pre/post snapshot pairs when modifying the system.</p> <h3>Cleanup Algorithms</h3>
<p>Snapper provides several algorithms to clean up old snapshots. The algorithms are executed in a daily cronjob or systemd timer. This can be configured in the corresponding configurations files along with parameters for every algorithm.</p>
<p>number</p>
<p>Deletes old snapshots when a certain number of snapshots is reached.</p>
<p>timeline</p>
<p>Deletes old snapshots but keeps a number of hourly, daily, weekly, monthly and yearly snapshots.</p>
<p>empty-pre-post</p>
<p>Deletes pre/post snapshot pairs with empty diffs.</p>
<p>The number and timeline cleanup algorithms can also try to keep the space used by snapshots below a limit and the free space of the filesystem above a limit. For the first condition quota must be setup, see command setup-quota. Additional the NUMBER_LIMIT and TIMELINE_LIMIT variables in the config file must have ranges (min- and max-value). The algorithms will then make two passes:</p>

<p>1.Delete snapshots above the max-value independent of the snapshot and filesystem space.</p>

<p>2.Delete snapshots above the min-value until the limits for the snapshot and filesystem are reached.</p>
<p>The limit for the used space can be configured via the SPACE_LIMIT variable. Note: Only snapshots that have a cleanup algorithm set are taken into account when calculating the space used by snapshots. The limit for the free space can be configured via the FREE_LIMIT variable.</p> <h3>Filters</h3>
<p>Some files keep state information of the system, e.g. /etc/mtab. Such files should never be reverted. To help users, snapper allows one to ignore these files.</p>
<p>Filters are read from the files /etc/snapper/filters/*.txt and /usr/share/snapper/filters/*.txt, where for files with the same name the former location has precedence. Each line in those files specifies a pattern. When snapper computes the difference between two snapshots it ignores all files and directories matching any of those patterns by using <b><a href="/docs/linux/man/3-fnmatch/">fnmatch</a></b>(3) with the flag FNM_LEADING_DIR.</p>
<p>Note that filters do not exclude files or directories from being snapshotted. For that, use subvolumes or mount points.</p> <h2>GLOBAL OPTIONS</h2>
<p><b>-q, --quiet</b></p>
<p>Suppress normal output. Error messages will still be printed, though.</p>
<p><b>-v, --verbose</b></p>
<p>Increase verbosity.</p>
<p><b>--debug</b></p>
<p>Turn on debugging.</p>
<p><b>--utc</b></p>
<p>Display dates and times in UTC. By default, local time is used.</p>
<p><b>--iso</b></p>
<p>Display dates and times in ISO format. ISO format is always used for machine-readable outputs.</p>
<p><b>-t, --table-style </b><b></b><i>style</i></p>
<p>Specifies table style. Table style is identified by an integer number.</p>
<p><b>--abbreviate</b></p>
<p>Try to abbreviate texts in some columns so that tables fit the width of the screen.</p>
<p><b>--machine-readable </b><b></b><i>format</i></p>
<p>Specifies a machine-readable output format. Possible options are csv and json.</p>
<p><b>--csvout</b></p>
<p>Sets CSV output format. See <b>RFC 4180</b>[1] for the details, except lines end with a LF, not CR+LF.</p>
<p><b>--jsonout</b></p>
<p>Sets JSON output format.</p>
<p><b>--separator </b><b></b><i>character</i></p>
<p>Specifies the character separator for CSV output format.</p>
<p><b>--no-headers</b></p>
<p>Suppress headers for CSV output format.</p>
<p><b>-c, --config </b><b></b><i>name</i></p>
<p>Use specified configuration instead of the default configuration. The default configuration is named &quot;root&quot;.</p>
<p><b>--no-dbus</b></p>
<p>Operate without a DBus connection.</p><p>Use with caution since a running snapperd will not know about modifications made to the system.</p> <p><b>-r, --root </b><b></b><i>path</i></p>
<p>Operate on target root. Only works together with no-dbus and only for some commands.</p>
<p><b>-a, --ambit </b><b></b><i>ambit</i></p>
<p>Operate in the specified ambit. Can be used to override the ambit detection. Allowed ambits are auto, classic and transactional.</p>
<p><b>--version</b></p>
<p>Print version and exit.</p> <h2>COMMANDS</h2>
<p>Snapper provides a number of <i>commands</i>. Each command accepts the options listed in the GLOBAL OPTIONS section. These options must be specified <i>before</i> the command name. In addition, many commands have specific options, which are listed in this section. These command-specific options must be specified <i>after</i> the name of the command and <i>before</i> any of the command arguments.</p>
<p><b>help</b></p>
<p>Show short help text.</p>
<p><b>list-configs [options]</b></p>
<p>List available configurations.</p><p><b>--columns</b> <i>columns</i></p>
<p>Select columns to show separated by comma.</p><p>Possible columns are: config, subvolume.</p> <p><b>create-config [options] </b><b></b><i>subvolume</i></p>
<p>Create a new configuration for a filesystem or subvolume. For this command you will likely need the global option <b>--config</b>, see GLOBAL OPTIONS and CONCEPTS.</p><p><b>-f, --fstype</b> <i>fstype</i></p>
<p>Manually set filesystem type. Supported values are btrfs, ext4 (discontinued) and lvm. For lvm, snapper uses LVM thin-provisioned snapshots. The filesystem type on top of LVM must be provided in parentheses, e.g. lvm(xfs).</p><p>Without this option snapper tries to detect the filesystem.</p> <p><b>-t, --template</b> <i>name</i></p>
<p>Name of template for the new configuration file.</p> <p><b>delete-config</b></p>
<p>Delete a configuration for a filesystem or subvolume. For this command you will likely need to global option <b>--config</b>, see GLOBAL OPTIONS and CONCEPTS.</p>
<p><b>get-config [options]</b></p>
<p>Displays the settings of the configuration.</p><p><b>--columns</b> <i>columns</i></p>
<p>Select columns to show separated by comma.</p><p>Possible columns are: key, value.</p>
<p>Columns are not selected when JSON format is used.</p> <p><b>set-config</b> <i>configdata</i></p>
<p>Changes the settings of the configuration. The settings <i>configdata</i> are a list of key-value-pairs separated by spaces and the key and value must be separated by an equal sign, e.g. &quot;NUMBER_CLEANUP=yes NUMBER_LIMIT=10&quot;. The value of SUBVOLUME and FSTYPE cannot be changed.</p>
<p><b>list (ls) [options]</b></p>
<p>List snapshots.</p><p><b>-t, --type</b> <i>type</i></p>
<p>Selects type of snapshots to list. Possible values are all, single and pre-post.</p>
<p><b>--disable-used-space</b></p>
<p>Disable display of used space.</p><p>Calculating the used space needs some time. Thus this option can speedup the listing.</p> <p><b>-a, --all-configs</b></p>
<p>List snapshots from all configs accessible by the user.</p>
<p><b>--columns</b> <i>columns</i></p>
<p>Select columns to show separated by comma.</p><p>Possible columns are: config, subvolume, number, default, active, date, user, used-space, cleanup, description, userdata, pre-number, post-number, post-date, read-only.</p> <p>For each snapshot the output consists of several columns. Some need explanation:</p>
<p>#, Pre # and Post #</p>
<p>The number of the snapshot.</p><p>For btrfs the number can be followed by a sign. A &quot;-&quot; indicates that the snapshot is the currently mounted snapshot and a &quot;+&quot; indicates that the snapshot will be mounted next time (It is the btrfs default subvolume). If both conditions apply a &quot;*&quot; is displayed.</p> <p>Used Space</p>
<p>For btrfs the exclusive space of the btrfs quota group corresponding to the snapshot.</p><p>Display of used space is automatically disabled if not available, e.g. quota not enabled on btrfs.</p> <p><b>create [options]</b></p>
<p>Create a new snapshot.</p><p><b>-t, --type</b> <i>type</i></p>
<p>Specifies the type of the new snapshot. Possible values are single, pre and post.</p>
<p><b>--pre-number</b> <i>number</i></p>
<p>For post snapshots the number of the pre snapshot must be provided.</p>
<p><b>-p, --print-number</b></p>
<p>Print number of the created snapshot.</p>
<p><b>-d, --description</b> <i>description</i></p>
<p>Description for the snapshot.</p>
<p><b>-c, --cleanup-algorithm</b> <i>cleanup-algorithm</i></p>
<p>Set the cleanup algorithm for the snapshot.</p>
<p><b>-u, --userdata</b> <i>userdata</i></p>
<p>Set userdata for the snapshot. The key-value pairs must be separated by comma and the key and value must be separated by an equal sign, e.g. requestid=42,user=arthur.</p>
<p><b>--command</b> <i>command</i></p>
<p>Create a pre and post snapshot and run command in between.</p>
<p><b>--read-only</b></p>
<p>Create a read-only snapshot. This is the default.</p>
<p><b>--read-write</b></p>
<p>Create a read-write snapshot.</p>
<p><b>--from</b> <i>number</i></p>
<p>Create a snapshot from the snapshot with the provided number instead of snapshot 0.</p> <p><b>modify [options] </b><b></b><i>number</i></p>
<p>Modify a snapshot.</p><p><b>-d, --description</b> <i>description</i></p>
<p>New description for snapshot.</p>
<p><b>-c, --cleanup-algorithm</b> <i>cleanup-algorithm</i></p>
<p>Set the cleanup algorithm for the snapshot.</p>
<p><b>-u, --userdata</b> <i>userdata</i></p>
<p>Set userdata for the snapshot. The key-value pairs must be separated by comma and the key and value must be separated by an equal sign, e.g. requestid=42,user=arthur.</p>
<p><b>--read-only</b></p>
<p>Set the snapshot read-only.</p>
<p><b>--read-write</b></p>
<p>Set the snapshot read-write.</p>
<p><b>--default</b></p>
<p>Set the snapshot as default snapshot. Only for btrfs.</p> <p><b>delete (remove|rm) </b><b></b><i>number</i><b> | </b><b></b><i>number1-number2</i></p>
<p>Delete a snapshot or a range of snapshots.</p><p><b>-s, --sync</b></p>
<p>Sync the filesystem after deleting the snapshots. The details depend on the filesystem type.</p><p>Btrfs normally asynchronously frees space after deleting snapshots. With this option snapper will wait until the space once used by the deleted snapshots is actually available again.</p> <p>Snapshot 0 cannot be deleted. For btrfs the currently mounted snapshot and the snapshot that will be mounted next time (the btrfs default subvolume) can also not be deleted.</p> <p><b>mount </b><b></b><i>number</i></p>
<p>Mount a snapshot. Not required for all filesystem types.</p>
<p><b>umount </b><b></b><i>number</i></p>
<p>Unmount a snapshot. Not required for all filesystem types.</p>
<p><b>status [options] </b><b></b><i>number1</i><b>..</b><b></b><i>number2</i></p>
<p>Compare the snapshots <i>number1</i> and <i>number2</i>. This will show a list of files and directories that have been created, modified or deleted in the time between the two snapshots have been made.</p><p><b>-o, --output</b> <i>file</i></p>
<p>Write output to file <i>file</i>.</p>
<p>The output consists of a string encoding the status followed by the filename. The characters of the status string are:</p>

<p>1.A &quot;+&quot; means the file was created, a &quot;-&quot; means the file was deleted. A &quot;c&quot; means the content of the file has changed and a &quot;t&quot; means the type of the file has changed (e.g. from regular file to directory).</p>

<p>2.A &quot;p&quot; means the permissions are have changed.</p>

<p>3.An &quot;u&quot; means the user ownership has changed.</p>

<p>4.A &quot;g&quot; means the group ownership has changed.</p>

<p>5.A &quot;x&quot; means the extended attribute information has changed.</p>

<p>6.An &quot;a&quot; means the ACL information has changed.</p>
<p>If there is no change a &quot;.&quot; is outputted.</p> <p><b>diff [options] </b><b></b><i>number1</i><b>..</b><b></b><i>number2</i><b> [files]</b></p>
<p>Compare the snapshots <i>number1</i> and <i>number2</i>. This will show a diff of the content of files and directories that have been created, modified or deleted in the time between the two snapshots have been made.</p><p><b>-i, --input</b> <i>file</i></p>
<p>Read files to diff from file <i>file</i>.</p>
<p><b>--diff-cmd</b> <i>command</i></p>
<p>Command used for comparing files. The default is /usr/bin/diff --new-file --unified. The two files to compare are passed as parameters to the command.</p>
<p><b>-x, --extensions</b> <i>options</i></p>
<p>Extra options passed to the diff command.</p> <p><b>undochange [options] </b><b></b><i>number1</i><b>..</b><b></b><i>number2</i><b> [files]</b></p>
<p>Undo changes done between snapshot <i>number1</i> and <i>number2</i>.</p><p><b>-i, --input</b> <i>file</i></p>
<p>Read files for which to undo changes from file <i>file</i>.</p> <p><b>rollback [options] [</b><b></b><i>number</i><b>]</b></p>
<p>Creates two new snapshots and sets the default subvolume. Per default the system boots from the default subvolume of the root filesystem. The exact actions depend on whether a number is provided or not:</p>
<p>•Without a number, a first read-only snapshot of the default subvolume is created. A second read-write snapshot of the current system is created. The system is set to boot from the second snapshot.</p>

<p>•With a number, a first read-only snapshot of the current system is created. A second read-write snapshot is created of <i>number</i>. The system is set to boot from the second snapshot.</p>
<p>Rollback is only supported with btrfs and requires a properly configured system.</p>
<p><b>-p, --print-number</b></p>
<p>Print number of the second created snapshot.</p>
<p><b>-d, --description</b> <i>description</i></p>
<p>Description for the snapshot.</p>
<p><b>-c, --cleanup-algorithm</b> <i>cleanup-algorithm</i></p>
<p>Set the cleanup algorithm for the snapshot.</p>
<p><b>-u, --userdata</b> <i>userdata</i></p>
<p>Set userdata for the snapshot. The key-value pairs must be separated by comma and the key and value must be separated by an equal sign, e.g. requestid=42,user=arthur.</p>
<p>The rollback command also sets the description, the cleanup algorithm and some userdata unless the values are specified on the command line. This will automate cleanup of snapshots created by rollbacks.</p>
<p>In other ambits than classic the rollback command does what is required to do a rollback. Anyway it is recommended to use specific programs in that case.</p> <p><b>setup-quota</b></p>
<p>Sets up quota. Currently only supported with btrfs.</p>
<p><b>cleanup [options] </b><b></b><i>cleanup-algorithm</i></p>
<p>Run the cleanup algorithm <i>cleanup-algorithm</i>. Currently implemented cleanup algorithms are number, timeline and empty-pre-post. To run all cleanup algorithms, all can be provided as cleanup-algorithm.</p><p><b>--path</b> <i>path</i></p>
<p>Cleanup all configs affecting path. Only useful for btrfs.</p>
<p><b>--free-space</b> <i>free-space</i></p>
<p>Try to make free-space available. Only useful for btrfs.</p> <p><b>xadiff </b><b></b><i>number1</i><b>..</b><b></b><i>number2</i><b> [files]</b></p>
<p>Compare the extended attributes between snapshot <i>number1</i> and <i>number2</i>. See examples below:</p>
<p>•+:user.foo for created attributes</p>

<p>•-:user.bar for removed attributes</p>

<p>•-+:security.selinux for modified attributes</p> <h2>PERMISSIONS</h2>
<p>Non-root users can be allowed to use a configuration by setting ALLOW_USERS or ALLOW_GROUPS in the config file. For all operations to work, the user must also be able to read and access the .snapshots directory inside the subvolume. The .snapshots directory must be owned by root and must not be writable by anybody else.</p>
<p>Here are some methods how to achieve that:</p>

<p>•Make the directory accessible for everyone:</p><p><b>chmod a+rx .snapshots</b></p> 
<p>•Make the directory accessible for a group the user belongs to, e.g.:</p><p><b>chown :users .snapshots</b></p> 
<p>•Make the directory accessible for the user using ACLs, e.g.:</p><p><b>setfacl -m u:tux:rx .snapshots</b></p> <p>The last method can be performed by snapper, see the SYNC_ACL setting in <b><a href="/docs/linux/man/5-snapper-configs/">snapper-configs</a></b>(5).</p> <h2>PLUGINS</h2>
<p>snapper can execute external scripts after certain actions. Scripts have to be placed in /usr/lib/snapper/plugins. The name has to start with a digit, execution order is alphabetical.</p>
<p>The first argument of a script is the action snapper executed. The following actions are defined:</p>
<p><b>create-config-pre </b><b></b><i>subvolume</i><b> </b><b></b><i>fstype</i></p>
<p>Executed before a new config is created</p>
<p><b>create-config-post </b><b></b><i>subvolume</i><b> </b><b></b><i>fstype</i></p>
<p>Executed after a new config was created</p>
<p><b>delete-config-pre </b><b></b><i>subvolume</i><b> </b><b></b><i>fstype</i></p>
<p>Executed before a config is deleted</p>
<p><b>delete-config-post </b><b></b><i>subvolume</i><b> </b><b></b><i>fstype</i></p>
<p>Executed after a config was deleted</p>
<p><b>create-snapshot-pre </b><b></b><i>subvolume</i><b> </b><b></b><i>fstype</i><b> </b><b></b><i>snapshot-number</i></p>
<p>Executed before a new snapshot is created</p>
<p><b>create-snapshot-post </b><b></b><i>subvolume</i><b> </b><b></b><i>fstype</i><b> </b><b></b><i>snapshot-number</i></p>
<p>Executed after a new snapshot was created</p>
<p><b>modify-snapshot-pre </b><b></b><i>subvolume</i><b> </b><b></b><i>fstype</i><b> </b><b></b><i>snapshot-number</i></p>
<p>Executed before a snapshot is modified</p>
<p><b>modify-snapshot-post </b><b></b><i>subvolume</i><b> </b><b></b><i>fstype</i><b> </b><b></b><i>snapshot-number</i></p>
<p>Executed after a snapshot was modified</p>
<p><b>delete-snapshot-pre </b><b></b><i>subvolume</i><b> </b><b></b><i>fstype</i><b> </b><b></b><i>snapshot-number</i></p>
<p>Executed before a snapshot is removed</p>
<p><b>delete-snapshot-post </b><b></b><i>subvolume</i><b> </b><b></b><i>fstype</i><b> </b><b></b><i>snapshot-number</i></p>
<p>Executed after a snapshot was removed</p>
<p><b>set-default-snapshot-pre </b><b></b><i>subvolume</i><b> </b><b></b><i>fstype</i><b> </b><b></b><i>snapshot-number</i></p>
<p>Executed before the default snapshot is changed</p>
<p><b>set-default-snapshot-post </b><b></b><i>subvolume</i><b> </b><b></b><i>fstype</i><b> </b><b></b><i>snapshot-number</i></p>
<p>Executed after the default snapshot was changed</p>
<p><b>rollback-post </b><b></b><i>subvolume</i><b> </b><b></b><i>fstype</i><b> </b><b></b><i>old-snapshot-number</i><b> </b><b></b><i>new-snapshot-number</i></p>
<p>Executed after a rollback was done</p>
<p>More actions and arguments can be added any time. Using snapper in the plugins is not allowed.</p>
<p>It is undefined whether the plugins are called from the client (snapper) or server (snapperd).</p> <h2>FILES</h2>
<p>/etc/default/snapper</p>
<p>Global configuration file.</p>
<p>/etc/snapper/configs</p>
<p>Directory containing configuration files.</p>
<p>/etc/snapper/config-templates</p>
<p>Directory containing configuration templates.</p>
<p>/usr/share/snapper/config-templates</p>
<p>Fallback directory containing configuration templates.</p>
<p>/etc/snapper/filters/*.txt</p>
<p>Filter files.</p>
<p>/usr/share/snapper/filters/*.txt</p>
<p>Fallback filter files.</p>
<p>/var/log/snapper.log</p>
<p>Logfile. Please include this file in bug reports.</p> <h2>NOTES</h2>
<p>There is no mechanism to ensure consistency of the files while a snapshot it made. E.g. the files of a database can be inconsistent while the database is running.</p>
<p>Consistency after undochange is not guaranteed. E.g. when the creation of a user is undone, there might still exist files from that user.</p>
<p>Support for individual filesystems, rollback and extended attributes are compile-time options and may not be available.</p> <h2>HOMEPAGE</h2>
<p><b>http://snapper.io/</b></p> <h2>AUTHORS</h2>
<p>Arvin Schnell &lt;aschnell@suse.com&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-snapper-configs/">snapper-configs</a></b>(5), <b>snapper-zypp-plugin</b>(8), <b><a href="/docs/linux/man/8-pam_snapper/">pam_snapper</a></b>(8), <b><a href="/docs/linux/man/8-btrfs/">btrfs</a></b>(8), <b><a href="/docs/linux/man/8-lvm/">lvm</a></b>(8), <b><a href="/docs/linux/man/5-attr/">attr</a></b>(5), <b><a href="/docs/linux/man/5-acl/">acl</a></b>(5)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>RFC 4180</dd>
</dl>
<p>https://tools.ietf.org/html/rfc4180</p>
