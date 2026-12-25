---
title: "pvscan(8)"
name: "pvscan"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pvscan/"
description: "pvscan – List all physical volumes"
---

<p>pvscan – List all physical volumes</p> <h2>SYNOPSIS</h2>
<p>pvscan option_args position_args [ option_args ] [ position_args ]</p><p>-a|--activate y|n|ay -A|--allpvs --autoactivation String --cache --checkcomplete --commandprofile String --config String -d|--debug --devices PV --devicesfile String --driverloaded y|n -e|--exported -h|--help --ignorelockingfailure --journal String --listlvs --listvg --lockopt String --longhelp -j|--major Number --minor Number --nohints --nolocking --noudevsync -n|--novolumegroup --profile String -q|--quiet --reportformat basic|json|json_std -s|--short -t|--test --udevoutput -u|--uuid -v|--verbose --version --vgonline -y|--yes</p><h2>DESCRIPTION</h2>
<p>When called without the --cache option, pvscan lists PVs on the system, like <b><a href="/docs/linux/man/8-pvs/">pvs</a></b>(8) or <b><a href="/docs/linux/man/8-pvdisplay/">pvdisplay</a></b>(8).</p>
<p>When --cache is used, pvscan updates runtime lvm state on the system, or with -aay performs autoactivation.</p>
<p><b>pvscan --cache</b> <i>device</i></p>
<p>If device is present, lvm records that the PV on device is online. If device is not present, lvm removes the online record for the PV. pvscan only reads the named device.</p>
<p><b>pvscan --cache</b></p>
<p>Updates the runtime state for all lvm devices.</p>
<p><b>pvscan --cache -aay</b> <i>device</i></p>
<p>Performs the --cache steps for the device, then checks if the VG using the device is complete. If so, LVs in the VG are autoactivated, the same as vgchange -aay vgname would do. (A device name may be replaced with major and minor numbers.)</p>
<p><b>pvscan --cache -aay</b></p>
<p>Performs the --cache steps for all devices, then autoactivates any complete VGs.</p>
<p><b>pvscan --cache --listvg|--listlvs</b> <i>device</i></p>
<p>Performs the --cache steps for the device, then prints the name of the VG using the device, or the names of LVs using the device. --checkcomplete is usually included to check if all PVs for the VG or LVs are online. When this command is called by a udev rule, the output must conform to udev rule specifications (see --udevoutput.) The udev rule will use the results to perform autoactivation.</p>
<p>Autoactivation of VGs or LVs can be enabled/disabled using vgchange or lvchange with --setautoactivation y|n, or by adding names to <b><a href="/docs/linux/man/5-lvm-conf/">lvm.conf</a></b>(5) <b>activation/auto_activation_volume_list</b></p>
<p>See <b>lvmautoactivation</b>(7) for more information about how pvscan is used for autoactivation.</p> <h2>USAGE</h2>
<p>Display PV information. <br/>
</p>
<p><b>pvscan</b> <br/>
</p>
<p>[ <b>-e</b>|<b>--exported</b> ]
<br/>
[ <b>-n</b>|<b>--novolumegroup</b> ]
<br/>
[ <b>-s</b>|<b>--short</b> ]
<br/>
[ <b>-u</b>|<b>--uuid</b> ]
<br/>
[ <b>-A</b>|<b>--allpvs</b> ]
<br/>
[ <b>--ignorelockingfailure</b> ]
<br/>
[ <b>--reportformat</b> <b>basic</b>|<b>json</b>|<b>json_std</b> ]
<br/>
[ COMMON_OPTIONS ]</p>
<p>—</p>
<p>Record that a PV is online or offline. <br/>
</p>
<p><b>pvscan</b> <b>--cache</b> <br/>
</p>
<p>[ <b>-j</b>|<b>--major</b> <i>Number</i> ]
<br/>
[ <b>--ignorelockingfailure</b> ]
<br/>
[ <b>--reportformat</b> <b>basic</b>|<b>json</b>|<b>json_std</b> ]
<br/>
[ <b>--minor</b> <i>Number</i> ]
<br/>
[ <b>--noudevsync</b> ]
<br/>
[ COMMON_OPTIONS ]</p>
<p>[ <i>String</i>|<i>PV</i> ... ]</p>
<p>—</p>
<p>Record that a PV is online and autoactivate the VG if complete. <br/>
</p>
<p><b>pvscan</b> <b>--cache</b> <b>-a</b>|<b>--activate</b> <b>ay</b> <br/>
</p>
<p>[ <b>-j</b>|<b>--major</b> <i>Number</i> ]
<br/>
[ <b>--ignorelockingfailure</b> ]
<br/>
[ <b>--reportformat</b> <b>basic</b>|<b>json</b>|<b>json_std</b> ]
<br/>
[ <b>--minor</b> <i>Number</i> ]
<br/>
[ <b>--noudevsync</b> ]
<br/>
[ <b>--autoactivation</b> <i>String</i> ]
<br/>
[ COMMON_OPTIONS ]</p>
<p>[ <i>String</i>|<i>PV</i> ... ]</p>
<p>—</p>
<p>Record that a PV is online and list the VG using the PV. <br/>
</p>
<p><b>pvscan</b> <b>--cache</b> <b>--listvg</b> <i>PV</i> <br/>
</p>
<p>[ <b>--ignorelockingfailure</b> ]
<br/>
[ <b>--checkcomplete</b> ]
<br/>
[ <b>--vgonline</b> ]
<br/>
[ <b>--udevoutput</b> ]
<br/>
[ <b>--autoactivation</b> <i>String</i> ]
<br/>
[ COMMON_OPTIONS ]</p>
<p>—</p>
<p>Record that a PV is online and list LVs using the PV. <br/>
</p>
<p><b>pvscan</b> <b>--cache</b> <b>--listlvs</b> <i>PV</i> <br/>
</p>
<p>[ <b>--ignorelockingfailure</b> ]
<br/>
[ <b>--checkcomplete</b> ]
<br/>
[ <b>--vgonline</b> ]
<br/>
[ COMMON_OPTIONS ]</p>
<p>—</p>
<p>List LVs using the PV. <br/>
</p>
<p><b>pvscan</b> <b>--listlvs</b> <i>PV</i> <br/>
</p>
<p>[ COMMON_OPTIONS ]</p>
<p>—</p>
<p>List the VG using the PV. <br/>
</p>
<p><b>pvscan</b> <b>--listvg</b> <i>PV</i> <br/>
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
<p><b>-a</b>|<b>--activate</b> <b>y</b>|<b>n</b>|<b>ay</b> <br/> Auto-activate LVs in a VG when the PVs scanned have completed the VG. (Only <b>ay</b> is applicable.)</p>
<p><b>-A</b>|<b>--allpvs</b> <br/> Show information about PVs outside the devices file. Displays the device ID for PVs included in the devices file.</p>
<p><b>--autoactivation</b> <i>String</i> <br/> Specify if autoactivation is being used from an event. This allows the command to apply settings that are specific to event activation, such as device scanning optimizations using pvs_online files created by event-based pvscans.</p>
<p><b>--cache</b> <br/> Scan one or more devices and record that they are online.</p>
<p><b>--checkcomplete</b> <br/> Check if all the devices used by a VG or LV are present, and print &quot;complete&quot; or &quot;incomplete&quot; for each listed VG or LV. This option is used as a part of event-based autoactivation, so pvscan will do nothing if this option is set and event_activation=0 in the config settings.</p>
<p><b>--commandprofile</b> <i>String</i> <br/> The command profile to use for command configuration. See <b><a href="/docs/linux/man/5-lvm-conf/">lvm.conf</a></b>(5) for more information about profiles.</p>
<p><b>--config</b> <i>String</i> <br/> Config settings for the command. These override <b><a href="/docs/linux/man/5-lvm-conf/">lvm.conf</a></b>(5) settings. The String arg uses the same format as <b><a href="/docs/linux/man/5-lvm-conf/">lvm.conf</a></b>(5), or may use section/field syntax. See <b><a href="/docs/linux/man/5-lvm-conf/">lvm.conf</a></b>(5) for more information about config.</p>
<p><b>-d</b>|<b>--debug</b> ... <br/> Set debug level. Repeat from 1 to 6 times to increase the detail of messages sent to the log file and/or syslog (if configured).</p>
<p><b>--devices</b> <i>PV</i> <br/> Restricts the devices that are visible and accessible to the command. Devices not listed will appear to be missing. This option can be repeated, or accepts a comma separated list of devices. This overrides the devices file.</p>
<p><b>--devicesfile</b> <i>String</i> <br/> A file listing devices that LVM should use. The file must exist in <i>/etc/lvm/devices/</i> and is managed with the <b>lvmdevices</b>(8) command. This overrides the <b><a href="/docs/linux/man/5-lvm-conf/">lvm.conf</a></b>(5) <b>devices/devicesfile</b> and <b>devices/use_devicesfile</b> settings.</p>
<p><b>--driverloaded</b> <b>y</b>|<b>n</b> <br/> If set to no, the command will not attempt to use device-mapper. For testing and debugging.</p>
<p><b>-e</b>|<b>--exported</b> <br/> Only show PVs belonging to exported VGs.</p>
<p><b>-h</b>|<b>--help</b> <br/> Display help text.</p>
<p><b>--ignorelockingfailure</b> <br/> Allows a command to continue with read-only metadata operations after locking failures.</p>
<p><b>--journal</b> <i>String</i> <br/> Record information in the systemd journal. This information is in addition to information enabled by the lvm.conf log/journal setting. command: record information about the command. output: record the default command output. debug: record full command debugging.</p>
<p><b>--listlvs</b> <br/> Print a list of LVs that use the device.</p>
<p><b>--listvg</b> <br/> Print the VG that uses the device.</p>
<p><b>--lockopt</b> <i>String</i> <br/> Used to pass options for special cases to lvmlockd. See <b><a href="/docs/linux/man/8-lvmlockd/">lvmlockd</a></b>(8) for more information.</p>
<p><b>--longhelp</b> <br/> Display long help text.</p>
<p><b>-j</b>|<b>--major</b> <i>Number</i> <br/> The major number of a device.</p>
<p><b>--minor</b> <i>Number</i> <br/> The minor number of a device.</p>
<p><b>--nohints</b> <br/> Do not use the hints file to locate devices for PVs. A command may read more devices to find PVs when hints are not used. The command will still perform standard hint file invalidation where appropriate.</p>
<p><b>--nolocking</b> <br/> Disable locking. Use with caution, concurrent commands may produce incorrect results.</p>
<p><b>--noudevsync</b> <br/> Disables udev synchronization. The process will not wait for notification from udev. It will continue irrespective of any possible udev processing in the background. Only use this if udev is not running or has rules that ignore the devices LVM creates.</p>
<p><b>-n</b>|<b>--novolumegroup</b> <br/> Only show PVs not belonging to any VG.</p>
<p><b>--profile</b> <i>String</i> <br/> An alias for --commandprofile or --metadataprofile, depending on the command.</p>
<p><b>-q</b>|<b>--quiet</b> ... <br/> Suppress output and log messages. Overrides --debug and --verbose. Repeat once to also suppress any prompts with answer 'no'.</p>
<p><b>--reportformat</b> <b>basic</b>|<b>json</b>|<b>json_std</b> <br/> Overrides current output format for reports which is defined globally by the report/output_format setting in <b><a href="/docs/linux/man/5-lvm-conf/">lvm.conf</a></b>(5). <b>basic</b> is the original format with columns and rows. If there is more than one report per command, each report is prefixed with the report name for identification. <b>json</b> produces report output in JSON format. <b>json_std</b> produces report output in JSON format which is more compliant with JSON standard. See <b><a href="/docs/linux/man/7-lvmreport/">lvmreport</a></b>(7) for more information.</p>
<p><b>-s</b>|<b>--short</b> <br/> Short listing format.</p>
<p><b>-t</b>|<b>--test</b> <br/> Run in test mode. Commands will not update metadata. This is implemented by disabling all metadata writing but nevertheless returning success to the calling function. This may lead to unusual error messages in multi-stage operations if a tool relies on reading back metadata it believes has changed but hasn't.</p>
<p><b>--udevoutput</b> <br/> Command output is modified to be imported from a udev rule.</p>
<p><b>-u</b>|<b>--uuid</b> <br/> Show UUIDs in addition to device names.</p>
<p><b>-v</b>|<b>--verbose</b> ... <br/> Set verbose level. Repeat from 1 to 4 times to increase the detail of messages sent to stdout and stderr.</p>
<p><b>--version</b> <br/> Display version information.</p>
<p><b>--vgonline</b> <br/> The first command to see a complete VG will report it uniquely. Other commands to see the complete VG will report it differently.</p>
<p><b>-y</b>|<b>--yes</b> <br/> Do not prompt for confirmation interactively but always assume the answer yes. Use with extreme caution. (For automatic no, see -qq.)</p> <h2>VARIABLES</h2>
<dl> 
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
