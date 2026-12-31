---
title: "criu(8)"
name: "criu"
section: "8"
letter: "c"
url: "/docs/linux/man/8-criu/"
description: "NAME criu – checkpoint/restore in userspace"
---

<p> <br/> <br/> <b>NAME</b> <br/> criu - checkpoint/restore in userspace</p>
<p> <br/> <br/> <b>SYNOPSIS</b></p>
<p><b>criu</b> <i>command</i> [<i>option</i> ...]</p>
<p> <br/> <br/> <b>DESCRIPTION</b></p>
<p><b>criu</b> is a tool for checkpointing and restoring running applications. It does this by saving their state as a collection of files (see the <b>dump</b> command) and creating equivalent processes from those files (see the <b>restore</b> command). The restore operation can be performed at a later time, on a different system, or both.</p>
<p> <br/> <br/> <b>OPTIONS</b></p>
<p>Most of the long flags can be prefixed with <b>no-</b> to negate the option (example: <b>--display-stats</b> and <b>--no-display-stats</b>).</p>
<p> <br/> <br/> <b>Common options</b></p>
<p>Common options are applicable to any <i>command</i>.</p>
<p><b>-v</b>[<b>v</b>...], <b>--verbosity</b></p>
<p>Increase verbosity up from the default level. In case of short option, multiple <b>v</b> can be used, each increasing verbosity by one.</p>
<p><b>-v</b><i>num</i>, <b>--verbosity=</b><i>num</i></p>
<p>Set verbosity level to <i>num</i>. The higher the level, the more output is produced.</p><p>The following levels are available:</p>

<p>•<b>-v0</b> no output;</p>

<p>•<b>-v1</b> only errors;</p>

<p>•<b>-v2</b> above plus warnings (this is the default level);</p>

<p>•<b>-v3</b> above plus information messages and timestamps;</p>

