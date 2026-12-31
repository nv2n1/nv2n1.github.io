---
title: "driverctl(8)"
name: "driverctl"
section: "8"
letter: "d"
url: "/docs/linux/man/8-driverctl/"
description: "driverctl – Device driver control utility."
---

<p>driverctl – Device driver control utility.</p> <h2>SYNOPSIS</h2>
<pre><code>driverctl [OPTIONS] COMMAND [DEVICE [DRIVER]]</code></pre><h2>DESCRIPTION</h2>
<p><b>driverctl</b> may be used to manipulate and inspect the system device driver choices.</p>
<p>Devices are normally assigned to their sole designated kernel driver by default. However in some situations it may be desirable to override that default, for example to try an older driver to work around a regression in a driver or to try an experimental alternative driver. Another common use-case is pass-through drivers and driver stubs to allow userspace to drive the device, such as in case of virtualization.</p>
<p><b>driverctl</b> integrates with <b>udev</b> to support overriding driver selection for both cold- and hotplugged devices from the moment of discovery, but can also change already assigned drivers, assuming they are not in use by the system. The driver overrides created by <b>driverctl</b> are persistent across system reboots by default.</p>
 <h2>OPTIONS</h2>
<p>The following options are understood:</p>

<p><b>-b|--bus &lt;BUS&gt;</b></p>
<p>Operate on devices on a given bus, such as <b>pci</b> or <b>usb</b>. Available options depend on system hardware and kernel, for example as of kernel 4.6.7 the USB subsystem does not yet support driver_override. By default <b>pci</b> bus is used.</p>

<p><b>--debug|--verbose|-v</b></p>
<p>Verbose mode, output more detailed information during operation.</p>

<p><b>-h|--help</b></p>
<p>Output usage information.</p>

<p><b>--noprobe</b></p>
<p>Do not (re)probe the device after changing the driver. Applies to the <b>*-override</b> commands.</p>

<p><b>--nosave</b></p>
<p>Do not set/unset permanently. Applies to <b>set-override</b> and <b>unset-override</b> commands.</p>
 <h2>COMMANDS</h2>
<p>The following commands are understood:</p>

<p><b>set-override</b> &lt;DEVICE&gt; &lt;DRIVER&gt;</p>
<p>Set a driver override for a device. By default the current driver is unbound from the device, the new driver is loaded into kernel, bound and the override is saved permanently.</p><p>As a special case, specifying &quot;none&quot; as the driver will prevent any driver to be bound to the device until the override is removed.</p> 
<p><b>unset-override</b> &lt;DEVICE&gt;</p>
<p>Unset a driver override for a device. By default the current driver is unbound from the device, the default driver of the device is bound and the override is permanently removed.</p>

<p><b>load-override</b> &lt;DEVICE&gt;</p>
<p>Load a previously set driver override for device from disk. There's usually no need to invoke this manually, the command exists mostly for udev interaction.</p>

<p><b>list-devices</b> [DEVICETYPE]</p>
<p>List currently plugged, overridable system devices on a bus (<b>pci</b> by default) along with their current drivers. Any overridden drivers are marked with <b>[*]</b>. With <b>-v</b> options, additional device description from udev database is shown to help identify devices. It is possible to limit displayed devices by specifying a device type as an optional argument, for example &quot;network&quot; to list only network devices.</p>

<p><b>list-overrides</b> [DEVICETYPE]</p>
<p>List currently overridden devices on a bus (<b>pci</b> by default) With <b>-v</b> options, additional device description from udev database is shown to help identify devices. It is possible to limit displayed devices by specifying a device type as an optional argument, for example &quot;network&quot; to list only network devices.</p>

<p><b>list-persisted</b></p>
<p>List devices with currently persisted overrides on a bus (<b>pci</b> by default) along with their driver to be bound on the next boot.</p>
 <h2>EXIT STATUS</h2>
<p>On success, 0 is returned, a non-zero failure code otherwise.</p>
 <h2>EXAMPLES</h2>
<pre>Find devices currently driven by <b>ixgbe</b> driver:
# driverctl -v list-devices | grep ixgbe
0000:01:00.0 ixgbe (Ethernet 10G 4P X520/I350 rNDC)
0000:01:00.1 ixgbe (Ethernet 10G 4P X520/I350 rNDC)
Change them to use the <b>vfio-pci</b> driver:
# driverctl set-override 0000:01:00.0 vfio-pci
# driverctl set-override 0000:01:00.1 vfio-pci
Find devices with driver overrides:
# driverctl -v list-overrides
0000:01:00.0 vfio-pci (Ethernet 10G 4P X520/I350 rNDC)
0000:01:00.1 vfio-pci (Ethernet 10G 4P X520/I350 rNDC)
Find network devices:
# driverctl list-devices network
0000:01:00.0 ixgbe
0000:01:00.1 ixgbe
0000:06:00.0 igb
0000:06:00.1 igb
Remove the override from slot 0000:01:00.1:
# driverctl unset-override 0000:01:00.1
Transiently remove the override from slot 0000:01:00.0:
# driverctl --nosave unset-override 0000:01:00.0
Find devices with persisted driver overrides:
# driverctl list-persisted
0000:01:00.0 vfio-pci
</pre> <h2>FILES</h2>
<p><i>/etc/driverctl.d/*</i></p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-udev/">udev</a></b>(7) <b><a href="/docs/linux/man/8-udevadm/">udevadm</a></b>(8) <b><a href="/docs/linux/man/8-lspci/">lspci</a></b>(8) <b><a href="/docs/linux/man/8-lsusb/">lsusb</a></b>(8)</p>
