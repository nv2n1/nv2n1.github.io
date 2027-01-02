---
title: "drbdadm(8)"
name: "drbdadm"
section: "8"
letter: "d"
url: "/docs/linux/man/8-drbdadm/"
description: "drbdadm – Administration tool for DRBD"
---

<p>drbdadm – Administration tool for DRBD</p> <h2>SYNOPSIS</h2>
<pre><code>drbdadm [-d] [-c {file}] [-t {file}] [-s {cmd}] [-m {cmd}] [-S] [-h {host}] [-- {backend-options}] {command} [{all} | {resource[/volume&gt;]...}]</code></pre><h2>DESCRIPTION</h2>
<p><b>Drbdadm</b> is the high level tool of the DRBD program suite. <b>Drbdadm</b> is to <b>drbdsetup</b> and <b>drbdmeta</b> what <b>ifup</b>/<b>ifdown</b> is to <b>ifconfig</b>. <b>Drbdadm</b> reads its configuration file and performs the specified commands by calling the <b>drbdsetup</b> and/or the <b>drbdmeta</b> program.</p>
<p><b>Drbdadm</b> can operate on whole resources or on individual volumes in a resource. The sub commands: <b>attach</b>, <b>detach</b>, <b>primary</b>, <b>secondary</b>, <b>invalidate</b>, <b>invalidate-remote</b>, <b>outdate</b>, <b>resize</b>, <b>verify</b>, <b>pause-sync</b>, <b>resume-sync</b>, <b>role</b>, <b>csytate</b>, <b>dstate</b>, <b>create-md</b>, <b>show-gi</b>, <b>get-gi</b>, <b>dump-md</b>, <b>wipe-md</b> work on whole resources and on individual volumes.</p>
<p>Resource level only commands are: <b>connect</b>, <b>disconnect</b>, <b>up</b>, <b>down</b>, <b>wait-connect</b> and <b>dump</b>.</p> <h2>OPTIONS</h2>
<p><b>-d</b>, <b>--dry-run</b></p>
<p>Just prints the calls of <b>drbdsetup</b> to stdout, but does not run the commands.</p>
<p><b>-c</b>, <b>--config-file</b> <i>file</i></p>
<p>Specifies the configuration file drbdadm will use. If this parameter is not specified, drbdadm will look for <b>/etc/drbd-84.conf</b>, <b>/etc/drbd-83.conf</b>, <b>/etc/drbd-08.conf</b> and <b>/etc/drbd.conf</b>.</p>
<p><b>-t</b>, <b>--config-to-test</b> <i>file</i></p>
<p>Specifies an additional configuration file drbdadm to check. This option is only allowed with the dump and the sh-nop commands.</p>
<p><b>-s</b>, <b>--drbdsetup</b> <i>file</i></p>
<p>Specifies the full path to the <b>drbdsetup</b> program. If this option is omitted, drbdadm will look for it beneath itself first, and then in the PATH.</p>
<p><b>-m</b>, <b>--drbdmeta</b> <i>file</i></p>
<p>Specifies the full path to the <b>drbdmeta</b> program. If this option is omitted, drbdadm will look for it beneath itself first, and then in the PATH.</p>
<p><b>-S</b>, <b>--stacked</b></p>
<p>Specifies that this command should be performed on a stacked resource.</p>
<p><b>-P</b>, <b>--peer</b></p>
<p>Specifies to which peer node to connect. Only necessary if there are more than two host sections in the resource you are working on.</p>
<p><b>--</b> <i>backend-options</i></p>
<p>All options following the doubly hyphen are considered <i>backend-options</i>. These are passed through to the backend command. I.e. to <b>drbdsetup</b>, <b>drbdmeta</b> or <b>drbd-proxy-ctl</b>.</p> <h2>COMMANDS</h2>
<p>attach</p>
<p>Attaches a local backing block device to the DRBD resource's device.</p>
<p>detach</p> <p>Removes the backing storage device from a DRBD resource's device.</p> <p>connect</p> <p>Sets up the network configuration of the resource's device. If the peer device is already configured, the two DRBD devices will connect. If there are more than two host sections in the resource you need to use the <b>--peer</b> option to select the peer you want to connect to.</p> <p>disconnect</p> <p>Removes the network configuration from the resource. The device will then go into StandAlone state.</p> <p>syncer</p> <p>Loads the resynchronization parameters into the device.</p> <p>up</p> <p>Is a shortcut for attach and connect.</p> <p>down</p> <p>Is a shortcut for disconnect and detach.</p> <p>primary</p> <p>Promote the resource's device into primary role. You need to do this before any access to the device, such as creating or mounting a file system.</p> <p>secondary</p> <p>Brings the device back into secondary role. This is needed since in a connected DRBD device pair, only one of the two peers may have primary role (except if <b>allow-two-primaries</b> is explicitly set in the configuration file).</p> <p>invalidate</p> <p>Forces DRBD to consider the data on the <i>local</i> backing storage device as out-of-sync. Therefore DRBD will copy each and every block from its peer, to bring the local storage device back in sync. To avoid races, you need an established replication link, or be disconnected Secondary.</p> <p>invalidate-remote</p> <p>This command is similar to the invalidate command, however, the <i>peer's</i> backing storage is invalidated and hence rewritten with the data of the local node. To avoid races, you need an established replication link, or be disconnected Primary.</p> <p>resize</p> <p>Causes DRBD to re-examine all sizing constraints, and resize the resource's device accordingly. For example, if you increased the size of your backing storage devices (on both nodes, of course), then DRBD will adopt the new size after you called this command on one of your nodes. Since new storage space must be synchronised this command only works if there is at least one primary node present.</p>
<p>Note that all of the following options are <b>backend-options</b> (i.e., separated via &quot;--&quot;).</p>
<p>The <b>--size</b> option can be used to online shrink the usable size of a drbd device. It's the users responsibility to make sure that a file system on the device is not truncated by that operation. Example:</p>
 <pre># drbdadm -- --size=10G resize r0</pre> <p>The <b>--assume-peer-has-space</b> allows you to resize a device which is currently not connected to the peer. Use with care, since if you do not resize the peer's disk as well, further connect attempts of the two will fail.</p>
