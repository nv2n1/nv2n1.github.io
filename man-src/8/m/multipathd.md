---
title: "multipathd(8)"
name: "multipathd"
section: "8"
letter: "m"
url: "/docs/linux/man/8-multipathd/"
description: "multipathd – Multipath daemon."
---

<p>multipathd – Multipath daemon.</p> <h2>SYNOPSIS</h2>
<p>multipathd [-d] [-s] [-v verbosity] [-B] [-w]</p><p>multipathd [-v verbosity] -kcommand</p><p>multipathd [-v verbosity] -k</p><h2>DESCRIPTION</h2>
<p>The <b>multipathd</b> daemon is in charge of checking for failed paths. When this happens, it will reconfigure the multipath map the path belongs to, so that this map regains its maximum performance and redundancy.</p>
<p>With the <b>-k</b> option, <b>multipathd</b> acts as a client utility that sends commands to a running instance of the multipathd daemon (see <b>COMMANDS</b> below).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b></dt> 
<dd>Foreground Mode. Don't daemonize, and print all messages to stdout and stderr.</dd> 
<dt><b>-s</b></dt> 
<dd>Suppress timestamps. Do not prefix logging messages with a timestamp.</dd> 
<dt><b>-v</b><i> level</i></dt> 
<dd>Verbosity level. Print additional information while running multipathd. A level of 0 means only print errors. A level of 3 or greater prints debugging information as well.</dd> 
<dt><b>-B</b></dt> 
<dd>Read-only bindings file. multipathd will not write to the <i>user_friendly_names</i> bindings file. If a <i>user_friendly_name</i> doesn't already exist for a device, it will use its WWID as its alias.</dd> 
<dt><b>-k<i>command</i><b></b></b></dt> 
<dd>multipathd executes the given command (see <b>COMMANDS</b> below). If the command contains whitespace or shell special characters, it needs to be quoted like in <i>multipathd -k'show topology'</i>. No whitespace is allowed between the <b>-k</b> and the command string. <p>Commands can also be issued without using <b>-k</b>. In this case, the command string should not be quoted. Command arguments that contain whitespace or special characters still need to be quoted, like in <i>multipathd show paths</i> <i>format &quot;%n %w&quot;</i></p> </dd> 
<dt><b>-k</b></dt> 
<dd>multipathd executes the <b>multipathc</b> interactive shell for entering commands (see <b>COMMANDS</b> below).</dd> 
<dt><b>-n</b></dt> 
<dd><b>IGNORED</b>. Use the option <i>find_multipaths</i> to control the treatment of newly detected devices by multipathd. See <b><a href="/docs/linux/man/5-multipath-conf/">multipath.conf</a>(5).</b></dd> 
<dt><b>-w</b></dt> 
<dd>Since kernel 4.14 a new device-mapper event polling interface is used for updating multipath devices on dmevents. Use this flag to force it to use the old event waiting method, based on creating a separate thread for each device.</dd>
</dl> <h2>COMMUNICATING WITH MULTIPATHD</h2>
<p>In addition to the multipathd CLI, the <b>libmpathcmd</b> library can be used to send commands (see <b>COMMANDS</b> below) to the multipathd daemon from other programs. By default, multipathd listens on both the <i>@/org/kernel/linux/storage/multipathd</i> abstract namespace socket and the <i>/run/multipathd.socket</i> socket file. libmpathcmd will use either of these sockets to connect to multipathd. The socket file can be useful to communicate with multipathd from different namespaces since it can be bind mounted in them, unlike the abstract namespace socket. Multipathd will accept <b>list|show</b> commands from any user. All other commands must be issued by root.</p>
<p>It is possible to change the sockets that multipathd listens on. If <i>multipathd.socket</i> is running, multipathd will use the sockets it listens on. A maximum of two sockets can be defined by <i>multipathd.socket</i>, and by default it listens on <i>@/org/kernel/linux/storage/multipathd</i> and <i>/run/multipathd.socket</i>. If <i>multipathd.socket</i> is not running, a single socket can be configured for listening on by setting the <i>MULTIPATH_SOCKET_NAME</i> environment variable when starting multipathd. This environment variable must also be set to make multipathd CLI commands (or any other program using libmpathcmd) connect to the multipathd daemon using a non-default socket, regardless of whether that socket was set for the daemon using <i>multipathd.socket</i> or the <i>MULTIPATH_SOCKET_NAME</i> environment variable.</p> <h2>COMMANDS</h2>
<dl> 
<dt>The following commands can be used in interactive mode:</dt> 
 
