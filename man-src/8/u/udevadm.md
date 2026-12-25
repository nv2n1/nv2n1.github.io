---
title: "udevadm(8)"
name: "udevadm"
section: "8"
letter: "u"
url: "/docs/linux/man/8-udevadm/"
description: "udevadm – udev management tool"
---

<p>udevadm – udev management tool</p> <h2>SYNOPSIS</h2>
<p>udevadm [--debug] [--version] [--help]</p><p>udevadm info [options...] [devpath|syspath|id|unit...]</p><p>udevadm trigger [options...] [devpath|syspath|id|unit...]</p><p>udevadm settle [options...]</p><p>udevadm control options...</p><p>udevadm monitor [options...]</p><p>udevadm test [options...] devpath|syspath|id|unit</p><p>udevadm test-builtin [options...] command devpath|syspath|id|unit</p><p>udevadm verify [options...] [files...]</p><p>udevadm cat [options...] [files...]</p><p>udevadm wait [options...] devpath|syspath...</p><p>udevadm lock [options...] command...</p><h2>DESCRIPTION</h2>
<p><b>udevadm</b> expects a command and command specific options. It controls the runtime behavior of <b>systemd-udevd</b>, requests kernel events, manages the event queue, and provides simple debugging mechanisms.</p> <h2>OPTIONS</h2>
<p><b>-d</b>, <b>--debug</b></p>
<p>Print debug messages to standard error. This option is implied in <b>udevadm test</b> and <b>udevadm test-builtin</b> commands.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Print a short version string and exit.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Print a short help text and exit.</p> <h3>udevadm info [<i>options</i>...] [<i>devpath</i>|<i>syspath</i>|<i>id</i>|<i>unit</i>...]</h3>
<p>Query the udev database for device information.</p>
<p>Positional arguments should be used to specify one or more devices. Each one may be a device name (in which case it must start with /dev/), a sys path (in which case it must start with /sys/), a device ID (such as &quot;n1&quot;, &quot;c5:1&quot;, or &quot;b259:1&quot;, see <b>sd_device_get_device_id</b>(3)). or a systemd device unit name (in which case it must end with &quot;.device&quot;, see <b>systemd.device</b>(5)).</p>
<p><b>-q</b>, <b>--query=</b><b></b><i>TYPE</i></p>
<p>Query the database for the specified type of device data. Valid <i>TYPE</i>s are: <b>name</b>, <b>symlink</b>, <b>path</b>, <b>property</b>, <b>all</b>.</p>
<p><b>--property=</b><b></b><i>NAME</i></p>
<p>When showing device properties using the <b>--query=property</b> option, limit display to properties specified in the argument. The argument should be a comma-separated list of property names. If not specified, all known properties are shown.</p><p>Added in version 250.</p> <p><b>--value</b></p>
<p>When showing device properties using the <b>--query=property</b> option, print only their values, and skip the property name and &quot;=&quot;.</p><p>Cannot be used together with <b>-x/--export</b> or <b>-P/--export-prefix</b>.</p>
<p>Added in version 250.</p> <p><b>-p</b>, <b>--path=</b><b></b><i>DEVPATH</i></p>
<p>The /sys/ path of the device to query, e.g. [/sys/]/class/block/sda. This option is an alternative to the positional argument with a /sys/ prefix. <b>udevadm info --path=/class/block/sda</b> is equivalent to <b>udevadm info /sys/class/block/sda</b>.</p>
<p><b>-n</b>, <b>--name=</b><b></b><i>FILE</i></p>
<p>The name of the device node or a symlink to query, e.g. [/dev/]/sda. This option is an alternative to the positional argument with a /dev/ prefix. <b>udevadm info --name=sda</b> is equivalent to <b>udevadm info /dev/sda</b>.</p>
<p><b>-r</b>, <b>--root</b></p>
<p>Print absolute paths in <b>name</b> or <b>symlink</b> query.</p>
<p><b>-a</b>, <b>--attribute-walk</b></p>
<p>Print all sysfs properties of the specified device that can be used in udev rules to match the specified device. It prints all devices along the chain, up to the root of sysfs that can be used in udev rules.</p><p>This switch supports JSON output mode (see <b>--json=</b> below). Note that because this switch generates multiple JSON objects, JSON-SEQ mode is automatically enabled (RFC7464). (Note: tools such as <b>jq</b>[1] natively support JSON-SEQ via the <b>--seq</b> switch.)</p> <p><b>-t</b>, <b>--tree</b></p>
<p>Display a sysfs tree. This recursively iterates through the sysfs hierarchy and displays it in a tree structure. If a path is specified only the subtree below and its parent directories are shown. This will show both device and subsystem items.</p><p>Added in version 251.</p> <p><b>-x</b>, <b>--export</b></p>
<p>Print output as key/value pairs. Values are enclosed in single quotes. This takes effects only when <b>--query=property</b> or <b>--device-id-of-file=</b><b></b><i>FILE</i> is specified.</p>
<p><b>-P</b>, <b>--export-prefix=</b><b></b><i>NAME</i></p>
<p>Add a prefix to the key name of exported values. This implies <b>--export</b>.</p>
<p><b>-d</b>, <b>--device-id-of-file=</b><b></b><i>FILE</i></p>
<p>Print major/minor numbers of the underlying device, where the file lives on. If this is specified, no positional arguments are accepted.</p>
<p><b>-e</b>, <b>--export-db</b></p>
<p>Export the content of the udev database.</p>
<p><b>-c</b>, <b>--cleanup-db</b></p>
<p>Cleanup the udev database.</p>
<p><b>-w</b><b>[SECONDS]</b>, <b>--wait-for-initialization</b><b>[=SECONDS]</b></p>
<p>Wait for device to be initialized. If argument <i>SECONDS</i> is not specified, the default is to wait forever.</p><p>Added in version 243.</p> <p><b>--subsystem-match</b><b>[=SUBSYSTEM]</b>, <b>--subsystem-nomatch</b><b>[=SUBSYSTEM]</b></p>
<p>When used with <b>--export-db</b>, only show devices of or not of the given subsystem respectively.</p><p>Added in version 255.</p> <p><b>--attr-match</b><b>[=FILE[=VALUE]]</b>, <b>--attr-nomatch</b><b>[=FILE[=VALUE]]</b></p>
<p>When used with <b>--export-db</b>, only show devices matching or not matching the given attribute respectively.</p><p>Added in version 255.</p> <p><b>--property-match</b><b>[=KEY=VALUE]</b></p>
<p>When used with <b>--export-db</b>, only show devices matching the given property and value.</p><p>Added in version 255.</p> <p><b>--tag-match</b><b>[=TAG]</b></p>
<p>When used with <b>--export-db</b>, only show devices with the given tag.</p><p>Added in version 255.</p> <p><b>--sysname-match</b><b>[=NAME]</b></p>
<p>When used with <b>--export-db</b>, only show devices with the given &quot;/sys&quot; path.</p><p>Added in version 255.</p> <p><b>--name-match</b><b>[=NAME]</b></p>
<p>When used with <b>--export-db</b>, only show devices with the given name in &quot;/dev&quot;.</p><p>Added in version 255.</p> <p><b>--parent-match</b><b>[=NAME]</b></p>
<p>When used with <b>--export-db</b>, only show devices with the given parent device.</p><p>Added in version 255.</p> <p><b>--initialized-match</b>, <b>--initialized-nomatch</b></p>
<p>When used with <b>--export-db</b>, only show devices that are initialized or not initialized respectively.</p><p>Added in version 255.</p> <p><b>--json=</b><b></b><i>MODE</i></p>
<p>Shows output formatted as JSON. Expects one of &quot;short&quot; (for the shortest possible output without any redundant whitespace or line breaks), &quot;pretty&quot; (for a pretty version of the same, with indentation and line breaks) or &quot;off&quot; (to turn off JSON output, the default).</p>
<p><b>--no-pager</b></p>
<p>Do not pipe output into a pager.</p>
<p>The generated output shows the current device database entry in a terse format. Each line shown is prefixed with one of the following characters:</p>
<p><b>Table 1. udevadm info output prefixes</b></p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Prefix</b></td> <td><b>Meaning</b></td> </tr> <tr> <td>&quot;P:&quot;</td> <td>Device path in /sys/</td> </tr> <tr> <td>&quot;M:&quot;</td> <td>Device name in /sys/ (i.e. the last component of &quot;P:&quot;)</td> </tr> <tr> <td>&quot;R:&quot;</td> <td>Device number in /sys/ (i.e. the numeric suffix of the last component of &quot;P:&quot;)</td> </tr> <tr> <td>&quot;J:&quot;</td> <td>Device ID</td> </tr> <tr> <td>&quot;U:&quot;</td> <td>Kernel subsystem</td> </tr> <tr> <td>&quot;B:&quot;</td> <td>Driver subsystem</td> </tr> <tr> <td>&quot;T:&quot;</td> <td>Kernel device type within subsystem</td> </tr> <tr> <td>&quot;D:&quot;</td> <td>Kernel device node major/minor</td> </tr> <tr> <td>&quot;I:&quot;</td> <td>Network interface index</td> </tr> <tr> <td>&quot;N:&quot;</td> <td>Kernel device node name</td> </tr> <tr> <td>&quot;L:&quot;</td> <td>Device node symlink priority</td> </tr> <tr> <td>&quot;S:&quot;</td> <td>Device node symlink</td> </tr> <tr> <td>&quot;Q:&quot;</td> <td>Block device sequence number (DISKSEQ)</td> </tr> <tr> <td>&quot;V:&quot;</td> <td>Attached driver</td> </tr> <tr> <td>&quot;E:&quot;</td> <td>Device property</td> </tr>
</table>
 <h3>udevadm trigger [<i>options</i>...] [<i>devpath</i>|<i>syspath</i>|<i>id</i>|<i>unit</i>...]</h3>
