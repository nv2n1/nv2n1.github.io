---
title: "lvextend(8)"
name: "lvextend"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lvextend/"
description: "lvextend – Add space to a logical volume"
---

<p>lvextend – Add space to a logical volume</p> <h2>SYNOPSIS</h2>
<p>lvextend option_args position_args [ option_args ] [ position_args ]</p><p>--alloc contiguous|cling|cling_by_tags|normal|anywhere|inherit -A|--autobackup y|n --commandprofile String --config String -d|--debug --devices PV --devicesfile String --driverloaded y|n -l|--extents [+]Number[PERCENT] -f|--force --fs String --fsmode String -h|--help --journal String --lockopt String --longhelp -m|--mirrors Number -n|--nofsck --nohints --nolocking --nosync --noudevsync --poolmetadatasize [+]Size[m|UNIT] --profile String -q|--quiet --reportformat basic|json|json_std -r|--resizefs -L|--size [+]Size[m|UNIT] -i|--stripes Number -I|--stripesize Size[k|UNIT] -t|--test --type linear|striped|snapshot|raid|mirror|thin|thin-pool|vdo|vdo-pool|cache|cache-pool|writecache --usepolicies -v|--verbose --version -y|--yes</p><h2>DESCRIPTION</h2>
<p>lvextend extends the size of an LV. This requires allocating logical extents from the VG's free physical extents. If the extension adds a new LV segment, the new segment will use the existing segment type of the LV.</p>
<p>Extending a copy-on-write snapshot LV adds space for COW blocks.</p>
<p>Use <b><a href="/docs/linux/man/8-lvconvert/">lvconvert</a></b>(8) to change the number of data images in a RAID or mirrored LV.</p>
<p>In the usage section below, <b>--size</b> <i>Size</i> can be replaced with <b>--extents</b> <i>Number</i>. See both descriptions the options section.</p> <h2>USAGE</h2>
<p>Extend an LV by a specified size. <br/>
</p>
<p><b>lvextend</b> <b>-L</b>|<b>--size</b> [<b>+</b>]<i>Size</i>[m|UNIT] <i>LV</i> <br/>
</p>
<p>[ <b>-l</b>|<b>--extents</b> [<b>+</b>]<i>Number</i>[PERCENT] ]
<br/>
[ <b>-r</b>|<b>--resizefs</b> ]
<br/>
[ <b>-i</b>|<b>--stripes</b> <i>Number</i> ]
<br/>
[ <b>-I</b>|<b>--stripesize</b> <i>Size</i>[k|UNIT] ]
<br/>
[ <b>--poolmetadatasize</b> [<b>+</b>]<i>Size</i>[m|UNIT] ]
<br/>
[ <b>--fs</b> <i>String</i> ]
<br/>
[ <b>--fsmode</b> <i>String</i> ]
<br/>
[ COMMON_OPTIONS ]</p>
<p>[ <i>PV</i> ... ]</p>
<p>—</p>
<p>Extend an LV by specified PV extents. <br/>
</p>
<p><b>lvextend</b> <i>LV</i> <i>PV</i> ... <br/>
</p>
<p>[ <b>-r</b>|<b>--resizefs</b> ]
<br/>
[ <b>-i</b>|<b>--stripes</b> <i>Number</i> ]
<br/>
[ <b>-I</b>|<b>--stripesize</b> <i>Size</i>[k|UNIT] ]
<br/>
[ <b>--fs</b> <i>String</i> ]
<br/>
[ <b>--fsmode</b> <i>String</i> ]
<br/>
[ COMMON_OPTIONS ]</p>
<p>—</p>
<p>Extend a pool metadata SubLV by a specified size. <br/>
</p>
<p><b>lvextend</b> <b>--poolmetadatasize</b> [<b>+</b>]<i>Size</i>[m|UNIT] <i>LV1</i> <br/>
</p>
<p>[ <b>-i</b>|<b>--stripes</b> <i>Number</i> ]
<br/>
[ <b>-I</b>|<b>--stripesize</b> <i>Size</i>[k|UNIT] ]
<br/>
[ COMMON_OPTIONS ]</p>
<p>[ <i>PV</i> ... ]</p>