<p>•<b>-v4</b> above plus lots of debug.</p> <p><b>--config</b> <i>file</i></p>
<p>Pass a specific configuration file to criu.</p>
<p><b>--no-default-config</b></p>
<p>Disable parsing of default configuration files.</p>
<p><b>--pidfile</b> <i>file</i></p>
<p>Write root task, service or page-server pid into a <i>file</i>.</p>
<p><b>-o</b>, <b>--log-file</b> <i>file</i></p>
<p>Write logging messages to a <i>file</i>.</p>
<p><b>--display-stats</b></p>
<p>During dump, as well as during restore, <b>criu</b> collects some statistics, like the time required to dump or restore the process, or the number of pages dumped or restored. This information is always saved to the <b>stats-dump</b> and <b>stats-restore</b> files, and can be shown using <b>crit</b>(1). The option <b>--display-stats</b> prints out this information on the console at the end of a dump or restore operation.</p>
<p><b>-D</b>, <b>--images-dir</b> <i>path</i></p>
<p>Use <i>path</i> as a base directory where to look for sets of image files.</p>
<p><b>--stream</b></p>
<p>dump/restore images using criu-image-streamer. See <b>https://github.com/checkpoint-restore/criu-image-streamer</b> for detailed usage.</p>
<p><b>--prev-images-dir</b> <i>path</i></p>
<p>Use <i>path</i> as a parent directory where to look for sets of image files. This option makes sense in case of incremental dumps.</p>
<p><b>-W</b>, <b>--work-dir</b> <i>dir</i></p>
<p>Use directory <i>dir</i> for putting logs, pidfiles and statistics. If not specified, <i>path</i> from <b>-D</b> option is taken.</p>
<p><b>--close</b> <i>fd</i></p>
<p>Close file descriptor <i>fd</i> before performing any actions.</p>
<p><b>-L</b>, <b>--libdir</b> <i>path</i></p>
<p>Path to plugins directory.</p>
<p><b>--enable-fs</b> [<i>fs</i>[,<i>fs</i>...]]</p>
<p>Specify a comma-separated list of filesystem names that should be auto-detected. The value <i>all</i> enables auto-detection for all filesystems.</p><p>Note: This option is not safe, use at your own risk. Auto-detecting a filesystem mount assumes that the mountpoint can be restored with <b>mount(src, mountpoint, flags, options)</b>. When used, <b>dump</b> is expected to always succeed if a mountpoint is to be auto-detected, however <b>restore</b> may fail (or do something wrong) if the assumption for restore logic is incorrect. This option is not compatible with <b>--external</b> <b>dev</b>.</p> <p><b>--action-script</b> <i>script</i></p>
<p>Add an external action script to be executed at certain stages. The environment variable <b>CRTOOLS_SCRIPT_ACTION</b> is available to the script to find out which action is being executed, and its value can be one of the following:</p><p><b>pre-dump</b></p>
<p>run prior to beginning a <b>dump</b></p>
<p><b>post-dump</b></p>
<p>run upon <b>dump</b> completion</p>
<p><b>pre-restore</b></p>
<p>run prior to beginning a <b>restore</b></p>
<p><b>post-restore</b></p>
<p>run upon <b>restore</b> completion</p>
<p><b>pre-resume</b></p>
<p>run when all processes and resources are restored but tasks are stopped waiting for final kick to run. Must not fail.</p>
<p><b>post-resume</b></p>
<p>called at the very end, when everything is restored and processes were resumed</p>
<p><b>network-lock</b></p>
<p>run to lock network in a target network namespace</p>
<p><b>network-unlock</b></p>
<p>run to unlock network in a target network namespace</p>
<p><b>setup-namespaces</b></p>
<p>run once root task has just been created with required namespaces. Note it is an early stage of restore, when nothing is restored yet, except for namespaces themselves</p>
<p><b>post-setup-namespaces</b></p>
<p>called after the namespaces are configured</p>
<p><b>orphan-pts-master</b></p>
<p>called after master pty is opened and unlocked. This hook can be used only in the RPC mode, and the notification message contains a file descriptor for the master pty</p>
<p><b>query-ext-files</b></p>
<p>called after the process tree is stopped and network is locked. This hook is used only in the RPC mode. The notification reply contains file ids to be added to external file list (may be empty).</p> <p><b>--unprivileged</b></p>
<p>This option tells <b>criu</b> to accept the limitations when running as non-root. Running as non-root requires <b>criu</b> at least to have <b>CAP_SYS_ADMIN</b> or <b>CAP_CHECKPOINT_RESTORE</b>. For details about running <b>criu</b> as non-root please consult the <b>NON-ROOT</b> section.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Print program version and exit.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Print some help and exit.</p>
<p> <br/> <br/> <b>pre-dump</b></p>
<p>Performs the pre-dump procedure, during which <b>criu</b> creates a snapshot of memory changes since the previous <b>pre-dump</b>. Note that during this <b>criu</b> also creates the fsnotify cache which speeds up the <b>restore</b> procedure. <b>pre-dump</b> requires at least <b>-t</b> option (see <b>dump</b> below). In addition, <b>page-server</b> options may be specified.</p>
<p><b>--track-mem</b></p>
<p>Turn on memory changes tracker in the kernel. If the option is not passed the memory tracker get turned on implicitly.</p>
<p><b>--pre-dump-mode</b>=<i>mode</i></p>
<p>There are two <i>mode</i> to operate pre-dump algorithm. The <i>splice</i> mode is parasite based, whereas <i>read</i> mode is based on process_vm_readv syscall. The <i>read</i> mode incurs reduced frozen time and reduced memory pressure as compared to <i>splice</i> mode. Default is <i>splice</i> mode.</p>
<p> <br/> <br/> <b>dump</b></p>
<p>Performs a checkpoint procedure.</p>
<p><b>-t</b>, <b>--tree</b> <i>pid</i></p>
<p>Checkpoint the whole process tree starting from <i>pid</i>.</p>
<p><b>-R</b>, <b>--leave-running</b></p>
<p>Leave tasks in running state after checkpoint, instead of killing. This option is pretty dangerous and should be used only if you understand what you are doing.</p><p>Note if task is about to run after been checkpointed, it can modify TCP connections, delete files and do other dangerous actions. Therefore, <b>criu</b> can not guarantee that the next <b>restore</b> action will succeed. Most likely if this option is used, at least the file system snapshot must be made with the help of <b>post-dump</b> action script.</p>
<p>In other words, do not use it unless really needed.</p> <p><b>-s</b>, <b>--leave-stopped</b></p>
<p>Leave tasks in stopped state after checkpoint, instead of killing.</p>
<p><b>--external</b> <i>type</i><b>[</b><i>id</i><b>]:</b><i>value</i></p>
<p>Dump an instance of an external resource. The generic syntax is <i>type</i> of resource, followed by resource <i>id</i> (enclosed in literal square brackets), and optional <i>value</i> (prepended by a literal colon). The following resource types are currently supported: <b>mnt</b>, <b>dev</b>, <b>file</b>, <b>tty</b>, <b>unix</b>. Syntax depends on type. Note to restore external resources, either <b>--external</b> or <b>--inherit-fd</b> is used, depending on resource type.</p>
<p><b>--external</b> <b>mnt[</b><i>mountpoint</i><b>]:</b><i>name</i></p>
<p>Dump an external bind mount referenced by <i>mountpoint</i>, saving it to image under the identifier <i>name</i>.</p>
<p><b>--external</b> <b>mnt[]:</b><i>flags</i></p>
<p>Dump all external bind mounts, autodetecting those. Optional <i>flags</i> can contain <b>m</b> to also dump external master mounts, <b>s</b> to also dump external shared mounts (default behavior is to abort dumping if such mounts are found). If <i>flags</i> are not provided, colon is optional.</p>
<p><b>--external</b> <b>dev[</b><i>major</i><b>/</b><i>minor</i><b>]:</b><i>name</i></p>
<p>Allow to dump a mount namespace having a real block device mounted. A block device is identified by its <i>major</i> and <i>minor</i> numbers, and <b>criu</b> saves its information to image under the identifier <i>name</i>.</p>
<p><b>--external</b> <b>file[</b><i>mnt_id</i><b>:</b><i>inode</i><b>]</b></p>
<p>Dump an external file, i.e. an opened file that is can not be resolved from the current mount namespace, which can not be dumped without using this option. The file is identified by <i>mnt_id</i> (a field obtained from <b>/proc/</b><i>pid</i><b>/fdinfo/</b><i>N</i>) and <i>inode</i> (as returned by <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2)).</p>
<p><b>--external</b> <b>tty[</b><i>rdev</i><b>:</b><i>dev</i><b>]</b></p>
<p>Dump an external TTY, identified by <b>st_rdev</b> and <b>st_dev</b> fields returned by <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2).</p>
<p><b>--external</b> <b>unix[</b><i>id</i><b>]</b></p>
<p>Tell <b>criu</b> that one end of a pair of UNIX sockets (created by <b><a href="/docs/linux/man/2-socketpair/">socketpair</a></b>(2)) with the given <i>id</i> is OK to be disconnected.</p>
<p><b>--external</b> <b>net[</b><i>inode</i><b>]:</b><i>name</i></p>
<p>Mark a network namespace as external and do not include it in the checkpoint. The label <i>name</i> can be used with <b>--inherit-fd</b> during restore to specify a file descriptor to a preconfigured network namespace.</p>
<p><b>--external</b> <b>pid[</b><i>inode</i><b>]:</b><i>name</i></p>
<p>Mark a PID namespace as external. This can be later used to restore a process into an existing PID namespace. The label <i>name</i> can be used to assign another PID namespace during restore with the help of <b>--inherit-fd</b>.</p>
<p><b>--freeze-cgroup</b></p>
<p>Use cgroup freezer to collect processes.</p>
<p><b>--manage-cgroups</b></p>
<p>Collect cgroups into the image thus they gonna be restored then. Without this option, <b>criu</b> will not save cgroups configuration associated with a task.</p>
<p><b>--cgroup-props</b> <i>spec</i></p>
<p>Specify controllers and their properties to be saved into the image file. <b>criu</b> predefines specifications for common controllers, but since the kernel can add new controllers and modify their properties, there should be a way to specify ones matched the kernel.</p><p><i>spec</i> argument describes the controller and properties specification in a simplified YAML form:</p>
 <pre>&quot;c1&quot;:
 - &quot;strategy&quot;: &quot;merge&quot;
 - &quot;properties&quot;: [&quot;a&quot;, &quot;b&quot;]
