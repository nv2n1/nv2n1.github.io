---
title: "multipath(8)"
name: "multipath"
section: "8"
letter: "m"
url: "/docs/linux/man/8-multipath/"
description: "multipath – Device mapper target autoconfig."
---

<p>multipath – Device mapper target autoconfig.</p> <h2>SYNOPSIS</h2>
<p>multipath [-v level] [-B|-d|-i|-q|-r] [-b file] [-p policy] [device]</p><p>multipath [-v level] [-R retries] -f device</p><p>multipath [-v level] [-R retries] -F</p><p>multipath [-v level] [-l|-ll] [device]</p><p>multipath [-v level] [-a|-w] device</p><p>multipath [-v level] -W</p><p>multipath [-v level] [-i] [-c|-C] device</p><p>multipath [-v level] [-i] [-u|-U]</p><p>multipath [-h|-t|-T]</p><h2>DESCRIPTION</h2>
<p><b>multipath</b> is used to detect and coalesce multiple paths to devices, for fail-over or performance reasons.</p> <h2>ARGUMENTS</h2>
<p>The <b>device</b> argument restricts <b>multipath</b>'s operation to devices matching the given expression. The argument may refer either to a multipath map or to its components (&quot;paths&quot;). The expression may be in one of the following formats:</p>
<dl> 
<dt><b>device node</b></dt> 
<dd>file name of a device node, e.g. <i>/dev/dm-10</i> or <i>/dev/sda</i>. If the node refers to an existing device mapper device representing a multipath map, this selects the map or its paths, depending on the operation mode. Otherwise, it selects a path device.</dd> 
<dt><b>device ID</b></dt> 
<dd>kernel device number specified by major:minor numbers, e.g. <i>65:16</i>. This format can only be used for path devices.</dd> 
<dt><b>WWID</b></dt> 
<dd>a World Wide Identifier matching a multipath map or its paths. To list WWIDs of devices present in the system, use e.g. the command &quot;<i>multipath -d -v3 2&gt;/dev/null</i>&quot;.</dd>
</dl> <h2>OPERATION MODES</h2>
<p>The default operation mode is to detect and set up multipath maps from the devices found in the system. Other operation modes are chosen by using one of the following command line switches:</p>
<dl> 
<dt><b>-f</b></dt> 
<dd>Flush (remove) a multipath device map specified as parameter, if unused. This operation is delegated to the multipathd daemon if it's running.</dd> 
<dt><b>-F</b></dt> 
<dd>Flush (remove) all unused multipath device maps. This operation is delegated to the multipathd daemon if it's running.</dd> 
<dt><b>-l</b></dt> 
<dd>Show (&quot;list&quot;) the current multipath topology from information fetched in sysfs and the device mapper.</dd> 
<dt><b>-ll</b></dt> 
<dd>Show (&quot;list&quot;) the current multipath topology from all available information (sysfs, the device mapper, path checkers ...).</dd> 
<dt><b>-a</b></dt> 
<dd>Add the WWID for the specified device to the WWIDs file.</dd> 
<dt><b>-w</b></dt> 
<dd>Remove the WWID for the specified device from the WWIDs file.</dd> 
<dt><b>-W</b></dt> 
<dd>Reset the WWIDs file to only include the current multipath devices.</dd> 
<dt><b>-c</b></dt> 
<dd>Check if a block device should be a path in a multipath device.</dd> 
<dt><b>-C</b></dt> 
<dd>Check if a multipath device has usable paths. This can be used to test whether or not I/O on this device is likely to succeed. The command itself doesn't attempt to do I/O on the device.</dd> 
<dt><b>-u</b></dt> 
<dd>Check if the device specified in the program environment should be a path in a multipath device.</dd> 
<dt><b>-U</b></dt> 
<dd>Check if the device specified in the program environment is a multipath device with usable paths. See <b>-C</b><b>.</b></dd> 
<dt><b>-h</b></dt> 
<dd>Print usage text.</dd> 
<dt><b>-t</b></dt> 
<dd>Display the currently used multipathd configuration.</dd> 
<dt><b>-T</b></dt> 
<dd>Display the currently used multipathd configuration, limiting the output to those devices actually present in the system. This can be used a template for creating <i>/etc/multipath.conf</i>.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b><i> level</i></dt> 
<dd>Verbosity of information printed to stdout in default and &quot;list&quot; operation modes. The default level is <i>-v 2</i>.</dd>
</dl> <dl> 
<dt><i>0</i></dt> 
<dd>Nothing is printed.</dd> 
<dt><i>1</i></dt> 
<dd>In default mode, Names/WWIDs of created or modified multipath maps are printed. In list mode, WWIDs of all multipath maps are printed.</dd> 
<dt><i>2</i></dt> 
<dd>In default mode, Topology of created or modified multipath maps is printed. In list mode, topology of all multipath maps is printed.</dd> 
<dt><i>3</i></dt> 
<dd>All detected paths and the topology of all multipath maps are printed.</dd>
</dl>
<p>The verbosity level also controls the level of log and debug messages printed to <i>stderr</i>. The default level corresponds to <i>LOG_NOTICE</i> (important messages that shouldn't be missed in normal operation).</p> <dl> 
<dt><b>-d</b></dt> 
<dd>Dry run, do not create or update devmaps.</dd> 
<dt><b>-e</b></dt> 
<dd>Enable all foreign libraries. This overrides the <i>enable_foreign</i> option from <b><a href="/docs/linux/man/5-multipath-conf/">multipath.conf</a>(5)</b>.</dd> 
<dt><b>-i</b></dt> 
<dd>Ignore WWIDs file when processing devices. If <i>find_multipaths strict</i> or <i>find_multipaths no</i> is set in <i>/etc/multipath.conf</i>, multipath only considers devices that are listed in the WWIDs file. This option overrides that behavior. For other values of <i>find_multipaths</i>, this option has no effect. See the description of <i>find_multipaths</i> in <b>/etc/multipath.conf</b>(5). This option should only be used in rare circumstances.</dd> 
<dt><b>-B</b></dt> 
<dd>Treat the bindings file as read only.</dd> 
<dt><b>-b</b><i> file</i></dt> 
<dd>(<b>deprecated, do not use</b>) Set <i>user_friendly_names</i> bindings file location. The default is <i>/etc/multipath/bindings</i>.</dd> 
<dt><b>-q</b></dt> 
<dd>Don't unset the device mapper feature <i>queue_if_no_path</i> for multipath maps. Normally, <b>multipath</b> would do so if <b>multipathd</b> is not running, because only a running multipath daemon guarantees that unusable paths are reinstated when they become usable again.</dd> 
<dt><b>-p</b><i> policy</i></dt> 
<dd>Force new maps to use the specified policy, overriding the configuration in <b><a href="/docs/linux/man/5-multipath-conf/">multipath.conf</a>(5)</b>. The possible values for <i>policy</i> are the same as the values for <i>path_grouping_policy</i> in <b><a href="/docs/linux/man/5-multipath-conf/">multipath.conf</a>(5)</b>. Existing maps are not modified.</dd> 
<dt><b>-r</b></dt> 
<dd>Force a reload of all existing multipath maps. This command is delegated to the multipathd daemon if it's running. In this case, other command line switches of the <i>multipath</i> command have no effect.</dd> 
<dt><b>-R</b><i> retries</i></dt> 
<dd>Number of times to retry flushing multipath devices that are in use. The default is <i>0</i>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-multipathd/">multipathd</a></b>(8), <b><a href="/docs/linux/man/5-multipath-conf/">multipath.conf</a></b>(5), <b><a href="/docs/linux/man/8-kpartx/">kpartx</a></b>(8), <b>udev</b>(8), <b><a href="/docs/linux/man/8-dmsetup/">dmsetup</a></b>(8), <b>hotplug</b>(8).</p> <h2>AUTHORS</h2>
<p><i>multipath-tools</i> was developed by Christophe Varoqui &lt;christophe.varoqui@opensvc.com&gt; and others.</p>