<p>Request device events from the kernel. Primarily used to replay events at system coldplug time. <br/>
</p>
<p>Takes device specifications as positional arguments. See the description of <b>udevadm info</b> above.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Print the list of devices which will be triggered.</p>
<p><b>-n</b>, <b>--dry-run</b></p>
<p>Do not actually trigger the event.</p>
<p><b>-q</b>, <b>--quiet</b></p>
<p>Suppress error logging in triggering events.</p><p>Added in version 248.</p> <p><b>-t</b>, <b>--type=</b><b></b><i>TYPE</i></p>
<p>Trigger a specific type of devices. Valid types are &quot;all&quot;, &quot;devices&quot;, and &quot;subsystems&quot;. The default value is &quot;devices&quot;.</p>
<p><b>-c</b>, <b>--action=</b><b></b><i>ACTION</i></p>
<p>Type of event to be triggered. Possible actions are &quot;add&quot;, &quot;remove&quot;, &quot;change&quot;, &quot;move&quot;, &quot;online&quot;, &quot;offline&quot;, &quot;bind&quot;, and &quot;unbind&quot;. Also, the special value &quot;help&quot; can be used to list the possible actions. The default value is &quot;change&quot;.</p>
<p><b>--prioritized-subsystem=</b><b></b><i>SUBSYSTEM</i><i>[,</i><i>SUBSYSTEM</i>...]</p>
<p>Takes a comma separated list of subsystems. When triggering events for devices, the devices from the specified subsystems and their parents are triggered first. For example, if <b>--prioritized-subsystem=block,net</b>, then firstly all block devices and their parents are triggered, in the next all network devices and their parents are triggered, and lastly the other devices are triggered. This option can be specified multiple times, and in that case the lists of the subsystems will be merged. That is, <b>--prioritized-subsystem=block --prioritized-subsystem=net</b> is equivalent to <b>--prioritized-subsystem=block,net</b>.</p><p>Added in version 251.</p> <p><b>-s</b>, <b>--subsystem-match=</b><b></b><i>SUBSYSTEM</i></p>
<p>Trigger events for devices which belong to a matching subsystem. This option supports shell style pattern matching. When this option is specified more than once, then each matching result is ORed, that is, all the devices in each subsystem are triggered.</p>
<p><b>-S</b>, <b>--subsystem-nomatch=</b><b></b><i>SUBSYSTEM</i></p>
<p>Do not trigger events for devices which belong to a matching subsystem. This option supports shell style pattern matching. When this option is specified more than once, then each matching result is ANDed, that is, devices which do not match all specified subsystems are triggered.</p>
<p><b>-a</b>, <b>--attr-match=</b><b></b><i>ATTRIBUTE</i><b>=</b><b></b><i>VALUE</i></p>
<p>Trigger events for devices with a matching sysfs attribute. If a value is specified along with the attribute name, the content of the attribute is matched against the given value using shell style pattern matching. If no value is specified, the existence of the sysfs attribute is checked. When this option is specified multiple times, then each matching result is ANDed, that is, only devices which have all specified attributes are triggered.</p>
<p><b>-A</b>, <b>--attr-nomatch=</b><b></b><i>ATTRIBUTE</i><b>=</b><b></b><i>VALUE</i></p>
<p>Do not trigger events for devices with a matching sysfs attribute. If a value is specified along with the attribute name, the content of the attribute is matched against the given value using shell style pattern matching. If no value is specified, the existence of the sysfs attribute is checked. When this option is specified multiple times, then each matching result is ANDed, that is, only devices which have none of the specified attributes are triggered.</p>
<p><b>-p</b>, <b>--property-match=</b><b></b><i>PROPERTY</i><b>=</b><b></b><i>VALUE</i></p>
<p>Trigger events for devices with a matching property value. This option supports shell style pattern matching. When this option is specified more than once, then each matching result is ORed, that is, devices which have one of the specified properties are triggered.</p>
<p><b>-g</b>, <b>--tag-match=</b><b></b><i>TAG</i></p>
<p>Trigger events for devices with a matching tag. When this option is specified multiple times, then each matching result is ANDed, that is, devices which have all specified tags are triggered.</p>
<p><b>-y</b>, <b>--sysname-match=</b><b></b><i>NAME</i></p>
<p>Trigger events for devices for which the last component (i.e. the filename) of the /sys/ path matches the specified <i>PATH</i>. This option supports shell style pattern matching. When this option is specified more than once, then each matching result is ORed, that is, all devices which have any of the specified <i>NAME</i> are triggered.</p>
<p><b>--name-match=</b><b></b><i>NAME</i></p>
<p>Trigger events for devices with a matching device path. When this option is specified more than once, then each matching result is ORed, that is, all specified devices are triggered.</p><p>Added in version 218.</p> <p><b>-b</b>, <b>--parent-match=</b><b></b><i>SYSPATH</i></p>
<p>Trigger events for all children of a given device. When this option is specified more than once, then each matching result is ORed, that is, all children of each specified device are triggered.</p>
<p><b>--initialized-match</b>, <b>--initialized-nomatch</b></p>
<p>When <b>--initialized-match</b> is specified, trigger events for devices that are already initialized by <b>systemd-udevd</b>, and skip devices that are not initialized yet.</p><p>When <b>--initialized-nomatch</b> is specified, trigger events for devices that are not initialized by <b>systemd-udevd</b> yet, and skip devices that are already initialized.</p>
<p>Typically, it is essential that applications which intend to use such a match, make sure a suitable udev rule is installed that sets at least one property on devices that shall be matched. See also Initialized Devices section below for more details.</p>

