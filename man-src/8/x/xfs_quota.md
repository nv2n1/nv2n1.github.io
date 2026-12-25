---
title: "xfs_quota(8)"
name: "xfs_quota"
section: "8"
letter: "x"
url: "/docs/linux/man/8-xfs_quota/"
description: "xfs_quota – manage use of quota on XFS filesystems"
---

<p>xfs_quota – manage use of quota on XFS filesystems</p> <h2>SYNOPSIS</h2>
<pre><code>xfs_quota [ -x ] [ -f ] [ -p
    prog ] [ -c cmd ] ... [ -d project ] ...
    [ -D projects_file ] [ -P projid_file ] [
    path ... ]
  
  xfs_quota -V</code></pre><h2>DESCRIPTION</h2>
<p><b>xfs_quota</b> is a utility for reporting and editing various aspects of filesystem quota.</p>
<p>The options to <b>xfs_quota</b> are:</p>
<dl> 
<dt><b>-c</b><i> cmd</i></dt> 
<dd><b>xfs_quota</b> commands may be run interactively (the default) or as arguments on the command line. Multiple <b>-c</b> arguments may be given. The commands are run in the sequence given, then the program exits.</dd> 
<dt><b>-p</b><i> prog</i></dt> 
<dd>Set the program name for prompts and some error messages, the default value is <b>xfs_quota</b>.</dd> 
<dt><b>-x</b></dt> 
<dd>Enable expert mode. All of the administrative commands (see the ADMINISTRATOR COMMANDS section below) which allow modifications to the quota system are available only in expert mode.</dd> 
<dt><b>-f</b></dt> 
<dd>Enable foreign filesystem mode. A limited number of user and administrative commands are available for use on some foreign (non-XFS) filesystems.</dd> 
<dt><b>-d</b><i> project</i></dt> 
<dd>Project names or numeric identifiers may be specified with this option, which restricts the output of the individual <b>xfs_quota</b> commands to the set of projects specified. Multiple <b>-d</b> arguments may be given.</dd> 
<dt><b>-D</b><i> projects_file</i></dt> 
<dd>Specify a file containing the mapping of numeric project identifiers to directory trees. <i>/etc/projects</i> as default, if this option is none.</dd> 
<dt><b>-P</b><i> projid_file</i></dt> 
<dd>Specify a file containing the mapping of numeric project identifiers to project names. <i>/etc/projid</i> as default, if this option is none.</dd> 
<dt><b>-V</b></dt> 
<dd>Prints the version number and exits.</dd>
</dl>
<p>The optional <i>path</i> argument(s) can be used to specify mount points or device files which identify XFS filesystems. The output of the individual <b>xfs_quota</b> commands will then be restricted to the set of filesystems specified.</p>
<p>This manual page is divided into two sections - firstly, information for users of filesystems with quota enabled, and the <b>xfs_quota</b> commands of interest to such users; and then information which is useful only to administrators of XFS filesystems using quota and the quota commands which allow modifications to the quota system.</p>
<p>Note that common to almost all of the individual commands described below are the options for specifying which quota types are of interest - user quota (<b>-u</b>), group quota (<b>-g</b>), and/or project quota (<b>-p</b>). Also, several commands provide options to operate on &quot;blocks used&quot; (<b>-b</b>), &quot;inodes used&quot; (<b>-i</b>), and/or &quot;realtime blocks used&quot; (<b>-r</b>).</p>
<p>Many commands also have extensive online help. Use the <b>help</b> command for more details on any command.</p> <h2>QUOTA OVERVIEW</h2>
<p>In most computing environments, disk space is not infinite. The quota subsystem provides a mechanism to control usage of disk space. Quotas can be set for each individual user on any/all of the local filesystems. The quota subsystem warns users when they exceed their allotted limit, but allows some extra space for current work (hard limit/soft limit). In addition, XFS filesystems with limit enforcement turned off can be used as an effective disk usage accounting system.</p> <h3>Users' View of Disk Quotas</h3>
<p>To most users, disk quotas are either of no concern or a fact of life that cannot be avoided. There are two possible quotas that can be imposed - a limit can be set on the amount of space a user can occupy, and there may be a limit on the number of files (inodes) they can own.</p>
<p>The <b>quota</b> command provides information on the quotas that have been set by the system administrators and current usage.</p>
<p>There are four numbers for each limit: current usage, soft limit (quota), hard limit, and time limit. The soft limit is the number of 1K-blocks (or files) that the user is expected to remain below. The hard limit cannot be exceeded. If a user's usage reaches the hard limit, further requests for space (or attempts to create a file) fail with the &quot;Quota exceeded&quot; (EDQUOT) error.</p>
<p>When a user exceeds the soft limit, the timer is enabled. Any time the quota drops below the soft limits, the timer is disabled. If the timer pops, the particular limit that has been exceeded is treated as if the hard limit has been reached, and no more resources are allocated to the user. The only way to reset this condition, short of turning off limit enforcement or increasing the limit, is to reduce usage below quota. Only the superuser (i.e. a sufficiently capable process) can set the time limits and this is done on a per filesystem basis.</p> <h3>Surviving When the Quota Limit Is Reached</h3>
<p>In most cases, the only way for a user to recover from over-quota conditions is to abort whatever activity is in progress on the filesystem that has reached its limit, remove sufficient files to bring the limit back below quota, and retry the failed program. <br/> However, if a user is in the editor and a write fails because of an over quota situation, that is not a suitable course of action. It is most likely that initially attempting to write the file has truncated its previous contents, so if the editor is aborted without correctly writing the file, not only are the recent changes lost, but possibly much, or even all, of the contents that previously existed. <br/> There are several possible safe exits for a user caught in this situation. They can use the editor shell escape command to examine their file space and remove surplus files. Alternatively, using <b><a href="/docs/linux/man/1-sh/">sh</a></b>(1), they can suspend the editor, remove some files, then resume it. A third possibility is to write the file to some other filesystem (perhaps to a file on <i>/tmp</i>) where the user's quota has not been exceeded. Then after rectifying the quota situation, the file can be moved back to the filesystem it belongs on.</p> <h3>Default Quotas</h3>
<p>The XFS quota subsystem allows a default quota to be enforced for any user, group or project which does not have a quota limit explicitly set. These limits are stored in and displayed as ID 0's limits, although they do not actually limit ID 0.</p> <h2>USER COMMANDS</h2>
<dl> 
<dt><b>print</b></dt> 
<dd>Lists all paths with devices/project identifiers. The path list can come from several places - the command line, the mount table, and the <i>/etc/projects</i> file.</dd> 
<dt><b>df</b></dt> 
<dd>See the <b>free</b> command.</dd>
</dl>
<p><b>quota</b> [ <b>-g</b> | <b>-p</b> | <b>-u</b> ] [ <b>-bir</b> ] [ <b>-hnNv</b> ] [ <b>-f</b> <i>file</i> ] [ <i>ID</i> | <i>name</i> ] ... <br/> Show individual usage and limits, for a single user <i>name</i> or numeric user <i>ID</i>. The <b>-h</b> option reports in a &quot;human-readable&quot; format similar to the <b><a href="/docs/linux/man/1-df/">df</a></b>(1) command. The <b>-n</b> option reports the numeric IDs rather than the name. The <b>-N</b> option omits the header. The <b>-v</b> option outputs verbose information. The <b>-f</b> option sends the output to <i>file</i> instead of stdout.</p>
<p><b>free</b> [ <b>-bir</b> ] [ <b>-hN</b> ] [ <b>-f</b> <i>file</i> ] <br/> Reports filesystem usage, much like the <b><a href="/docs/linux/man/1-df/">df</a></b>(1) utility. It can show usage for <b>b</b>locks, <b>i</b>node, and/or <b>r</b>ealtime block space, and shows used, free, and total available. If project quota are in use (see the DIRECTORY TREE QUOTA section below), it will also report utilisation for those projects (directory trees). The <b>-h</b> option reports in a &quot;human-readable&quot; format. The <b>-N</b> option omits the header. The <b>-f</b> option outputs the report to <i>file</i> instead of stdout.</p>
<p><b>help</b> [ <i>command</i> ] <br/> Online help for all commands, or one specific <i>command</i>.</p>
<dl> 
<dt><b>quit</b></dt> 
<dd>Exit <b>xfs_quota</b>.</dd> 
<dt><b>q</b></dt> 
<dd>See the <b>quit</b> command.</dd>
</dl> <h2>QUOTA ADMINISTRATION</h2>
<p>The XFS quota system differs to that of other filesystems in a number of ways. Most importantly, XFS considers quota information as filesystem metadata and uses journaling to provide a higher level guarantee of consistency. As such, it is administered differently, in particular:</p>
<dl> 
<dt>1.</dt> 
<dd>The <b>quotacheck</b> command has no effect on XFS filesystems. The first time quota accounting is turned on (at mount time), XFS does an automatic quotacheck internally; afterwards, the quota system will always be completely consistent until quotas are manually turned off.</dd> 
<dt>2.</dt> 
<dd>There is no need for quota file(s) in the root of the XFS filesystem.</dd> 
<dt>3.</dt> 
<dd>XFS distinguishes between quota accounting and limit enforcement. Quota accounting must be turned on at the time of mounting the XFS filesystem. However, it is possible to turn on/off limit enforcement any time quota accounting is turned on. The &quot;quota&quot; option to the <b>mount</b> command turns on both (user) quota accounting and enforcement. The &quot;uqnoenforce&quot; option must be used to turn on user accounting with limit enforcement disabled.</dd> 
<dt>4.</dt> 
<dd>Turning on quotas on the root filesystem is slightly different from the above. For Linux XFS, the quota mount flags must be passed in with the &quot;rootflags=&quot; boot parameter.</dd> 
<dt>5.</dt> 
<dd>It is useful to use the <b>state</b> to monitor the XFS quota subsystem at various stages - it can be used to see if quotas are turned on, and also to monitor the space occupied by the quota system itself..</dd> 
<dt>6.</dt> 
<dd>There is a mechanism built into <b>xfsdump</b> that allows quota limit information to be backed up for later restoration, should the need arise.</dd> 
<dt>7.</dt> 
<dd>Quota limits cannot be set before turning on quotas on.</dd> 
<dt>8.</dt> 
<dd>XFS filesystems keep quota accounting on the superuser (user ID zero), and the tool will display the superuser's usage information. However, limits are never enforced on the superuser (nor are they enforced for group and project ID zero).</dd> 
<dt>9.</dt> 
<dd>XFS filesystems perform quota accounting whether the user has quota limits or not.</dd> 
<dt>10.</dt> 
<dd>XFS supports the notion of project quota, which can be used to implement a form of directory tree quota (i.e. to restrict a directory tree to only being able to use up a component of the filesystems available space; or simply to keep track of the amount of space used, or number of inodes, within the tree).</dd>
</dl> <h2>ADMINISTRATOR COMMANDS</h2>
<p><b>path</b> [ <i>N</i> ] <br/> Lists all paths with devices/project identifiers or set the current path to the <i>N</i>th list entry (the current path is used by many of the commands described here, it identifies the filesystem toward which a command is directed). The path list can come from several places - the command line, the mount table, and the <i>/etc/projects</i> file.</p>
<p><b>report</b> [ <b>-gpu</b> ] [ <b>-bir</b> ] [ <b>-ahntlLNU</b> ] [ <b>-f</b> <i>file</i> ] <br/> Report filesystem quota information. This reports all quota usage for a filesystem, for the specified quota type (<b>u</b>/<b>g</b>/<b>p</b> and/or <b>b</b>locks/<b>i</b>nodes/<b>r</b>ealtime). It reports blocks in 1KB units by default. The <b>-h</b> option reports in a &quot;human-readable&quot; format similar to the <b><a href="/docs/linux/man/1-df/">df</a></b>(1) command. The <b>-f</b> option outputs the report to <i>file</i> instead of stdout. The <b>-a</b> option reports on all filesystems. By default, outputs the name of the user/group/project. If no name is defined for a given ID, outputs the numeric ID instead. The <b>-n</b> option outputs the numeric ID instead of the name. The <b>-L</b> and <b>-U</b> options specify lower and/or upper ID bounds to report on. If upper/lower bounds are specified, then by default only the IDs will be displayed in output; with the <b>-l</b> option, a lookup will be performed to translate these IDs to names. The <b>-N</b> option reports information without the header line. The <b>-t</b> option performs a terse report.</p>
<p><b>state</b> [ <b>-gpu</b> ] [ <b>-av</b> ] [ <b>-f</b> <i>file</i> ] <br/> Report overall quota state information. This reports on the state of quota accounting, quota enforcement, and the number of extents being used by quota metadata within the filesystem. The <b>-f</b> option outputs state information to <i>file</i> instead of stdout. The <b>-a</b> option reports state on all filesystems and not just the current path.</p>
<p><b>limit</b> [ <b>-g</b> | <b>-p</b> | <b>-u</b> ] <b>bsoft=</b><i>N</i> | <b>bhard=</b><i>N</i> | <b>isoft=</b><i>N</i> | <b>ihard=</b><i>N</i> | <b>rtbsoft=</b><i>N</i> | <b>rtbhard=</b><i>N</i> <b>-d</b> | <i>id</i> | <i>name</i> <br/> Set quota block limits (bhard/bsoft), inode count limits (ihard/isoft) and/or realtime block limits (rtbhard/rtbsoft) to N, where N is a number representing bytes or inodes. For block limits, a number with a s/b/k/m/g/t/p/e multiplication suffix as described in <b>mkfs.xfs</b>(8) is also accepted. For inode limits, no suffixes are allowed. The <b>-d</b> option (defaults) can be used to set the default value that will be used, otherwise a specific <b>u</b>ser/<b>g</b>roup/<b>p</b>roject <i>name</i> or numeric <i>id</i>entifier must be specified.</p>
<p><b>timer</b> [ <b>-g</b> | <b>-p</b> | <b>-u</b> ] [ <b>-bir</b> ] <i>value</i> [ <b>-d</b> | <i>id</i> | <i>name</i> ] <br/> Allows the quota enforcement timeout (i.e. the amount of time allowed to pass before the soft limits are enforced as the hard limits) to be modified. The current timeout setting can be displayed using the <b>state</b> command. <br/> When setting the default timer via the <b>-d</b> option, or for <b>id</b> 0, or if no argument is given after <i>value</i> the <i>value</i> argument is a number of seconds indicating the relative amount of time after soft limits are exceeded, before hard limits are enforced. <br/> When setting any other individual timer by <i>id</i> or <i>name,</i> the <i>value</i> is the number of seconds from now, at which time the hard limits will be enforced. This allows extending the grace time of an individual user who has exceeded soft limits. <br/> For <i>value,</i> units of 'minutes', 'hours', 'days', and 'weeks' are also understood (as are their abbreviations 'm', 'h', 'd', and 'w'). <br/>
</p>
<p><b>warn</b> [ <b>-g</b> | <b>-p</b> | <b>-u</b> ] [ <b>-bir</b> ] <i>value</i> <b>-d</b> | <i>id</i> | <i>name</i> <br/> Allows the quota warnings limit (i.e. the number of times a warning will be send to someone over quota) to be viewed and modified. The <b>-d</b> option (defaults) can be used to set the default time that will be used, otherwise a specific <b>u</b>ser/<b>g</b>roup/<b>p</b>roject <i>name</i> or numeric <i>id</i>entifier must be specified. <b>NOTE: this feature is not currently implemented.</b></p>
<dl> 
<dt><b>enable</b> [ <b>-gpu</b> ] [ <b>-v</b> ]</dt> 
<dd>Switches on quota enforcement for the filesystem identified by the current path. This requires the filesystem to have been mounted with quota enabled, and for accounting to be currently active. The <b>-v</b> option (verbose) displays the state after the operation has completed.</dd> 
<dt><b>disable</b> [ <b>-gpu</b> ] [ <b>-v</b> ]</dt> 
<dd>Disables quota enforcement, while leaving quota accounting active. The <b>-v</b> option (verbose) displays the state after the operation has completed.</dd> 
<dt><b>off</b> [ <b>-gpu</b> ] [ <b>-v</b> ]</dt> 
<dd>Permanently switches quota off for the filesystem identified by the current path. Quota can only be switched back on subsequently by unmounting and then mounting again.</dd> 
<dt><b>remove</b> [ <b>-gpu</b> ] [ <b>-v</b> ]</dt> 
<dd>Remove any space allocated to quota metadata from the filesystem identified by the current path. Quota must not be enabled on the filesystem, else this operation will report an error.</dd>
</dl>
<p><b>dump</b> [ <b>-g</b> | <b>-p</b> | <b>-u</b> ] [ <b>-L</b> | <b>-U</b> ] [ <b>-f</b> <i>file</i> ] <br/> Dump out quota limit information for backup utilities, either to standard output (default) or to a <i>file</i>. The <b>-L</b> and <b>-U</b> options specify lower and/or upper ID bounds to dump. This is only the limits, not the usage information, of course.</p>
<p><b>restore</b> [ <b>-g</b> | <b>-p</b> | <b>-u</b> ] [ <b>-f</b> <i>file</i> ] <br/> Restore quota limits from a backup <i>file</i>. The file must be in the format produced by the <b>dump</b> command.</p>
<p><b>quot</b> [ <b>-g</b> | <b>-p</b> | <b>-u</b> ] [ <b>-bir</b> ] [ <b>-acnv</b> ] [ <b>-f</b> <i>file</i> ] <br/> Summarize filesystem ownership, by user, group or project. This command uses a special XFS &quot;bulkstat&quot; interface to quickly scan an entire filesystem and report usage information. This command can be used even when filesystem quota are not enabled, as it is a full-filesystem scan (it may also take a long time...). The <b>-a</b> option displays information on all filesystems. The <b>-c</b> option displays a histogram instead of a report. The <b>-n</b> option displays numeric IDs rather than names. The <b>-v</b> option displays verbose information. The <b>-f</b> option send the output to <i>file</i> instead of stdout.</p>
<p><b>project</b> [ <b>-cCs</b> [ <b>-d</b> <i>depth</i> ] [ <b>-p</b> <i>path</i> ] <i>id</i> | <i>name</i> ] <br/> The <b>-c</b>, <b>-C</b>, and <b>-s</b> options allow the directory tree quota mechanism to be maintained. <b>-d</b> allows one to limit recursion level when processing project directories and <b>-p</b> allows one to specify project paths at command line ( instead of <i>/etc/projects</i> ). All options are discussed in detail below.</p> <h2>DIRECTORY TREE QUOTA</h2>
<p>The project quota mechanism in XFS can be used to implement a form of directory tree quota, where a specified directory and all of the files and subdirectories below it (i.e. a tree) can be restricted to using a subset of the available space in the filesystem.</p>
<p>A managed tree must be setup initially using the <b>-s</b> option to the <b>project</b> command. The specified project name or identifier is matched to one or more trees defined in <i>/etc/projects</i>, and these trees are then recursively descended to mark the affected inodes as being part of that tree. This process sets an inode flag and the project identifier on every file in the affected tree. Once this has been done, new files created in the tree will automatically be accounted to the tree based on their project identifier. An attempt to create a hard link to a file in the tree will only succeed if the project identifier matches the project identifier for the tree. The <b>xfs_io</b> utility can be used to set the project ID for an arbitrary file, but this can only be done by a privileged user.</p>
<p>A previously setup tree can be cleared from project quota control through use of the <b>project -C</b> option, which will recursively descend the tree, clearing the affected inodes from project quota control.</p>
<p>Finally, the <b>project -c</b> option can be used to check whether a tree is setup, it reports nothing if the tree is correct, otherwise it reports the paths of inodes which do not have the project ID of the rest of the tree, or if the inode flag is not set.</p>
<p>Option <b>-d</b> can be used to limit recursion level (-1 is infinite, 0 is top level only, 1 is first level ... ). Option <b>-p</b> adds possibility to specify project paths in command line without a need for <i>/etc/projects</i> to exist. Note that if projects file exists then it is also used.</p>
 <h2>EXAMPLES</h2>