<dt><b>list|show paths</b></dt> 
<dd>Show the paths that multipathd is monitoring, and their state.</dd> 
<dt><b>list|show paths [raw] format $format</b></dt> 
<dd>Show the paths that multipathd is monitoring, using a format string with path format wildcards. Adding <i>raw</i> will remove the headers and alignment padding from the output. See &quot;Path format wildcards&quot; below.</dd> 
<dt><b>list|show path $path</b></dt> 
<dd>Show whether path $path is offline or running.</dd> 
<dt><b>list|show maps|multipaths</b></dt> 
<dd>Show the multipath devices that the multipathd is monitoring.</dd> 
<dt><b>list|show maps|multipaths [raw] format $format</b></dt> 
<dd>Show the status of all multipath devices that the multipathd is monitoring, using a format string with multipath format wildcards. Adding <i>raw</i> will remove the headers and alignment padding from the output. See &quot;Multipath format wildcards&quot; below.</dd> 
<dt><b>list|show maps|multipaths status</b></dt> 
<dd>Show the status of all multipath devices that the multipathd is monitoring.</dd> 
<dt><b>list|show maps|multipaths stats</b></dt> 
<dd>Show some statistics of all multipath devices that the multipathd is monitoring.</dd> 
<dt><b>list|show maps|multipaths topology</b></dt> 
<dd>Show the current multipath topology. Same as '<i>multipath -ll</i>'.</dd> 
<dt><b>list|show maps|multipaths json</b></dt> 
<dd>Show information about all multipath devices in JSON format.</dd> 
<dt><b>list|show topology</b></dt> 
<dd>Show the current multipath topology. Same as '<i>multipath -ll</i>'.</dd> 
<dt><b>list|show map|multipath $map topology</b></dt> 
<dd>Show topology of a single multipath device specified by $map, for example 36005076303ffc56200000000000010aa. This map could be obtained from '<i>list maps</i>'.</dd> 
<dt><b>list|show map|multipath $map [raw] format $format.</b></dt> 
<dd>Show the status of multipath device $map, using a format string with multipath format wildcards. Adding <i>raw</i> will remove the headers and alignment padding from the output. See &quot;Multipath format wildcards&quot; below.</dd> 
<dt><b>list|show map|multipath $map json</b></dt> 
<dd>Show information about multipath device $map in JSON format.</dd> 
<dt><b>list|show wildcards</b></dt> 
<dd>Show the format wildcards used in interactive commands taking $format. See &quot;Format Wildcards&quot; below.</dd> 
<dt><b>list|show config</b></dt> 
<dd>Show the currently used configuration, derived from default values and values specified within the configuration file <i>/etc/multipath.conf</i>.</dd> 
<dt><b>list|show config local</b></dt> 
<dd>Show the currently used configuration like <i>show config</i>, but limiting the devices section to those devices that are actually present in the system.</dd> 
<dt><b>list|show blacklist</b></dt> 
<dd>Show the currently used blacklist rules, derived from default values and values specified within the configuration file <i>/etc/multipath.conf</i>.</dd> 
<dt><b>list|show devices</b></dt> 
<dd>Show all available block devices by name including the information if they are blacklisted or not.</dd> 
<dt><b>list|show status</b></dt> 
<dd>Show the number of path checkers in each possible state, the number of monitored paths, and whether multipathd is currently handling a uevent.</dd> 
<dt><b>list|show daemon</b></dt> 
<dd>Show the current state of the multipathd daemon.</dd> 
<dt><b>reset maps|multipaths stats</b></dt> 
<dd>Reset the statistics of all multipath devices.</dd> 
<dt><b>reset map|multipath $map stats</b></dt> 
<dd>Reset the statistics of multipath device $map.</dd> 
<dt><b>add path $path</b></dt> 
<dd>Add a path to the list of monitored paths. $path is as listed in /sys/block (e.g. sda).</dd> 
<dt><b>remove|del path $path</b></dt> 
<dd>Stop monitoring a path. $path is as listed in /sys/block (e.g. sda).</dd> 
<dt><b>add map|multipath $map</b></dt> 
<dd>Add a multipath device to the list of monitored devices. $map can either be a device-mapper device as listed in /sys/block (e.g. dm-0) or it can be the alias for the multipath device (e.g. mpath1) or the uid of the multipath device (e.g. 36005076303ffc56200000000000010aa).</dd> 
<dt><b>remove|del maps|multipaths</b></dt> 
<dd>Remove all multipath devices.</dd> 
<dt><b>remove|del map|multipath $map</b></dt> 
<dd>Remove the multipath device $map.</dd> 
<dt><b>resize map|multipath $map</b></dt> 
<dd>Resizes map $map to the given size.</dd> 
<dt><b>switch|switchgroup map|multipath $map group $group</b></dt> 
<dd>Force a multipath device to switch to a specific path group. $group is the path group index, starting with 1.</dd> 
<dt><b>reconfigure</b></dt> 
<dd>Rereads the configuration, and reloads all changed multipath devices. This also happens at startup, when the service is reload, or when a SIGHUP is received.</dd> 
<dt><b>reconfigure all</b></dt> 
<dd>Rereads the configuration, and reloads all multipath devices regardless of whether or not they have changed. This also happens when <i>multipath -r</i> is run.</dd> 
<dt><b>suspend map|multipath $map</b></dt> 
<dd>Sets map $map into suspend state.</dd> 
<dt><b>resume map|multipath $map</b></dt> 
<dd>Resumes map $map from suspend state.</dd> 
<dt><b>reset map|multipath $map</b></dt> 
<dd>Reassign existing device-mapper table(s) use the multipath device, instead of its path devices.</dd> 
<dt><b>reload map|multipath $map</b></dt> 
<dd>Reload a multipath device.</dd> 
<dt><b>fail path $path</b></dt> 
<dd>Sets path $path into failed state.</dd> 
<dt><b>reinstate path $path</b></dt> 
<dd>Resumes path $path from failed state.</dd> 
<dt><b>disablequeueing maps|multipaths</b></dt> 
<dd>Disable queueing on all multipath devices.</dd> 
<dt><b>restorequeueing maps|multipaths</b></dt> 
<dd>Restore queueing to the configured <i>no_path_retry</i> setting on all multipath devices whose queueing has been previously disabled by the <i>disablequeueing</i> command. <b>Note:</b> If <i>no_path_path_retry</i> is set to queue for a limited number of retries after all paths have failed, this will not enable queueing if there are no active paths.</dd> 
<dt><b>disablequeueing map|multipath $map</b></dt> 
<dd>Disable queuing on multipathed map $map.</dd> 
<dt><b>restorequeueing map|multipath $map</b></dt> 
<dd>restore queueing to the configured <i>no_path_retry</i> setting on multipathed map $map whose queueing has been previously disabled by the <i>disablequeueing</i> command. <b>Note:</b> If <i>no_path_path_retry</i> is set to queue for a limited number of retries after all paths have failed, this will not enable queueing if there are no active paths.</dd> 
<dt><b>forcequeueing daemon</b></dt> 
<dd>Forces multipathd into queue_without_daemon mode, so that no_path_retry queueing will not be disabled when the daemon stops.</dd> 
<dt><b>restorequeueing daemon</b></dt> 
<dd>Restores configured queue_without_daemon mode.</dd> 
<dt><b>setprstatus map|multipath $map</b></dt> 
<dd>Enable persistent reservation management on $map.</dd> 
<dt><b>setprstatus map|multipath $map pathlist $pathlist</b></dt> 
<dd>Enable persistent reservation management on $map, and notify multipathd of the paths that have been registered, so it doesn't attempt to re-register them.</dd> 
<dt><b>unsetprstatus map|multipath $map</b></dt> 
<dd>Disable persistent reservation management on $map.</dd> 
<dt><b>getprstatus map|multipath $map</b></dt> 
<dd>Get the current persistent reservation management status of $map.</dd> 
<dt><b>getprkey map|multipath $map</b></dt> 
<dd>Get the current persistent reservation key associated with $map.</dd> 
<dt><b>setprkey map|multipath $map key $key</b></dt> 
<dd>Set the persistent reservation key associated with $map to $key in the <i>prkeys_file</i>. This key will only be used by multipathd if <i>reservation_key</i> is set to <b>file</b> in <i>/etc/multipath.conf</i>.</dd> 
<dt><b>unsetprkey map|multipath $map</b></dt> 
<dd>Remove the persistent reservation key associated with $map from the <i>prkeys_file</i>. This will only unset the key used by multipathd if <i>reservation_key</i> is set to <b>file</b> in <i>/etc/multipath.conf</i>.</dd> 
<dt><b>setmarginal path $path</b></dt> 
<dd>move $path to a marginal pathgroup. The path will remain in the marginal path group until <i>unsetmarginal</i> is called. This command will only work if <i>marginal_pathgroups</i> is enabled and there is no Shaky paths detection method configured (see the multipath.conf man page for details).</dd> 
<dt><b>unsetmarginal path $path</b></dt> 
<dd>return marginal path $path to its normal pathgroup. This command will only work if <i>marginal_pathgroups</i> is enabled and there is no Shaky paths detection method configured (see the multipath.conf man page for details).</dd> 
<dt><b>unsetmarginal map $map</b></dt> 
<dd>return all marginal paths in $map to their normal pathgroups. This command will only work if <i>marginal_pathgroups</i> is enabled and there is no Shaky paths detection method configured (see the multipath.conf man page for details).</dd> 
<dt><b>quit|exit</b></dt> 
<dd>End interactive session.</dd> 
<dt><b>shutdown</b></dt> 
<dd>Stop multipathd.</dd>
</dl> <h2>Format Wildcards</h2>
<p>Multipathd commands that take a $format option require a format string. This string controls how a device is printed and should include format wildcards. When the devices are printed, these wildcards will be replaced by the appropriate device information. The following wildcards are supported.</p>
<dl> 
<dt><b>Multipath format wildcards</b></dt> 

