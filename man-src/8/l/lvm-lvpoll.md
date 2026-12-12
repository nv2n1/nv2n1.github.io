---
title: "lvm-lvpoll(8)"
name: "lvm-lvpoll"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lvm-lvpoll/"
description: "lvm lvpoll – Continue already initiated poll operation on a logical volume"
---

<p>lvm lvpoll &#8211; Continue already initiated poll operation on a logical volume</p>
<h2>Synopsis</h2>
<p><code>lvm lvpoll</code> <i>option_args</i> <i>position_args</i> </p>
<p>&nbsp;&nbsp;&nbsp;&nbsp;[&nbsp;<i>option_args</i>&nbsp;]</p>
<h2>Description</h2>
<p>lvm lvpoll is an internal command used by <code><a href="/docs/linux/man/8-lvmpolld/">lvmpolld</a></code>(8) to monitor and complete <code><a href="/docs/linux/man/8-lvconvert/">lvconvert</a></code>(8) and <code><a href="/docs/linux/man/8-pvmove/">pvmove</a></code>(8) operations. lvpoll itself does not initiate these operations and should not normally need to be run directly.</p>
<h2>Usage</h2>
<p><code>lvm lvpoll</code> <code>--polloperation</code> <code>pvmove</code>|<code>convert</code>|<code>merge</code>|<code>merge_thin</code> <i>LV</i> &#8230; </p>
<dl>
<dd>[ <code>-A</code>|<code>--autobackup</code> <code>y</code>|<code>n</code> ]<br/>
 [ <code>-i</code>|<code>--interval</code> <i>Number</i> ]<br/>
 [ <code>--abort</code> ]<br/>
 [ <code>--handlemissingpvs</code> ]<br/>
 [ COMMON_OPTIONS ]</dd></dl>
<p> Common options for lvm:</p>
<dl>
<dd>[ <code>-d</code>|<code>--debug</code> ]<br/>
 [ <code>-h</code>|<code>--help</code> ]<br/>
 [ <code>-q</code>|<code>--quiet</code> ]<br/>
 [ <code>-t</code>|<code>--test</code> ]<br/>
 [ <code>-v</code>|<code>--verbose</code> ]<br/>
 [ <code>-y</code>|<code>--yes</code> ]<br/>
 [ <code>--commandprofile</code> <i>String</i> ]<br/>
 [ <code>--config</code> <i>String</i> ]<br/>
 [ <code>--driverloaded</code> <code>y</code>|<code>n</code> ]<br/>
 [ <code>--lockopt</code> <i>String</i> ]<br/>
 [ <code>--longhelp</code> ]<br/>
 [ <code>--nolocking</code> ]<br/>
 [ <code>--profile</code> <i>String</i> ]<br/>
 [ <code>--version</code> ]</dd></dl>