<p><br/>
<b>Warning</b>
<br/>
<b>--initialized-nomatch</b> can potentially save a significant amount of time compared to re-triggering all devices in the system and e.g. can be used to optimize boot time. However, this is not safe to be used in a boot sequence in general. Especially, when udev rules for a device depend on its parent devices (e.g. &quot;ATTRS&quot; or &quot;IMPORT{parent}&quot; keys, see <b><a href="/docs/linux/man/7-udev/">udev</a></b>(7) for more details), the final state of the device becomes easily unstable with this option.</p>
<p>Added in version 251.</p>
<p><b>--include-parents</b></p>
<p>Trigger parent devices of found devices even if the parents will not match the filter condition. This is useful if we are interested to limit the coldplug activities to some devices or subsystems.</p><p>Added in version 258.</p> <p><b>-w</b>, <b>--settle</b></p>
<p>Apart from triggering events, also waits for those events to finish. Note that this is different from calling <b>udevadm settle</b>. <b>udevadm settle</b> waits for all events to finish. This option only waits for events triggered by the same command to finish.</p><p>Added in version 238.</p> <p><b>--uuid</b></p>
<p>Trigger the synthetic device events, and associate a randomized UUID with each. These UUIDs are printed to standard output, one line for each event. These UUIDs are included in the uevent environment block (in the &quot;SYNTH_UUID=&quot; property) and may be used to track delivery of the generated events.</p><p>Added in version 249.</p> <p><b>--wait-daemon[=</b><b></b><i>SECONDS</i><b>]</b></p>
<p>Before triggering uevents, wait for systemd-udevd daemon to be initialized. Optionally takes timeout value. Default timeout is 5 seconds. This is equivalent to invoking <b>udevadm control --ping</b> before <b>udevadm trigger</b>.</p><p>Added in version 241.</p> <p>In addition, optional positional arguments can be used to specify device names or sys paths. They must start with /dev/ or /sys/ respectively.</p> <h3>udevadm settle [<i>options</i>...]</h3>
<p>Watches the udev event queue, and exits if all current events are handled.</p>
<p><b>-t</b>, <b>--timeout=</b><b></b><i>SECONDS</i></p>
<p>Maximum number of seconds to wait for the event queue to become empty. The default value is 120 seconds. A value of 0 will check if the queue is empty and always return immediately. A non-zero value will return an exit code of 0 if queue became empty before timeout was reached, non-zero otherwise.</p>
<p><b>-E</b>, <b>--exit-if-exists=</b><b></b><i>FILE</i></p>
<p>Stop waiting if file exists.</p>
<p>See <b>systemd-udev-settle.service</b>(8) for more information.</p> <h3>udevadm control <i>options</i>...</h3>
<p>Modify the internal state of the running udev daemon.</p>
<p><b>-e</b>, <b>--exit</b></p>
<p>Signal and wait for systemd-udevd to exit. No option except for <b>--timeout</b> can be specified after this option. Note that systemd-udevd.service contains <b>Restart=always</b> and so as a result, this option restarts systemd-udevd. If you want to stop systemd-udevd.service, please use the following:</p> <pre>systemctl stop systemd-udevd-control.socket systemd-udevd-kernel.socket systemd-udevd-varlink.socket systemd-udevd.service</pre>  <p><b>-l</b>, <b>--log-level=</b><b></b><i>value</i></p>
<p>Set the internal log level of systemd-udevd. Valid values are the numerical syslog priorities or their textual representations: <b>emerg</b>, <b>alert</b>, <b>crit</b>, <b>err</b>, <b>warning</b>, <b>notice</b>, <b>info</b>, and <b>debug</b>.</p>
<p><b>-s</b>, <b>--stop-exec-queue</b></p>
<p>Signal systemd-udevd to stop executing new events. Incoming events will be queued.</p>
<p><b>-S</b>, <b>--start-exec-queue</b></p>
<p>Signal systemd-udevd to enable the execution of events.</p>
<p><b>-R</b>, <b>--reload</b></p>
<p>Signal systemd-udevd to reload the rules files and other databases like the kernel module index. Reloading rules and databases does not apply any changes to already existing devices; the new configuration will only be applied to new events.</p>
<p><b>-p</b>, <b>--property=</b><b></b><i>KEY</i><b>=</b><b></b><i>value</i></p>
<p>Set a global property for all events.</p>
<p><b>-m</b>, <b>--children-max=</b><b></b><i>value</i></p>
<p>Set the maximum number of events, systemd-udevd will handle at the same time. When 0 is specified, then the maximum is determined based on the system resources.</p>
<p><b>--ping</b></p>
<p>Send a ping message to systemd-udevd and wait for the reply. This may be useful to check that systemd-udevd daemon is running.</p><p>Added in version 241.</p> <p><b>--trace=</b><b></b><i>BOOL</i></p>
<p>Enable/disable trace logging in <b>systemd-udevd</b>.</p><p>Added in version 258.</p> <p><b>--revert</b></p>
<p>Revert settings previously set with <b>udevadm control</b> command. When specified, settings set with <b>-l/--log-level=</b>, <b>--trace</b>, <b>-m/--children-max=</b>, and <b>-p/--property=</b> will be cleared.</p><p>Added in version 258.</p> <p><b>-t</b>, <b>--timeout=</b><b></b><i>seconds</i></p>
<p>The maximum number of seconds to wait for a reply from systemd-udevd.</p>
<p><b>--load-credentials</b></p>
<p>When specified, the following credentials are used when passed in:</p><p><i>udev.conf.*</i></p>
<p>These credentials should contain valid <b>udev.conf</b>(5) configuration data. From each matching credential a separate file is created. Example: a passed credential udev.conf.50-foobar will be copied into a configuration file /run/udev/udev.conf.d/50-foobar.conf.</p><p>Added in version 256.</p> <p><i>udev.rules.*</i></p>
<p>These credentials should contain valid <b><a href="/docs/linux/man/7-udev/">udev</a></b>(7) rules. From each matching credential a separate file is created. Example: a passed credential udev.rules.50-foobar will be copied into a configuration file /run/udev/rules.d/50-foobar.rules.</p><p>Added in version 256.</p> <p>Note, this <i>does not</i> imply <b>--reload</b> option. So, if <b>systemd-udevd</b> is already running, please consider to also specify <b>-reload</b> to make the copied udev rules files used by <b>systemd-udevd</b>.</p>
<p>Added in version 256.</p> <h3>udevadm monitor [<i>options</i>...]</h3>
<p>Listens to the kernel uevents and events sent out by a udev rule and prints the devpath of the event to the console. It can be used to analyze the event timing, by comparing the timestamps of the kernel uevent and the udev event.</p>
<p><b>-k</b>, <b>--kernel</b></p>
<p>Print the kernel uevents.</p>
<p><b>-u</b>, <b>--udev</b></p>
<p>Print the udev event after the rule processing.</p>
<p><b>-p</b>, <b>--property</b></p>
<p>Also print the properties of the event.</p>
<p><b>-s</b>, <b>--subsystem-match=</b><b></b><i>string[/string]</i></p>
<p>Filter kernel uevents and udev events by subsystem[/devtype]. Only events with a matching subsystem value will pass. When this option is specified more than once, then each matching result is ORed, that is, all devices in the specified subsystems are monitored.</p>
<p><b>-t</b>, <b>--tag-match=</b><b></b><i>string</i></p>
<p>Filter udev events by tag. Only udev events with a given tag attached will pass. When this option is specified more than once, then each matching result is ORed, that is, devices which have one of the specified tags are monitored.</p> <h3>udevadm test [<i>options</i>...] <i>devpath</i>|<i>syspath</i>|<i>id</i>|<i>unit</i></h3>
<p>Simulate a udev event run for the given device, and print debug output. The option <b>--json=</b> may be useful for parsing the final result. See also Example section.</p>
<p><b>-a</b>, <b>--action=</b><b></b><i>ACTION</i></p>
<p>Type of event to be simulated. Possible actions are &quot;add&quot;, &quot;remove&quot;, &quot;change&quot;, &quot;move&quot;, &quot;online&quot;, &quot;offline&quot;, &quot;bind&quot;, and &quot;unbind&quot;. Also, the special value &quot;help&quot; can be used to list the possible actions. The default value is &quot;add&quot;.</p>
<p><b>-N</b>, <b>--resolve-names=</b><b></b><b>early</b><b>|</b><b></b><b>late</b><b>|</b><b></b><b>never</b></p>
<p>Specify when <b>udevadm</b> should resolve names of users and groups specified in udev rules. When set to <b>early</b> (the default), names will be resolved when the rules are parsed. When set to <b>late</b>, names will be resolved during the event being processed. When set to <b>never</b>, names will never be resolved and relevant udev rules will be ignored.</p><p>Added in version 209.</p> <p><b>-D </b><b></b><i>DIR</i>, <b>--extra-rules-dir=</b><b></b><i>DIR</i></p>
<p>Also load udev rules files from the specified directory. This option can be specified multiple times. It may be useful for debugging udev rules by copying some udev rules files to a temporary directory, editing them, and specifying the directory with this option. Files found in the specified directories have a higher priority than rules files in the default udev/rules.d directories used by <b>systemd-udevd</b>. See <b><a href="/docs/linux/man/7-udev/">udev</a></b>(7) for more details about the search paths.</p><p>Added in version 258.</p> <p><b>-v</b>, <b>--verbose</b></p>
<p>Shows verbose logs in processing udev rules.</p><p>Added in version 258.</p> <p><b>--json=</b><b></b><i>MODE</i></p>
<p>Shows output formatted as JSON. Expects one of &quot;short&quot; (for the shortest possible output without any redundant whitespace or line breaks), &quot;pretty&quot; (for a pretty version of the same, with indentation and line breaks) or &quot;off&quot; (to turn off JSON output, the default).</p> <h3>udevadm test-builtin [<i>options</i>...] <i>command</i> <i>devpath</i>|<i>file</i>|<i>unit</i></h3>
<p>Run a built-in command <i>COMMAND</i> for device <i>DEVPATH</i>, and print debug output.</p>
<p><b>-a</b>, <b>--action=</b><b></b><i>ACTION</i></p>
<p>Type of event to be simulated. Possible actions are &quot;add&quot;, &quot;remove&quot;, &quot;change&quot;, &quot;move&quot;, &quot;online&quot;, &quot;offline&quot;, &quot;bind&quot;, and &quot;unbind&quot;. Also, the special value &quot;help&quot; can be used to list the possible actions. The default value is &quot;add&quot;.</p><p>Added in version 250.</p> <h3>udevadm verify [<i>options</i>...] [<i>files</i>...]</h3>
<p>Verify syntactic, semantic, and stylistic correctness of udev rules files.</p>
<p>Positional arguments can be used to specify one or more files to check. Each argument must be an absolute path to a udev rules file or a directory that contains rules files, or a file name of udev rules file (e.g. 99-systemd.rules). If a file name is specified, the file will be searched in the udev/rules.d directories that are processed by <b>systemd-udevd</b>, and searched in the current working directory if not found. If no files are specified, the udev rules are read from the files located in the same udev/rules.d directories that are processed by <b>systemd-udevd</b>. See <b><a href="/docs/linux/man/7-udev/">udev</a></b>(7) for more details about the search paths.</p>
<p>The exit status is <b>0</b> if all specified udev rules files are syntactically, semantically, and stylistically correct, and a non-zero error code otherwise.</p>
<p><b>-N</b>, <b>--resolve-names=</b><b></b><b>early</b><b>|</b><b></b><b>late</b><b>|</b><b></b><b>never</b></p>
<p>Specify when <b>udevadm</b> should resolve names of users and groups specified in udev rules. When set to <b>early</b> (the default), names will be resolved when the rules are parsed. When set to <b>late</b>, names will not be verified, as <b>systemd-udevd</b> resolves names during each event being processed. When set to <b>never</b>, names will never be resolved and relevant rules will be ignored.</p><p>Added in version 254.</p> <p><b>--root=</b><b></b><i>PATH</i></p>
<p>When looking for udev rules files located in the udev/rules.d directories, operate on files underneath the specified root path <i>PATH</i>. When a file name is specified, and it is not found in the udev/rules.d directories, the file will be searched in the specified root path <i>PATH</i>, rather than the current working directory.</p><p>Added in version 254.</p> <p><b>--no-summary</b></p>
<p>Do not show summary.</p><p>Added in version 254.</p> <p><b>--no-style</b></p>
<p>Ignore style issues. When specified, even if style issues are found in udev rules files, the exit status is <b>0</b> if no syntactic or semantic errors are found.</p><p>Added in version 254.</p> <h3>udevadm cat [<i>options</i>...] [<i>file</i>...]</h3>
<p>Show udev rules files or udev.conf.</p>
<p>Positional arguments can be used to specify one or more files to show. Each argument must be an absolute path to a udev rules file or a directory that contains rules files, or a file name of udev rules file (e.g. 99-systemd.rules). If a file name is specified, the file will be searched in the udev/rules.d directories that are processed by <b>systemd-udevd</b>, and searched in the current working directory if not found. If no files are specified, the udev rules are read from the files located in the same udev/rules.d directories that are processed by <b>systemd-udevd</b>. See <b><a href="/docs/linux/man/7-udev/">udev</a></b>(7) for more details about the search paths.</p>
<p><b>--root=</b><b></b><i>PATH</i></p>
<p>When looking for udev rules files located in the udev/rules.d directories, operate on files underneath the specified root path <i>PATH</i>. When a file name is specified, and it is not found in the udev/rules.d directories, the file will be searched in the specified root path <i>PATH</i>, rather than the current working directory.</p><p>Added in version 258.</p> <p><b>--tldr</b></p>
<p>Only print the &quot;interesting&quot; parts of the configuration files, skipping comments and empty lines and section headers followed only by comments and empty lines.</p><p>Added in version 258.</p> <p><b>--config</b></p>
<p>Shows <b>udev.conf</b>(5) files, rather than udev rules files. When specified, no udev rules file cannot be specified.</p><p>Added in version 258.</p> <h3>udevadm wait [<i>options</i>...] <i>devpath|syspath</i>...</h3>
<p>Wait for devices or device symlinks being created and initialized by <b>systemd-udevd</b>. Each device path must start with &quot;/dev/&quot; or &quot;/sys/&quot;, e.g. &quot;/dev/sda&quot;, &quot;/dev/disk/by-path/pci-0000:3c:00.0-nvme-1-part1&quot;, &quot;/sys/devices/pci0000:00/0000:00:1f.6/net/eth0&quot;, or &quot;/sys/class/net/eth0&quot;. This can take multiple devices. This may be useful for waiting for devices being processed by <b>systemd-udevd</b> after e.g. partitioning or formatting the devices.</p>
<p><b>-t</b>, <b>--timeout=</b><b></b><i>SECONDS</i></p>
<p>Maximum number of seconds to wait for the specified devices or device symlinks being created, initialized, or removed. The default value is &quot;infinity&quot;.</p><p>Added in version 251.</p> <p><b>--initialized=</b><b></b><i>BOOL</i></p>
<p>Check if <b>systemd-udevd</b> initialized devices. Defaults to true. When false, the command only checks if the specified devices exist. Set false to this setting if there is no udev rules for the specified devices, as the devices will never be considered as initialized in that case. See Initialized Devices section below for more details.</p><p>Added in version 251.</p> <p><b>--removed</b></p>
<p>When specified, the command wait for devices being removed instead of created or initialized. If this is specified, <b>--initialized=</b> will be ignored.</p><p>Added in version 251.</p> <p><b>--settle</b></p>
<p>When specified, also watches the udev event queue, and wait for all queued events being processed by <b>systemd-udevd</b>.</p><p>Added in version 251.</p> <h3>udevadm lock [<i>options</i>...] <i>command</i>...</h3>
<p><b>udevadm lock</b> takes an (advisory) exclusive lock on a block device (or all specified devices), as per <b>Locking Block Device Access</b>[2] and invokes a program with the locks taken. When the invoked program exits the locks are automatically released and its return value is propagated as exit code of <b>udevadm lock</b>.</p>
<p>This tool is in particular useful to ensure that <b>systemd-udevd.service</b>(8) does not probe a block device while changes are made to it, for example partitions created or file systems formatted. Note that many tools that interface with block devices natively support taking relevant locks, see for example <b><a href="/docs/linux/man/8-sfdisk/">sfdisk</a></b>(8)'s <b>--lock</b> switch.</p>
<p>The command expects at least one block device specified via <b>--device=</b> or <b>--backing=</b>, and a command line to execute as arguments.</p>
<p><b>--device=</b><b></b><i>DEVICE</i>, <b>-d </b><b></b><i>DEVICE</i></p>
<p>Takes a path to a device node of the device to lock. This switch may be used multiple times (and in combination with <b>--backing=</b>) in order to lock multiple devices. If a partition block device node is specified the containing &quot;whole&quot; block device is automatically determined and used for the lock, as per the specification. If multiple devices are specified, they are deduplicated, sorted by the major/minor of their device nodes and then locked in order.</p><p>This switch must be used at least once, to specify at least one device to lock. (Alternatively, use <b>--backing=</b>, see below.)</p>
<p>Added in version 251.</p> <p><b>--backing=</b><b></b><i>PATH</i>, <b>-b </b><b></b><i>PATH</i></p>
<p>If a path to a device node is specified, identical to <b>--device=</b>. However, this switch alternatively accepts a path to a regular file or directory, in which case the block device of the file system the file/directory resides on is automatically determined and used as if it was specified with <b>--device=</b>.</p><p>Added in version 251.</p> <p><b>--timeout=</b><b></b><i>SECS</i>, <b>-t </b><b></b><i>SECS</i></p>
<p>Specifies how long to wait at most until all locks can be taken. Takes a value in seconds, or in the usual supported time units, see <b>systemd.time</b>(7). If specified as zero the lock is attempted and if not successful the invocation will immediately fail. If passed as &quot;infinity&quot; (the default) the invocation will wait indefinitely until the lock can be acquired. If the lock cannot be taken in the specified time the specified command will not be executed and the invocation will fail.</p><p>Added in version 251.</p> <p><b>--print</b>, <b>-p</b></p>
<p>Instead of locking the specified devices and executing a command, just print the device paths that would be locked, and execute no command. This command is useful to determine the &quot;whole&quot; block device in case a partition block device is specified. The devices will be sorted by their device node major number as primary ordering key and the minor number as secondary ordering key (i.e. they are shown in the order they'd be locked). Note that the number of lines printed here can be less than the number of <b>--device=</b> and <b>--backing=</b> switches specified in case these resolve to the same &quot;whole&quot; devices.</p><p>Added in version 251.</p> <h2>INITIALIZED DEVICES</h2>
<p>Initialized devices are those for which at least one udev rule already completed execution – for any action but &quot;remove&quot; — that set a property or other device setting (and thus has an entry in the udev device database). Devices are no longer considered initialized if a &quot;remove&quot; action is seen for them (which removes their entry in the udev device database). Note that devices that have no udev rules are never considered initialized, but might still be announced via the sd-device API (or similar).</p> <h2>EXAMPLE</h2>
<p><b>Example 1. Format a File System</b></p>
<p>Take a lock on the backing block device while creating a file system, to ensure that <b>systemd-udevd</b> does not probe or announce the new superblock before it is comprehensively written:</p>
 <pre># udevadm lock --device=/dev/sda1 mkfs.ext4 /dev/sda1</pre> <p><b>Example 2. Format a RAID File System</b></p>
<p>Similar, but take locks on multiple devices at once:</p>
 <pre># udevadm lock --device=/dev/sda1 --device=/dev/sdb1 mkfs.btrfs /dev/sda1 /dev/sdb1</pre> <p><b>Example 3. Copy in a File System</b></p>
<p>Take a lock on the backing block device while copying in a prepared file system image, to ensure that <b>systemd-udevd</b> does not probe or announce the new superblock before it is fully written:</p>
 <pre># udevadm lock -d /dev/sda1 dd if=fs.raw of=/dev/sda1</pre> <p><b>Example 4. Predict Network Interface Renaming</b></p>
<p>To predict a network interface name, <b>udevadm test</b> can be used:</p>
 <pre>$ udevadm test /sys/class/net/wlan0 --json=pretty 2&gt;/dev/null | jq .networkInterface.name
&quot;wlp59s0&quot;</pre> <p><b>Example 5. Predict Symbolic links of a Device Node</b></p>
<p>To predict symbolic links to a device node, <b>udevadm test</b> can be used:</p>
 <pre>$ udevadm test /dev/nvme0n1p1 --json=pretty 2&gt;/dev/null | jq .node.symlinks
[
  &quot;/dev/disk/by-diskseq/1-part1&quot;,
  &quot;/dev/disk/by-id/nvme-WDC_PC_SN720_SDAQNTW-512G-1001_192290802247-part1&quot;,
  &quot;/dev/disk/by-id/nvme-WDC_PC_SN720_SDAQNTW-512G-1001_192290802247_1-part1&quot;,
  &quot;/dev/disk/by-id/nvme-eui.1922908022470001001b448b44ccb9d6-part1&quot;,
  &quot;/dev/disk/by-path/pci-0000:3c:00.0-nvme-1-part/by-partnum/1&quot;,
  &quot;/dev/disk/by-path/pci-0000:3c:00.0-nvme-1-part1&quot;
]
$ udevadm test /dev/input/event3 --json=pretty 2&gt;/dev/null | jq .node.symlinks
[
  &quot;/dev/input/by-path/platform-i8042-serio-0-event-kbd&quot;
]</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-udev/">udev</a></b>(7), <b>systemd-udevd.service</b>(8), <b>udev.conf</b>(5)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>jq</dd>
</dl>
<p>https://jqlang.github.io/jq/manual/</p>
<dl> 
<dt> 2.</dt> 
<dd>Locking Block Device Access</dd>
</dl>
<p>https://systemd.io/BLOCK_DEVICE_LOCKING</p>
