---
title: "lvdisplay(8)"
name: "lvdisplay"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lvdisplay/"
description: "lvdisplay – Display information about a logical volume"
---

<p>lvdisplay – Display information about a logical volume</p> <h2>SYNOPSIS</h2>
<p>lvdisplay option_args [ option_args ] [ position_args ]</p><p>--aligned -a|--all --binary -c|--colon -C|--columns --commandprofile String --config String --configreport log|vg|lv|pv|pvseg|seg -d|--debug --devices PV --devicesfile String --driverloaded y|n --foreign --headings none|abbrev|full|0|1|2 -h|--help -H|--history --ignorelockingfailure --journal String --lockopt String --logonly --longhelp -m|--maps --nameprefixes --noheadings --nohints --nolocking --nosuffix -o|--options String --profile String -q|--quiet --readonly --reportformat basic|json|json_std --rows --segments -S|--select String --separator String --shared -O|--sort String -t|--test --unbuffered --units [Number]r|R|h|H|b|B|s|S|k|K|m|M|g|G|t|T|p|P|e|E --unquoted -v|--verbose --version -y|--yes</p><h2>DESCRIPTION</h2>
<p>lvdisplay shows the attributes of LVs, like size, read/write status, snapshot information, etc.</p>
<p><b><a href="/docs/linux/man/8-lvs/">lvs</a></b>(8) is a preferred alternative that shows the same information and more, using a more compact and configurable output format.</p> <h2>USAGE</h2>
<p><b>lvdisplay</b> <br/>
</p>
<p>[ <b>-m</b>|<b>--maps</b> ]
<br/>
[ COMMON_OPTIONS ]</p>
<p>[ <i>VG</i>|<i>LV</i>|<i>Tag</i> ... ]</p>
<p>—</p>
<p>Display output in columns like lvs. <br/>
</p>
<p><b>lvdisplay</b> <b>-C</b>|<b>--columns</b> <br/>
</p>
<p>[ <b>-o</b>|<b>--options</b> <i>String</i> ]
<br/>
[ <b>-O</b>|<b>--sort</b> <i>String</i> ]
<br/>
[ <b>--aligned</b> ]
<br/>
[ <b>--binary</b> ]
<br/>
[ <b>--headings</b> <b>none</b>|<b>abbrev</b>|<b>full</b>|<b>0</b>|<b>1</b>|<b>2</b> ]
<br/>
[ <b>--nameprefixes</b> ]
<br/>
[ <b>--noheadings</b> ]
<br/>
[ <b>--nosuffix</b> ]
<br/>
[ <b>--rows</b> ]
<br/>
[ <b>--separator</b> <i>String</i> ]
<br/>
[ <b>--unbuffered</b> ]
<br/>
[ <b>--unquoted</b> ]
<br/>
[ COMMON_OPTIONS ]</p>
<p>[ <i>VG</i>|<i>LV</i>|<i>Tag</i> ... ]</p>
<p>—</p>
<p>Generate colon separated output. <br/>
</p>
<p><b>lvdisplay</b> <b>-c</b>|<b>--colon</b> <br/>
</p>
<p>[ COMMON_OPTIONS ]</p>
<p>[ <i>VG</i>|<i>LV</i>|<i>Tag</i> ... ]</p>
<p>—</p>
<p>Common options for command:</p>
<p>[ <b>-a</b>|<b>--all</b> ]
<br/>
[ <b>-H</b>|<b>--history</b> ]
<br/>
[ <b>-S</b>|<b>--select</b> <i>String</i> ]
<br/>
[ <b>--configreport</b> <b>log</b>|<b>vg</b>|<b>lv</b>|<b>pv</b>|<b>pvseg</b>|<b>seg</b> ]
<br/>
[ <b>--foreign</b> ]
<br/>
[ <b>--ignorelockingfailure</b> ]
<br/>
[ <b>--logonly</b> ]
<br/>
[ <b>--readonly</b> ]
<br/>
[ <b>--reportformat</b> <b>basic</b>|<b>json</b>|<b>json_std</b> ]
<br/>
[ <b>--segments</b> ]
<br/>
[ <b>--shared</b> ]
<br/>
[ <b>--units</b> [<i>Number</i>]<b>r</b>|<b>R</b>|<b>h</b>|<b>H</b>|<b>b</b>|<b>B</b>|<b>s</b>|<b>S</b>|<b>k</b>|<b>K</b>|<b>m</b>|<b>M</b>|<b>g</b>|<b>G</b>|<b>t</b>|<b>T</b>|<b>p</b>|<b>P</b>|<b>e</b>|<b>E</b> ]</p>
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
<p><b>--aligned</b> <br/> Use with --separator to align the output columns</p>
<p><b>-a</b>|<b>--all</b> <br/> Show information about internal LVs. These are components of normal LVs, such as mirrors, which are not independently accessible, e.g. not mountable.</p>
<p><b>--binary</b> <br/> Use binary values &quot;0&quot; or &quot;1&quot; instead of descriptive literal values for columns that have exactly two valid values to report (not counting the &quot;unknown&quot; value which denotes that the value could not be determined).</p>
<p><b>-c</b>|<b>--colon</b> <br/> Generate colon separated output for easier parsing in scripts or programs. Also see <b><a href="/docs/linux/man/8-lvs/">lvs</a></b>(8) which provides considerably more control over the output. The values are: <br/> • logical volume name <br/> • volume group name <br/> • logical volume access <br/> • logical volume status <br/> • internal logical volume number <br/> • open count of logical volume <br/> • logical volume size in sectors <br/> • current logical extents associated to logical volume <br/> • allocated logical extents of logical volume <br/> • allocation policy of logical volume <br/> • read ahead sectors of logical volume <br/> • major device number of logical volume <br/> • minor device number of logical volume</p>
<p><b>-C</b>|<b>--columns</b> <br/> Display output in columns. The equivalent of <b><a href="/docs/linux/man/8-lvs/">lvs</a></b>(8). Options listed are the same as options given in <b><a href="/docs/linux/man/8-lvs/">lvs</a></b>(8).</p>
<p><b>--commandprofile</b> <i>String</i> <br/> The command profile to use for command configuration. See <b><a href="/docs/linux/man/5-lvm-conf/">lvm.conf</a></b>(5) for more information about profiles.</p>
<p><b>--config</b> <i>String</i> <br/> Config settings for the command. These override <b><a href="/docs/linux/man/5-lvm-conf/">lvm.conf</a></b>(5) settings. The String arg uses the same format as <b><a href="/docs/linux/man/5-lvm-conf/">lvm.conf</a></b>(5), or may use section/field syntax. See <b><a href="/docs/linux/man/5-lvm-conf/">lvm.conf</a></b>(5) for more information about config.</p>
<p><b>--configreport</b> <b>log</b>|<b>vg</b>|<b>lv</b>|<b>pv</b>|<b>pvseg</b>|<b>seg</b> <br/> See <b><a href="/docs/linux/man/7-lvmreport/">lvmreport</a></b>(7).</p>
<p><b>-d</b>|<b>--debug</b> ... <br/> Set debug level. Repeat from 1 to 6 times to increase the detail of messages sent to the log file and/or syslog (if configured).</p>
<p><b>--devices</b> <i>PV</i> <br/> Restricts the devices that are visible and accessible to the command. Devices not listed will appear to be missing. This option can be repeated, or accepts a comma separated list of devices. This overrides the devices file.</p>
<p><b>--devicesfile</b> <i>String</i> <br/> A file listing devices that LVM should use. The file must exist in <i>/etc/lvm/devices/</i> and is managed with the <b>lvmdevices</b>(8) command. This overrides the <b><a href="/docs/linux/man/5-lvm-conf/">lvm.conf</a></b>(5) <b>devices/devicesfile</b> and <b>devices/use_devicesfile</b> settings.</p>
<p><b>--driverloaded</b> <b>y</b>|<b>n</b> <br/> If set to no, the command will not attempt to use device-mapper. For testing and debugging.</p>
<p><b>--foreign</b> <br/> Report/display foreign VGs that would otherwise be skipped. See <b><a href="/docs/linux/man/7-lvmsystemid/">lvmsystemid</a></b>(7) for more information about foreign VGs.</p>
<p><b>--headings</b> <b>none</b>|<b>abbrev</b>|<b>full</b>|<b>0</b>|<b>1</b>|<b>2</b> <br/> Type of headings to use in report output. <b>none</b> or <b>0</b>: No headings. <b>abbrev</b> or <b>1</b>: Column name abbreviations. <b>full</b> or <b>2</b>: Full column names.</p>
<p><b>-h</b>|<b>--help</b> <br/> Display help text.</p>
<p><b>-H</b>|<b>--history</b> <br/> Include historical LVs in the output. (This has no effect unless LVs were removed while <b><a href="/docs/linux/man/5-lvm-conf/">lvm.conf</a></b>(5) <b>metadata/record_lvs_history</b> was enabled.</p>
<p><b>--ignorelockingfailure</b> <br/> Allows a command to continue with read-only metadata operations after locking failures.</p>
<p><b>--journal</b> <i>String</i> <br/> Record information in the systemd journal. This information is in addition to information enabled by the lvm.conf log/journal setting. command: record information about the command. output: record the default command output. debug: record full command debugging.</p>
<p><b>--lockopt</b> <i>String</i> <br/> Used to pass options for special cases to lvmlockd. See <b><a href="/docs/linux/man/8-lvmlockd/">lvmlockd</a></b>(8) for more information.</p>
<p><b>--logonly</b> <br/> Suppress command report and display only log report.</p>
<p><b>--longhelp</b> <br/> Display long help text.</p>
<p><b>-m</b>|<b>--maps</b> <br/> Display the mapping of logical extents to PVs and physical extents. To map physical extents to logical extents use: pvs --segments -o+lv_name,seg_start_pe,segtype</p>
<p><b>--nameprefixes</b> <br/> Add an &quot;LVM2_&quot; prefix plus the field name to the output. Useful with --noheadings to produce a list of field=value pairs that can be used to set environment variables (for example, in udev rules).</p>
<p><b>--noheadings</b> <br/> Suppress the headings line that is normally the first line of output. Useful if grepping the output.</p>
<p><b>--nohints</b> <br/> Do not use the hints file to locate devices for PVs. A command may read more devices to find PVs when hints are not used. The command will still perform standard hint file invalidation where appropriate.</p>
<p><b>--nolocking</b> <br/> Disable locking. Use with caution, concurrent commands may produce incorrect results.</p>
<p><b>--nosuffix</b> <br/> Suppress the suffix on output sizes. Use with --units (except h and H) if processing the output.</p>
<p><b>-o</b>|<b>--options</b> <i>String</i> <br/> Comma-separated, ordered list of fields to display in columns. String arg syntax is: [<b>+</b>|<b>-</b>|<b>#</b>]<i>Field1</i>[<b>,</b><i>Field2</i> ...] The prefix <b>+</b> will append the specified fields to the default fields, <b>-</b> will remove the specified fields from the default fields, and <b>#</b> will compact specified fields (removing them when empty for all rows.) Use <b>-o help</b> to view the list of all available fields. Use separate lists of fields to add, remove or compact by repeating the -o option: -o+field1,field2 -o-field3,field4 -o#field5. These lists are evaluated from left to right. Use field name <b>lv_all</b> to view all LV fields, <b>vg_all</b> all VG fields, <b>pv_all</b> all PV fields, <b>pvseg_all</b> all PV segment fields, <b>seg_all</b> all LV segment fields, and <b>pvseg_all</b> all PV segment columns. See the <b><a href="/docs/linux/man/5-lvm-conf/">lvm.conf</a></b>(5) report section for more config options. See <b><a href="/docs/linux/man/7-lvmreport/">lvmreport</a></b>(7) for more information about reporting.</p>
<p><b>--profile</b> <i>String</i> <br/> An alias for --commandprofile or --metadataprofile, depending on the command.</p>
<p><b>-q</b>|<b>--quiet</b> ... <br/> Suppress output and log messages. Overrides --debug and --verbose. Repeat once to also suppress any prompts with answer 'no'.</p>
<p><b>--readonly</b> <br/> Prevent the command from making changes, including activation and metadata updates. (See --permission r for read only LVs.)</p>
<p><b>--reportformat</b> <b>basic</b>|<b>json</b>|<b>json_std</b> <br/> Overrides current output format for reports which is defined globally by the report/output_format setting in <b><a href="/docs/linux/man/5-lvm-conf/">lvm.conf</a></b>(5). <b>basic</b> is the original format with columns and rows. If there is more than one report per command, each report is prefixed with the report name for identification. <b>json</b> produces report output in JSON format. <b>json_std</b> produces report output in JSON format which is more compliant with JSON standard. See <b><a href="/docs/linux/man/7-lvmreport/">lvmreport</a></b>(7) for more information.</p>
<p><b>--rows</b> <br/> Output columns as rows.</p>
<p><b>--segments</b> <br/>
</p>
<p><b>-S</b>|<b>--select</b> <i>String</i> <br/> Select objects for processing and reporting based on specified criteria. The criteria syntax is described by <b>--select help</b> and <b><a href="/docs/linux/man/7-lvmreport/">lvmreport</a></b>(7). For reporting commands, one row is displayed for each object matching the criteria. See <b>--options help</b> for selectable object fields. Rows can be displayed with an additional &quot;selected&quot; field (-o selected) showing 1 if the row matches the selection and 0 otherwise. For non-reporting commands which process LVM entities, the selection is used to choose items to process.</p>
<p><b>--separator</b> <i>String</i> <br/> String to use to separate each column. Useful if grepping the output.</p>
<p><b>--shared</b> <br/> Report/display shared VGs that would otherwise be skipped when lvmlockd is not being used on the host. See <b><a href="/docs/linux/man/8-lvmlockd/">lvmlockd</a></b>(8) for more information about shared VGs.</p>
<p><b>-O</b>|<b>--sort</b> <i>String</i> <br/> Comma-separated ordered list of columns to sort by. Replaces the default selection. Precede any column with <b>-</b> for a reverse sort on that column.</p>
<p><b>-t</b>|<b>--test</b> <br/> Run in test mode. Commands will not update metadata. This is implemented by disabling all metadata writing but nevertheless returning success to the calling function. This may lead to unusual error messages in multi-stage operations if a tool relies on reading back metadata it believes has changed but hasn't.</p>
<p><b>--unbuffered</b> <br/> Produce output immediately without sorting or aligning the columns properly.</p>
<p><b>--units</b> [<i>Number</i>]<b>r</b>|<b>R</b>|<b>h</b>|<b>H</b>|<b>b</b>|<b>B</b>|<b>s</b>|<b>S</b>|<b>k</b>|<b>K</b>|<b>m</b>|<b>M</b>|<b>g</b>|<b>G</b>|<b>t</b>|<b>T</b>|<b>p</b>|<b>P</b>|<b>e</b>|<b>E</b> <br/> All sizes are output in these units: human-(r)eadable with '&lt;' rounding indicator, (h)uman-readable, (b)ytes, (s)ectors, (k)ilobytes, (m)egabytes, (g)igabytes, (t)erabytes, (p)etabytes, (e)xabytes. Capitalise to use multiples of 1000 (S.I.) instead of 1024. Custom units can be specified, e.g. --units 3M.</p>
<p><b>--unquoted</b> <br/> When used with --nameprefixes, output values in the field=value pairs are not quoted.</p>
<p><b>-v</b>|<b>--verbose</b> ... <br/> Set verbose level. Repeat from 1 to 4 times to increase the detail of messages sent to stdout and stderr.</p>
<p><b>--version</b> <br/> Display version information.</p>
<p><b>-y</b>|<b>--yes</b> <br/> Do not prompt for confirmation interactively but always assume the answer yes. Use with extreme caution. (For automatic no, see -qq.)</p> <h2>VARIABLES</h2>
<dl> 
<dt><i>VG</i></dt> 
<dd>Volume Group name. See <b><a href="/docs/linux/man/8-lvm/">lvm</a></b>(8) for valid names.</dd> 
<dt><i>LV</i></dt> 
<dd>Logical Volume name. See <b><a href="/docs/linux/man/8-lvm/">lvm</a></b>(8) for valid names. An LV positional arg generally includes the VG name and LV name, e.g. VG/LV.</dd> 
<dt><i>Tag</i></dt> 
<dd>Tag name. See <b><a href="/docs/linux/man/8-lvm/">lvm</a></b>(8) for information about tag names and using tags in place of a VG, LV or PV.</dd> 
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