<p>LV1 types: linear thinpool</p>
<p>—</p>
<p>Extend an LV according to a predefined policy. <br/>
</p>
<p><b>lvextend</b> <b>--usepolicies</b> <i>LV1</i> <br/>
</p>
<p>[ <b>-r</b>|<b>--resizefs</b> ]
<br/>
[ <b>--fs</b> <i>String</i> ]
<br/>
[ <b>--fsmode</b> <i>String</i> ]
<br/>
[ COMMON_OPTIONS ]</p>
<p>[ <i>PV</i> ... ]</p>

<p>LV1 types: snapshot thinpool vdopool</p>
<p>—</p>
<p>Common options for command:</p>
<p>[ <b>-A</b>|<b>--autobackup</b> <b>y</b>|<b>n</b> ]
<br/>
[ <b>-f</b>|<b>--force</b> ]
<br/>
[ <b>-m</b>|<b>--mirrors</b> <i>Number</i> ]
<br/>
[ <b>-n</b>|<b>--nofsck</b> ]
<br/>
[ <b>--alloc</b> <b>contiguous</b>|<b>cling</b>|<b>cling_by_tags</b>|<b>normal</b>|<b>anywhere</b>|<b>inherit</b> ]
<br/>
[ <b>--nosync</b> ]
<br/>
[ <b>--noudevsync</b> ]
<br/>
[ <b>--reportformat</b> <b>basic</b>|<b>json</b>|<b>json_std</b> ]
<br/>
[ <b>--type</b> <b>linear</b>|<b>striped</b>|<b>snapshot</b>|<b>raid</b>|<b>mirror</b>|<b>thin</b>|<b>thin-pool</b>|<b>vdo</b>|<b>vdo-pool</b>|<b>cache</b>|<b>cache-pool</b>|<b>writecache</b> ]</p>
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
<p><b>--alloc</b> <b>contiguous</b>|<b>cling</b>|<b>cling_by_tags</b>|<b>normal</b>|<b>anywhere</b>|<b>inherit</b> <br/> Determines the allocation policy when a command needs to allocate Physical Extents (PEs) from the VG. Each VG and LV has an allocation policy which can be changed with vgchange/lvchange, or overridden on the command line. <b>normal</b> applies common sense rules such as not placing parallel stripes on the same PV. <b>inherit</b> applies the VG policy to an LV. <b>contiguous</b> requires new PEs be placed adjacent to existing PEs. <b>cling</b> places new PEs on the same PV as existing PEs in the same stripe of the LV. If there are sufficient PEs for an allocation, but normal does not use them, <b>anywhere</b> will use them even if it reduces performance, e.g. by placing two stripes on the same PV. Optional positional PV args on the command line can also be used to limit which PVs the command will use for allocation. See <b><a href="/docs/linux/man/8-lvm/">lvm</a></b>(8) for more information about allocation.</p>
<p><b>-A</b>|<b>--autobackup</b> <b>y</b>|<b>n</b> <br/> Specifies if metadata should be backed up automatically after a change. Enabling this is strongly advised! See <b><a href="/docs/linux/man/8-vgcfgbackup/">vgcfgbackup</a></b>(8) for more information.</p>
<p><b>--commandprofile</b> <i>String</i> <br/> The command profile to use for command configuration. See <b><a href="/docs/linux/man/5-lvm-conf/">lvm.conf</a></b>(5) for more information about profiles.</p>
<p><b>--config</b> <i>String</i> <br/> Config settings for the command. These override <b><a href="/docs/linux/man/5-lvm-conf/">lvm.conf</a></b>(5) settings. The String arg uses the same format as <b><a href="/docs/linux/man/5-lvm-conf/">lvm.conf</a></b>(5), or may use section/field syntax. See <b><a href="/docs/linux/man/5-lvm-conf/">lvm.conf</a></b>(5) for more information about config.</p>
<p><b>-d</b>|<b>--debug</b> ... <br/> Set debug level. Repeat from 1 to 6 times to increase the detail of messages sent to the log file and/or syslog (if configured).</p>
<p><b>--devices</b> <i>PV</i> <br/> Restricts the devices that are visible and accessible to the command. Devices not listed will appear to be missing. This option can be repeated, or accepts a comma separated list of devices. This overrides the devices file.</p>
<p><b>--devicesfile</b> <i>String</i> <br/> A file listing devices that LVM should use. The file must exist in <i>/etc/lvm/devices/</i> and is managed with the <b>lvmdevices</b>(8) command. This overrides the <b><a href="/docs/linux/man/5-lvm-conf/">lvm.conf</a></b>(5) <b>devices/devicesfile</b> and <b>devices/use_devicesfile</b> settings.</p>
<p><b>--driverloaded</b> <b>y</b>|<b>n</b> <br/> If set to no, the command will not attempt to use device-mapper. For testing and debugging.</p>
<p><b>-l</b>|<b>--extents</b> [<b>+</b>]<i>Number</i>[PERCENT] <br/> Specifies the new size of the LV in logical extents. The --size and --extents options are alternate methods of specifying size. The total number of physical extents used will be greater when redundant data is needed for RAID levels. An alternate syntax allows the size to be determined indirectly as a percentage of the size of a related VG, LV, or set of PVs. The suffix <b>%VG</b> denotes the total size of the VG, the suffix <b>%FREE</b> the remaining free space in the VG, and the suffix <b>%PVS</b> the free space in the specified PVs. For a snapshot, the size can be expressed as a percentage of the total size of the origin LV with the suffix <b>%ORIGIN</b> (<b>100%ORIGIN</b> provides space for the whole origin). When expressed as a percentage, the size defines an upper limit for the number of logical extents in the new LV. The precise number of logical extents in the new LV is not determined until the command has completed. When the plus <b>+</b> or minus <b>-</b> prefix is used, the value is not an absolute size, but is relative and added or subtracted from the current size.</p>
<p><b>-f</b>|<b>--force</b> ... <br/> Override various checks, confirmations and protections. Use with extreme caution.</p>
<p><b>--fs</b> <i>String</i> <br/> Control file system resizing when resizing an LV. <b>checksize</b>: Check the fs size and reduce the LV if the fs is not using the reduced space (fs reduce is not needed.) If the reduced space is used by the fs, then do not resize the fs or LV, and return an error. (checksize only applies when reducing, and does nothing for extend.) <b>resize</b>: Resize the fs by calling the fs-specific resize command. This may also include mounting, unmounting, or running fsck. See --fsmode to control mounting behavior, and --nofsck to disable fsck. <b>resize_fsadm</b>: Use the old method of calling fsadm to handle the fs (deprecated.) Warning: this option does not prevent lvreduce from destroying file systems that are unmounted (or mounted if prompts are skipped.) <b>ignore</b>: Resize the LV without checking for or handling a file system. Warning: using ignore when reducing the LV size may destroy the file system.</p>
<p><b>--fsmode</b> <i>String</i> <br/> Control file system mounting behavior for fs resize. <b>manage</b>: Mount or unmount the fs as needed to resize the fs, and attempt to restore the original mount state at the end. <b>nochange</b>: Do not mount or unmount the fs. If mounting or unmounting is required to resize the fs, then do not resize the fs or the LV and fail the command. <b>offline</b>: Unmount the fs if it is mounted, and resize the fs while it is unmounted. If mounting is required to resize the fs, then do not resize the fs or the LV and fail the command.</p>
<p><b>-h</b>|<b>--help</b> <br/> Display help text.</p>
<p><b>--journal</b> <i>String</i> <br/> Record information in the systemd journal. This information is in addition to information enabled by the lvm.conf log/journal setting. command: record information about the command. output: record the default command output. debug: record full command debugging.</p>
<p><b>--lockopt</b> <i>String</i> <br/> Used to pass options for special cases to lvmlockd. See <b><a href="/docs/linux/man/8-lvmlockd/">lvmlockd</a></b>(8) for more information.</p>
<p><b>--longhelp</b> <br/> Display long help text.</p>
<p><b>-m</b>|<b>--mirrors</b> <i>Number</i> <br/> Not used.</p>
<p><b>-n</b>|<b>--nofsck</b> <br/> Do not perform fsck when resizing the file system with --resizefs.</p>
<p><b>--nohints</b> <br/> Do not use the hints file to locate devices for PVs. A command may read more devices to find PVs when hints are not used. The command will still perform standard hint file invalidation where appropriate.</p>
<p><b>--nolocking</b> <br/> Disable locking. Use with caution, concurrent commands may produce incorrect results.</p>
<p><b>--nosync</b> <br/> Causes the creation of mirror, raid1, raid4, raid5 and raid10 to skip the initial synchronization. In case of mirror, raid1 and raid10, any data written afterwards will be mirrored, but the original contents will not be copied. In case of raid4 and raid5, no parity blocks will be written, though any data written afterwards will cause parity blocks to be stored. This is useful for skipping a potentially long and resource intensive initial sync of an empty mirror/raid1/raid4/raid5 and raid10 LV. This option is not valid for raid6, because raid6 relies on proper parity (P and Q Syndromes) being created during initial synchronization in order to reconstruct proper user date in case of device failures. raid0 and raid0_meta do not provide any data copies or parity support and thus do not support initial synchronization.</p>
<p><b>--noudevsync</b> <br/> Disables udev synchronization. The process will not wait for notification from udev. It will continue irrespective of any possible udev processing in the background. Only use this if udev is not running or has rules that ignore the devices LVM creates.</p>
<p><b>--poolmetadatasize</b> [<b>+</b>]<i>Size</i>[m|UNIT] <br/> Specifies the new size of the pool metadata LV. The plus prefix <b>+</b> can be used, in which case the value is added to the current size.</p>
<p><b>--profile</b> <i>String</i> <br/> An alias for --commandprofile or --metadataprofile, depending on the command.</p>
<p><b>-q</b>|<b>--quiet</b> ... <br/> Suppress output and log messages. Overrides --debug and --verbose. Repeat once to also suppress any prompts with answer 'no'.</p>
<p><b>--reportformat</b> <b>basic</b>|<b>json</b>|<b>json_std</b> <br/> Overrides current output format for reports which is defined globally by the report/output_format setting in <b><a href="/docs/linux/man/5-lvm-conf/">lvm.conf</a></b>(5). <b>basic</b> is the original format with columns and rows. If there is more than one report per command, each report is prefixed with the report name for identification. <b>json</b> produces report output in JSON format. <b>json_std</b> produces report output in JSON format which is more compliant with JSON standard. See <b><a href="/docs/linux/man/7-lvmreport/">lvmreport</a></b>(7) for more information.</p>
<p><b>-r</b>|<b>--resizefs</b> <br/> Resize the fs using the fs-specific resize command. May include mounting, unmounting, or running fsck. See --fsmode to control mounting behavior, and --nofsck to disable fsck. See --fs for more options (--resizefs is equivalent to --fs resize.)</p>
<p><b>-L</b>|<b>--size</b> [<b>+</b>]<i>Size</i>[m|UNIT] <br/> Specifies the new size of the LV. The --size and --extents options are alternate methods of specifying size. The total number of physical extents used will be greater when redundant data is needed for RAID levels. When the plus <b>+</b> or minus <b>-</b> prefix is used, the value is not an absolute size, but is relative and added or subtracted from the current size.</p>
<p><b>-i</b>|<b>--stripes</b> <i>Number</i> <br/> Specifies the number of stripes in a striped LV. This is the number of PVs (devices) that a striped LV is spread across. Data that appears sequential in the LV is spread across multiple devices in units of the stripe size (see --stripesize). This does not change existing allocated space, but only applies to space being allocated by the command. When creating a RAID 4/5/6 LV, this number does not include the extra devices that are required for parity. The largest number depends on the RAID type (raid0: 64, raid10: 32, raid4/5: 63, raid6: 62), and when unspecified, the default depends on the RAID type (raid0: 2, raid10: 2, raid4/5: 3, raid6: 5.) To stripe a new raid LV across all PVs by default, see <b><a href="/docs/linux/man/5-lvm-conf/">lvm.conf</a></b>(5) <b>allocation/raid_stripe_all_devices</b>.</p>
<p><b>-I</b>|<b>--stripesize</b> <i>Size</i>[k|UNIT] <br/> The amount of data that is written to one device before moving to the next in a striped LV.</p>
<p><b>-t</b>|<b>--test</b> <br/> Run in test mode. Commands will not update metadata. This is implemented by disabling all metadata writing but nevertheless returning success to the calling function. This may lead to unusual error messages in multi-stage operations if a tool relies on reading back metadata it believes has changed but hasn't.</p>
<p><b>--type</b> <b>linear</b>|<b>striped</b>|<b>snapshot</b>|<b>raid</b>|<b>mirror</b>|<b>thin</b>|<b>thin-pool</b>|<b>vdo</b>|<b>vdo-pool</b>|<b>cache</b>|<b>cache-pool</b>|<b>writecache</b> <br/> The LV type, also known as &quot;segment type&quot; or &quot;segtype&quot;. See usage descriptions for the specific ways to use these types. For more information about redundancy and performance (<b>raid</b>&lt;N&gt;, <b>mirror</b>, <b>striped</b>, <b>linear</b>) see <b><a href="/docs/linux/man/7-lvmraid/">lvmraid</a></b>(7). For thin provisioning (<b>thin</b>, <b>thin-pool</b>) see <b><a href="/docs/linux/man/7-lvmthin/">lvmthin</a></b>(7). For performance caching (<b>cache</b>, <b>cache-pool</b>) see <b><a href="/docs/linux/man/7-lvmcache/">lvmcache</a></b>(7). For copy-on-write snapshots (<b>snapshot</b>) see usage definitions. For VDO (<b>vdo</b>) see <b><a href="/docs/linux/man/7-lvmvdo/">lvmvdo</a></b>(7). Several commands omit an explicit type option because the type is inferred from other options or shortcuts (e.g. --stripes, --mirrors, --snapshot, --virtualsize, --thin, --cache, --vdo). Use inferred types with care because it can lead to unexpected results.</p>
<p><b>--usepolicies</b> <br/> Perform an operation according to the policy configured in <b><a href="/docs/linux/man/5-lvm-conf/">lvm.conf</a></b>(5) or a profile.</p>
<p><b>-v</b>|<b>--verbose</b> ... <br/> Set verbose level. Repeat from 1 to 4 times to increase the detail of messages sent to stdout and stderr.</p>
<p><b>--version</b> <br/> Display version information.</p>
<p><b>-y</b>|<b>--yes</b> <br/> Do not prompt for confirmation interactively but always assume the answer yes. Use with extreme caution. (For automatic no, see -qq.)</p> <h2>VARIABLES</h2>
<dl> 
<dt><i>LV</i></dt> 
<dd>Logical Volume name. See <b><a href="/docs/linux/man/8-lvm/">lvm</a></b>(8) for valid names. An LV positional arg generally includes the VG name and LV name, e.g. VG/LV. LV1 indicates the LV must have a specific type, where the accepted LV types are listed. (raid represents raid&lt;N&gt; type).</dd> 
<dt><i>PV</i></dt> 
<dd>Physical Volume name, a device path under /dev. For commands managing physical extents, a PV positional arg generally accepts a suffix indicating a range (or multiple ranges) of physical extents (PEs). When the first PE is omitted, it defaults to the start of the device, and when the last PE is omitted it defaults to end. Start and end range (inclusive): <i>PV</i>[<b>:</b><i>PE</i><b>-</b><i>PE</i>]... Start and length range (counting from 0): <i>PV</i>[<b>:</b><i>PE</i><b>+</b><i>PE</i>]...</dd> 
<dt><i>String</i></dt> 
<dd>See the option description for information about the string content.</dd> 
<dt><i>Size</i>[UNIT]</dt> 
<dd>Size is an input number that accepts an optional unit. Input units are always treated as base two values, regardless of capitalization, e.g. 'k' and 'K' both refer to 1024. The default input unit is specified by letter, followed by |UNIT. UNIT represents other possible input units: <b>b</b>|<b>B</b> is bytes, <b>s</b>|<b>S</b> is sectors of 512 bytes, <b>k</b>|<b>K</b> is KiB, <b>m</b>|<b>M</b> is MiB, <b>g</b>|<b>G</b> is GiB, <b>t</b>|<b>T</b> is TiB, <b>p</b>|<b>P</b> is PiB, <b>e</b>|<b>E</b> is EiB. (This should not be confused with the output control --units, where capital letters mean multiple of 1000.)</dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<p>See <b><a href="/docs/linux/man/8-lvm/">lvm</a></b>(8) for information about environment variables used by lvm. For example, LVM_VG_NAME can generally be substituted for a required VG parameter.</p> <h2>EXAMPLES</h2>
<p>Extend the size of an LV by 54MiB, using a specific PV. <br/> <b>lvextend -L +54 vg01/lvol10 /dev/sdk3</b></p>
<p>Extend the size of an LV by the amount of free space on PV /dev/sdk3. This is equivalent to specifying &quot;-l +100%PVS&quot; on the command line. <br/> <b>lvextend vg01/lvol01 /dev/sdk3</b></p>
<p>Extend an LV by 16MiB using specific physical extents. <br/> <b>lvextend -L+16m vg01/lvol01 /dev/sda:8-9 /dev/sdb:8-9</b></p>
<p>Extend an LV to use all remaining free space in volume group and all resize its filesystem with <b><a href="/docs/linux/man/8-fsadm/">fsadm</a></b>(8). <br/> <b>lvextend -l+100%FREE -r vg01/lvol01</b></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-lvm/">lvm</a></b>(8), <b><a href="/docs/linux/man/5-lvm-conf/">lvm.conf</a></b>(5), <b><a href="/docs/linux/man/8-lvmconfig/">lvmconfig</a></b>(8), <b>lvmdevices</b>(8),</p>
<p><b><a href="/docs/linux/man/8-pvchange/">pvchange</a></b>(8), <b><a href="/docs/linux/man/8-pvck/">pvck</a></b>(8), <b><a href="/docs/linux/man/8-pvcreate/">pvcreate</a></b>(8), <b><a href="/docs/linux/man/8-pvdisplay/">pvdisplay</a></b>(8), <b><a href="/docs/linux/man/8-pvmove/">pvmove</a></b>(8), <b><a href="/docs/linux/man/8-pvremove/">pvremove</a></b>(8), <b><a href="/docs/linux/man/8-pvresize/">pvresize</a></b>(8), <b><a href="/docs/linux/man/8-pvs/">pvs</a></b>(8), <b><a href="/docs/linux/man/8-pvscan/">pvscan</a></b>(8),</p>
<p><b><a href="/docs/linux/man/8-vgcfgbackup/">vgcfgbackup</a></b>(8), <b><a href="/docs/linux/man/8-vgcfgrestore/">vgcfgrestore</a></b>(8), <b><a href="/docs/linux/man/8-vgchange/">vgchange</a></b>(8), <b><a href="/docs/linux/man/8-vgck/">vgck</a></b>(8), <b><a href="/docs/linux/man/8-vgcreate/">vgcreate</a></b>(8), <b><a href="/docs/linux/man/8-vgconvert/">vgconvert</a></b>(8), <b><a href="/docs/linux/man/8-vgdisplay/">vgdisplay</a></b>(8), <b><a href="/docs/linux/man/8-vgexport/">vgexport</a></b>(8), <b><a href="/docs/linux/man/8-vgextend/">vgextend</a></b>(8), <b><a href="/docs/linux/man/8-vgimport/">vgimport</a></b>(8), <b><a href="/docs/linux/man/8-vgimportclone/">vgimportclone</a></b>(8), <b>vgimportdevices</b>(8), <b><a href="/docs/linux/man/8-vgmerge/">vgmerge</a></b>(8), <b><a href="/docs/linux/man/8-vgmknodes/">vgmknodes</a></b>(8), <b><a href="/docs/linux/man/8-vgreduce/">vgreduce</a></b>(8), <b><a href="/docs/linux/man/8-vgremove/">vgremove</a></b>(8), <b><a href="/docs/linux/man/8-vgrename/">vgrename</a></b>(8), <b><a href="/docs/linux/man/8-vgs/">vgs</a></b>(8), <b><a href="/docs/linux/man/8-vgscan/">vgscan</a></b>(8), <b><a href="/docs/linux/man/8-vgsplit/">vgsplit</a></b>(8),</p>
<p><b><a href="/docs/linux/man/8-lvcreate/">lvcreate</a></b>(8), <b><a href="/docs/linux/man/8-lvchange/">lvchange</a></b>(8), <b><a href="/docs/linux/man/8-lvconvert/">lvconvert</a></b>(8), <b><a href="/docs/linux/man/8-lvdisplay/">lvdisplay</a></b>(8), <b><a href="/docs/linux/man/8-lvextend/">lvextend</a></b>(8), <b><a href="/docs/linux/man/8-lvreduce/">lvreduce</a></b>(8), <b><a href="/docs/linux/man/8-lvremove/">lvremove</a></b>(8), <b><a href="/docs/linux/man/8-lvrename/">lvrename</a></b>(8), <b><a href="/docs/linux/man/8-lvresize/">lvresize</a></b>(8), <b><a href="/docs/linux/man/8-lvs/">lvs</a></b>(8), <b><a href="/docs/linux/man/8-lvscan/">lvscan</a></b>(8),</p>
<p><b><a href="/docs/linux/man/8-lvm-fullreport/">lvm-fullreport</a></b>(8), <b><a href="/docs/linux/man/8-lvm-lvpoll/">lvm-lvpoll</a></b>(8), <b><a href="/docs/linux/man/8-blkdeactivate/">blkdeactivate</a></b>(8), <b><a href="/docs/linux/man/8-lvmdump/">lvmdump</a></b>(8),</p>
<p><b><a href="/docs/linux/man/8-dmeventd/">dmeventd</a></b>(8), <b><a href="/docs/linux/man/8-lvmpolld/">lvmpolld</a></b>(8), <b><a href="/docs/linux/man/8-lvmlockd/">lvmlockd</a></b>(8), <b><a href="/docs/linux/man/8-lvmlockctl/">lvmlockctl</a></b>(8), <b><a href="/docs/linux/man/8-cmirrord/">cmirrord</a></b>(8), <b>lvmdbusd</b>(8), <b><a href="/docs/linux/man/8-fsadm/">fsadm</a></b>(8),</p>
<p><b><a href="/docs/linux/man/7-lvmsystemid/">lvmsystemid</a></b>(7), <b><a href="/docs/linux/man/7-lvmreport/">lvmreport</a></b>(7), <b><a href="/docs/linux/man/7-lvmcache/">lvmcache</a></b>(7), <b><a href="/docs/linux/man/7-lvmraid/">lvmraid</a></b>(7), <b><a href="/docs/linux/man/7-lvmthin/">lvmthin</a></b>(7), <b><a href="/docs/linux/man/7-lvmvdo/">lvmvdo</a></b>(7), <b>lvmautoactivation</b>(7)</p>