</dl> <dl> 
<dt><b>%n</b></dt> 
<dd>The device name.</dd> 
<dt><b>%w</b></dt> 
<dd>The device WWID (uuid).</dd> 
<dt><b>%d</b></dt> 
<dd>The device sysfs name (dm-&lt;minor_nr&gt;).</dd> 
<dt><b>%F</b></dt> 
<dd>The device <b>failback</b> setting. For deferred failbacks, it will either include the configured time if a deferred failback is not in progress, or it will show the current progress of a deferred failback in seconds.</dd> 
<dt><b>%Q</b></dt> 
<dd>The device <b>no_path_retry</b> setting. If no_path_retry is set to a number of retries, it will either print the configured number of checker retries if the device is not in recovery mode, the number of seconds until queueing is disabled if the device is queueing in recovery mode, or <i>off</i> if the device has disabled queueing.</dd> 
<dt><b>%N</b></dt> 
<dd>The number of active paths for the device.</dd> 
<dt><b>%r</b></dt> 
<dd>The device write-protect setting, either <i>ro</i> or <i>rw</i>.</dd> 
<dt><b>%t</b></dt> 
<dd>The state of the device in device-mapper. <i>suspend</i> if the devices is suspended, and <i>active</i> otherwise.</dd> 
<dt><b>%S</b></dt> 
<dd>The device size, using the suffixes <b>K</b>, <b>M</b>, <b>G</b>, <b>T</b>, and <b>P</b>, to stand for kilobytes, megabytes, gigabytes, terabytes, and petabytes, respectively.</dd> 
<dt><b>%f</b></dt> 
<dd>The &quot;features&quot; string of the device-mapper table in the kernel.</dd> 
<dt><b>%x</b></dt> 
<dd>The number of times the device has entered a state where it will fail IO. This is an alias for the <b>%4</b> wildcard. This value can be reset with the '<i>reset map $map stats</i>' command.</dd> 
<dt><b>%h</b></dt> 
<dd>The device table hardware handler string.</dd> 
<dt><b>%A</b></dt> 
<dd>The last action multipathd took on the device. This wildcard is for debugging use, as understanding its meaning requires looking at the code.</dd> 
<dt><b>%0</b></dt> 
<dd>The number of times a path in the device has failed. This value can be reset with the '<i>reset map $map stats</i>' command.</dd> 
<dt><b>%1</b></dt> 
<dd>The number of times multipathd has initiated a pathgroup switch for the device. This value can be reset with the '<i>reset map $map stats</i>' command.</dd> 
<dt><b>%2</b></dt> 
<dd>The number of times multipathd has loaded a new table for the device. This value can be reset with the '<i>reset map $map stats</i>' command.</dd> 
<dt><b>%3</b></dt> 
<dd>The approximate number of seconds that multipathd has spent queueing with no usable paths. This value can be reset with the '<i>reset map $map stats</i>' command.</dd> 
<dt><b>%4</b></dt> 
<dd>The number of times the device has entered a state where it will fail IO. This is an alias for the <b>%x</b> wildcard. This value can be reset with the '<i>reset map $map stats</i>' command.</dd> 
<dt><b>%s</b></dt> 
<dd>The vendor/product string for the device.</dd> 
<dt><b>%v</b></dt> 
<dd>The array vendor string for the device.</dd> 
<dt><b>%p</b></dt> 
<dd>The array product string for the device.</dd> 
<dt><b>%e</b></dt> 
<dd>The array firmware revision string for the device.</dd> 
<dt><b>%G</b></dt> 
<dd>The foreign library used for the device, or <b>--</b> for native device-mapper multipath devices. See &quot;FOREIGN MULTIPATH SUPPORT&quot; in <b>/etc/multipath.conf</b>(5).</dd> 
<dt><b>%g</b></dt> 
<dd>Data from vendor specific vpd pages for the device, if any. Currently multipathd supports VPD page 0xc0 for HPE 3PAR / Primera / Alletra storage arrays.</dd> 
<dt><b>%k</b></dt> 
<dd>The actual max_sectors_kb setting for the device (which may be different from the configured one).</dd>
</dl> <dl> 
<dt><b>Path format wildcards</b></dt> 