&quot;c2&quot;:
 - &quot;strategy&quot;: &quot;replace&quot;
 - &quot;properties&quot;: [&quot;c&quot;, &quot;d&quot;]</pre> <p>where <i>c1</i> and <i>c2</i> are controllers names, and <i>a</i>, <i>b</i>, <i>c</i>, <i>d</i> are their properties.</p>
<p>Note the format: double quotes, spaces and new lines are required. The <i>strategy</i> specifies what to do if a controller specified already exists as a built-in one: <b>criu</b> can either <b>merge</b> or <b>replace</b> such.</p>
<p>For example, the command line for the above example should look like this:</p>
 <pre>--cgroup-props &quot;\&quot;c1\&quot;:\n - \&quot;strategy\&quot;: \&quot;merge\&quot;\n - \&quot;properties\&quot;: [\&quot;a\&quot;, \&quot;b\&quot;]\n \&quot;c2\&quot;:\n - \&quot;strategy\&quot;: \&quot;replace\&quot;\n - \&quot;properties\&quot;: [\&quot;c\&quot;, \&quot;d\&quot;]&quot;</pre> <p><b>--cgroup-props-file</b> <i>file</i></p>
<p>Same as <b>--cgroup-props</b>, except the specification is read from the <i>file</i>.</p>
<p><b>--cgroup-dump-controller</b> <i>name</i></p>
<p>Dump a controller with <i>name</i> only, skipping anything else that was discovered automatically (usually via <b>/proc</b>). This option is useful when one needs <b>criu</b> to skip some controllers.</p>
<p><b>--cgroup-yard</b> <i>path</i></p>
<p>Instead of trying to mount cgroups in CRIU, provide a path to a directory with already created cgroup yard. Useful if you don’t want to grant CAP_SYS_ADMIN to CRIU. For every cgroup mount there should be exactly one directory. If there is only one controller in this mount, the dir’s name should be just the name of the controller. If there are multiple controllers comounted, the directory name should have them be separated by a comma.</p><p>For example, if <b>/proc/cgroups</b> looks like this:</p>
 <pre>#subsys_name hierarchy num_cgroups enabled
cpu          1         1           1
devices      2         2           1
freezer      2         2           1</pre> <p>then you can create the cgroup yard by the following commands:</p>
 <pre>mkdir private_yard
cd private_yard
mkdir cpu
mount -t cgroup -o cpu none cpu
mkdir devices,freezer
mount -t cgroup -o devices,freezer none devices,freezer</pre> <p><b>--tcp-established</b></p>
<p>Checkpoint established TCP connections.</p>
<p><b>--tcp-close</b></p>
<p>Don’t dump the state of, or block, established tcp connections (including the connection is once established but now closed). This is useful when tcp connections are not going to be restored.</p>
<p><b>--skip-in-flight</b></p>
<p>This option skips in-flight TCP connections. If any TCP connections that are not yet completely established are found, <b>criu</b> ignores these connections, rather than errors out. The TCP stack on the client side is expected to handle the re-connect gracefully.</p>
<p><b>--evasive-devices</b></p>
<p>Use any path to a device file if the original one is inaccessible.</p>
<p><b>--page-server</b></p>
<p>Send pages to a page server (see the <b>page-server</b> command).</p>
<p><b>--force-irmap</b></p>
<p>Force resolving names for inotify and fsnotify watches.</p>
<p><b>--auto-dedup</b></p>
<p>Deduplicate &quot;old&quot; data in pages images of previous <b>dump</b>. This option implies incremental <b>dump</b> mode (see the <b>pre-dump</b> command).</p>
<p><b>-l</b>, <b>--file-locks</b></p>
<p>Dump file locks. It is necessary to make sure that all file lock users are taken into dump, so it is only safe to use this for enclosed containers where locks are not held by any processes outside of dumped process tree.</p>
<p><b>--link-remap</b></p>
<p>Allows to link unlinked files back, if possible (modifies filesystem during <b>restore</b>).</p>
<p><b>--timeout</b> <i>number</i></p>
<p>Set a time limit in seconds for collecting tasks during the dump operation. The timeout is 10 seconds by default.</p>
<p><b>--ghost-limit</b> <i>size</i></p>
<p>Set the maximum size of deleted file to be carried inside image. By default, up to 1M file is allowed. Using this option allows to not put big deleted files inside images. Argument <i>size</i> may be postfixed with a <b>K</b>, <b>M</b> or <b>G</b>, which stands for kilo-, mega, and gigabytes, accordingly.</p>
<p><b>--ghost-fiemap</b></p>
<p>Enable an optimization based on fiemap ioctl that can reduce the number of system calls used when checkpointing highly sparse ghost files. This option is enabled by default, and it can be disabled with <b>--no-ghost-fiemap</b>. An automatic fallback to SEEK_HOLE/SEEK_DATA is used when fiemap is not supported.</p>
<p><b>-j</b>, <b>--shell-job</b></p>
<p>Allow one to dump shell jobs. This implies the restored task will inherit session and process group ID from the <b>criu</b> itself. This option also allows to migrate a single external tty connection, to migrate applications like <b>top</b>. If used with <b>dump</b> command, it must be specified with <b>restore</b> as well.</p>
<p><b>--cpu-cap</b> [<i>cap</i>[,<i>cap</i>...]]</p>
<p>Specify CPU capabilities to write to an image file. The argument is a comma-separated list of:</p>
<p>•<b>none</b> to ignore capabilities at all; the image will not be produced on dump, neither any check performed on restore;</p>