<h2>Options</h2>
<dl>
<dt> <code>--abort</code></dt>
<dd>Stop processing a poll operation in lvmpolld.</dd>
<dt> <code>-A</code>|<code>--autobackup</code> <code>y</code>|<code>n</code></dt>
<dd>Specifies if metadata should be backed up automatically after a change. Enabling this is strongly advised! See <code><a href="/docs/linux/man/8-vgcfgbackup/">vgcfgbackup</a></code>(8) for more information.</dd>
<dt> <code>--commandprofile</code> <i>String</i></dt>
<dd>The command profile to use for command configuration. See <code><a href="/docs/linux/man/5-lvm-conf/">lvm.conf</a></code>(5) for more information about profiles.</dd>
<dt> <code>--config</code> <i>String</i></dt>
<dd>Config settings for the command. These override lvm.conf settings. The String arg uses the same format as lvm.conf, or may use section/field syntax. See <code><a href="/docs/linux/man/5-lvm-conf/">lvm.conf</a></code>(5) for more information about config.</dd>
<dt> <code>-d</code>|<code>--debug</code> &#8230;</dt>
<dd>Set debug level. Repeat from 1 to 6 times to increase the detail of messages sent to the log file and/or syslog (if configured).</dd>
<dt> <code>--driverloaded</code> <code>y</code>|<code>n</code></dt>
<dd>If set to no, the command will not attempt to use device-mapper. For testing and debugging.</dd>
<dt> <code>--handlemissingpvs</code></dt>
<dd>Allows a polling operation to continue when PVs are missing, e.g. for repairs due to faulty devices.</dd>
<dt> <code>-h</code>|<code>--help</code></dt>
<dd>Display help text.</dd>
<dt> <code>-i</code>|<code>--interval</code> <i>Number</i></dt>
<dd>Report progress at regular intervals.</dd>
<dt> <code>--lockopt</code> <i>String</i></dt>
<dd>Used to pass options for special cases to lvmlockd. See <code><a href="/docs/linux/man/8-lvmlockd/">lvmlockd</a></code>(8) for more information.</dd>
<dt> <code>--longhelp</code></dt>
<dd>Display long help text.</dd>
<dt> <code>--nolocking</code></dt>
<dd>Disable locking.</dd>
<dt> <code>--polloperation</code> <code>pvmove</code>|<code>convert</code>|<code>merge</code>|<code>merge_thin</code></dt>
<dd>The command to perform from lvmpolld.</dd>
<dt> <code>--profile</code> <i>String</i></dt>
<dd>An alias for &#8211;commandprofile or &#8211;metadataprofile, depending on the command.</dd>
<dt> <code>-q</code>|<code>--quiet</code> &#8230;</dt>
<dd>Suppress output and log messages. Overrides &#8211;debug and &#8211;verbose. Repeat once to also suppress any prompts with answer &#8216;no&#8217;.</dd>
<dt> <code>-t</code>|<code>--test</code></dt>
<dd>Run in test mode. Commands will not update metadata. This is implemented by disabling all metadata writing but nevertheless returning success to the calling function. This may lead to unusual error messages in multi-stage operations if a tool relies on reading back metadata it believes has changed but hasn&#8217;t.</dd>
<dt> <code>-v</code>|<code>--verbose</code> &#8230;</dt>
<dd>Set verbose level. Repeat from 1 to 4 times to increase the detail of messages sent to stdout and stderr.</dd>
<dt> <code>--version</code></dt>
<dd>Display version information.</dd>
<dt> <code>-y</code>|<code>--yes</code></dt>
<dd>Do not prompt for confirmation interactively but always assume the answer yes. Use with extreme caution. (For automatic no, see -qq.)</dd></dl>
<h2>Variables</h2>
<dl>
<dt> <i>LV</i></dt>
<dd>Logical Volume name. See <code><a href="/docs/linux/man/8-lvm/">lvm</a></code>(8) for valid names. An LV positional arg generally includes the VG name and LV name, e.g. VG/LV.</dd>
<dt> <i>String</i></dt>
<dd>See the option description for information about the string content.</dd>
<dt> <i>Size</i>[UNIT]</dt>
<dd>Size is an input number that accepts an optional unit. Input units are always treated as base two values, regardless of capitalization, e.g. &#8216;k&#8217; and &#8216;K&#8217; both refer to 1024. The default input unit is specified by letter, followed by |UNIT. UNIT represents other possible input units: <code>bBsSkKmMgGtTpPeE</code>. b|B is bytes, s|S is sectors of 512 bytes, k|K is kilobytes, m|M is megabytes, g|G is gigabytes, t|T is terabytes, p|P is petabytes, e|E is exabytes. (This should not be confused with the output control &#8211;units, where capital letters mean multiple of 1000.)</dd></dl>
<h2>Environment Variables</h2>
<p>See <code><a href="/docs/linux/man/8-lvm/">lvm</a></code>(8) for information about environment variables used by lvm. For example, LVM_VG_NAME can generally be substituted for a required VG parameter.</p>
<h2>Notes</h2>
<p>To find the name of the pvmove LV that was created by an original <code>pvmove /dev/name</code> command, use the command:<br/>
 <code>lvs -a -S move_pv=/dev/name</code>.</p>
<h2>Examples</h2>
<p>Continue polling a pvmove operation.<br/>
 <code>lvm lvpoll --polloperation pvmove vg00/pvmove0</code> </p>
<p> Abort a pvmove operation.<br/>
 <code>lvm lvpoll --polloperation pvmove --abort vg00/pvmove0</code> </p>
<p> Continue polling a mirror conversion.<br/>
 <code>lvm lvpoll --polloperation convert vg00/lvmirror</code> </p>
<p> Continue mirror repair.<br/>
 <code>lvm lvpoll --polloperation convert vg/damaged_mirror --handlemissingpvs</code> </p>
<p> Continue snapshot merge.<br/>
 <code>lvm lvpoll --polloperation merge vg/snapshot_old</code> </p>
<p> Continue thin snapshot merge.<br/>
 <code>lvm lvpoll --polloperation merge_thin vg/thin_snapshot</code></p>
