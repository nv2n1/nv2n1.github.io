---
title: "lvm(8)"
name: "lvm"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lvm/"
description: "lvm – LVM tools"
---

<p>lvm – LVM tools</p> <h2>SYNOPSIS</h2>
<pre><code>lvm [command|file]</code></pre><h2>DESCRIPTION</h2>
<p>The Logical Volume Manager (LVM) provides tools to create virtual block devices from physical devices. Virtual devices may be easier to manage than physical devices, and can have capabilities beyond what the physical devices provide themselves. A Volume Group (VG) is a collection of one or more physical devices, each called a Physical Volume (PV). A Logical Volume (LV) is a virtual block device that can be used by the system or applications. Each block of data in an LV is stored on one or more PV in the VG, according to algorithms implemented by Device Mapper (DM) in the kernel.</p>
<p>The lvm command, and other commands listed below, are the command-line tools for LVM. A separate manual page describes each command in detail.</p>
<p>If <b>lvm</b> is invoked with no arguments it presents a editline prompt (assuming it was compiled with editline support). LVM commands may be entered interactively at this prompt with editline facilities including history and command name and option completion. Refer to <b><a href="/docs/linux/man/3-editline/">editline</a></b>(3) for details.</p>
<p>If <b>lvm</b> is invoked with argv[0] set to the name of a specific LVM command (for example by using a hard or soft link) it acts as that command.</p>
<p>On invocation, <b>lvm</b> requires that only the standard file descriptors stdin, stdout and stderr are available. If others are found, they get closed and messages are issued warning about the leak. This warning can be suppressed by setting the environment variable <b>LVM_SUPPRESS_FD_WARNINGS</b>.</p>
<p>Where commands take VG or LV names as arguments, the full path name is optional. An LV called &quot;lvol0&quot; in a VG called &quot;vg0&quot; can be specified as &quot;vg0/lvol0&quot;. Where a list of VGs is required but is left empty, a list of all VGs will be substituted. Where a list of LVs is required but a VG is given, a list of all the LVs in that VG will be substituted. So <b>lvdisplay vg0</b> will display all the LVs in &quot;vg0&quot;.</p>
<p>A file containing a simple script with one command per line can also be given on the command line. The script can also be executed directly if the first line is #! followed by the absolute path of <b>lvm</b>.</p>
<p>Additional hyphens within option names are ignored. For example, <b>--readonly</b> and <b>--read-only</b> are both accepted.</p> <h2>BUILT-IN COMMANDS</h2>
<p>The following commands are built into lvm without links normally being created in the filesystem for them.</p>

<dl> 
<dt><b>config</b></dt> 
<dd>The same as <b><a href="/docs/linux/man/8-lvmconfig/">lvmconfig</a></b>(8) below.</dd> 
<dt><b>devtypes</b></dt> 
<dd>Display the recognised built-in block device types.</dd> 
<dt><b>dumpconfig</b></dt> 
<dd>The same as <b><a href="/docs/linux/man/8-lvmconfig/">lvmconfig</a></b>(8) below.</dd> 
<dt><b>formats</b></dt> 
<dd>Display recognised metadata formats.</dd> 
<dt><b>fullreport</b></dt> 
<dd>Report information about PVs, PV segments, VGs, LVs and LV segments, all at once.</dd> 
<dt><b>help</b></dt> 
<dd>Display the help text.</dd> 
<dt><b>lastlog</b></dt> 
<dd>Display log report of last command run in LVM shell if command log reporting is enabled.</dd> 
<dt><b>lvpoll</b></dt> 
<dd>Complete lvmpolld operations (Internal command).</dd> 
<dt><b>segtypes</b></dt> 
<dd>Display recognised Logical Volume segment types.</dd> 
<dt><b>systemid</b></dt> 
<dd>Display any system ID currently set on this host.</dd> 
<dt><b>tags</b></dt> 
<dd>Display any tags defined on this host.</dd> 
<dt><b>version</b></dt> 
<dd>Display version information.</dd>
</dl> <h2>COMMANDS</h2>
<p>The following commands implement the core LVM functionality.</p>