<p>Enabling quota enforcement on an XFS filesystem (restrict a user to a set amount of space).</p>
<pre># mount -o uquota /dev/xvm/home /home
# xfs_quota -x -c 'limit bsoft=500m bhard=550m tanya' /home
# xfs_quota -x -c report /home
</pre>
<p>Enabling project quota on an XFS filesystem (restrict files in log file directories to only using 1 gigabyte of space).</p>
<pre># mount -o prjquota /dev/xvm/var /var
# echo 42:/var/log &gt;&gt; /etc/projects
# echo logfiles:42 &gt;&gt; /etc/projid
# xfs_quota -x -c 'project -s logfiles' /var
# xfs_quota -x -c 'limit -p bhard=1g logfiles' /var
</pre>
<p>Same as above without a need for configuration files.</p>
<pre># rm -f /etc/projects /etc/projid
# mount -o prjquota /dev/xvm/var /var
# xfs_quota -x -c 'project -s -p /var/log 42' /var
# xfs_quota -x -c 'limit -p bhard=1g 42' /var
</pre> <h2>CAVEATS</h2>
<p>The XFS allocation mechanism will always reserve the maximum amount of space required before proceeding with an allocation. If insufficient space for this reservation is available, due to the block quota limit being reached for example, this may result in the allocation failing even though there is sufficient space. Quota enforcement can thus sometimes happen in situations where the user is under quota and the end result of some operation would still have left the user under quota had the operation been allowed to run its course. This additional overhead is typically in the range of tens of blocks.</p>
<p>Both of these properties are unavoidable side effects of the way XFS operates, so should be kept in mind when assigning block limits.</p> <h2>BUGS</h2>
<p>Quota support for filesystems with realtime subvolumes is not yet implemented, nor is the quota warning mechanism (the Linux <b><a href="/docs/linux/man/8-warnquota/">warnquota</a></b>(8) tool can be used to provide similar functionality on that platform).</p> <h2>FILES</h2>
<dl> 
<dt><i>/etc/projects</i></dt> 
<dd>Mapping of numeric project identifiers to directories trees.</dd> 
<dt><i>/etc/projid</i></dt> 
<dd>Mapping of numeric project identifiers to project names.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-df/">df</a></b>(1), <b><a href="/docs/linux/man/1-mount/">mount</a></b>(1), <b><a href="/docs/linux/man/2-sync/">sync</a></b>(2), <b><a href="/docs/linux/man/5-projid/">projid</a></b>(5), <b><a href="/docs/linux/man/5-projects/">projects</a></b>(5). <b><a href="/docs/linux/man/5-xfs/">xfs</a></b>(5). <b><a href="/docs/linux/man/8-warnquota/">warnquota</a></b>(8),</p>
