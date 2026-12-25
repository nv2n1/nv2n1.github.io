---
title: "systemd-udevd-varlink.socket(8)"
name: "systemd-udevd-varlink-socket"
section: "8"
letter: "s"
url: "/docs/linux/man/8-systemd-udevd-varlink-socket/"
description: "systemd-udevd.service, systemd-udevd-control.socket, systemd-udevd-kernel.socket, systemd-udevd-varlink.socket, systemd-udevd – Device event managing daemon"
---

<p>systemd-udevd.service, systemd-udevd-control.socket, systemd-udevd-kernel.socket, systemd-udevd-varlink.socket, systemd-udevd – Device event managing daemon</p> <h2>SYNOPSIS</h2>
<p>systemd-udevd.service</p><p>systemd-udevd-control.socket</p><p>systemd-udevd-kernel.socket</p><p>systemd-udevd-varlink.socket</p><p>/usr/lib/systemd/systemd-udevd [--daemon] [--debug] [--children-max=] [--exec-delay=] [--event-timeout=] [--resolve-names=early|late|never] [--version] [--help]</p><h2>DESCRIPTION</h2>
<p><b>systemd-udevd</b> listens to kernel uevents. For every event, systemd-udevd executes matching instructions specified in udev rules. See <b><a href="/docs/linux/man/7-udev/">udev</a></b>(7).</p>
<p>The behavior of the daemon can be configured using <b>udev.conf</b>(5), its command line options, environment variables, and on the kernel command line, or changed dynamically with <b>udevadm control</b>.</p> <h2>OPTIONS</h2>
<p><b>-d</b>, <b>--daemon</b></p>
<p>Detach and run in the background.</p><p>Added in version 186.</p> <p><b>-D</b>, <b>--debug</b></p>
<p>Print debug messages to standard error.</p><p>Added in version 186.</p> <p><b>-c</b>, <b>--children-max=</b></p>
<p>Limit the number of events executed in parallel.</p><p>Added in version 186.</p> <p><b>-e</b>, <b>--exec-delay=</b></p>
<p>Delay the execution of each <i>RUN{</i><i></i><i>program</i><i>}</i> parameter by the given number of seconds. This option might be useful when debugging system crashes during coldplug caused by loading non-working kernel modules.</p><p>Added in version 186.</p> <p><b>-t</b>, <b>--event-timeout=</b></p>
<p>Set the number of seconds to wait for events to finish. After this time, the event will be terminated. The default is 180 seconds.</p><p>Added in version 216.</p> <p><b>-s</b>, <b>--timeout-signal=</b></p>
<p>Set the signal which systemd-udevd will send to forked off processes after reaching event timeout. The setting can be overridden at boot time with the kernel command line option <i>udev.timeout_signal=</i>. Setting to <b>SIGABRT</b> may be helpful in order to debug worker timeouts. Defaults to <b>SIGKILL</b>. Note that setting the option on the command line overrides the setting from the configuration file.</p><p>Added in version 246.</p> <p><b>-N</b>, <b>--resolve-names=</b></p>
<p>Specify when systemd-udevd should resolve names of users and groups. When set to <b>early</b> (the default), names will be resolved when the rules are parsed. When set to <b>late</b>, names will be resolved for every event. When set to <b>never</b>, names will never be resolved and all devices will be owned by root.</p><p>Added in version 186.</p> <p><b>-h</b>, <b>--help</b></p>
<p>Print a short help text and exit.</p>
<p><b>--version</b></p>
<p>Print a short version string and exit.</p> <h2>KERNEL COMMAND LINE</h2>
<p>Parameters prefixed with &quot;rd.&quot; will be read when <b>systemd-udevd</b> is used in an initrd, those without will be processed both in the initrd and on the host.</p>
<p><i>udev.log_level=</i>, <i>rd.udev.log_level=</i></p>
<p>Set the log level.</p><p>Added in version 247.</p> <p><i>udev.trace[=</i><i></i><i>BOOL</i><i>]</i>, <i>rd.udev.trace[=</i><i></i><i>BOOL</i><i>]</i></p>
<p>Enable/disable trace logging. When enabled, <i>udev.log_level=</i> will be ignored, and &quot;debug&quot; level is assumed.</p><p>Added in version 258.</p> <p><i>udev.children_max=</i>, <i>rd.udev.children_max=</i></p>
<p>Limit the number of events executed in parallel.</p><p>Added in version 186.</p> <p><i>udev.exec_delay=</i>, <i>rd.udev.exec_delay=</i></p>
<p>Delay the execution of each <i>RUN{</i><i></i><i>program</i><i>}</i> parameter by the given number of seconds. This option might be useful when debugging system crashes during coldplug caused by loading non-working kernel modules.</p><p>Added in version 186.</p> <p><i>udev.event_timeout=</i>, <i>rd.udev.event_timeout=</i></p>
<p>Wait for events to finish up to the given number of seconds. This option might be useful if events are terminated due to kernel drivers taking too long to initialize.</p><p>Added in version 216.</p> <p><i>udev.timeout_signal=</i>, <i>rd.udev.timeout_signal=</i></p>
<p>Specifies a signal that systemd-udevd will send to workers on timeout. Note that kernel command line option overrides both the setting in the configuration file and the one on the program command line.</p><p>Added in version 246.</p> <p><i>udev.blockdev_read_only</i>, <i>rd.udev.blockdev_read_only</i></p>
<p>If specified, mark all physical block devices read-only as they appear. Synthetic block devices (such as loopback block devices or device mapper devices) are left as they are. This is useful to guarantee that the contents of physical block devices remains unmodified during runtime, for example to implement fully stateless systems, for testing or for recovery situations where corrupted file systems shall not be corrupted further through accidental modification.</p><p>A block device may be marked writable again by issuing the <b>blockdev --setrw</b> command, see <b><a href="/docs/linux/man/8-blockdev/">blockdev</a></b>(8) for details.</p>
<p>Added in version 246.</p> <p><i>net.ifnames=</i></p>
<p>Network interfaces are renamed to give them predictable names when possible. It is enabled by default; specifying 0 disables it.</p><p>Added in version 199.</p> <p><i>net.naming_scheme=</i></p>
<p>Network interfaces are renamed to give them predictable names when possible (unless <i>net.ifnames=0</i> is specified, see above). With this kernel command line option it is possible to pick a specific version of this algorithm and override the default chosen at compilation time. Expects one of the naming scheme identifiers listed in <b>systemd.net-naming-scheme</b>(7), or &quot;latest&quot; to select the latest scheme known (to this particular version of systemd-udevd.service).</p><p>Note that selecting a specific scheme is not sufficient to fully stabilize interface naming: the naming is generally derived from driver attributes exposed by the kernel. As the kernel is updated, previously missing attributes systemd-udevd.service is checking might appear, which affects older name derivation algorithms, too.</p>
<p>Added in version 240.</p> <p><i>net.ifname_policy=</i><i></i><i>policy1</i><i>[,</i><i></i><i>policy2</i><i>,...][,</i><i></i><i>MAC</i><i>]</i></p>
<p>Specifies naming policies applied when renaming network interfaces. Takes a list of policies and an optional MAC address separated with comma. Each policy value must be one of the policies understood by the <i>NamePolicy=</i> setting in .link files, e.g. &quot;onboard&quot; or &quot;path&quot;. See <b>systemd.link</b>(5) for more details. When the MAC address is specified, the policies are applied to the interface which has the address. When no MAC address is specified, the policies are applied to all interfaces. This kernel command line argument can be specified multiple times.</p><p>This argument is not directly read by <b>systemd-udevd</b>, but is instead converted to a .link file by <b>systemd-network-generator.service</b>(8). For this argument to take effect, systemd-network-generator.service must be enabled.</p>
<p>Example:</p>
 <pre>net.ifname_policy=keep,kernel,path,slot,onboard,01:23:45:67:89:ab
net.ifname_policy=keep,kernel,path,slot,onboard,mac</pre> <p>This is mostly equivalent to creating the following .link files:</p>
 <pre># 91-name-policy-with-mac.link
[Match]
MACAddress=01:23:45:67:89:ab
[Link]
NamePolicy=keep kernel path slot onboard
AlternativeNamePolicy=path slot onboard</pre> <p>and</p>
 <pre># 92-name-policy-for-all.link
[Match]
OriginalName=*
[Link]
NamePolicy=keep kernel path slot onboard mac
AlternativeNamePolicy=path slot onboard mac</pre> <p>Added in version 250.</p> <h2>SEE ALSO</h2>
<p><b>udev.conf</b>(5), <b><a href="/docs/linux/man/7-udev/">udev</a></b>(7), <b><a href="/docs/linux/man/8-udevadm/">udevadm</a></b>(8)</p>
