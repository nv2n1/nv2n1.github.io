---
title: "lvm-dumpconfig(8)"
name: "lvm-dumpconfig"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lvm-dumpconfig/"
description: "lvmconfig – Display and manipulate configuration information"
---

<p>lvmconfig – Display and manipulate configuration information</p> <h2>SYNOPSIS</h2>
<pre><code>lvmconfig
  
   [ option_args ]
  
   [ position_args ]</code></pre><h2>DESCRIPTION</h2>
<p>lvmconfig, lvm config, lvm dumpconfig (for compatibility reasons, to be phased out) produce formatted output from the LVM configuration tree. The sources of the configuration data include <b><a href="/docs/linux/man/5-lvm-conf/">lvm.conf</a></b>(5) and command line settings from --config.</p> <h2>USAGE</h2>
<p><b>lvmconfig</b> <br/>
</p>
<p>[ <b>-f</b>|<b>--file</b> <i>String</i> ]
<br/>
[ <b>-l</b>|<b>--list</b> ]
<br/>
[ <b>--atversion</b> <i>String</i> ]
<br/>
[ <b>--typeconfig</b> <b>current</b>|<b>default</b>|<b>diff</b>|<b>full</b>|<b>list</b>|<b>missing</b>|<b>new</b>|<b>profilable</b>|<b>profilable-command</b>|<b>profilable-metadata</b> ]
<br/>
[ <b>--ignoreadvanced</b> ]
<br/>
[ <b>--ignoreunsupported</b> ]
<br/>
[ <b>--ignorelocal</b> ]
<br/>
[ <b>--mergedconfig</b> ]
<br/>
[ <b>--metadataprofile</b> <i>String</i> ]
<br/>
[ <b>--sinceversion</b> <i>String</i> ]
<br/>
[ <b>--showdeprecated</b> ]
<br/>
[ <b>--showunsupported</b> ]
<br/>
[ <b>--validate</b> ]
<br/>
[ <b>--valuesonly</b> ]
<br/>
[ <b>--withsummary</b> ]
<br/>
[ <b>--withcomments</b> ]
<br/>
[ <b>--withgeneralpreamble</b> ]
<br/>
[ <b>--withlocalpreamble</b> ]
<br/>
[ <b>--withspaces</b> ]
<br/>
[ <b>--unconfigured</b> ]
<br/>
[ <b>--withversions</b> ]
<br/>
[ COMMON_OPTIONS ]</p>
<p>[ <i>String</i> ... ]</p>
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
<p><b>--atversion</b> <i>String</i> <br/> Specify an LVM version in x.y.z format where x is the major version, the y is the minor version and z is the patchlevel (e.g. 2.2.106). When configuration is displayed, the configuration settings recognized at this LVM version will be considered only. This can be used to display a configuration that a certain LVM version understands and which does not contain any newer settings for which LVM would issue a warning message when checking the configuration.</p>
<p><b>--commandprofile</b> <i>String</i> <br/> The command profile to use for command configuration. See <b><a href="/docs/linux/man/5-lvm-conf/">lvm.conf</a></b>(5) for more information about profiles.</p>
<p><b>--config</b> <i>String</i> <br/> Config settings for the command. These override <b><a href="/docs/linux/man/5-lvm-conf/">lvm.conf</a></b>(5) settings. The String arg uses the same format as <b><a href="/docs/linux/man/5-lvm-conf/">lvm.conf</a></b>(5), or may use section/field syntax. See <b><a href="/docs/linux/man/5-lvm-conf/">lvm.conf</a></b>(5) for more information about config.</p>
<p><b>-d</b>|<b>--debug</b> ... <br/> Set debug level. Repeat from 1 to 6 times to increase the detail of messages sent to the log file and/or syslog (if configured).</p>
<p><b>--devices</b> <i>PV</i> <br/> Restricts the devices that are visible and accessible to the command. Devices not listed will appear to be missing. This option can be repeated, or accepts a comma separated list of devices. This overrides the devices file.</p>
<p><b>--devicesfile</b> <i>String</i> <br/> A file listing devices that LVM should use. The file must exist in <i>/etc/lvm/devices/</i> and is managed with the <b>lvmdevices</b>(8) command. This overrides the <b><a href="/docs/linux/man/5-lvm-conf/">lvm.conf</a></b>(5) <b>devices/devicesfile</b> and <b>devices/use_devicesfile</b> settings.</p>
<p><b>--driverloaded</b> <b>y</b>|<b>n</b> <br/> If set to no, the command will not attempt to use device-mapper. For testing and debugging.</p>
<p><b>-f</b>|<b>--file</b> <i>String</i> <br/> Write output to the named file.</p>
<p><b>-h</b>|<b>--help</b> <br/> Display help text.</p>
<p><b>--ignoreadvanced</b> <br/> Exclude advanced configuration settings from the output.</p>
<p><b>--ignorelocal</b> <br/> Ignore the local section. The local section should be defined in the lvmlocal.conf file, and should contain config settings specific to the local host which should not be copied to other hosts.</p>
<p><b>--ignoreunsupported</b> <br/> Exclude unsupported configuration settings from the output. These settings are either used for debugging and development purposes only or their support is not yet complete and they are not meant to be used in production. The <b>current</b> and <b>diff</b> types include unsupported settings in their output by default, all the other types ignore unsupported settings.</p>
<p><b>--journal</b> <i>String</i> <br/> Record information in the systemd journal. This information is in addition to information enabled by the lvm.conf log/journal setting. command: record information about the command. output: record the default command output. debug: record full command debugging.</p>
<p><b>-l</b>|<b>--list</b> <br/> List config settings with summarizing comment. This is the same as using options --typeconfig list --withsummary.</p>
<p><b>--lockopt</b> <i>String</i> <br/> Used to pass options for special cases to lvmlockd. See <b><a href="/docs/linux/man/8-lvmlockd/">lvmlockd</a></b>(8) for more information.</p>
<p><b>--longhelp</b> <br/> Display long help text.</p>
<p><b>--mergedconfig</b> <br/> When the command is run with --config and/or --commandprofile (or using LVM_COMMAND_PROFILE environment variable), --profile, or --metadataprofile, merge all the contents of the &quot;config cascade&quot; before displaying it. Without merging, only the configuration at the front of the cascade is displayed. See <b><a href="/docs/linux/man/5-lvm-conf/">lvm.conf</a></b>(5) for more information about config.</p>
<p><b>--metadataprofile</b> <i>String</i> <br/> The metadata profile to use for command configuration. See <b><a href="/docs/linux/man/5-lvm-conf/">lvm.conf</a></b>(5) for more information about profiles.</p>
<p><b>--nohints</b> <br/> Do not use the hints file to locate devices for PVs. A command may read more devices to find PVs when hints are not used. The command will still perform standard hint file invalidation where appropriate.</p>
<p><b>--nolocking</b> <br/> Disable locking. Use with caution, concurrent commands may produce incorrect results.</p>
<p><b>--profile</b> <i>String</i> <br/> An alias for --commandprofile or --metadataprofile, depending on the command.</p>
<p><b>-q</b>|<b>--quiet</b> ... <br/> Suppress output and log messages. Overrides --debug and --verbose. Repeat once to also suppress any prompts with answer 'no'.</p>
<p><b>--showdeprecated</b> <br/> Include deprecated configuration settings in the output. These settings are deprecated after a certain version. If a concrete version is specified with --atversion, deprecated settings are automatically included if the specified version is lower than the version in which the settings were deprecated. The current and diff types include deprecated settings in their output by default, all the other types ignore deprecated settings.</p>
<p><b>--showunsupported</b> <br/> Include unsupported configuration settings in the output. These settings are either used for debugging or development purposes only, or their support is not yet complete and they are not meant to be used in production. The current and diff types include unsupported settings in their output by default, all the other types ignore unsupported settings.</p>
<p><b>--sinceversion</b> <i>String</i> <br/> Specify an LVM version in x.y.z format where x is the major version, the y is the minor version and z is the patchlevel (e.g. 2.2.106). This option is currently applicable only with --typeconfig new to display all configuration settings introduced since given version.</p>
<p><b>-t</b>|<b>--test</b> <br/> Run in test mode. Commands will not update metadata. This is implemented by disabling all metadata writing but nevertheless returning success to the calling function. This may lead to unusual error messages in multi-stage operations if a tool relies on reading back metadata it believes has changed but hasn't.</p>
<p><b>--typeconfig</b> <b>current</b>|<b>default</b>|<b>diff</b>|<b>full</b>|<b>list</b>|<b>missing</b>|<b>new</b>|<b>profilable</b>|<b>profilable-command</b>|<b>profilable-metadata</b> <br/> <b>current</b> prints the config settings that would be applied to an lvm command (assuming the command does not override them on the command line.) This includes: settings that have been modified in lvm config files, settings that get their default values from config files, and default settings that have been uncommented in config files. <b>default</b> prints all settings with their default values. Changes made in lvm config files are not reflected in the output. Some settings get their default values internally, and these settings are printed as comments. Other settings get their default values from config files, and these settings are not printed as comments. <b>diff</b> prints only config settings that have been modified from their default values in config files (the difference between current and default.) <b>full</b> prints every setting uncommented and set to the current value, i.e. how it would be used by an lvm command. This includes settings modified in config files, settings that usually get defaults internally, and settings that get defaults from config files. <b>list</b> prints all config names without values. <b>missing</b> prints settings that are missing from the lvm config files. A missing setting that usually gets its default from config files is printed uncommented and set to the internal default. Settings that get their default internally and are not set in config files are printed commented with the internal default. <b>new</b> prints config settings that have been added since the lvm version specified by --sinceversion. They are printed with their default values. <b>profilable</b> prints settings with their default values that can be set from a profile. <b>profilable-command</b> prints settings with their default values that can be set from a command profile. <b>profilable-metadata</b> prints settings with their default values that can be set from a metadata profile. Also see <b><a href="/docs/linux/man/5-lvm-conf/">lvm.conf</a></b>(5).</p>
<p><b>--unconfigured</b> <br/> Internal option used for generating config file during build.</p>
<p><b>--validate</b> <br/> Validate current configuration used and exit with appropriate return code. The validation is done only for the configuration at the front of the &quot;config cascade&quot;. To validate the whole merged configuration tree, also use --mergedconfig. The validation is done even if <b><a href="/docs/linux/man/5-lvm-conf/">lvm.conf</a></b>(5) <b>config/checks</b> is disabled.</p>
<p><b>--valuesonly</b> <br/> When printing config settings, print only values without keys.</p>
<p><b>-v</b>|<b>--verbose</b> ... <br/> Set verbose level. Repeat from 1 to 4 times to increase the detail of messages sent to stdout and stderr.</p>
<p><b>--version</b> <br/> Display version information.</p>
<p><b>--withcomments</b> <br/> Display a full comment for each configuration node. For deprecated settings, also display comments about deprecation.</p>
<p><b>--withgeneralpreamble</b> <br/> Include general config file preamble.</p>
<p><b>--withlocalpreamble</b> <br/> Include local config file preamble.</p>
<p><b>--withspaces</b> <br/> Where appropriate, add more spaces in output for better readability.</p>
<p><b>--withsummary</b> <br/> Display a one line comment for each configuration node.</p>
<p><b>--withversions</b> <br/> Also display a comment containing the version of introduction for each configuration node. If the setting is deprecated, also display the version since which it is deprecated.</p>
<p><b>-y</b>|<b>--yes</b> <br/> Do not prompt for confirmation interactively but always assume the answer yes. Use with extreme caution. (For automatic no, see -qq.)</p> <h2>VARIABLES</h2>
<dl> 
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
