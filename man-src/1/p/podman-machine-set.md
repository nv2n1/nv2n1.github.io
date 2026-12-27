---
title: "podman-machine-set(1)"
name: "podman-machine-set"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-machine-set/"
description: "podman-machine-set – Set a virtual machine setting"
---

<p>podman-machine-set – Set a virtual machine setting</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman machine set [options] [name]</code></pre><h2>DESCRIPTION</h2>
<p>Change a machine setting.</p>

<p>The default machine name is <b>podman-machine-default</b>. If a machine name is not specified as an argument, then the settings will be applied to <b>podman-machine-default</b>.</p>

<p>Rootless only.</p>

<p>Default Podman machine settings can be set via the [machine] section in the containers.conf(5) file.</p>
 <h2>OPTIONS</h2> <h3><b>--cpus</b>=<i>number</i></h3>
<p>Number of CPUs. Only supported for QEMU machines.</p>
 <h3><b>--disk-size</b>=<i>number</i></h3>
<p>Size of the disk for the guest VM in GB. Can only be increased. Only supported for QEMU machines.</p>
 <h3><b>--help</b></h3>
<p>Print usage statement.</p>
 <h3><b>--memory</b>, <b>-m</b>=<i>number</i></h3>
<p>Memory (in MB). Only supported for QEMU machines.</p>
 <h3><b>--rootful</b></h3>
<p>Whether this machine prefers rootful (<b>true</b>) or rootless (<b>false</b>) container execution. This option updates the current podman remote connection default if it is currently pointing at the specified machine name (or <b>podman-machine-default</b> if no name is specified).</p>

<p>Unlike [<b>podman system connection default</b>] this option makes the API socket, if available, forward to the rootful/rootless socket in the VM.</p>

<p>Note that changing this option means that all the existing containers/images/volumes, etc... are no longer visible with the default connection/socket. This is because the root and rootless users in the VM are completely separated and do not share any storage. The data however is not lost and you can always change this option back or use the other connection to access it.</p>
 <h3><b>--usb</b>=<i>bus=number,devnum=number</i> or <i>vendor=hexadecimal,product=hexadecimal</i> or <i>&quot;&quot;</i></h3>
<p>Assign a USB device from the host to the VM. Only supported for QEMU Machines.</p>

<p>The device needs to be present when the VM starts. The device needs to have proper permissions in order to be assign to podman machine.</p>

<p>Use an empty string to remove all previously set USB devices.</p>

<p>Note that using bus and device number are simpler but the values can change every boot or when the device is unplugged. Using vendor and product might lead to collision in the case of multiple devices with the same vendor product value, the first available device is assigned.</p>
 <h3><b>--user-mode-networking</b></h3>
<p>This option can only be used for the WSL provider on Windows. On all other platforms this option is ignored and user mode networking will always be <b>true</b> there because these providers always depend on gvproxy (our user mode networking tool for the VMs)</p>

<p>In contrast, The Windows/WSL backend defaults to <b>false</b>, and follows the standard WSL network setup. Changing this setting to <b>true</b> on Windows/WSL informs Podman to replace the WSL networking setup on start of this machine instance with a user-mode networking distribution. Since WSL shares the same kernel across distributions, all other running distributions reuses this network. Likewise, when the last machine instance with a <b>true</b> setting stops, the original networking setup is restored.</p>

<p>In some VPN configurations the VPN may drop traffic from alternate network interfaces, including VM network devices. By enabling user-mode networking VPNs observe all podman machine traffic as coming from the host, bypassing the problem.</p>
 <h2>EXAMPLES</h2>
<p>To switch the default Podman machine from rootless to rootful:</p>

<pre>$ podman machine set --rootful
</pre>

<p>or more explicitly set with value true.</p>

<pre>$ podman machine set --rootful=true
</pre>

<p>Switch the default Podman machine from rootful to rootless.</p>

<pre>$ podman machine set --rootful=false
</pre>

<p>Switch the specified Podman machine from rootless to rootful.</p>

<pre>$ podman machine set --rootful myvm
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-machine(1)</b>, <b>containers.conf(5)</b></p>
 <h2>HISTORY</h2>
<p>February 2022, Originally compiled by Jason Greene jason.greene@redhat.com ⟨mailto:jason.greene@redhat.com⟩</p>