<p>•<b>fpu</b> to check if FPU module is compatible;</p>

<p>•<b>ins</b> to check if CPU supports all instructions required;</p>

<p>•<b>cpu</b> to check if CPU capabilities are exactly matching;</p>

<p>•<b>all</b> for all above set.</p>
<p>By default the option is set to <b>fpu</b> and <b>ins</b>.</p> <p><b>--cgroup-root</b> [<i>controller</i>:]/<i>newroot</i></p>
<p>Change the root for the controller that will be dumped. By default, <b>criu</b> simply dumps everything below where any of the tasks live. However, if a container moves all of its tasks into a cgroup directory below the container engine’s default directory for tasks, permissions will not be preserved on the upper directories with no tasks in them, which may cause problems.</p>
<p><b>--lazy-pages</b></p>
<p>Perform the dump procedure without writing memory pages into the image files and prepare to service page requests over the network. When <b>dump</b> runs in this mode it presumes that <b>lazy-pages</b> daemon will connect to it and fetch memory pages to lazily inject them into the restored process address space. This option is intended for post-copy (lazy) migration and should be used in conjunction with <b>restore</b> with appropriate options.</p>
<p><b>--file-validation</b> [<i>mode</i>]</p>
<p>Set the method to be used to validate open files. Validation is done to ensure that the version of the file being restored is the same version when it was dumped.</p><p>The <i>mode</i> may be one of the following:</p>
<p><b>filesize</b></p>
<p>To explicitly use only the file size check all the time. This is the fastest and least intensive check.</p>
<p><b>buildid</b></p>
<p>To validate ELF files with their build-ID. If the build-ID cannot be obtained, <i>chksm-first</i> method will be used. This is the default if mode is unspecified.</p> <p><b>--network-lock</b> [<i>mode</i>]</p>
<p>Set the method to be used for network locking/unlocking. Locking is done to ensure that tcp packets are dropped between dump and restore. This is done to avoid the kernel sending RST when a packet arrives destined for the dumped process.</p><p>The <i>mode</i> may be one of the following:</p>
<p><b>iptables</b></p>
<p>Use iptables rules to drop the packets. This is the default if <i>mode</i> is not specified.</p>
<p><b>nftables</b></p>
<p>Use nftables rules to drop the packets.</p>
<p><b>skip</b></p>
<p>Don’t lock the network. If <b>--tcp-close</b> is not used, the network must be locked externally to allow CRIU to dump TCP connections.</p> <p><b>--allow-uprobes</b></p>
<p>Allow dumping when uprobes vma is present. When used on dump, this option is required on restore as well.</p> <pre>A uprobes vma is automatically created by the kernel once a uprobe is
triggered. This mapping is not removed even once the uprobe is deleted. So,
even if a process once had uprobes attached to it, and they're removed by
the time the process is dumped, this option is still required because criu
has no way of knowing whether there are active uprobes or not.</pre>  <pre>When using this option on restore, make sure the uprobes (if any) active on
the dumped processes are still active. Otherwise, when execution reaches
a uprobe'd location in any of the restored processes, that process will be
sent a SIGTRAP.</pre>  <pre>As an example, say a uprobe is set at function foo in the executable of the
process p_bar. Whenever execution in p_bar reaches function foo, the uprobe
is triggered. If the uprobe has been triggered at least once, then the kernel
will have created the uprobes vma. To dump p_bar, this option is
necessary. After dumping, say the uprobe is deleted. Now, on restoring with
this option, once execution reaches function foo, SIGTRAP will be sent to
the restored p_bar. Unless it has a signal handler installed for SIGTRAP,
it will be terminated and core dumped.</pre> <p> <br/> <br/> <b>restore</b></p>
<p>Restores previously checkpointed processes.</p>
<p><b>--inherit-fd</b> <b>fd[</b><i>N</i><b>]:</b><i>resource</i></p>
<p>Inherit a file descriptor. This option lets <b>criu</b> use an already opened file descriptor <i>N</i> for restoring a file identified by <i>resource</i>. This option can be used to restore an external resource dumped with the help of <b>--external</b> <b>file</b>, <b>tty</b>, <b>pid</b> and <b>unix</b> options.</p><p>The <i>resource</i> argument can be one of the following:</p>

