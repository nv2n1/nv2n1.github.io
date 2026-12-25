---
title: "vgcreate(8)"
name: "vgcreate"
section: "8"
letter: "v"
url: "/docs/linux/man/8-vgcreate/"
description: "vgcreate – Create a volume group"
---

<p>vgcreate – Create a volume group</p> <h2>SYNOPSIS</h2>
<pre><code>vgcreate position_args
  
   [ option_args ]</code></pre><h2>DESCRIPTION</h2>
<p>vgcreate creates a new VG on block devices. If the devices were not previously initialized as PVs with <b><a href="/docs/linux/man/8-pvcreate/">pvcreate</a></b>(8), vgcreate will initialize them, making them PVs. The pvcreate options for initializing devices are also available with vgcreate.</p>
<p>When vgcreate uses an existing PV, that PV's existing values for metadata size, PE start, etc, are used, even if different values are specified in the vgcreate command. To change these values, first use pvremove on the device.</p> <h2>USAGE</h2>
<p><b>vgcreate</b> <i>VG</i><i>_new</i> <i>PV</i> ... <br/>
</p>
<p>[ <b>-A</b>|<b>--autobackup</b> <b>y</b>|<b>n</b> ]
<br/>
[ <b>-c</b>|<b>--clustered</b> <b>y</b>|<b>n</b> ]
<br/>
[ <b>-l</b>|<b>--maxlogicalvolumes</b> <i>Number</i> ]
<br/>
[ <b>-p</b>|<b>--maxphysicalvolumes</b> <i>Number</i> ]
<br/>
[ <b>-M</b>|<b>--metadatatype</b> <b>lvm2</b> ]
<br/>
[ <b>-s</b>|<b>--physicalextentsize</b> <i>Size</i>[m|UNIT] ]
<br/>
[ <b>-f</b>|<b>--force</b> ]
<br/>
[ <b>-Z</b>|<b>--zero</b> <b>y</b>|<b>n</b> ]
<br/>
[ <b>--addtag</b> <i>Tag</i> ]
<br/>
[ <b>--alloc</b> <b>contiguous</b>|<b>cling</b>|<b>cling_by_tags</b>|<b>normal</b>|<b>anywhere</b>|<b>inherit</b> ]
<br/>
[ <b>--metadataprofile</b> <i>String</i> ]
<br/>
[ <b>--labelsector</b> <i>Number</i> ]
<br/>
[ <b>--metadatasize</b> <i>Size</i>[m|UNIT] ]
<br/>
[ <b>--pvmetadatacopies</b> <b>0</b>|<b>1</b>|<b>2</b> ]
<br/>
[ <b>--</b>[<b>vg</b>]<b>metadatacopies</b> <b>all</b>|<b>unmanaged</b>|<i>Number</i> ]
<br/>
[ <b>--reportformat</b> <b>basic</b>|<b>json</b>|<b>json_std</b> ]
<br/>
[ <b>--dataalignment</b> <i>Size</i>[k|UNIT] ]
<br/>
[ <b>--dataalignmentoffset</b> <i>Size</i>[k|UNIT] ]
<br/>
[ <b>--shared</b> ]
<br/>
[ <b>--systemid</b> <i>String</i> ]
<br/>
[ <b>--locktype</b> <b>sanlock</b>|<b>dlm</b>|<b>none</b> ]
<br/>
[ <b>--setautoactivation</b> <b>y</b>|<b>n</b> ]
<br/>
[ COMMON_OPTIONS ]</p>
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
<p><b>--addtag</b> <i>Tag</i> <br/> Adds a tag to a PV, VG or LV. This option can be repeated to add multiple tags at once. See <b><a href="/docs/linux/man/8-lvm/">lvm</a></b>(8) for information about tags.</p>
<p><b>--alloc</b> <b>contiguous</b>|<b>cling</b>|<b>cling_by_tags</b>|<b>normal</b>|<b>anywhere</b>|<b>inherit</b> <br/> Determines the allocation policy when a command needs to allocate Physical Extents (PEs) from the VG. Each VG and LV has an allocation policy which can be changed with vgchange/lvchange, or overridden on the command line. <b>normal</b> applies common sense rules such as not placing parallel stripes on the same PV. <b>inherit</b> applies the VG policy to an LV. <b>contiguous</b> requires new PEs be placed adjacent to existing PEs. <b>cling</b> places new PEs on the same PV as existing PEs in the same stripe of the LV. If there are sufficient PEs for an allocation, but normal does not use them, <b>anywhere</b> will use them even if it reduces performance, e.g. by placing two stripes on the same PV. Optional positional PV args on the command line can also be used to limit which PVs the command will use for allocation. See <b><a href="/docs/linux/man/8-lvm/">lvm</a></b>(8) for more information about allocation.</p>
<p><b>-A</b>|<b>--autobackup</b> <b>y</b>|<b>n</b> <br/> Specifies if metadata should be backed up automatically after a change. Enabling this is strongly advised! See <b><a href="/docs/linux/man/8-vgcfgbackup/">vgcfgbackup</a></b>(8) for more information.</p>
<p><b>-c</b>|<b>--clustered</b> <b>y</b>|<b>n</b> <br/> This option was specific to clvm and is now replaced by the --shared option with <b><a href="/docs/linux/man/8-lvmlockd/">lvmlockd</a></b>(8).</p>
<p><b>--commandprofile</b> <i>String</i> <br/> The command profile to use for command configuration. See <b><a href="/docs/linux/man/5-lvm-conf/">lvm.conf</a></b>(5) for more information about profiles.</p>
<p><b>--config</b> <i>String</i> <br/> Config settings for the command. These override <b><a href="/docs/linux/man/5-lvm-conf/">lvm.conf</a></b>(5) settings. The String arg uses the same format as <b><a href="/docs/linux/man/5-lvm-conf/">lvm.conf</a></b>(5), or may use section/field syntax. See <b><a href="/docs/linux/man/5-lvm-conf/">lvm.conf</a></b>(5) for more information about config.</p>
<p><b>--dataalignment</b> <i>Size</i>[k|UNIT] <br/> Align the start of a PV data area with a multiple of this number. To see the location of the first Physical Extent (PE) of an existing PV, use pvs -o +pe_start. In addition, it may be shifted by an alignment offset, see --dataalignmentoffset. Also specify an appropriate PE size when creating a VG.</p>
<p><b>--dataalignmentoffset</b> <i>Size</i>[k|UNIT] <br/> Shift the start of the PV data area by this additional offset.</p>
<p><b>-d</b>|<b>--debug</b> ... <br/> Set debug level. Repeat from 1 to 6 times to increase the detail of messages sent to the log file and/or syslog (if configured).</p>
<p><b>--devices</b> <i>PV</i> <br/> Restricts the devices that are visible and accessible to the command. Devices not listed will appear to be missing. This option can be repeated, or accepts a comma separated list of devices. This overrides the devices file.</p>
<p><b>--devicesfile</b> <i>String</i> <br/> A file listing devices that LVM should use. The file must exist in <i>/etc/lvm/devices/</i> and is managed with the <b>lvmdevices</b>(8) command. This overrides the <b><a href="/docs/linux/man/5-lvm-conf/">lvm.conf</a></b>(5) <b>devices/devicesfile</b> and <b>devices/use_devicesfile</b> settings.</p>
<p><b>--driverloaded</b> <b>y</b>|<b>n</b> <br/> If set to no, the command will not attempt to use device-mapper. For testing and debugging.</p>
<p><b>-f</b>|<b>--force</b> ... <br/> Override various checks, confirmations and protections. Use with extreme caution.</p>
<p><b>-h</b>|<b>--help</b> <br/> Display help text.</p>
<p><b>--journal</b> <i>String</i> <br/> Record information in the systemd journal. This information is in addition to information enabled by the lvm.conf log/journal setting. command: record information about the command. output: record the default command output. debug: record full command debugging.</p>
<p><b>--labelsector</b> <i>Number</i> <br/> By default the PV is labelled with an LVM2 identifier in its second sector (sector 1). This lets you use a different sector near the start of the disk (between 0 and 3 inclusive - see LABEL_SCAN_SECTORS in the source). Use with care.</p>
<p><b>--lockopt</b> <i>String</i> <br/> Used to pass options for special cases to lvmlockd. See <b><a href="/docs/linux/man/8-lvmlockd/">lvmlockd</a></b>(8) for more information.</p>
<p><b>--locktype</b> <b>sanlock</b>|<b>dlm</b>|<b>none</b> <br/> Specify the VG lock type directly in place of using --shared. See <b><a href="/docs/linux/man/8-lvmlockd/">lvmlockd</a></b>(8) for more information.</p>
<p><b>--longhelp</b> <br/> Display long help text.</p>
<p><b>-l</b>|<b>--maxlogicalvolumes</b> <i>Number</i> <br/> Sets the maximum number of LVs allowed in a VG.</p>
<p><b>-p</b>|<b>--maxphysicalvolumes</b> <i>Number</i> <br/> Sets the maximum number of PVs that can belong to the VG. The value 0 removes any limitation. For large numbers of PVs, also see options --pvmetadatacopies, and --vgmetadatacopies for improving performance.</p>
<p><b>--metadataprofile</b> <i>String</i> <br/> The metadata profile to use for command configuration. See <b><a href="/docs/linux/man/5-lvm-conf/">lvm.conf</a></b>(5) for more information about profiles.</p>
<p><b>--metadatasize</b> <i>Size</i>[m|UNIT] <br/> The approximate amount of space used for each VG metadata area. The size may be rounded.</p>
<p><b>-M</b>|<b>--metadatatype</b> <b>lvm2</b> <br/> Specifies the type of on-disk metadata to use. <b>lvm2</b> (or just <b>2</b>) is the current, standard format. <b>lvm1</b> (or just <b>1</b>) is no longer used.</p>
<p><b>--nohints</b> <br/> Do not use the hints file to locate devices for PVs. A command may read more devices to find PVs when hints are not used. The command will still perform standard hint file invalidation where appropriate.</p>
<p><b>--nolocking</b> <br/> Disable locking. Use with caution, concurrent commands may produce incorrect results.</p>
<p><b>-s</b>|<b>--physicalextentsize</b> <i>Size</i>[m|UNIT] <br/> Sets the physical extent size of PVs in the VG. The value must be either a power of 2 of at least 1 sector (where the sector size is the largest sector size of the PVs currently used in the VG), or at least 128 KiB. Once this value has been set, it is difficult to change without recreating the VG, unless no extents need moving.</p>
<p><b>--profile</b> <i>String</i> <br/> An alias for --commandprofile or --metadataprofile, depending on the command.</p>
<p><b>--pvmetadatacopies</b> <b>0</b>|<b>1</b>|<b>2</b> <br/> The number of metadata areas to set aside on a PV for storing VG metadata. When 2, one copy of the VG metadata is stored at the front of the PV and a second copy is stored at the end. When 1, one copy of the VG metadata is stored at the front of the PV. When 0, no copies of the VG metadata are stored on the given PV. This may be useful in VGs containing many PVs (this places limitations on the ability to use vgsplit later.)</p>
<p><b>-q</b>|<b>--quiet</b> ... <br/> Suppress output and log messages. Overrides --debug and --verbose. Repeat once to also suppress any prompts with answer 'no'.</p>
<p><b>--reportformat</b> <b>basic</b>|<b>json</b>|<b>json_std</b> <br/> Overrides current output format for reports which is defined globally by the report/output_format setting in <b><a href="/docs/linux/man/5-lvm-conf/">lvm.conf</a></b>(5). <b>basic</b> is the original format with columns and rows. If there is more than one report per command, each report is prefixed with the report name for identification. <b>json</b> produces report output in JSON format. <b>json_std</b> produces report output in JSON format which is more compliant with JSON standard. See <b><a href="/docs/linux/man/7-lvmreport/">lvmreport</a></b>(7) for more information.</p>
<p><b>--setautoactivation</b> <b>y</b>|<b>n</b> <br/> Set the autoactivation property on a VG or LV. Display the property with vgs or lvs &quot;-o autoactivation&quot;. When the autoactivation property is disabled, the VG or LV will not be activated by a command doing autoactivation (vgchange, lvchange, or pvscan using -aay.) If autoactivation is disabled on a VG, no LVs will be autoactivated in that VG, and the LV autoactivation property has no effect. If autoactivation is enabled on a VG, autoactivation can be disabled for individual LVs.</p>
<p><b>--shared</b> <br/> Create a shared VG using lvmlockd if LVM is compiled with lockd support. lvmlockd will select lock type sanlock or dlm depending on which lock manager is running. This allows multiple hosts to share a VG on shared devices. lvmlockd and a lock manager must be configured and running. See <b><a href="/docs/linux/man/8-lvmlockd/">lvmlockd</a></b>(8) for more information about shared VGs.</p>
<p><b>--systemid</b> <i>String</i> <br/> Specifies the system ID that will be given to the new VG, overriding the system ID of the host running the command. A VG is normally created without this option, in which case the new VG is given the system ID of the host creating it. Using this option requires caution because the system ID of the new VG may not match the system ID of the host running the command, leaving the VG inaccessible to the host. See <b><a href="/docs/linux/man/7-lvmsystemid/">lvmsystemid</a></b>(7) for more information.</p>
<p><b>-t</b>|<b>--test</b> <br/> Run in test mode. Commands will not update metadata. This is implemented by disabling all metadata writing but nevertheless returning success to the calling function. This may lead to unusual error messages in multi-stage operations if a tool relies on reading back metadata it believes has changed but hasn't.</p>
<p><b>-v</b>|<b>--verbose</b> ... <br/> Set verbose level. Repeat from 1 to 4 times to increase the detail of messages sent to stdout and stderr.</p>
<p><b>--version</b> <br/> Display version information.</p>
<p><b>--</b>[<b>vg</b>]<b>metadatacopies</b> <b>all</b>|<b>unmanaged</b>|<i>Number</i> <br/> Number of copies of the VG metadata that are kept. VG metadata is kept in VG metadata areas on PVs in the VG, i.e. reserved space at the start and/or end of the PVs. Keeping a copy of the VG metadata on every PV can reduce performance in VGs containing a large number of PVs. When this number is set to a non-zero value, LVM will automatically choose PVs on which to store metadata, using the metadataignore flags on PVs to achieve the specified number. The number can also be replaced with special string values: <b>unmanaged</b> causes LVM to not automatically manage the PV metadataignore flags. <b>all</b> causes LVM to first clear the metadataignore flags on all PVs, and then to become unmanaged.</p>
<p><b>-y</b>|<b>--yes</b> <br/> Do not prompt for confirmation interactively but always assume the answer yes. Use with extreme caution. (For automatic no, see -qq.)</p>
<p><b>-Z</b>|<b>--zero</b> <b>y</b>|<b>n</b> <br/> Controls if the first 4 sectors (2048 bytes) of the device are wiped. The default is to wipe these sectors unless either or both of --restorefile or --uuid are specified.</p> <h2>VARIABLES</h2>
<dl> 
<dt><i>VG</i></dt> 
<dd>Volume Group name. See <b><a href="/docs/linux/man/8-lvm/">lvm</a></b>(8) for valid names.</dd> 
<dt><i>PV</i></dt> 
<dd>Physical Volume name, a device path under /dev. For commands managing physical extents, a PV positional arg generally accepts a suffix indicating a range (or multiple ranges) of physical extents (PEs). When the first PE is omitted, it defaults to the start of the device, and when the last PE is omitted it defaults to end. Start and end range (inclusive): <i>PV</i>[<b>:</b><i>PE</i><b>-</b><i>PE</i>]... Start and length range (counting from 0): <i>PV</i>[<b>:</b><i>PE</i><b>+</b><i>PE</i>]...</dd> 
<dt><i>String</i></dt> 
<dd>See the option description for information about the string content.</dd> 
<dt><i>Size</i>[UNIT]</dt> 
<dd>Size is an input number that accepts an optional unit. Input units are always treated as base two values, regardless of capitalization, e.g. 'k' and 'K' both refer to 1024. The default input unit is specified by letter, followed by |UNIT. UNIT represents other possible input units: <b>b</b>|<b>B</b> is bytes, <b>s</b>|<b>S</b> is sectors of 512 bytes, <b>k</b>|<b>K</b> is KiB, <b>m</b>|<b>M</b> is MiB, <b>g</b>|<b>G</b> is GiB, <b>t</b>|<b>T</b> is TiB, <b>p</b>|<b>P</b> is PiB, <b>e</b>|<b>E</b> is EiB. (This should not be confused with the output control --units, where capital letters mean multiple of 1000.)</dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<p>See <b><a href="/docs/linux/man/8-lvm/">lvm</a></b>(8) for information about environment variables used by lvm. For example, LVM_VG_NAME can generally be substituted for a required VG parameter.</p> <h2>EXAMPLES</h2>
<p>Create a VG with two PVs, using the default physical extent size. <br/> <b>vgcreate myvg /dev/sdk1 /dev/sdl1</b></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-lvm/">lvm</a></b>(8), <b><a href="/docs/linux/man/5-lvm-conf/">lvm.conf</a></b>(5), <b><a href="/docs/linux/man/8-lvmconfig/">lvmconfig</a></b>(8), <b>lvmdevices</b>(8),</p>
<p><b><a href="/docs/linux/man/8-pvchange/">pvchange</a></b>(8), <b><a href="/docs/linux/man/8-pvck/">pvck</a></b>(8), <b><a href="/docs/linux/man/8-pvcreate/">pvcreate</a></b>(8), <b><a href="/docs/linux/man/8-pvdisplay/">pvdisplay</a></b>(8), <b><a href="/docs/linux/man/8-pvmove/">pvmove</a></b>(8), <b><a href="/docs/linux/man/8-pvremove/">pvremove</a></b>(8), <b><a href="/docs/linux/man/8-pvresize/">pvresize</a></b>(8), <b><a href="/docs/linux/man/8-pvs/">pvs</a></b>(8), <b><a href="/docs/linux/man/8-pvscan/">pvscan</a></b>(8),</p>
<p><b><a href="/docs/linux/man/8-vgcfgbackup/">vgcfgbackup</a></b>(8), <b><a href="/docs/linux/man/8-vgcfgrestore/">vgcfgrestore</a></b>(8), <b><a href="/docs/linux/man/8-vgchange/">vgchange</a></b>(8), <b><a href="/docs/linux/man/8-vgck/">vgck</a></b>(8), <b><a href="/docs/linux/man/8-vgcreate/">vgcreate</a></b>(8), <b><a href="/docs/linux/man/8-vgconvert/">vgconvert</a></b>(8), <b><a href="/docs/linux/man/8-vgdisplay/">vgdisplay</a></b>(8), <b><a href="/docs/linux/man/8-vgexport/">vgexport</a></b>(8), <b><a href="/docs/linux/man/8-vgextend/">vgextend</a></b>(8), <b><a href="/docs/linux/man/8-vgimport/">vgimport</a></b>(8), <b><a href="/docs/linux/man/8-vgimportclone/">vgimportclone</a></b>(8), <b>vgimportdevices</b>(8), <b><a href="/docs/linux/man/8-vgmerge/">vgmerge</a></b>(8), <b><a href="/docs/linux/man/8-vgmknodes/">vgmknodes</a></b>(8), <b><a href="/docs/linux/man/8-vgreduce/">vgreduce</a></b>(8), <b><a href="/docs/linux/man/8-vgremove/">vgremove</a></b>(8), <b><a href="/docs/linux/man/8-vgrename/">vgrename</a></b>(8), <b><a href="/docs/linux/man/8-vgs/">vgs</a></b>(8), <b><a href="/docs/linux/man/8-vgscan/">vgscan</a></b>(8), <b><a href="/docs/linux/man/8-vgsplit/">vgsplit</a></b>(8),</p>
<p><b><a href="/docs/linux/man/8-lvcreate/">lvcreate</a></b>(8), <b><a href="/docs/linux/man/8-lvchange/">lvchange</a></b>(8), <b><a href="/docs/linux/man/8-lvconvert/">lvconvert</a></b>(8), <b><a href="/docs/linux/man/8-lvdisplay/">lvdisplay</a></b>(8), <b><a href="/docs/linux/man/8-lvextend/">lvextend</a></b>(8), <b><a href="/docs/linux/man/8-lvreduce/">lvreduce</a></b>(8), <b><a href="/docs/linux/man/8-lvremove/">lvremove</a></b>(8), <b><a href="/docs/linux/man/8-lvrename/">lvrename</a></b>(8), <b><a href="/docs/linux/man/8-lvresize/">lvresize</a></b>(8), <b><a href="/docs/linux/man/8-lvs/">lvs</a></b>(8), <b><a href="/docs/linux/man/8-lvscan/">lvscan</a></b>(8),</p>
<p><b><a href="/docs/linux/man/8-lvm-fullreport/">lvm-fullreport</a></b>(8), <b><a href="/docs/linux/man/8-lvm-lvpoll/">lvm-lvpoll</a></b>(8), <b><a href="/docs/linux/man/8-blkdeactivate/">blkdeactivate</a></b>(8), <b><a href="/docs/linux/man/8-lvmdump/">lvmdump</a></b>(8),</p>
<p><b><a href="/docs/linux/man/8-dmeventd/">dmeventd</a></b>(8), <b><a href="/docs/linux/man/8-lvmpolld/">lvmpolld</a></b>(8), <b><a href="/docs/linux/man/8-lvmlockd/">lvmlockd</a></b>(8), <b><a href="/docs/linux/man/8-lvmlockctl/">lvmlockctl</a></b>(8), <b><a href="/docs/linux/man/8-cmirrord/">cmirrord</a></b>(8), <b>lvmdbusd</b>(8), <b><a href="/docs/linux/man/8-fsadm/">fsadm</a></b>(8),</p>
<p><b><a href="/docs/linux/man/7-lvmsystemid/">lvmsystemid</a></b>(7), <b><a href="/docs/linux/man/7-lvmreport/">lvmreport</a></b>(7), <b><a href="/docs/linux/man/7-lvmcache/">lvmcache</a></b>(7), <b><a href="/docs/linux/man/7-lvmraid/">lvmraid</a></b>(7), <b><a href="/docs/linux/man/7-lvmthin/">lvmthin</a></b>(7), <b><a href="/docs/linux/man/7-lvmvdo/">lvmvdo</a></b>(7), <b>lvmautoactivation</b>(7)</p>
