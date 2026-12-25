---
title: "vgreduce(8)"
name: "vgreduce"
section: "8"
letter: "v"
url: "/docs/linux/man/8-vgreduce/"
description: "vgreduce – Remove physical volume(s) from a volume group"
---

<p>vgreduce – Remove physical volume(s) from a volume group</p> <h2>SYNOPSIS</h2>
<p>vgreduce option_args position_args [ option_args ]</p><p>-a|--all -A|--autobackup y|n --commandprofile String --config String -d|--debug --devices PV --devicesfile String --driverloaded y|n -f|--force -h|--help --journal String --lockopt String --longhelp --mirrorsonly --nohints --nolocking --profile String -q|--quiet --removemissing --reportformat basic|json|json_std -t|--test -v|--verbose --version -y|--yes</p><h2>DESCRIPTION</h2>
<p>vgreduce removes one or more unused PVs from a VG.</p> <h2>USAGE</h2>
<p>Remove a PV from a VG. <br/>
</p>
<p><b>vgreduce</b> <i>VG</i> <i>PV</i> ... <br/>
</p>
<p>[ COMMON_OPTIONS ]</p>
<p>—</p>
<p>Remove all unused PVs from a VG. <br/>
</p>
<p><b>vgreduce</b> <b>-a</b>|<b>--all</b> <i>VG</i> <br/>
</p>
<p>[ COMMON_OPTIONS ]</p>
<p>—</p>
<p>Remove all missing PVs from a VG. <br/>
</p>
<p><b>vgreduce</b> <b>--removemissing</b> <i>VG</i> <br/>
</p>
<p>[ <b>--mirrorsonly</b> ]
<br/>
[ COMMON_OPTIONS ]</p>
<p>—</p>
<p>Common options for command:</p>
<p>[ <b>-A</b>|<b>--autobackup</b> <b>y</b>|<b>n</b> ]
<br/>
[ <b>-f</b>|<b>--force</b> ]
<br/>
[ <b>--reportformat</b> <b>basic</b>|<b>json</b>|<b>json_std</b> ]</p>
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
<p><b>-a</b>|<b>--all</b> <br/> Removes all empty PVs if none are named on the command line.</p>
<p><b>-A</b>|<b>--autobackup</b> <b>y</b>|<b>n</b> <br/> Specifies if metadata should be backed up automatically after a change. Enabling this is strongly advised! See <b><a href="/docs/linux/man/8-vgcfgbackup/">vgcfgbackup</a></b>(8) for more information.</p>
<p><b>--commandprofile</b> <i>String</i> <br/> The command profile to use for command configuration. See <b><a href="/docs/linux/man/5-lvm-conf/">lvm.conf</a></b>(5) for more information about profiles.</p>
<p><b>--config</b> <i>String</i> <br/> Config settings for the command. These override <b><a href="/docs/linux/man/5-lvm-conf/">lvm.conf</a></b>(5) settings. The String arg uses the same format as <b><a href="/docs/linux/man/5-lvm-conf/">lvm.conf</a></b>(5), or may use section/field syntax. See <b><a href="/docs/linux/man/5-lvm-conf/">lvm.conf</a></b>(5) for more information about config.</p>
<p><b>-d</b>|<b>--debug</b> ... <br/> Set debug level. Repeat from 1 to 6 times to increase the detail of messages sent to the log file and/or syslog (if configured).</p>
<p><b>--devices</b> <i>PV</i> <br/> Restricts the devices that are visible and accessible to the command. Devices not listed will appear to be missing. This option can be repeated, or accepts a comma separated list of devices. This overrides the devices file.</p>
<p><b>--devicesfile</b> <i>String</i> <br/> A file listing devices that LVM should use. The file must exist in <i>/etc/lvm/devices/</i> and is managed with the <b>lvmdevices</b>(8) command. This overrides the <b><a href="/docs/linux/man/5-lvm-conf/">lvm.conf</a></b>(5) <b>devices/devicesfile</b> and <b>devices/use_devicesfile</b> settings.</p>
<p><b>--driverloaded</b> <b>y</b>|<b>n</b> <br/> If set to no, the command will not attempt to use device-mapper. For testing and debugging.</p>
<p><b>-f</b>|<b>--force</b> ... <br/> Override various checks, confirmations and protections. Use with extreme caution.</p>
<p><b>-h</b>|<b>--help</b> <br/> Display help text.</p>
<p><b>--journal</b> <i>String</i> <br/> Record information in the systemd journal. This information is in addition to information enabled by the lvm.conf log/journal setting. command: record information about the command. output: record the default command output. debug: record full command debugging.</p>
<p><b>--lockopt</b> <i>String</i> <br/> Used to pass options for special cases to lvmlockd. See <b><a href="/docs/linux/man/8-lvmlockd/">lvmlockd</a></b>(8) for more information.</p>
<p><b>--longhelp</b> <br/> Display long help text.</p>
<p><b>--mirrorsonly</b> <br/> Only remove missing PVs from mirror LVs.</p>
<p><b>--nohints</b> <br/> Do not use the hints file to locate devices for PVs. A command may read more devices to find PVs when hints are not used. The command will still perform standard hint file invalidation where appropriate.</p>
<p><b>--nolocking</b> <br/> Disable locking. Use with caution, concurrent commands may produce incorrect results.</p>
<p><b>--profile</b> <i>String</i> <br/> An alias for --commandprofile or --metadataprofile, depending on the command.</p>
<p><b>-q</b>|<b>--quiet</b> ... <br/> Suppress output and log messages. Overrides --debug and --verbose. Repeat once to also suppress any prompts with answer 'no'.</p>
<p><b>--removemissing</b> <br/> Removes all missing PVs from the VG, if there are no LVs allocated on them. This resumes normal operation of the VG (new LVs may again be created, changed and so on). If this is not possible because LVs are referencing the missing PVs, this option can be combined with --force to have the command remove any partial LVs. In this case, any LVs and dependent snapshots that were partly on the missing disks are removed completely, including those parts on disks that are still present. If LVs spanned several disks, including ones that are lost, salvaging some data first may be possible by activating LVs in partial mode.</p>
<p><b>--reportformat</b> <b>basic</b>|<b>json</b>|<b>json_std</b> <br/> Overrides current output format for reports which is defined globally by the report/output_format setting in <b><a href="/docs/linux/man/5-lvm-conf/">lvm.conf</a></b>(5). <b>basic</b> is the original format with columns and rows. If there is more than one report per command, each report is prefixed with the report name for identification. <b>json</b> produces report output in JSON format. <b>json_std</b> produces report output in JSON format which is more compliant with JSON standard. See <b><a href="/docs/linux/man/7-lvmreport/">lvmreport</a></b>(7) for more information.</p>
<p><b>-t</b>|<b>--test</b> <br/> Run in test mode. Commands will not update metadata. This is implemented by disabling all metadata writing but nevertheless returning success to the calling function. This may lead to unusual error messages in multi-stage operations if a tool relies on reading back metadata it believes has changed but hasn't.</p>
<p><b>-v</b>|<b>--verbose</b> ... <br/> Set verbose level. Repeat from 1 to 4 times to increase the detail of messages sent to stdout and stderr.</p>
<p><b>--version</b> <br/> Display version information.</p>
<p><b>-y</b>|<b>--yes</b> <br/> Do not prompt for confirmation interactively but always assume the answer yes. Use with extreme caution. (For automatic no, see -qq.)</p> <h2>VARIABLES</h2>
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
<p>See <b><a href="/docs/linux/man/8-lvm/">lvm</a></b>(8) for information about environment variables used by lvm. For example, LVM_VG_NAME can generally be substituted for a required VG parameter.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-lvm/">lvm</a></b>(8), <b><a href="/docs/linux/man/5-lvm-conf/">lvm.conf</a></b>(5), <b><a href="/docs/linux/man/8-lvmconfig/">lvmconfig</a></b>(8), <b>lvmdevices</b>(8),</p>
<p><b><a href="/docs/linux/man/8-pvchange/">pvchange</a></b>(8), <b><a href="/docs/linux/man/8-pvck/">pvck</a></b>(8), <b><a href="/docs/linux/man/8-pvcreate/">pvcreate</a></b>(8), <b><a href="/docs/linux/man/8-pvdisplay/">pvdisplay</a></b>(8), <b><a href="/docs/linux/man/8-pvmove/">pvmove</a></b>(8), <b><a href="/docs/linux/man/8-pvremove/">pvremove</a></b>(8), <b><a href="/docs/linux/man/8-pvresize/">pvresize</a></b>(8), <b><a href="/docs/linux/man/8-pvs/">pvs</a></b>(8), <b><a href="/docs/linux/man/8-pvscan/">pvscan</a></b>(8),</p>
<p><b><a href="/docs/linux/man/8-vgcfgbackup/">vgcfgbackup</a></b>(8), <b><a href="/docs/linux/man/8-vgcfgrestore/">vgcfgrestore</a></b>(8), <b><a href="/docs/linux/man/8-vgchange/">vgchange</a></b>(8), <b><a href="/docs/linux/man/8-vgck/">vgck</a></b>(8), <b><a href="/docs/linux/man/8-vgcreate/">vgcreate</a></b>(8), <b><a href="/docs/linux/man/8-vgconvert/">vgconvert</a></b>(8), <b><a href="/docs/linux/man/8-vgdisplay/">vgdisplay</a></b>(8), <b><a href="/docs/linux/man/8-vgexport/">vgexport</a></b>(8), <b><a href="/docs/linux/man/8-vgextend/">vgextend</a></b>(8), <b><a href="/docs/linux/man/8-vgimport/">vgimport</a></b>(8), <b><a href="/docs/linux/man/8-vgimportclone/">vgimportclone</a></b>(8), <b>vgimportdevices</b>(8), <b><a href="/docs/linux/man/8-vgmerge/">vgmerge</a></b>(8), <b><a href="/docs/linux/man/8-vgmknodes/">vgmknodes</a></b>(8), <b><a href="/docs/linux/man/8-vgreduce/">vgreduce</a></b>(8), <b><a href="/docs/linux/man/8-vgremove/">vgremove</a></b>(8), <b><a href="/docs/linux/man/8-vgrename/">vgrename</a></b>(8), <b><a href="/docs/linux/man/8-vgs/">vgs</a></b>(8), <b><a href="/docs/linux/man/8-vgscan/">vgscan</a></b>(8), <b><a href="/docs/linux/man/8-vgsplit/">vgsplit</a></b>(8),</p>
<p><b><a href="/docs/linux/man/8-lvcreate/">lvcreate</a></b>(8), <b><a href="/docs/linux/man/8-lvchange/">lvchange</a></b>(8), <b><a href="/docs/linux/man/8-lvconvert/">lvconvert</a></b>(8), <b><a href="/docs/linux/man/8-lvdisplay/">lvdisplay</a></b>(8), <b><a href="/docs/linux/man/8-lvextend/">lvextend</a></b>(8), <b><a href="/docs/linux/man/8-lvreduce/">lvreduce</a></b>(8), <b><a href="/docs/linux/man/8-lvremove/">lvremove</a></b>(8), <b><a href="/docs/linux/man/8-lvrename/">lvrename</a></b>(8), <b><a href="/docs/linux/man/8-lvresize/">lvresize</a></b>(8), <b><a href="/docs/linux/man/8-lvs/">lvs</a></b>(8), <b><a href="/docs/linux/man/8-lvscan/">lvscan</a></b>(8),</p>
<p><b><a href="/docs/linux/man/8-lvm-fullreport/">lvm-fullreport</a></b>(8), <b><a href="/docs/linux/man/8-lvm-lvpoll/">lvm-lvpoll</a></b>(8), <b><a href="/docs/linux/man/8-blkdeactivate/">blkdeactivate</a></b>(8), <b><a href="/docs/linux/man/8-lvmdump/">lvmdump</a></b>(8),</p>
<p><b><a href="/docs/linux/man/8-dmeventd/">dmeventd</a></b>(8), <b><a href="/docs/linux/man/8-lvmpolld/">lvmpolld</a></b>(8), <b><a href="/docs/linux/man/8-lvmlockd/">lvmlockd</a></b>(8), <b><a href="/docs/linux/man/8-lvmlockctl/">lvmlockctl</a></b>(8), <b><a href="/docs/linux/man/8-cmirrord/">cmirrord</a></b>(8), <b>lvmdbusd</b>(8), <b><a href="/docs/linux/man/8-fsadm/">fsadm</a></b>(8),</p>
<p><b><a href="/docs/linux/man/7-lvmsystemid/">lvmsystemid</a></b>(7), <b><a href="/docs/linux/man/7-lvmreport/">lvmreport</a></b>(7), <b><a href="/docs/linux/man/7-lvmcache/">lvmcache</a></b>(7), <b><a href="/docs/linux/man/7-lvmraid/">lvmraid</a></b>(7), <b><a href="/docs/linux/man/7-lvmthin/">lvmthin</a></b>(7), <b><a href="/docs/linux/man/7-lvmvdo/">lvmvdo</a></b>(7), <b>lvmautoactivation</b>(7)</p>