<p>•<b>tty[</b><i>rdev</i><b>:</b><i>dev</i><b>]</b></p>

<p>•<b>pipe[</b><i>inode</i><b>]</b></p>

<p>•<b>socket[</b><i>inode</i>*]*</p>

<p>•<b>file[</b><i>mnt_id</i><b>:</b><i>inode</i><b>]</b></p>

<p>•<i>path/to/file</i></p>
<p>Note that square brackets used in this option arguments are literals and usually need to be escaped from shell.</p> <p><b>-d</b>, <b>--restore-detached</b></p>
<p>Detach <b>criu</b> itself once restore is complete.</p>
<p><b>-s</b>, <b>--leave-stopped</b></p>
<p>Leave tasks in stopped state after restore (rather than resuming their execution).</p>
<p><b>-S</b>, <b>--restore-sibling</b></p>
<p>Restore root task as a sibling (makes sense only with <b>--restore-detached</b>).</p>
<p><b>--log-pid</b></p>
<p>Write separate logging files per each pid.</p>
<p><b>-r</b>, <b>--root</b> <i>path</i></p>
<p>Change the root filesystem to <i>path</i> (when run in a mount namespace). This option is required to restore a mount namespace. The directory <i>path</i> must be a mount point and its parent must not be overmounted.</p>
<p><b>--external</b> <i>type</i><b>[</b><i>id</i><b>]:</b><i>value</i></p>
<p>Restore an instance of an external resource. The generic syntax is <i>type</i> of resource, followed by resource <i>id</i> (enclosed in literal square brackets), and optional <i>value</i> (prepended by a literal colon). The following resource types are currently supported: <b>mnt</b>, <b>dev</b>, <b>veth</b>, <b>macvlan</b>. Syntax depends on type. Note to restore external resources dealing with opened file descriptors (such as dumped with the help of <b>--external</b> <b>file</b>, <b>tty</b>, and <b>unix</b> options), option <b>--inherit-fd</b> should be used.</p>
<p><b>--external</b> <b>mnt[</b><i>name</i><b>]:</b><i>mountpoint</i></p>
<p>Restore an external bind mount referenced in the image by <i>name</i>, bind-mounting it from the host <i>mountpoint</i> to a proper mount point.</p>
<p><b>--external mnt[]</b></p>
<p>Restore all external bind mounts (dumped with the help of <b>--external mnt[]</b> auto-detection).</p>
<p><b>--external</b> <b>dev[</b><i>name</i><b>]:</b><i>/dev/path</i></p>
<p>Restore an external mount device, identified in the image by <i>name</i>, using the existing block device <i>/dev/path</i>.</p>
<p><b>--external</b> <b>veth[</b><i>inner_dev</i><b>]:</b><i>outer_dev</i><b>@</b><i>bridge</i></p>
<p>Set the outer VETH device name (corresponding to <i>inner_dev</i> being restored) to <i>outer_dev</i>. If optional <b>@</b><i>bridge</i> is specified, <i>outer_dev</i> is added to that bridge. If the option is not used, <i>outer_dev</i> will be autogenerated by the kernel.</p>
<p><b>--external</b> <b>macvlan[</b><i>inner_dev</i><b>]:</b><i>outer_dev</i></p>
<p>When restoring an image that have a MacVLAN device in it, this option must be used to specify to which <i>outer_dev</i> (an existing network device in CRIU namespace) the restored <i>inner_dev</i> should be bound to.</p>
<p><b>-J</b>, <b>--join-ns</b> <b>NS</b>:{<b>PID</b>|<b>NS_FILE</b>}[,<b>EXTRA_OPTS</b>]</p>
<p>Restore process tree inside an existing namespace. The namespace can be specified in <i>PID</i> or <i>NS_FILE</i> path format (example: <b>--join-ns net:12345</b> or <b>--join-ns net:/foo/bar</b>). Currently supported values for <b>NS</b> are: <b>ipc</b>, <b>net</b>, <b>time</b>, <b>user</b>, and <b>uts</b>. This option doesn’t support joining a PID namespace, however, this is possible using <b>--external</b> and <b>--inheritfd</b>. <i>EXTRA_OPTS</i> is optional and can be used to specify UID and GID for user namespace (e.g., <b>--join-ns user:PID,UID,GID</b>).</p>
<p><b>--manage-cgroups</b> [<i>mode</i>]</p>
<p>Restore cgroups configuration associated with a task from the image. Controllers are always restored in an optimistic way — if already present in system, <b>criu</b> reuses it, otherwise it will be created.</p><p>The <i>mode</i> may be one of the following:</p>
<p><b>none</b></p>
<p>Do not restore cgroup properties but require cgroup to pre-exist at the moment of <b>restore</b> procedure.</p>
<p><b>props</b></p>
<p>Restore cgroup properties and require cgroup to pre-exist.</p>
<p><b>soft</b></p>
<p>Restore cgroup properties if only cgroup has been created by <b>criu</b>, otherwise do not restore properties. This is the default if mode is unspecified.</p>
<p><b>full</b></p>
<p>Always restore all cgroups and their properties.</p>
<p><b>strict</b></p>
<p>Restore all cgroups and their properties from the scratch, requiring them to not present in the system.</p>
<p><b>ignore</b></p>
<p>Don’t deal with cgroups and pretend that they don’t exist.</p> <p><b>--cgroup-yard</b> <i>path</i></p>
<p>Instead of trying to mount cgroups in CRIU, provide a path to a directory with already created cgroup yard. For more information look in the <b>dump</b> section.</p>
<p><b>--cgroup-root</b> [<i>controller</i><b>:</b>]/<i>newroot</i></p>
<p>Change the root cgroup the controller will be installed into. No controller means that root is the default for all controllers not specified.</p>
<p><b>--tcp-established</b></p>
<p>Restore previously dumped established TCP connections. This implies that the network has been locked between <b>dump</b> and <b>restore</b> phases so other side of a connection simply notice a kind of lag.</p>
<p><b>--tcp-close</b></p>
<p>Restore connected TCP sockets in closed state.</p>
<p><b>--veth-pair</b> <i>IN</i><b>=</b><i>OUT</i></p>
<p>Correspondence between outside and inside names of veth devices.</p>
<p><b>-l</b>, <b>--file-locks</b></p>
<p>Restore file locks from the image.</p>
<p><b>--lsm-profile</b> <i>type</i><b>:</b><i>name</i></p>
<p>Specify an LSM profile to be used during restore. The <i>type</i> can be either <b>apparmor</b> or <b>selinux</b>.</p>
<p><b>--lsm-mount-context</b> <i>context</i></p>
<p>Specify a new mount context to be used during restore.</p><p>This option will only replace existing mount context information with the one specified with this option. Mounts without the <i>context=</i> option will not be changed.</p>
<p>If a mountpoint has been checkpointed with an option like</p>
 <pre>context=&quot;system_u:object_r:container_file_t:s0:c82,c137&quot;</pre> <p>it is possible to change this option using</p>
 <pre>--lsm-mount-context &quot;system_u:object_r:container_file_t:s0:c204,c495&quot;</pre> <p>which will result that the mountpoint will be restored with the new <i>context=</i>.</p>