<p>The <b>--assume-clean</b> allows you to resize an existing device and avoid syncing the new space. This is useful when adding addtional blank storage to your device. Example:</p>
 <pre># drbdadm -- --assume-clean resize r0</pre> <p>The options <b>--al-stripes</b> and <b>--al-stripe-size-kB</b> may be used to change the layout of the activity log online. In case of internal meta data this may invovle shrinking the user visible size at the same time (unsing the <b>--size</b>) or increasing the avalable space on the backing devices.</p> <p>check-resize</p> <p>Calls drbdmeta to eventually move internal meta data. If the backing device was resized, while DRBD was not running, meta data has to be moved to the end of the device, so that the next <b>attach</b> command can succeed.</p> <p>create-md</p> <p>Initializes the meta data storage. This needs to be done before a DRBD resource can be taken online for the first time. In case of issues with that command have a look at <b>drbdmeta</b>(8)</p> <p>get-gi</p> <p>Shows a short textual representation of the data generation identifiers.</p> <p>show-gi</p> <p>Prints a textual representation of the data generation identifiers including explanatory information.</p> <p>dump-md</p> <p>Dumps the whole contents of the meta data storage, including the stored bit-map and activity-log, in a textual representation.</p> <p>outdate</p> <p>Sets the outdated flag in the meta data.</p> <p>adjust</p> <p>Synchronizes the configuration of the device with your configuration file. You should always examine the output of the dry-run mode before actually executing this command.</p> <p>wait-connect</p> <p>Waits until the device is connected to its peer device.</p> <p>role</p> <p>Shows the current roles of the devices (local/peer). E.g. Primary/Secondary</p> <p>state</p> <p>Deprecated alias for &quot;role&quot;, see above.</p> <p>cstate</p> <p>Shows the current connection state of the devices.</p> <p>dump</p> <p>Just parse the configuration file and dump it to stdout. May be used to check the configuration file for syntactic correctness.</p> <p>outdate</p> <p>Used to mark the node's data as outdated. Usually used by the peer's fence-peer handler.</p> <p>verify</p> <p>Starts online verify. During online verify, data on both nodes is compared for equality. See /proc/drbd for online verify progress. If out-of-sync blocks are found, they are <i>not</i> resynchronized automatically. To do that, <b>disconnect</b> and <b>connect</b> the resource when verification has completed.</p>
<p>See also the notes on data integrity on the drbd.conf manpage.</p> <p>pause-sync</p> <p>Temporarily suspend an ongoing resynchronization by setting the local pause flag. Resync only progresses if neither the local nor the remote pause flag is set. It might be desirable to postpone DRBD's resynchronization until after any resynchronization of the backing storage's RAID setup.</p> <p>resume-sync</p> <p>Unset the local sync pause flag.</p> <p>new-current-uuid</p> <p>Generates a new currend UUID and rotates all other UUID values.</p>
<p>This can be used to shorten the initial resync of a cluster. See the <b>drbdsetup</b> manpage for a more details.</p> <p>dstate</p> <p>Show the current state of the backing storage devices. (local/peer)</p> <p>hidden-commands</p>
<p>Shows all commands undocumented on purpose.</p> <h2>VERSION</h2>
<p>This document was revised for version 8.4.0 of the DRBD distribution.</p> <h2>AUTHOR</h2>
<p>Written by Philipp Reisner &lt;philipp.reisner@linbit.com&gt; and Lars Ellenberg &lt;lars.ellenberg@linbit.com&gt;</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;drbd-user@lists.linbit.com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001-2011 LINBIT Information Technologies, Philipp Reisner, Lars Ellenberg. This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b>drbd.conf</b>(5), <b>drbd</b>(8), <b>drbddisk</b>(8), <b>drbdsetup</b>(8), <b>drbdmeta</b>(8) and the <b>DRBD project web site</b>[1]</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>DRBD project web site</dd>
</dl>
<p>http://www.drbd.org/</p>