</dl> <dl> 
<dt><b>%w</b></dt> 
<dd>The device WWID (uuid).</dd> 
<dt><b>%i</b></dt> 
<dd>The device Host:Channel:Id:Lun for SCSI devices. The device &quot;Controller Instance Number&quot;:&quot;Controller ID&quot;:&quot;Namespace Instance Number&quot;:&quot;Namespace ID&quot; for NVMe devices. The Controller and Namespace Instance Numbers match the NVMe device name: &quot;nvme&lt;Controller_Instance_Number&gt;n&lt;Namespace_Instance_Number&gt;&quot;</dd> 
<dt><b>%d</b></dt> 
<dd>The device sysfs name.</dd> 
<dt><b>%D</b></dt> 
<dd>The device major:minor</dd> 
<dt><b>%t</b></dt> 
<dd>The device-mapper state of the device, either <i>active</i> or <i>failed</i>.</dd> 
<dt><b>%o</b></dt> 
<dd>The offline state of the device. This shows &quot;offline&quot; if the device's &quot;state&quot; attribute in sysfs is &quot;offline&quot; (for SCSI) or &quot;dead&quot; (for NVMe). For all other sysfs states, it shows &quot;running&quot;.</dd> 
<dt><b>%T</b></dt> 
<dd>The multipathd path checker state of the device. The possible states are:</dd>
</dl> <dl> 
<dt><i>ready</i></dt> 
<dd>The device is ready to handle IO.</dd> 
<dt><i>faulty</i></dt> 
<dd>The device is unusable.</dd> 
<dt><i>shaky</i></dt> 
<dd>The device is not able to handle IO but can still be accessed to check the priority.</dd> 
<dt><i>ghost</i></dt> 
<dd>The device is in stand-by state.</dd> 
<dt><i>i/o pending</i></dt> 
<dd>The checker is in the process of determining the device state.</dd> 
<dt><i>i/o timeout</i></dt> 
<dd>The path checker has timed out, failing the device.</dd> 
<dt><i>delayed</i></dt> 
<dd>The device appears usable, but it being delayed for marginal path checking.</dd> 
<dt><i>undef</i></dt> 
<dd>The device either is not part of a multipath device, or its path checker has not yet run.</dd>
</dl> <dl> 
<dt><b>%s</b></dt> 
<dd>The vendor/product/revision string for the device.</dd> 
<dt><b>%c</b></dt> 
<dd>The name of the device's path checking algorithm</dd> 
<dt><b>%C</b></dt> 
<dd>The progress towards the next path checker run on the device in seconds.</dd> 
<dt><b>%p</b></dt> 
<dd>The device priority.</dd> 
<dt><b>%S</b></dt> 
<dd>The device size, using the suffixes <b>K</b>, <b>M</b>, <b>G</b>, <b>T</b>, and <b>P</b>, to stand for kilobytes, megabytes, gigabytes, terabytes, and petabytes, respectively.</dd> 
<dt><b>%z</b></dt> 
<dd>The device serial number.</dd> 
<dt><b>%M</b></dt> 
<dd>The device marginal state, either <i>marginal</i> or <i>normal</i>.</dd> 
<dt><b>%m</b></dt> 
<dd>The multipath device that this device is a path of, or <i>[offline]</i> if this device could not be added to a device because it is offline or <i>[orphan]</i> if it is not part of any multipath device.</dd> 
<dt><b>%N</b></dt> 
<dd>The host World Wide Node Name (WWNN) of the device, if any.</dd> 
<dt><b>%n</b></dt> 
<dd>The target World Wide Node Name (WWNN) of the device, if any.</dd> 
<dt><b>%R</b></dt> 
<dd>The host World Wide Port Name (WWPN) of the device, if any.</dd> 
<dt><b>%r</b></dt> 
<dd>The target World Wide Port Name (WWPN) of the device, if any.</dd> 
<dt><b>%a</b></dt> 
<dd>The host adapter name for the device (only SCSI devices).</dd> 
<dt><b>%G</b></dt> 
<dd>The foreign library used for the device, or <b>--</b> for native device-mapper multipath devices. See &quot;FOREIGN MULTIPATH SUPPORT&quot; in <b>/etc/multipath.conf</b>(5).</dd> 
<dt><b>%g</b></dt> 
<dd>Data from vendor specific vpd pages for the device, if any. Currently multipathd supports VPD page 0xc0 for HPE 3PAR / Primera / Alletra storage arrays.</dd> 
<dt><b>%0</b></dt> 
<dd>The number of times this device has failed.</dd> 
<dt><b>%P</b></dt> 
<dd>The device protocol. See <b>/etc/multipath.conf</b>(5).</dd> 
<dt><b>%I</b></dt> 
<dd>The device initialization state. Devices that have been fully initialized are shown as <i>ok</i>.</dd> 
<dt><b>%L</b></dt> 
<dd>The device SCSI LUN ID in hexadecimal format. This is only meaningful for SCSI devices.</dd> 
<dt><b>%A</b></dt> 
<dd>The ALUA Target Port Group ID for the device, if applicable.</dd> 
<dt><b>%k</b></dt> 
<dd>The actual max_sectors_kb setting for the device (which may be different than the configured one).</dd>
</dl> <h2>SYSTEMD INTEGRATION</h2>
<p>When compiled with systemd support two systemd service files are installed, <i>multipathd.service</i> and <i>multipathd.socket</i>. If enabled, the <i>multipathd.socket</i> service instructs systemd to intercept the CLI command socket, so that any call to the CLI interface will start-up the daemon if required. The <i>multipathd.service</i> file carries the definitions for controlling the multipath daemon. The daemon itself uses the <b><a href="/docs/linux/man/3-sd_notify/">sd_notify</a></b>(3) interface to communicate with systemd. The following unit keywords are recognized:</p>
<dl> 
<dt><b>WatchdogSec=</b></dt> 
<dd>Enables the internal watchdog from systemd. multipath will send a notification via <b><a href="/docs/linux/man/3-sd_notify/">sd_notify</a></b>(3) to systemd to reset the watchdog. If specified the <i>polling_interval</i> and <i>max_polling_interval</i> settings will be overridden by the watchdog settings. Please note that systemd prior to version 207 has issues which prevent the systemd-provided watchdog from working correctly. So the watchdog is not enabled per default, but has to be enabled manually by updating the <i>multipathd.service</i> file.</dd> 
<dt><b>OOMScoreAdjust=</b></dt> 
<dd>Overrides the internal OOM adjust mechanism.</dd> 
<dt><b>LimitNOFILE=</b></dt> 
<dd>Overrides the <i>max_fds</i> configuration setting.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>multipathc</b>(8), <b><a href="/docs/linux/man/8-multipath/">multipath</a></b>(8), <b><a href="/docs/linux/man/8-kpartx/">kpartx</a></b>(8) <br/> <b><a href="/docs/linux/man/3-sd_notify/">sd_notify</a></b>(3), <b><a href="/docs/linux/man/5-systemd-service/">systemd.service</a></b>(5).</p> <h2>AUTHORS</h2>
<p><i>multipath-tools</i> was developed by Christophe Varoqui &lt;christophe.varoqui@opensvc.com&gt; and others.</p>