<dl> 
<dt><b>pvchange</b></dt> 
<dd>Change attributes of a Physical Volume.</dd> 
<dt><b>pvck</b></dt> 
<dd>Check Physical Volume metadata.</dd> 
<dt><b>pvcreate</b></dt> 
<dd>Initialize a disk or partition for use by LVM.</dd> 
<dt><b>pvdisplay</b></dt> 
<dd>Display attributes of a Physical Volume.</dd> 
<dt><b>pvmove</b></dt> 
<dd>Move Physical Extents.</dd> 
<dt><b>pvremove</b></dt> 
<dd>Remove a Physical Volume.</dd> 
<dt><b>pvresize</b></dt> 
<dd>Resize a disk or partition in use by LVM.</dd> 
<dt><b>pvs</b></dt> 
<dd>Report information about Physical Volumes.</dd> 
<dt><b>pvscan</b></dt> 
<dd>List Physical Volumes.</dd> 
<dt><b>vgcfgbackup</b></dt> 
<dd>Backup Volume Group descriptor area.</dd> 
<dt><b>vgcfgrestore</b></dt> 
<dd>Restore Volume Group descriptor area.</dd> 
<dt><b>vgchange</b></dt> 
<dd>Change attributes of a Volume Group.</dd> 
<dt><b>vgck</b></dt> 
<dd>Check Volume Group metadata.</dd> 
<dt><b>vgcreate</b></dt> 
<dd>Create a Volume Group.</dd> 
<dt><b>vgdisplay</b></dt> 
<dd>Display attributes of Volume Groups.</dd> 
<dt><b>vgexport</b></dt> 
<dd>Make volume Groups unknown to the system.</dd> 
<dt><b>vgextend</b></dt> 
<dd>Add Physical Volumes to a Volume Group.</dd> 
<dt><b>vgimport</b></dt> 
<dd>Make exported Volume Groups known to the system.</dd> 
<dt><b>vgimportclone</b></dt> 
<dd>Import and rename duplicated Volume Group (e.g. a hardware snapshot).</dd> 
<dt><b>vgimportdevices</b></dt> 
<dd>Add PVs from a VG to the devices file.</dd> 
<dt><b>vgmerge</b></dt> 
<dd>Merge two Volume Groups.</dd> 
<dt><b>vgmknodes</b></dt> 
<dd>Recreate Volume Group directory and Logical Volume special files</dd> 
<dt><b>vgreduce</b></dt> 
<dd>Reduce a Volume Group by removing one or more Physical Volumes.</dd> 
<dt><b>vgremove</b></dt> 
<dd>Remove a Volume Group.</dd> 
<dt><b>vgrename</b></dt> 
<dd>Rename a Volume Group.</dd> 
<dt><b>vgs</b></dt> 
<dd>Report information about Volume Groups.</dd> 
<dt><b>vgscan</b></dt> 
<dd>List Volume Groups.</dd> 
<dt><b>vgsplit</b></dt> 
<dd>Split a Volume Group into two, moving any logical volumes from one Volume Group to another by moving entire Physical Volumes.</dd> 
<dt><b>lvchange</b></dt> 
<dd>Change attributes of a Logical Volume.</dd> 
<dt><b>lvconvert</b></dt> 
<dd>Convert a Logical Volume from linear to mirror or snapshot.</dd> 
<dt><b>lvcreate</b></dt> 
<dd>Create a Logical Volume in an existing Volume Group.</dd> 
<dt><b>lvdisplay</b></dt> 
<dd>Display attributes of a Logical Volume.</dd> 
<dt><b>lvextend</b></dt> 
<dd>Extend the size of a Logical Volume.</dd> 
<dt><b>lvmconfig</b></dt> 
<dd>Display the configuration information after loading <b><a href="/docs/linux/man/5-lvm-conf/">lvm.conf</a></b>(5) and any other configuration files.</dd> 
<dt><b>lvmdevices</b></dt> 
<dd>Manage the devices file.</dd> 
<dt><b>lvmdiskscan</b></dt> 
<dd>Scan for all devices visible to LVM.</dd> 
<dt><b>lvmdump</b></dt> 
<dd>Create LVM information dumps for diagnostic purposes.</dd> 
<dt><b>lvreduce</b></dt> 
<dd>Reduce the size of a Logical Volume.</dd> 
<dt><b>lvremove</b></dt> 
<dd>Remove a Logical Volume.</dd> 
<dt><b>lvrename</b></dt> 
<dd>Rename a Logical Volume.</dd> 
<dt><b>lvresize</b></dt> 
<dd>Resize a Logical Volume.</dd> 
<dt><b>lvs</b></dt> 
<dd>Report information about Logical Volumes.</dd> 
<dt><b>lvscan</b></dt> 
<dd>List Logical Volumes.</dd>
</dl>
<p>For performance metrics, use <b><a href="/docs/linux/man/8-dmstats/">dmstats</a></b>(8) or to manipulate the kernel device-mapper driver used by LVM directly, use <b><a href="/docs/linux/man/8-dmsetup/">dmsetup</a></b>(8).</p> <h2>VALID NAMES</h2>
<p>The valid characters for VG and LV names are: <b>a</b>–<b>z</b> <b>A</b>–<b>Z</b> <b>0</b>–<b>9</b> <b>+ _ . -</b></p>
<p>VG names cannot begin with a hyphen. The name of a new LV also cannot begin with a hyphen. However, if the configuration setting <b>metadata/record_lvs_history</b> is enabled then an LV name with a hyphen as a prefix indicates that, although the LV was removed, it is still being tracked because it forms part of the history of at least one LV that is still present. This helps to record the ancestry of thin snapshots even after some links in the chain have been removed. A reference to the historical LV 'lvol1' in VG 'vg00' would be 'vg00/-lvol1' or just '-lvol1' if the VG is already set. (The latter form must be preceded by '--' to terminate command line option processing before reaching this argument.)</p>
<p>There are also various reserved names that are used internally by lvm that can not be used as LV or VG names. A VG cannot be called anything that exists in <i>/dev/</i> at the time of creation, nor can it be called '<b>.</b>' or '<b>..</b>'. An LV cannot be called '<b>.</b>', '<b>..</b>', '<b>snapshot</b>' or '<b>pvmove</b>'. The LV name may also not contain any of the following strings: '<b>_cdata</b>', '<b>_cmeta</b>', '<b>_corig</b>', '<b>_iorig</b>', '<b>_mimage</b>', '<b>_mlog</b>', '<b>_pmspare</b>', '<b>_rimage</b>', '<b>_rmeta</b>', '<b>_tdata</b>', '<b>_tmeta</b>', '<b>_vdata</b>', '<b>_vorigin</b>' or '<b>_wcorig</b>'. A directory bearing the name of each Volume Group is created under <i>/dev</i> when any of its Logical Volumes are activated. Each active Logical Volume is accessible from this directory as a symbolic link leading to a device node. Links or nodes in <i>/dev/mapper</i> are intended only for internal use and the precise format and escaping might change between releases and distributions. Other software and scripts should use the <i>/dev/VolumeGroupName/LogicalVolumeName</i> format to reduce the chance of needing amendment when the software is updated. Should you need to process the node names in /dev/mapper, you may use <b>dmsetup splitname</b> to separate out the original VG, LV and internal layer names.</p> <h2>UNIQUE NAMES</h2>
<p>VG names should be unique. vgcreate will produce an error if the specified VG name matches an existing VG name. However, there are cases where different VGs with the same name can appear to LVM, e.g. after moving disks or changing filters.</p>
<p>When VGs with the same name exist, commands operating on all VGs will include all of the VGs with the same name. If the ambiguous VG name is specified on the command line, the command will produce an error. The error states that multiple VGs exist with the specified name. To process one of the VGs specifically, the --select option should be used with the UUID of the intended VG: --select vg_uuid=&lt;uuid&gt;</p>
<p>An exception is if all but one of the VGs with the shared name is foreign (see <b><a href="/docs/linux/man/7-lvmsystemid/">lvmsystemid</a></b>(7)). In this case, the one VG that is not foreign is assumed to be the intended VG and is processed.</p>
<p>LV names are unique within a VG. The name of an historical LV cannot be reused until the historical LV has itself been removed or renamed.</p> <h2>TAGS</h2>
<p>Tags are user-defined strings that can be attached to PVs, VGs and LVs. Tags can be displayed with commands pvs/vgs/lvs -o tags. Certain commands will accept a tag name in place of a PV, VG, or LV name. In these cases, the command will operate on each PV/VG/LV with the given tag. Tags should be prefixed with @ to avoid ambiguity. <br/> Characters allowed in tags are: <b>A–Z a–z 0–9 _ + . - / = ! : # &amp;</b></p> <h2>ALLOCATION</h2>
<p>When an operation needs to allocate Physical Extents for one or more Logical Volumes, the tools proceed as follows:</p>
<p>First of all, they generate the complete set of unallocated Physical Extents in the Volume Group. If any ranges of Physical Extents are supplied at the end of the command line, only unallocated Physical Extents within those ranges on the specified Physical Volumes are considered.</p>
<p>Then they try each allocation policy in turn, starting with the strictest policy (<b>contiguous</b>) and ending with the allocation policy specified using <b>--alloc</b> or set as the default for the particular Logical Volume or Volume Group concerned. For each policy, working from the lowest-numbered Logical Extent of the empty Logical Volume space that needs to be filled, they allocate as much space as possible according to the restrictions imposed by the policy. If more space is needed, they move on to the next policy.</p>
<p>The restrictions are as follows:</p>
<p><b>Contiguous</b> requires that the physical location of any Logical Extent that is not the first Logical Extent of a Logical Volume is adjacent to the physical location of the Logical Extent immediately preceding it.</p>
<p><b>Cling</b> requires that the Physical Volume used for any Logical Extent to be added to an existing Logical Volume is already in use by at least one Logical Extent earlier in that Logical Volume. If the configuration parameter <b>allocation/cling_tag_list</b> is defined, then two Physical Volumes are considered to match if any of the listed tags is present on both Physical Volumes. This allows groups of Physical Volumes with similar properties (such as their physical location) to be tagged and treated as equivalent for allocation purposes.</p>
<p>When a Logical Volume is striped or mirrored, the above restrictions are applied independently to each stripe or mirror image (leg) that needs space.</p>
<p><b>Normal</b> will not choose a Physical Extent that shares the same Physical Volume as a Logical Extent already allocated to a parallel Logical Volume (i.e. a different stripe or mirror image/leg) at the same offset within that parallel Logical Volume.</p>
<p>When allocating a mirror log at the same time as Logical Volumes to hold the mirror data, Normal will first try to select different Physical Volumes for the log and the data. If that's not possible and the <b>allocation/mirror_logs_require_separate_pvs</b> configuration parameter is set to 0, it will then allow the log to share Physical Volume(s) with part of the data.</p>
<p>When allocating thin pool metadata, similar considerations to those of a mirror log in the last paragraph apply based on the value of the <b>allocation/thin_pool_metadata_require_separate_pvs</b> configuration parameter.</p>
<p>If you rely upon any layout behaviour beyond that documented here, be aware that it might change in future versions of the code.</p>
<p>For example, if you supply on the command line two empty Physical Volumes that have an identical number of free Physical Extents available for allocation, the current code considers using each of them in the order they are listed, but there is no guarantee that future releases will maintain that property. If it is important to obtain a specific layout for a particular Logical Volume, then you should build it up through a sequence of <b><a href="/docs/linux/man/8-lvcreate/">lvcreate</a></b>(8) and <b><a href="/docs/linux/man/8-lvconvert/">lvconvert</a></b>(8) steps such that the restrictions described above applied to each step leave the tools no discretion over the layout.</p>
<p>To view the way the allocation process currently works in any specific case, read the debug logging output, for example by adding <b>-vvvv</b> to a command.</p> <h2>LOGICAL VOLUME TYPES</h2>
<p>Some logical volume types are simple to create and can be done with a single <b><a href="/docs/linux/man/8-lvcreate/">lvcreate</a></b>(8) command. The linear and striped logical volume types are an example of this. Other logical volume types may require more than one command to create. The cache (<b><a href="/docs/linux/man/7-lvmcache/">lvmcache</a></b>(7)) and thin provisioning (<b><a href="/docs/linux/man/7-lvmthin/">lvmthin</a></b>(7)) types are examples of this.</p> <h2>DIAGNOSTICS</h2>
<p>All tools return a status code of zero on success or non-zero on failure. The non-zero codes distinguish only between the broad categories of unrecognised commands, problems processing the command line arguments and any other failures. As LVM remains under active development, the code used in a specific case occasionally changes between releases. Message text may also change.</p> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>HOME</b></dt> 
<dd>Directory containing <i>.lvm_history</i> if the internal editline shell is invoked.</dd> 
<dt><b>LVM_OUT_FD</b></dt> 
<dd>File descriptor to use for common output from LVM commands.</dd> 
<dt><b>LVM_ERR_FD</b></dt> 
<dd>File descriptor to use for error output from LVM commands.</dd> 
<dt><b>LVM_REPORT_FD</b></dt> 
<dd>File descriptor to use for report output from LVM commands.</dd> 
<dt><b>LVM_COMMAND_PROFILE</b></dt> 
<dd>Name of default command profile to use for LVM commands. This profile is overridden by direct use of <b>--commandprofile</b> command line option.</dd> 
<dt><b>LVM_RUN_BY_DMEVENTD</b></dt> 
<dd>This variable is normally set by dmeventd plugin to inform lvm command it is running from dmeventd plugin so lvm takes some extra action to avoid communication and deadlocks with dmeventd.</dd> 
<dt><b>LVM_SYSTEM_DIR</b></dt> 
<dd>Directory containing <b><a href="/docs/linux/man/5-lvm-conf/">lvm.conf</a></b>(5) and other LVM system files. Defaults to &quot;<i>/etc/lvm</i>&quot;.</dd> 
<dt><b>LVM_SUPPRESS_FD_WARNINGS</b></dt> 
<dd>Suppress warnings about unexpected file descriptors passed into LVM.</dd> 
<dt><b>LVM_SUPPRESS_SYSLOG</b></dt> 
<dd>Suppress contacting syslog.</dd> 
<dt><b>LVM_VG_NAME</b></dt> 
<dd>The Volume Group name that is assumed for any reference to a Logical Volume that doesn't specify a path. Not set by default.</dd> 
<dt><b>LVM_LVMPOLLD_PIDFILE</b></dt> 
<dd>Path to the file that stores the lvmpolld process ID.</dd> 
<dt><b>LVM_LVMPOLLD_SOCKET</b></dt> 
<dd>Path to the socket used to communicate with lvmpolld..</dd> 
<dt><b>LVM_LOG_FILE_EPOCH</b></dt> 
<dd>A string of up to 32 letters appended to the log filename and followed by the process ID and a startup timestamp using this format string &quot;_%s_%d_%llu&quot;. When set, each process logs to a separate file.</dd> 
<dt><b>LVM_LOG_FILE_MAX_LINES</b></dt> 
<dd>If more than this number of lines are sent to the log file, the command gets aborted. Automated tests use this to terminate looping commands.</dd> 
<dt><b>LVM_EXPECTED_EXIT_STATUS</b></dt> 
<dd>The status anticipated when the process exits. Use &quot;&gt;N&quot; to match any status greater than N. If the actual exit status matches and a log file got produced, it is deleted. <b>LVM_LOG_FILE_EPOCH</b> and <b>LVM_EXPECTED_EXIT_STATUS</b> together allow automated test scripts to discard uninteresting log data.</dd> 
<dt><b>LVM_SUPPRESS_LOCKING_FAILURE_MESSAGES</b></dt> 
<dd>Used to suppress warning messages when the configured locking is known to be unavailable.</dd> 
<dt><b>DM_ABORT_ON_INTERNAL_ERRORS</b></dt> 
<dd>Abort processing if the code detects a non-fatal internal error.</dd> 
<dt><b>DM_DISABLE_UDEV</b></dt> 
<dd>Avoid interaction with udev. LVM will manage the relevant nodes in /dev directly.</dd> 
<dt><b>DM_DEBUG_WITH_LINE_NUMBERS</b></dt> 
<dd>Prepends source file name and code line number with libdm debugging.</dd>
</dl> <h2>FILES</h2>
<p><i>/etc/lvm/lvm.conf</i> <br/> <i>/etc/lvm/lvmlocal.conf</i> <br/> <i>$HOME/.lvm_history</i></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-lvm/">lvm</a></b>(8), <b><a href="/docs/linux/man/5-lvm-conf/">lvm.conf</a></b>(5), <b><a href="/docs/linux/man/8-lvmconfig/">lvmconfig</a></b>(8), <b>lvmdevices</b>(8),</p>
<p><b><a href="/docs/linux/man/8-pvchange/">pvchange</a></b>(8), <b><a href="/docs/linux/man/8-pvck/">pvck</a></b>(8), <b><a href="/docs/linux/man/8-pvcreate/">pvcreate</a></b>(8), <b><a href="/docs/linux/man/8-pvdisplay/">pvdisplay</a></b>(8), <b><a href="/docs/linux/man/8-pvmove/">pvmove</a></b>(8), <b><a href="/docs/linux/man/8-pvremove/">pvremove</a></b>(8), <b><a href="/docs/linux/man/8-pvresize/">pvresize</a></b>(8), <b><a href="/docs/linux/man/8-pvs/">pvs</a></b>(8), <b><a href="/docs/linux/man/8-pvscan/">pvscan</a></b>(8),</p>
<p><b><a href="/docs/linux/man/8-vgcfgbackup/">vgcfgbackup</a></b>(8), <b><a href="/docs/linux/man/8-vgcfgrestore/">vgcfgrestore</a></b>(8), <b><a href="/docs/linux/man/8-vgchange/">vgchange</a></b>(8), <b><a href="/docs/linux/man/8-vgck/">vgck</a></b>(8), <b><a href="/docs/linux/man/8-vgcreate/">vgcreate</a></b>(8), <b><a href="/docs/linux/man/8-vgconvert/">vgconvert</a></b>(8), <b><a href="/docs/linux/man/8-vgdisplay/">vgdisplay</a></b>(8), <b><a href="/docs/linux/man/8-vgexport/">vgexport</a></b>(8), <b><a href="/docs/linux/man/8-vgextend/">vgextend</a></b>(8), <b><a href="/docs/linux/man/8-vgimport/">vgimport</a></b>(8), <b><a href="/docs/linux/man/8-vgimportclone/">vgimportclone</a></b>(8), <b>vgimportdevices</b>(8), <b><a href="/docs/linux/man/8-vgmerge/">vgmerge</a></b>(8), <b><a href="/docs/linux/man/8-vgmknodes/">vgmknodes</a></b>(8), <b><a href="/docs/linux/man/8-vgreduce/">vgreduce</a></b>(8), <b><a href="/docs/linux/man/8-vgremove/">vgremove</a></b>(8), <b><a href="/docs/linux/man/8-vgrename/">vgrename</a></b>(8), <b><a href="/docs/linux/man/8-vgs/">vgs</a></b>(8), <b><a href="/docs/linux/man/8-vgscan/">vgscan</a></b>(8), <b><a href="/docs/linux/man/8-vgsplit/">vgsplit</a></b>(8),</p>
<p><b><a href="/docs/linux/man/8-lvcreate/">lvcreate</a></b>(8), <b><a href="/docs/linux/man/8-lvchange/">lvchange</a></b>(8), <b><a href="/docs/linux/man/8-lvconvert/">lvconvert</a></b>(8), <b><a href="/docs/linux/man/8-lvdisplay/">lvdisplay</a></b>(8), <b><a href="/docs/linux/man/8-lvextend/">lvextend</a></b>(8), <b><a href="/docs/linux/man/8-lvreduce/">lvreduce</a></b>(8), <b><a href="/docs/linux/man/8-lvremove/">lvremove</a></b>(8), <b><a href="/docs/linux/man/8-lvrename/">lvrename</a></b>(8), <b><a href="/docs/linux/man/8-lvresize/">lvresize</a></b>(8), <b><a href="/docs/linux/man/8-lvs/">lvs</a></b>(8), <b><a href="/docs/linux/man/8-lvscan/">lvscan</a></b>(8),</p>
<p><b><a href="/docs/linux/man/8-lvm-fullreport/">lvm-fullreport</a></b>(8), <b><a href="/docs/linux/man/8-lvm-lvpoll/">lvm-lvpoll</a></b>(8), <b><a href="/docs/linux/man/8-blkdeactivate/">blkdeactivate</a></b>(8), <b><a href="/docs/linux/man/8-lvmdump/">lvmdump</a></b>(8),</p>
<p><b><a href="/docs/linux/man/8-dmeventd/">dmeventd</a></b>(8), <b><a href="/docs/linux/man/8-lvmpolld/">lvmpolld</a></b>(8), <b><a href="/docs/linux/man/8-lvmlockd/">lvmlockd</a></b>(8), <b><a href="/docs/linux/man/8-lvmlockctl/">lvmlockctl</a></b>(8), <b><a href="/docs/linux/man/8-cmirrord/">cmirrord</a></b>(8), <b>lvmdbusd</b>(8), <b><a href="/docs/linux/man/8-fsadm/">fsadm</a></b>(8),</p>
<p><b><a href="/docs/linux/man/7-lvmsystemid/">lvmsystemid</a></b>(7), <b><a href="/docs/linux/man/7-lvmreport/">lvmreport</a></b>(7), <b><a href="/docs/linux/man/7-lvmcache/">lvmcache</a></b>(7), <b><a href="/docs/linux/man/7-lvmraid/">lvmraid</a></b>(7), <b><a href="/docs/linux/man/7-lvmthin/">lvmthin</a></b>(7), <b><a href="/docs/linux/man/7-lvmvdo/">lvmvdo</a></b>(7), <b>lvmautoactivation</b>(7),</p>
<p><b><a href="/docs/linux/man/8-dmsetup/">dmsetup</a></b>(8), <b><a href="/docs/linux/man/8-dmstats/">dmstats</a></b>(8), <b><a href="/docs/linux/man/3-editline/">editline</a></b>(3)</p>