<h2>See Also</h2>
<p><code><a href="/docs/linux/man/8-lvm/">lvm</a></code>(8) <code><a href="/docs/linux/man/5-lvm-conf/">lvm.conf</a></code>(5) <code><a href="/docs/linux/man/8-lvmconfig/">lvmconfig</a></code>(8) <code><a href="/docs/linux/man/8-pvchange/">pvchange</a></code>(8) <code><a href="/docs/linux/man/8-pvck/">pvck</a></code>(8) <code><a href="/docs/linux/man/8-pvcreate/">pvcreate</a></code>(8) <code><a href="/docs/linux/man/8-pvdisplay/">pvdisplay</a></code>(8) <code><a href="/docs/linux/man/8-pvmove/">pvmove</a></code>(8) <code><a href="/docs/linux/man/8-pvremove/">pvremove</a></code>(8) <code><a href="/docs/linux/man/8-pvresize/">pvresize</a></code>(8) <code><a href="/docs/linux/man/8-pvs/">pvs</a></code>(8) <code><a href="/docs/linux/man/8-pvscan/">pvscan</a></code>(8) <code><a href="/docs/linux/man/8-vgcfgbackup/">vgcfgbackup</a></code>(8) <code><a href="/docs/linux/man/8-vgcfgrestore/">vgcfgrestore</a></code>(8) <code><a href="/docs/linux/man/8-vgchange/">vgchange</a></code>(8) <code><a href="/docs/linux/man/8-vgck/">vgck</a></code>(8) <code><a href="/docs/linux/man/8-vgcreate/">vgcreate</a></code>(8) <code><a href="/docs/linux/man/8-vgconvert/">vgconvert</a></code>(8) <code><a href="/docs/linux/man/8-vgdisplay/">vgdisplay</a></code>(8) <code><a href="/docs/linux/man/8-vgexport/">vgexport</a></code>(8) <code><a href="/docs/linux/man/8-vgextend/">vgextend</a></code>(8) <code><a href="/docs/linux/man/8-vgimport/">vgimport</a></code>(8) <code><a href="/docs/linux/man/8-vgimportclone/">vgimportclone</a></code>(8) <code><a href="/docs/linux/man/8-vgmerge/">vgmerge</a></code>(8) <code><a href="/docs/linux/man/8-vgmknodes/">vgmknodes</a></code>(8) <code><a href="/docs/linux/man/8-vgreduce/">vgreduce</a></code>(8) <code><a href="/docs/linux/man/8-vgremove/">vgremove</a></code>(8) <code><a href="/docs/linux/man/8-vgrename/">vgrename</a></code>(8) <code><a href="/docs/linux/man/8-vgs/">vgs</a></code>(8) <code><a href="/docs/linux/man/8-vgscan/">vgscan</a></code>(8) <code><a href="/docs/linux/man/8-vgsplit/">vgsplit</a></code>(8) <code><a href="/docs/linux/man/8-lvcreate/">lvcreate</a></code>(8) <code><a href="/docs/linux/man/8-lvchange/">lvchange</a></code>(8) <code><a href="/docs/linux/man/8-lvconvert/">lvconvert</a></code>(8) <code><a href="/docs/linux/man/8-lvdisplay/">lvdisplay</a></code>(8) <code><a href="/docs/linux/man/8-lvextend/">lvextend</a></code>(8) <code><a href="/docs/linux/man/8-lvreduce/">lvreduce</a></code>(8) <code><a href="/docs/linux/man/8-lvremove/">lvremove</a></code>(8) <code><a href="/docs/linux/man/8-lvrename/">lvrename</a></code>(8) <code><a href="/docs/linux/man/8-lvresize/">lvresize</a></code>(8) <code><a href="/docs/linux/man/8-lvs/">lvs</a></code>(8) <code><a href="/docs/linux/man/8-lvscan/">lvscan</a></code>(8) <code><a href="/docs/linux/man/8-lvm-fullreport/">lvm-fullreport</a></code>(8) <code><a href="/docs/linux/man/8-lvm-lvpoll/">lvm-lvpoll</a></code>(8) <code><a href="/docs/linux/man/8-lvm2-activation-generator/">lvm2-activation-generator</a></code>(8) <code><a href="/docs/linux/man/8-blkdeactivate/">blkdeactivate</a></code>(8) <code><a href="/docs/linux/man/8-lvmdump/">lvmdump</a></code>(8) <code><a href="/docs/linux/man/8-dmeventd/">dmeventd</a></code>(8) <code><a href="/docs/linux/man/8-lvmpolld/">lvmpolld</a></code>(8) <code><a href="/docs/linux/man/8-lvmlockd/">lvmlockd</a></code>(8) <code><a href="/docs/linux/man/8-lvmlockctl/">lvmlockctl</a></code>(8) <code><a href="/docs/linux/man/8-cmirrord/">cmirrord</a></code>(8) <code>lvmdbusd</code>(8) <code><a href="/docs/linux/man/7-lvmsystemid/">lvmsystemid</a></code>(7) <code><a href="/docs/linux/man/7-lvmreport/">lvmreport</a></code>(7) <code><a href="/docs/linux/man/7-lvmraid/">lvmraid</a></code>(7) <code><a href="/docs/linux/man/7-lvmthin/">lvmthin</a></code>(7) <code><a href="/docs/linux/man/7-lvmcache/">lvmcache</a></code>(7) </p>
