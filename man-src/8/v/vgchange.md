---
title: "vgchange(8)"
name: "vgchange"
section: "8"
letter: "v"
url: "/docs/linux/man/8-vgchange/"
description: "vgchange – Change volume group attributes"
---

<p>vgchange – Change volume group attributes</p> <h2>SYNOPSIS</h2>
<p>vgchange option_args position_args [ option_args ] [ position_args ]</p><p>-a|--activate y|n|ay --activationmode partial|degraded|complete --addtag Tag --alloc contiguous|cling|cling_by_tags|normal|anywhere|inherit --autoactivation String -A|--autobackup y|n --commandprofile String --config String -d|--debug --deltag Tag --detachprofile --devices PV --devicesfile String --driverloaded y|n -f|--force -h|--help -K|--ignoreactivationskip --ignorelockingfailure --ignoremonitoring --journal String --lockopt String --lockstart --lockstop --locktype sanlock|dlm|none -l|--logicalvolume Number --longhelp --majoritypvs -p|--maxphysicalvolumes Number --metadataprofile String --monitor y|n --nohints --nolocking --noudevsync -P|--partial -s|--physicalextentsize Size[m|UNIT] --poll y|n --profile String --pvmetadatacopies 0|1|2 -q|--quiet --readonly --refresh --reportformat basic|json|json_std -x|--resizeable y|n -S|--select String --setautoactivation y|n --sysinit --systemid String -t|--test -u|--uuid -v|--verbose --version --[vg]metadatacopies all|unmanaged|Number -y|--yes</p><h2>DESCRIPTION</h2>
<p>vgchange changes VG attributes, changes LV activation in the kernel, and includes other utilities for VG maintenance.</p> <h2>USAGE</h2>
<p>Change a general VG attribute. <br/> For options listed in parentheses, any one is <br/> required, after which the others are optional. <br/>
</p>
<p><b>vgchange</b></p>
<p>( <b>-l</b>|<b>--logicalvolume</b> <i>Number</i>
<br/> <b>-p</b>|<b>--maxphysicalvolumes</b> <i>Number</i>
<br/> <b>-u</b>|<b>--uuid</b>
<br/> <b>-s</b>|<b>--physicalextentsize</b> <i>Size</i>[m|UNIT]
<br/> <b>-x</b>|<b>--resizeable</b> <b>y</b>|<b>n</b>
<br/> <b>--addtag</b> <i>Tag</i>
<br/> <b>--deltag</b> <i>Tag</i>
<br/> <b>--alloc</b> <b>contiguous</b>|<b>cling</b>|<b>cling_by_tags</b>|<b>normal</b>|<b>anywhere</b>|<b>inherit</b>
<br/> <b>--pvmetadatacopies</b> <b>0</b>|<b>1</b>|<b>2</b>
<br/> <b>--</b>[<b>vg</b>]<b>metadatacopies</b> <b>all</b>|<b>unmanaged</b>|<i>Number</i>
<br/> <b>--profile</b> <i>String</i>
<br/> <b>--detachprofile</b>
<br/> <b>--metadataprofile</b> <i>String</i>
<br/> <b>--setautoactivation</b> <b>y</b>|<b>n</b> )</p><p>[ <b>-A</b>|<b>--autobackup</b> <b>y</b>|<b>n</b> ]
<br/>
[ <b>-S</b>|<b>--select</b> <i>String</i> ]
<br/>
[ <b>-f</b>|<b>--force</b> ]
<br/>
[ <b>--poll</b> <b>y</b>|<b>n</b> ]
<br/>
[ <b>--ignoremonitoring</b> ]
<br/>
[ <b>--noudevsync</b> ]
<br/>
[ <b>--reportformat</b> <b>basic</b>|<b>json</b>|<b>json_std</b> ]
<br/>
[ COMMON_OPTIONS ]</p>
<p>[ <i>VG</i>|<i>Tag</i>|<i>Select</i> ... ]</p>
<p>—</p>
<p>Start or stop monitoring LVs from dmeventd. <br/>
</p>
<p><b>vgchange</b> <b>--monitor</b> <b>y</b>|<b>n</b> <br/>
</p>
<p>[ <b>-A</b>|<b>--autobackup</b> <b>y</b>|<b>n</b> ]
<br/>
[ <b>-S</b>|<b>--select</b> <i>String</i> ]
<br/>
[ <b>-f</b>|<b>--force</b> ]
<br/>
[ <b>--sysinit</b> ]
<br/>
[ <b>--ignorelockingfailure</b> ]
<br/>
[ <b>--poll</b> <b>y</b>|<b>n</b> ]
<br/>
[ <b>--ignoremonitoring</b> ]
<br/>
[ <b>--noudevsync</b> ]
<br/>
[ <b>--reportformat</b> <b>basic</b>|<b>json</b>|<b>json_std</b> ]
<br/>
[ COMMON_OPTIONS ]</p>
<p>[ <i>VG</i>|<i>Tag</i>|<i>Select</i> ... ]</p>
<p>—</p>
<p>Start or stop processing LV conversions. <br/>
</p>
<p><b>vgchange</b> <b>--poll</b> <b>y</b>|<b>n</b> <br/>
</p>
<p>[ <b>-A</b>|<b>--autobackup</b> <b>y</b>|<b>n</b> ]
<br/>
[ <b>-S</b>|<b>--select</b> <i>String</i> ]
<br/>
[ <b>-f</b>|<b>--force</b> ]
<br/>
[ <b>--ignorelockingfailure</b> ]
<br/>
[ <b>--ignoremonitoring</b> ]
<br/>
[ <b>--noudevsync</b> ]
<br/>
[ <b>--reportformat</b> <b>basic</b>|<b>json</b>|<b>json_std</b> ]
<br/>
[ COMMON_OPTIONS ]</p>
<p>[ <i>VG</i>|<i>Tag</i>|<i>Select</i> ... ]</p>
<p>—</p>
<p>Activate or deactivate LVs. <br/>
</p>
<p><b>vgchange</b> <b>-a</b>|<b>--activate</b> <b>y</b>|<b>n</b>|<b>ay</b> <br/>
</p>
<p>[ <b>-K</b>|<b>--ignoreactivationskip</b> ]
<br/>
[ <b>-P</b>|<b>--partial</b> ]
<br/>
[ <b>-A</b>|<b>--autobackup</b> <b>y</b>|<b>n</b> ]
<br/>
[ <b>-S</b>|<b>--select</b> <i>String</i> ]
<br/>
[ <b>-f</b>|<b>--force</b> ]
<br/>
[ <b>--activationmode</b> <b>partial</b>|<b>degraded</b>|<b>complete</b> ]
<br/>
[ <b>--sysinit</b> ]
<br/>
[ <b>--readonly</b> ]
<br/>
[ <b>--ignorelockingfailure</b> ]
<br/>
[ <b>--monitor</b> <b>y</b>|<b>n</b> ]
<br/>
[ <b>--poll</b> <b>y</b>|<b>n</b> ]
<br/>
[ <b>--autoactivation</b> <i>String</i> ]
<br/>
[ <b>--ignoremonitoring</b> ]
<br/>
[ <b>--noudevsync</b> ]
<br/>
[ <b>--reportformat</b> <b>basic</b>|<b>json</b>|<b>json_std</b> ]
<br/>
[ COMMON_OPTIONS ]</p>
<p>[ <i>VG</i>|<i>Tag</i>|<i>Select</i> ... ]</p>
<p>—</p>
<p>Reactivate LVs using the latest metadata. <br/>
</p>
<p><b>vgchange</b> <b>--refresh</b> <br/>
</p>
<p>[ <b>-A</b>|<b>--autobackup</b> <b>y</b>|<b>n</b> ]
<br/>
[ <b>-S</b>|<b>--select</b> <i>String</i> ]
<br/>
[ <b>-f</b>|<b>--force</b> ]
<br/>
[ <b>--sysinit</b> ]
<br/>
[ <b>--ignorelockingfailure</b> ]
<br/>
[ <b>--poll</b> <b>y</b>|<b>n</b> ]
<br/>
[ <b>--ignoremonitoring</b> ]
<br/>
[ <b>--noudevsync</b> ]
<br/>
[ <b>--reportformat</b> <b>basic</b>|<b>json</b>|<b>json_std</b> ]
<br/>
[ COMMON_OPTIONS ]</p>
<p>[ <i>VG</i>|<i>Tag</i>|<i>Select</i> ... ]</p>
<p>—</p>
<p>Change the system ID of a VG. <br/>
</p>
<p><b>vgchange</b> <b>--systemid</b> <i>String</i> <i>VG</i>|<i>Tag</i>|<i>Select</i> <br/>
</p>
<p>[ <b>-S</b>|<b>--select</b> <i>String</i> ]
<br/>
[ <b>--majoritypvs</b> ]
<br/>
[ COMMON_OPTIONS ]</p>
<p>—</p>
<p>Start the lockspace of a shared VG in lvmlockd. <br/>
</p>
<p><b>vgchange</b> <b>--lockstart</b> <br/>
</p>
<p>[ <b>-S</b>|<b>--select</b> <i>String</i> ]
<br/>
[ COMMON_OPTIONS ]</p>
<p>[ <i>VG</i>|<i>Tag</i>|<i>Select</i> ... ]</p>
<p>—</p>
<p>Stop the lockspace of a shared VG in lvmlockd. <br/>
</p>
<p><b>vgchange</b> <b>--lockstop</b> <br/>
</p>
<p>[ <b>-S</b>|<b>--select</b> <i>String</i> ]
<br/>
[ COMMON_OPTIONS ]</p>
<p>[ <i>VG</i>|<i>Tag</i>|<i>Select</i> ... ]</p>
<p>—</p>
<p>Change the lock type for a shared VG. <br/>
</p>
<p><b>vgchange</b> <b>--locktype</b> <b>sanlock</b>|<b>dlm</b>|<b>none</b> <i>VG</i> <br/>
</p>
<p>[ COMMON_OPTIONS ]</p>
<p>—</p>
<p>Common options for lvm:</p>
<p>[ <b>-d</b>|<b>--debug</b> ]
<br/>
[ <b>-h</b>|<b>--help</b> ]
<br/>
[ <b>-q</b>|<b>--quiet</b> ]
<br/>
[ <b>-t</b>|<b>--test</b> ]
<br/>
[ <b>-v</b>|<b>--verbose</b> ]
<br/>
[ <b>-y</b>|<b>--yes</b> ]
<br/>
[ <b>--commandprofile</b> <i>String</i> ]
<br/>
[ <b>--config</b> <i>String</i> ]
<br/>
[ <b>--devices</b> <i>PV</i> ]
<br/>
[ <b>--devicesfile</b> <i>String</i> ]
<br/>
[ <b>--driverloaded</b> <b>y</b>|<b>n</b> ]
<br/>
[ <b>--journal</b> <i>String</i> ]
<br/>
[ <b>--lockopt</b> <i>String</i> ]
<br/>
[ <b>--longhelp</b> ]
<br/>
[ <b>--nohints</b> ]
<br/>
[ <b>--nolocking</b> ]
<br/>
[ <b>--profile</b> <i>String</i> ]
<br/>
[ <b>--version</b> ]</p> <h2>OPTIONS</h2>
<p><b>-a</b>|<b>--activate</b> <b>y</b>|<b>n</b>|<b>ay</b> <br/> Change the active state of LVs. An active LV can be used through a block device, allowing data on the LV to be accessed. <b>y</b> makes LVs active, or available. <b>n</b> makes LVs inactive, or unavailable. The block device for the LV is added or removed from the system using device-mapper in the kernel. A symbolic link /dev/VGName/LVName pointing to the device node is also added/removed. All software and scripts should access the device through the symbolic link and present this as the name of the device. The location and name of the underlying device node may depend on the distribution, configuration (e.g. udev), or release version. <b>ay</b> specifies autoactivation, which is used by system-generated activation commands. By default, LVs are autoactivated. An autoactivation property can be set on a VG or LV to disable autoactivation, see --setautoactivation y|n in vgchange, lvchange, vgcreate, and lvcreate. Display the property with vgs or lvs &quot;-o autoactivation&quot;. The <b><a href="/docs/linux/man/5-lvm-conf/">lvm.conf</a></b>(5) auto_activation_volume_list includes names of VGs or LVs that should be autoactivated, and anything not listed is not autoactivated. When auto_activation_volume_list is undefined (the default), it has no effect. If auto_activation_volume_list is defined and empty, no LVs are autoactivated. Items included by auto_activation_volume_list will not be autoactivated if the autoactivation property has been disabled. See <b><a href="/docs/linux/man/8-lvmlockd/">lvmlockd</a></b>(8) for more information about activation options <b>ey</b> and <b>sy</b> for shared VGs.</p>
<p><b>--activationmode</b> <b>partial</b>|<b>degraded</b>|<b>complete</b> <br/> Determines if LV activation is allowed when PVs are missing, e.g. because of a device failure. <b>complete</b> only allows LVs with no missing PVs to be activated, and is the most restrictive mode. <b>degraded</b> allows RAID LVs with missing PVs to be activated. (This does not include the &quot;mirror&quot; type, see &quot;raid1&quot; instead.) <b>partial</b> allows any LV with missing PVs to be activated, and should only be used for recovery or repair. For default, see <b><a href="/docs/linux/man/5-lvm-conf/">lvm.conf</a></b>(5) activation_mode. See <b><a href="/docs/linux/man/7-lvmraid/">lvmraid</a></b>(7) for more information.</p>
<p><b>--addtag</b> <i>Tag</i> <br/> Adds a tag to a PV, VG or LV. This option can be repeated to add multiple tags at once. See <b><a href="/docs/linux/man/8-lvm/">lvm</a></b>(8) for information about tags.</p>
<p><b>--alloc</b> <b>contiguous</b>|<b>cling</b>|<b>cling_by_tags</b>|<b>normal</b>|<b>anywhere</b>|<b>inherit</b> <br/> Determines the allocation policy when a command needs to allocate Physical Extents (PEs) from the VG. Each VG and LV has an allocation policy which can be changed with vgchange/lvchange, or overridden on the command line. <b>normal</b> applies common sense rules such as not placing parallel stripes on the same PV. <b>inherit</b> applies the VG policy to an LV. <b>contiguous</b> requires new PEs be placed adjacent to existing PEs. <b>cling</b> places new PEs on the same PV as existing PEs in the same stripe of the LV. If there are sufficient PEs for an allocation, but normal does not use them, <b>anywhere</b> will use them even if it reduces performance, e.g. by placing two stripes on the same PV. Optional positional PV args on the command line can also be used to limit which PVs the command will use for allocation. See <b><a href="/docs/linux/man/8-lvm/">lvm</a></b>(8) for more information about allocation.</p>
<p><b>--autoactivation</b> <i>String</i> <br/> Specify if autoactivation is being used from an event. This allows the command to apply settings that are specific to event activation, such as device scanning optimizations using pvs_online files created by event-based pvscans.</p>
<p><b>-A</b>|<b>--autobackup</b> <b>y</b>|<b>n</b> <br/> Specifies if metadata should be backed up automatically after a change. Enabling this is strongly advised! See <b><a href="/docs/linux/man/8-vgcfgbackup/">vgcfgbackup</a></b>(8) for more information.</p>
<p><b>--commandprofile</b> <i>String</i> <br/> The command profile to use for command configuration. See <b><a href="/docs/linux/man/5-lvm-conf/">lvm.conf</a></b>(5) for more information about profiles.</p>
<p><b>--config</b> <i>String</i> <br/> Config settings for the command. These override <b><a href="/docs/linux/man/5-lvm-conf/">lvm.conf</a></b>(5) settings. The String arg uses the same format as <b><a href="/docs/linux/man/5-lvm-conf/">lvm.conf</a></b>(5), or may use section/field syntax. See <b><a href="/docs/linux/man/5-lvm-conf/">lvm.conf</a></b>(5) for more information about config.</p>
<p><b>-d</b>|<b>--debug</b> ... <br/> Set debug level. Repeat from 1 to 6 times to increase the detail of messages sent to the log file and/or syslog (if configured).</p>
<p><b>--deltag</b> <i>Tag</i> <br/> Deletes a tag from a PV, VG or LV. This option can be repeated to delete multiple tags at once. See <b><a href="/docs/linux/man/8-lvm/">lvm</a></b>(8) for information about tags.</p>
<p><b>--detachprofile</b> <br/> Detaches a metadata profile from a VG or LV. See <b><a href="/docs/linux/man/5-lvm-conf/">lvm.conf</a></b>(5) for more information about profiles.</p>
<p><b>--devices</b> <i>PV</i> <br/> Restricts the devices that are visible and accessible to the command. Devices not listed will appear to be missing. This option can be repeated, or accepts a comma separated list of devices. This overrides the devices file.</p>
<p><b>--devicesfile</b> <i>String</i> <br/> A file listing devices that LVM should use. The file must exist in <i>/etc/lvm/devices/</i> and is managed with the <b>lvmdevices</b>(8) command. This overrides the <b><a href="/docs/linux/man/5-lvm-conf/">lvm.conf</a></b>(5) <b>devices/devicesfile</b> and <b>devices/use_devicesfile</b> settings.</p>
<p><b>--driverloaded</b> <b>y</b>|<b>n</b> <br/> If set to no, the command will not attempt to use device-mapper. For testing and debugging.</p>
<p><b>-f</b>|<b>--force</b> ... <br/> Override various checks, confirmations and protections. Use with extreme caution.</p>
<p><b>-h</b>|<b>--help</b> <br/> Display help text.</p>
<p><b>-K</b>|<b>--ignoreactivationskip</b> <br/> Ignore the &quot;activation skip&quot; LV flag during activation to allow LVs with the flag set to be activated.</p>
<p><b>--ignorelockingfailure</b> <br/> Allows a command to continue with read-only metadata operations after locking failures.</p>
<p><b>--ignoremonitoring</b> <br/> Do not interact with dmeventd unless --monitor is specified. Do not use this if dmeventd is already monitoring a device.</p>
<p><b>--journal</b> <i>String</i> <br/> Record information in the systemd journal. This information is in addition to information enabled by the lvm.conf log/journal setting. command: record information about the command. output: record the default command output. debug: record full command debugging.</p>
<p><b>--lockopt</b> <i>String</i> <br/> Used to pass options for special cases to lvmlockd. See <b><a href="/docs/linux/man/8-lvmlockd/">lvmlockd</a></b>(8) for more information.</p>
<p><b>--lockstart</b> <br/> Start the lockspace of a shared VG in lvmlockd. lvmlockd locks becomes available for the VG, allowing LVM to use the VG. See <b><a href="/docs/linux/man/8-lvmlockd/">lvmlockd</a></b>(8) for more information.</p>
<p><b>--lockstop</b> <br/> Stop the lockspace of a shared VG in lvmlockd. lvmlockd locks become unavailable for the VG, preventing LVM from using the VG. See <b><a href="/docs/linux/man/8-lvmlockd/">lvmlockd</a></b>(8) for more information.</p>
<p><b>--locktype</b> <b>sanlock</b>|<b>dlm</b>|<b>none</b> <br/> Change the VG lock type to or from a shared lock type used with lvmlockd. See <b><a href="/docs/linux/man/8-lvmlockd/">lvmlockd</a></b>(8) for more information.</p>
<p><b>-l</b>|<b>--logicalvolume</b> <i>Number</i> <br/> Sets the maximum number of LVs allowed in a VG.</p>
<p><b>--longhelp</b> <br/> Display long help text.</p>
<p><b>--majoritypvs</b> <br/> Change the VG system ID if the majority of PVs in the VG are present (one more than half).</p>
<p><b>-p</b>|<b>--maxphysicalvolumes</b> <i>Number</i> <br/> Sets the maximum number of PVs that can belong to the VG. The value 0 removes any limitation. For large numbers of PVs, also see options --pvmetadatacopies, and --vgmetadatacopies for improving performance.</p>
<p><b>--metadataprofile</b> <i>String</i> <br/> The metadata profile to use for command configuration. See <b><a href="/docs/linux/man/5-lvm-conf/">lvm.conf</a></b>(5) for more information about profiles.</p>
<p><b>--monitor</b> <b>y</b>|<b>n</b> <br/> Start (yes) or stop (no) monitoring an LV with dmeventd. dmeventd monitors kernel events for an LV, and performs automated maintenance for the LV in response to specific events. See <b><a href="/docs/linux/man/8-dmeventd/">dmeventd</a></b>(8) for more information.</p>
<p><b>--nohints</b> <br/> Do not use the hints file to locate devices for PVs. A command may read more devices to find PVs when hints are not used. The command will still perform standard hint file invalidation where appropriate.</p>
<p><b>--nolocking</b> <br/> Disable locking. Use with caution, concurrent commands may produce incorrect results.</p>
<p><b>--noudevsync</b> <br/> Disables udev synchronization. The process will not wait for notification from udev. It will continue irrespective of any possible udev processing in the background. Only use this if udev is not running or has rules that ignore the devices LVM creates.</p>
<p><b>-P</b>|<b>--partial</b> <br/> Commands will do their best to activate LVs with missing PV extents. Missing extents may be replaced with error or zero segments according to the missing_stripe_filler setting. Metadata may not be changed with this option.</p>
<p><b>-s</b>|<b>--physicalextentsize</b> <i>Size</i>[m|UNIT] <br/> Sets the physical extent size of PVs in the VG. The value must be either a power of 2 of at least 1 sector (where the sector size is the largest sector size of the PVs currently used in the VG), or at least 128 KiB. Once this value has been set, it is difficult to change without recreating the VG, unless no extents need moving. Before increasing the physical extent size, you might need to use lvresize, pvresize and/or pvmove so that everything fits. For example, every contiguous range of extents used in a LV must start and end on an extent boundary.</p>
<p><b>--poll</b> <b>y</b>|<b>n</b> <br/> When yes, start the background transformation of an LV. An incomplete transformation, e.g. pvmove or lvconvert interrupted by reboot or crash, can be restarted from the last checkpoint with --poll y. When no, background transformation of an LV will not occur, and the transformation will not complete. It may not be appropriate to immediately poll an LV after activation, in which case --poll n can be used to defer polling until a later --poll y command.</p>
<p><b>--profile</b> <i>String</i> <br/> An alias for --commandprofile or --metadataprofile, depending on the command.</p>
<p><b>--pvmetadatacopies</b> <b>0</b>|<b>1</b>|<b>2</b> <br/> The number of metadata areas to set aside on a PV for storing VG metadata. When 2, one copy of the VG metadata is stored at the front of the PV and a second copy is stored at the end. When 1, one copy of the VG metadata is stored at the front of the PV. When 0, no copies of the VG metadata are stored on the given PV. This may be useful in VGs containing many PVs (this places limitations on the ability to use vgsplit later.)</p>
<p><b>-q</b>|<b>--quiet</b> ... <br/> Suppress output and log messages. Overrides --debug and --verbose. Repeat once to also suppress any prompts with answer 'no'.</p>
<p><b>--readonly</b> <br/> Prevent the command from making changes, including activation and metadata updates. (See --permission r for read only LVs.)</p>
<p><b>--refresh</b> <br/> If the LV is active, reload its metadata. In an environment where udev is used to manage the /dev content, usage of this option is highly recommended. This is because refresh also regenerates udev events for an LV based on which existing udev rules are applied to set the /dev content and permissions. Also, this operation may be useful if something has gone wrong, or if some form of manual LV sharing is being used.</p>
<p><b>--reportformat</b> <b>basic</b>|<b>json</b>|<b>json_std</b> <br/> Overrides current output format for reports which is defined globally by the report/output_format setting in <b><a href="/docs/linux/man/5-lvm-conf/">lvm.conf</a></b>(5). <b>basic</b> is the original format with columns and rows. If there is more than one report per command, each report is prefixed with the report name for identification. <b>json</b> produces report output in JSON format. <b>json_std</b> produces report output in JSON format which is more compliant with JSON standard. See <b><a href="/docs/linux/man/7-lvmreport/">lvmreport</a></b>(7) for more information.</p>
<p><b>-x</b>|<b>--resizeable</b> <b>y</b>|<b>n</b> <br/> Enables or disables the addition or removal of PVs to/from a VG (by vgextend/vgreduce).</p>
<p><b>-S</b>|<b>--select</b> <i>String</i> <br/> Select objects for processing and reporting based on specified criteria. The criteria syntax is described by <b>--select help</b> and <b><a href="/docs/linux/man/7-lvmreport/">lvmreport</a></b>(7). For reporting commands, one row is displayed for each object matching the criteria. See <b>--options help</b> for selectable object fields. Rows can be displayed with an additional &quot;selected&quot; field (-o selected) showing 1 if the row matches the selection and 0 otherwise. For non-reporting commands which process LVM entities, the selection is used to choose items to process.</p>
<p><b>--setautoactivation</b> <b>y</b>|<b>n</b> <br/> Set the autoactivation property on a VG or LV. Display the property with vgs or lvs &quot;-o autoactivation&quot;. When the autoactivation property is disabled, the VG or LV will not be activated by a command doing autoactivation (vgchange, lvchange, or pvscan using -aay.) If autoactivation is disabled on a VG, no LVs will be autoactivated in that VG, and the LV autoactivation property has no effect. If autoactivation is enabled on a VG, autoactivation can be disabled for individual LVs.</p>
<p><b>--sysinit</b> <br/> Indicates that vgchange/lvchange is being invoked from early system initialisation scripts (e.g. rc.sysinit or an initrd), before writable filesystems are available. As such, some functionality needs to be disabled and this option acts as a shortcut which selects an appropriate set of options. Currently, this is equivalent to using --ignorelockingfailure, --ignoremonitoring, --poll n, and setting env var LVM_SUPPRESS_LOCKING_FAILURE_MESSAGES. vgchange/lvchange skip autoactivation, and defer to pvscan autoactivation.</p>
<p><b>--systemid</b> <i>String</i> <br/> Changes the system ID of the VG. Using this option requires caution because the VG may become foreign to the host running the command, leaving the host unable to access it. See <b><a href="/docs/linux/man/7-lvmsystemid/">lvmsystemid</a></b>(7) for more information.</p>
<p><b>-t</b>|<b>--test</b> <br/> Run in test mode. Commands will not update metadata. This is implemented by disabling all metadata writing but nevertheless returning success to the calling function. This may lead to unusual error messages in multi-stage operations if a tool relies on reading back metadata it believes has changed but hasn't.</p>
<p><b>-u</b>|<b>--uuid</b> <br/> Generate new random UUID for specified VGs.</p>
<p><b>-v</b>|<b>--verbose</b> ... <br/> Set verbose level. Repeat from 1 to 4 times to increase the detail of messages sent to stdout and stderr.</p>
<p><b>--version</b> <br/> Display version information.</p>
<p><b>--</b>[<b>vg</b>]<b>metadatacopies</b> <b>all</b>|<b>unmanaged</b>|<i>Number</i> <br/> Number of copies of the VG metadata that are kept. VG metadata is kept in VG metadata areas on PVs in the VG, i.e. reserved space at the start and/or end of the PVs. Keeping a copy of the VG metadata on every PV can reduce performance in VGs containing a large number of PVs. When this number is set to a non-zero value, LVM will automatically choose PVs on which to store metadata, using the metadataignore flags on PVs to achieve the specified number. The number can also be replaced with special string values: <b>unmanaged</b> causes LVM to not automatically manage the PV metadataignore flags. <b>all</b> causes LVM to first clear the metadataignore flags on all PVs, and then to become unmanaged.</p>
<p><b>-y</b>|<b>--yes</b> <br/> Do not prompt for confirmation interactively but always assume the answer yes. Use with extreme caution. (For automatic no, see -qq.)</p> <h2>VARIABLES</h2>
<dl> 
<dt><i>VG</i></dt> 
<dd>Volume Group name. See <b><a href="/docs/linux/man/8-lvm/">lvm</a></b>(8) for valid names.</dd> 
<dt><i>Tag</i></dt> 
<dd>Tag name. See <b><a href="/docs/linux/man/8-lvm/">lvm</a></b>(8) for information about tag names and using tags in place of a VG, LV or PV.</dd> 
<dt><i>Select</i></dt> 
<dd>Select indicates that a required positional parameter can be omitted if the <b>--select</b> option is used. No arg appears in this position.</dd> 
<dt><i>String</i></dt> 
<dd>See the option description for information about the string content.</dd> 
<dt><i>Size</i>[UNIT]</dt> 
<dd>Size is an input number that accepts an optional unit. Input units are always treated as base two values, regardless of capitalization, e.g. 'k' and 'K' both refer to 1024. The default input unit is specified by letter, followed by |UNIT. UNIT represents other possible input units: <b>b</b>|<b>B</b> is bytes, <b>s</b>|<b>S</b> is sectors of 512 bytes, <b>k</b>|<b>K</b> is KiB, <b>m</b>|<b>M</b> is MiB, <b>g</b>|<b>G</b> is GiB, <b>t</b>|<b>T</b> is TiB, <b>p</b>|<b>P</b> is PiB, <b>e</b>|<b>E</b> is EiB. (This should not be confused with the output control --units, where capital letters mean multiple of 1000.)</dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<p>See <b><a href="/docs/linux/man/8-lvm/">lvm</a></b>(8) for information about environment variables used by lvm. For example, LVM_VG_NAME can generally be substituted for a required VG parameter.</p> <h2>NOTES</h2>
<p>If vgchange recognizes COW snapshot LVs that were dropped because they ran out of space, it displays a message informing the administrator that the snapshots should be removed.</p> <h2>EXAMPLES</h2>
<p>Activate all LVs in all VGs on all existing devices. <br/> <b>vgchange -a y</b></p>
<p>Change the maximum number of LVs for an inactive VG. <br/> <b>vgchange -l 128 vg00</b></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-lvm/">lvm</a></b>(8), <b><a href="/docs/linux/man/5-lvm-conf/">lvm.conf</a></b>(5), <b><a href="/docs/linux/man/8-lvmconfig/">lvmconfig</a></b>(8), <b>lvmdevices</b>(8),</p>
<p><b><a href="/docs/linux/man/8-pvchange/">pvchange</a></b>(8), <b><a href="/docs/linux/man/8-pvck/">pvck</a></b>(8), <b><a href="/docs/linux/man/8-pvcreate/">pvcreate</a></b>(8), <b><a href="/docs/linux/man/8-pvdisplay/">pvdisplay</a></b>(8), <b><a href="/docs/linux/man/8-pvmove/">pvmove</a></b>(8), <b><a href="/docs/linux/man/8-pvremove/">pvremove</a></b>(8), <b><a href="/docs/linux/man/8-pvresize/">pvresize</a></b>(8), <b><a href="/docs/linux/man/8-pvs/">pvs</a></b>(8), <b><a href="/docs/linux/man/8-pvscan/">pvscan</a></b>(8),</p>
<p><b><a href="/docs/linux/man/8-vgcfgbackup/">vgcfgbackup</a></b>(8), <b><a href="/docs/linux/man/8-vgcfgrestore/">vgcfgrestore</a></b>(8), <b><a href="/docs/linux/man/8-vgchange/">vgchange</a></b>(8), <b><a href="/docs/linux/man/8-vgck/">vgck</a></b>(8), <b><a href="/docs/linux/man/8-vgcreate/">vgcreate</a></b>(8), <b><a href="/docs/linux/man/8-vgconvert/">vgconvert</a></b>(8), <b><a href="/docs/linux/man/8-vgdisplay/">vgdisplay</a></b>(8), <b><a href="/docs/linux/man/8-vgexport/">vgexport</a></b>(8), <b><a href="/docs/linux/man/8-vgextend/">vgextend</a></b>(8), <b><a href="/docs/linux/man/8-vgimport/">vgimport</a></b>(8), <b><a href="/docs/linux/man/8-vgimportclone/">vgimportclone</a></b>(8), <b>vgimportdevices</b>(8), <b><a href="/docs/linux/man/8-vgmerge/">vgmerge</a></b>(8), <b><a href="/docs/linux/man/8-vgmknodes/">vgmknodes</a></b>(8), <b><a href="/docs/linux/man/8-vgreduce/">vgreduce</a></b>(8), <b><a href="/docs/linux/man/8-vgremove/">vgremove</a></b>(8), <b><a href="/docs/linux/man/8-vgrename/">vgrename</a></b>(8), <b><a href="/docs/linux/man/8-vgs/">vgs</a></b>(8), <b><a href="/docs/linux/man/8-vgscan/">vgscan</a></b>(8), <b><a href="/docs/linux/man/8-vgsplit/">vgsplit</a></b>(8),</p>
<p><b><a href="/docs/linux/man/8-lvcreate/">lvcreate</a></b>(8), <b><a href="/docs/linux/man/8-lvchange/">lvchange</a></b>(8), <b><a href="/docs/linux/man/8-lvconvert/">lvconvert</a></b>(8), <b><a href="/docs/linux/man/8-lvdisplay/">lvdisplay</a></b>(8), <b><a href="/docs/linux/man/8-lvextend/">lvextend</a></b>(8), <b><a href="/docs/linux/man/8-lvreduce/">lvreduce</a></b>(8), <b><a href="/docs/linux/man/8-lvremove/">lvremove</a></b>(8), <b><a href="/docs/linux/man/8-lvrename/">lvrename</a></b>(8), <b><a href="/docs/linux/man/8-lvresize/">lvresize</a></b>(8), <b><a href="/docs/linux/man/8-lvs/">lvs</a></b>(8), <b><a href="/docs/linux/man/8-lvscan/">lvscan</a></b>(8),</p>
<p><b><a href="/docs/linux/man/8-lvm-fullreport/">lvm-fullreport</a></b>(8), <b><a href="/docs/linux/man/8-lvm-lvpoll/">lvm-lvpoll</a></b>(8), <b><a href="/docs/linux/man/8-blkdeactivate/">blkdeactivate</a></b>(8), <b><a href="/docs/linux/man/8-lvmdump/">lvmdump</a></b>(8),</p>
<p><b><a href="/docs/linux/man/8-dmeventd/">dmeventd</a></b>(8), <b><a href="/docs/linux/man/8-lvmpolld/">lvmpolld</a></b>(8), <b><a href="/docs/linux/man/8-lvmlockd/">lvmlockd</a></b>(8), <b><a href="/docs/linux/man/8-lvmlockctl/">lvmlockctl</a></b>(8), <b><a href="/docs/linux/man/8-cmirrord/">cmirrord</a></b>(8), <b>lvmdbusd</b>(8), <b><a href="/docs/linux/man/8-fsadm/">fsadm</a></b>(8),</p>
<p><b><a href="/docs/linux/man/7-lvmsystemid/">lvmsystemid</a></b>(7), <b><a href="/docs/linux/man/7-lvmreport/">lvmreport</a></b>(7), <b><a href="/docs/linux/man/7-lvmcache/">lvmcache</a></b>(7), <b><a href="/docs/linux/man/7-lvmraid/">lvmraid</a></b>(7), <b><a href="/docs/linux/man/7-lvmthin/">lvmthin</a></b>(7), <b><a href="/docs/linux/man/7-lvmvdo/">lvmvdo</a></b>(7), <b>lvmautoactivation</b>(7)</p>