<p>This option is useful if using <b>selinux</b> and if the <b>selinux</b> labels need to be changed on restore like if a container is restored into an existing Pod.</p> <p><b>--auto-dedup</b></p>
<p>As soon as a page is restored it get punched out from image.</p>
<p><b>-j</b>, <b>--shell-job</b></p>
<p>Restore shell jobs, in other words inherit session and process group ID from the criu itself.</p>
<p><b>--cpu-cap</b> [<i>cap</i>[,<i>cap</i>...]]</p>
<p>Specify CPU capabilities to be present on the CPU the process is restoring. To inverse a capability, prefix it with <b>^</b>. This option implies that <b>--cpu-cap</b> has been passed on <b>dump</b> as well, except <b>fpu</b> option case. The <i>cap</i> argument can be the following (or a set of comma-separated values):</p><p><b>all</b></p>
<p>Require all capabilities. This is <b>default</b> mode if <b>--cpu-cap</b> is passed without arguments. Most safe mode.</p>
<p><b>cpu</b></p>
<p>Require the CPU to have all capabilities in image to match runtime CPU.</p>
<p><b>fpu</b></p>
<p>Require the CPU to have compatible FPU. For example the process might be dumped with xsave capability but attempted to restore without it present on target CPU. In such case we refuse to proceed. This is <b>default</b> mode if <b>--cpu-cap</b> is not present in command line. Note this argument might be passed even if on the <b>dump</b> no <b>--cpu-cap</b> have been specified because FPU frames are always encoded into images.</p>
<p><b>ins</b></p>
<p>Require CPU compatibility on instructions level.</p>
<p><b>none</b></p>
<p>Ignore capabilities. Most dangerous mode. The behaviour is implementation dependent. Try to not use it until really required.</p><p>For example, this option can be used in case <b>--cpu-cap=cpu</b> was used during <b>dump</b>, and images are migrated to a less capable CPU and are to be restored. By default, <b>criu</b> shows an error that CPU capabilities are not adequate, but this can be suppressed by using <b>--cpu-cap=none</b>.</p> <p><b>--weak-sysctls</b></p>
<p>Silently skip restoring sysctls that are not available. This allows to restore on an older kernel, or a kernel configured without some options.</p>
<p><b>--lazy-pages</b></p>
<p>Restore the processes without filling out the entire memory contents. When this option is used, <b>restore</b> sets up the infrastructure required to fill memory pages either on demand when the process accesses them or in the background without stopping the restored process. This option requires running <b>lazy-pages</b> daemon.</p>
<p><b>--file-validation</b> [<i>mode</i>]</p>
<p>Set the method to be used to validate open files. Validation is done to ensure that the version of the file being restored is the same version when it was dumped.</p><p>The <i>mode</i> may be one of the following:</p>
<p><b>filesize</b></p>
<p>To explicitly use only the file size check all the time. This is the fastest and least intensive check.</p>
<p><b>buildid</b></p>
<p>To validate ELF files with their build-ID. If the build-ID cannot be obtained, <i>chksm-first</i> method will be used. This is the default if mode is unspecified.</p> <p><b>--skip-file-rwx-check</b></p>
<p>Skip checking file permissions (r/w/x for u/g/o) on restore.</p>
<p><b>--allow-uprobes</b></p>
<p>Required when dumped with this option. Refer to this option in the section on dumping for more details.</p>
<p> <br/> <br/> <b>check</b></p>
<p>Checks whether the kernel supports the features needed by <b>criu</b> to dump and restore a process tree.</p>
<p>There are three categories of kernel support, as described below. <b>criu check</b> always checks Category 1 features unless <b>--feature</b> is specified which only checks a specified feature.</p>
<p><b>Category 1</b></p>
<p>Absolutely required. These are features like support for <b>/proc/PID/map_files</b>, <b>NETLINK_SOCK_DIAG</b> socket monitoring, <b>/proc/sys/kernel/ns_last_pid</b> etc.</p>
<p><b>Category 2</b></p>
<p>Required only for specific cases. These are features like AIO remap, <b>/dev/net/tun</b> and others that are only required if a process being dumped or restored is using those.</p>
<p><b>Category 3</b></p>
<p>Experimental. These are features like <b>task-diag</b> that are used for experimental purposes (mostly during development).</p>
<p>If there are no errors or warnings, <b>criu</b> prints &quot;Looks good.&quot; and its exit code is 0.</p>
<p>A missing Category 1 feature causes <b>criu</b> to print &quot;Does not look good.&quot; and its exit code is non-zero.</p>
<p>Missing Category 2 and 3 features cause <b>criu</b> to print &quot;Looks good but ...&quot; and its exit code is be non-zero.</p>
<p>Without any options, <b>criu check</b> checks Category 1 features. This behavior can be changed by using the following options:</p>
<p><b>--extra</b></p>
<p>Check kernel support for Category 2 features.</p>
<p><b>--experimental</b></p>
<p>Check kernel support for Category 3 features.</p>
<p><b>--all</b></p>
<p>Check kernel support for Category 1, 2, and 3 features.</p>
<p><b>--feature</b> <i>name</i></p>
<p>Check a specific feature. If <i>name</i> is <b>list</b>, a list of valid kernel feature names that can be checked will be printed.</p>
<p> <br/> <br/> <b>page-server</b></p>
<p>Launches <b>criu</b> in page server mode.</p>
<p><b>--daemon</b></p>
<p>Runs page server as a daemon (background process).</p>
<p><b>--status-fd</b></p>
<p>Write \0 to the FD and close it once page-server is ready to handle requests. The status-fd allows to not daemonize a process and get its exit code at the end. It isn’t supposed to use --daemon and --status-fd together.</p>
<p><b>--address</b> <i>address</i></p>
<p>Page server IP address or hostname.</p>
<p><b>--port</b> <i>number</i></p>
<p>Page server port number.</p>
<p><b>--ps-socket</b> <i>fd</i></p>
<p>Use provided file descriptor as socket for incoming connection. In this case --address and --port are ignored. Useful for intercepting page-server traffic e.g. to add encryption or authentication.</p>
<p><b>--lazy-pages</b></p>
<p>Serve local memory dump to a remote <b>lazy-pages</b> daemon. In this mode the <b>page-server</b> reads local memory dump and allows the remote <b>lazy-pages</b> daemon to request memory pages in random order.</p>
<p><b>--tls-cacert</b> <i>file</i></p>
<p>Specifies the path to a trusted Certificate Authority (CA) certificate file to be used for verification of a client or server certificate. The <i>file</i> must be in PEM format. When this option is used only the specified CA is used for verification. Otherwise, the system’s trusted CAs and, if present, <i>/etc/pki/CA/cacert.pem</i> will be used.</p>
<p><b>--tls-cacrl</b> <i>file</i></p>
<p>Specifies a path to a Certificate Revocation List (CRL) <i>file</i> which contains a list of revoked certificates that should no longer be trusted. The <i>file</i> must be in PEM format. When this option is not specified, the file, if present, <i>/etc/pki/CA/cacrl.pem</i> will be used.</p>
<p><b>--tls-cert</b> <i>file</i></p>
<p>Specifies a path to a file that contains a X.509 certificate to present to the remote entity. The <i>file</i> must be in PEM format. When this option is not specified, the default location (<i>/etc/pki/criu/cert.pem</i>) will be used.</p>
<p><b>--tls-key</b> <i>file</i></p>
<p>Specifies a path to a file that contains TLS private key. The <i>file</i> must be in PEM format. When this option is not the default location (<i>/etc/pki/criu/private/key.pem</i>) will be used.</p>
<p><b>--tls</b></p>
<p>Use TLS to secure remote connections.</p>
<p> <br/> <br/> <b>lazy-pages</b></p>
<p>Launches <b>criu</b> in lazy-pages daemon mode.</p>
<p>The <b>lazy-pages</b> daemon is responsible for managing user-level demand paging for the restored processes. It gets information required to fill the process memory pages from the <b>restore</b> and from the checkpoint directory. When a restored process access certain memory page for the first time, the <b>lazy-pages</b> daemon injects its contents into the process address space. The memory pages that are not yet requested by the restored processes are injected in the background.</p>
<p> <br/> <br/> <b>exec</b></p>
<p>Executes a system call inside a destination task's context. This functionality is deprecated; please use <b>Compel</b> instead.</p>
<p> <br/> <br/> <b>service</b></p>
<p>Launches <b>criu</b> in RPC daemon mode, where <b>criu</b> is listening for RPC commands over socket to perform. This is convenient for a case where daemon itself is running in a privileged (superuser) mode but clients are not.</p>
<p> <br/> <br/> <b>dedup</b></p>
<p>Starts pagemap data deduplication procedure, where <b>criu</b> scans over all pagemap files and tries to minimize the number of pagemap entries by obtaining the references from a parent pagemap image.</p>
<p> <br/> <br/> <b>cpuinfo dump</b></p>
<p>Fetches current CPU features and write them into an image file.</p>
<p> <br/> <br/> <b>cpuinfo check</b></p>
<p>Fetches current CPU features (i.e. CPU the <b>criu</b> is running on) and test if they are compatible with the ones present in an image file.</p>
<p> <br/> <br/> <b>CONFIGURATION FILES</b></p>
<p><b>Criu</b> supports usage of configuration files to avoid the need of writing every option on command line, which is useful especially with repeated usage of same options. A specific configuration file can be passed with the &quot;<b>--config</b> <i>file</i>&quot; option. If no file is passed, the default configuration files <i>/etc/criu/default.conf</i> and <i>$HOME/.criu/default.conf</i> are parsed (if present on the system). If the environment variable CRIU_CONFIG_FILE is set, it will also be parsed.</p>
<p>The options passed to CRIU via CLI, RPC or configuration file are evaluated in the following order:</p>

<p>•apply_config(/etc/criu/default.conf)</p>

<p>•apply_config($HOME/.criu/default.conf)</p>

<p>•apply_config(CRIU_CONFIG_FILE)</p>

<p>•apply_config(<b>--config</b> <i>file</i>)</p>

<p>•apply_config(CLI) or apply_config(RPC)</p>

<p>•apply_config(RPC configuration file) (only for RPC mode)</p>
<p>Default configuration file parsing can be deactivated with &quot;<b>--no-default-config</b>&quot; if needed. Parsed configuration files are merged with command line options, which allows overriding boolean options.</p>
<p> <br/> <br/> <b>Configuration file syntax</b></p>
<p>Comments are supported using '#' sign. The rest of the line is ignored. Options are the same as command line options without the '--' prefix, use one option per line (with corresponding argument if applicable, divided by whitespaces). If needed, the argument can be provided in double quotes (this should be needed only if the argument contains whitespaces). In case this type of argument contains a literal double quote as well, it can be escaped using the '\' sign. Usage of commands is disallowed and all other escape sequences are interpreted literally.</p>
<p>Example of configuration file to illustrate syntax:</p>
 <pre>$ cat ~/.criu/default.conf
tcp-established
work-dir &quot;/home/USERNAME/criu/my \&quot;work\&quot; directory&quot;
#this is a comment
no-restore-sibling   # this is another comment</pre> <p> <br/> <br/> <b>Configuration files in RPC mode</b></p>
<p>Not only does <b>criu</b> evaluate configuration files in CLI mode, it also evaluates configuration files in RPC mode. Just as in CLI mode the configuration file values are evaluated first. This means that any option set via RPC will overwrite the configuration file setting. The user can thus change <b>criu</b>'s default behavior but it is not possible to change settings which are explicitly set by the RPC client.</p>
<p>The RPC client can, however, specify an additional configuration file which will be evaluated after the RPC options (see above for option evaluation order). The RPC client can specify this additional configuration file via &quot;req.opts.config_file = <i>/path/to/file</i>&quot;. The values from this configuration file will overwrite all other configuration file settings or RPC options. <b>This can lead to undesired behavior of criu and should only be used carefully.</b></p>
<p> <br/> <br/> <b>NON-ROOT</b></p>
<p><b>criu</b> can be used as non-root with either the <b>CAP_SYS_ADMIN</b> capability or with the <b>CAP_CHECKPOINT_RESTORE</b> capability introduces in Linux kernel 5.9. <b>CAP_CHECKPOINT_RESTORE</b> is the minimum that is required.</p>
<p><b>criu</b> also needs either <b>CAP_SYS_PTRACE</b> or a value of 0 in <b>/proc/sys/kernel/yama/ptrace_scope</b> (see <b><a href="/docs/linux/man/2-ptrace/">ptrace</a></b>(2)) to be able to interrupt the process for dumping.</p>
<p>Running <b>criu</b> as non-root has many limitations and depending on the process to checkpoint and restore it may not be possible.</p>
<p>In addition to <b>CAP_CHECKPOINT_RESTORE</b> it is possible to give <b>criu</b> additional capabilities to enable additional features in non-root mode.</p>
<p>Currently <b>criu</b> can benefit from the following additional capabilities:</p>

<p>•<b>CAP_NET_ADMIN</b></p>

<p>•<b>CAP_SYS_CHROOT</b></p>

<p>•<b>CAP_SETUID</b></p>

<p>•<b>CAP_SYS_RESOURCE</b></p>
<p>Note that for some operations, having a capability in a namespace other than the init namespace (i.e. the default/root namespace) is not sufficient. For example, in order to read symlinks in proc/[pid]/map_files CRIU requires CAP_CHECKPOINT_RESTORE in the init namespace; having CAP_CHECKPOINT_RESTORE while running in another user namespace (e.g. in a container) does not allow CRIU to read symlinks in /proc/[pid]/map_files.</p>
<p>Without access to /proc/[pid]/map_files checkpointing/restoring processes that have mapped deleted files may not be possible.</p>
<p>Independent of the capabilities it is always necessary to use &quot;<b>--unprivileged</b>&quot; to accept <b>criu</b>'s limitation in non-root mode.</p>
<p> <br/> <br/> <b>EXAMPLES</b></p>
<p>To checkpoint a program with pid of <b>1234</b> and write all image files into directory <b>checkpoint</b>:</p>
 <pre>    criu dump -D checkpoint -t 1234</pre> <p>To restore this program detaching criu itself:</p>
 <pre>    criu restore -d -D checkpoint</pre> <p> <br/> <br/> <b>AUTHOR</b></p>
<p>The CRIU team.</p>
<p> <br/> <br/> <b>COPYRIGHT</b></p>
<p>Copyright (C) 2011-2016, Parallels Holdings, Inc.</p>
