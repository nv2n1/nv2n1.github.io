---
title: "podman-machine-init(1)"
name: "podman-machine-init"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-machine-init/"
description: "podman-machine-init – Initialize a new virtual machine"
---

<p>podman-machine-init – Initialize a new virtual machine</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman machine init [options] [name]</code></pre><h2>DESCRIPTION</h2>
<p>Initialize a new virtual machine for Podman.</p>

<p>The default machine name is <b>podman-machine-default</b>. If a machine name is not specified as an argument, then the new machine will be named <b>podman-machine-default</b>.</p>

<p>Rootless only.</p>

<p>Podman on MacOS and Windows requires a virtual machine. This is because containers are Linux - containers do not run on any other OS because containers' core functionality are tied to the Linux kernel. Podman machine must be used to manage MacOS and Windows machines, but can be optionally used on Linux.</p>

<p><b>podman machine init</b> initializes a new Linux virtual machine where containers are run. SSH keys are automatically generated to access the VM, and system connections to the root account and a user account inside the VM are added.</p>

<p>By default, the VM distribution is a custom Fedora CoreOS based image pushed to quay.io/podman/machine-os (build in https://github.com/containers/podman-machine-os). WSL is an exception and is based on a custom Fedora image.</p>

<p>To check if there is an upgrade available for your machine os, you can run the following command:</p>

<pre>$ podman machine ssh 'sudo rpm-ostree upgrade --check'
</pre>

<p>If an update is available, you can rerun the above command and remove the <b>--check</b> and your operating system will be updated. After updating, you must stop and start your machine with <b>podman machine stop &amp;&amp; podman machine start</b> for it to take effect.</p>

<p>The above mechanism is only used to update patch (Z) versions of podman. For updates to new major and minor version (X.Y) use the <b>podman machine os apply</b> command, see the docs there for more information.</p>

<p>Note: Updating as described above can result in version mismatches between Podman on the host and Podman in the machine. Executing <b>podman info</b> should reveal versions of both. A configuration where the Podman host and machine mismatch are unsupported.</p>

<p>To update the WSL image you must run dnf update inside, use the following command:</p>

<pre>$ podman machine ssh dnf update
</pre>

<p>Default Podman machine settings can be set via the [machine] section in the containers.conf(5) file.</p>
 <h2>OPTIONS</h2> <h3><b>--cpus</b>=<i>number</i></h3>
<p>Number of CPUs.</p>
 <h3><b>--disk-size</b>=<i>number</i></h3>
<p>Size of the disk for the guest VM in GiB.</p>
 <h3><b>--help</b></h3>
<p>Print usage statement.</p>
 <h3><b>--ignition-path</b></h3>
<p>Fully qualified path of the ignition file.</p>

<p>If an ignition file is provided, the file is copied into the user's CONF_DIR and renamed. Additionally, no SSH keys are generated, nor are any system connections made. It is assumed that the user does these things manually or handled otherwise.</p>
 <h3><b>--image</b></h3>
<p>Fully qualified registry, path, or URL to a VM image. Registry target must be in the form of <b>docker://registry/repo/image:version</b>.</p>

<p>Note: Only images provided by podman will be supported.</p>
 <h3><b>--memory</b>, <b>-m</b>=<i>number</i></h3>
<p>Memory (in MiB). Note: 1024MiB = 1GiB.</p>
 <h3><b>--now</b></h3>
<p>Start the virtual machine immediately after it has been initialized.</p>
 <h3><b>--playbook</b></h3>
<p>Add the provided Ansible playbook to the machine and execute it after the first boot.</p>

<p>Note: The playbook will be executed with the same privileges given to the user in the virtual machine. The playbook provided cannot include other files from the host system, as they will not be copied. Use of the <b>--playbook</b> flag will require the image to include Ansible. The default image provided will have Ansible included.</p>
 <h3><b>--rootful</b></h3>
<p>Whether this machine prefers rootful (<b>true</b>) or rootless (<b>false</b>) container execution. This option determines the remote connection default if there is no existing remote connection configurations.</p>

<p>API forwarding, if available, follows this setting.</p>
 <h3><b>--swap</b>, <b>-s</b>=<i>number</i></h3>
<p>Swap (in MiB). Note: 1024MiB = 1GiB.</p>

<p>Renders a <b>zram-generator.conf</b> file with zram-size set to the value passed to --swap</p>
 <h3><b>--timezone</b></h3>
<p>Set the timezone for the machine and containers. Valid values are <b>local</b> or a <b>timezone</b> such as <b>America/Chicago</b>. A value of <b>local</b>, which is the default, means to use the timezone of the machine host.</p>

<p>The timezone setting is not used with WSL. WSL automatically sets the timezone to the same as the host Windows operating system.</p>
 <h3><b>--tls-verify</b></h3>
<p>Require HTTPS and verify certificates when contacting registries (default: <b>true</b>). If explicitly set to <b>true</b>, TLS verification is used. If set to <b>false</b>, TLS verification is not used. If not specified, TLS verification is used unless the target registry is listed as an insecure registry in <b>containers-registries.conf(5)</b></p>
 <h3><b>--usb</b>=<i>bus=number,devnum=number</i> or <i>vendor=hexadecimal,product=hexadecimal</i></h3>
<p>Assign a USB device from the host to the VM via USB passthrough. Only supported for QEMU Machines.</p>

<p>The device needs to have proper permissions in order to be passed to the machine. This means the device needs to be under your user group.</p>

<p>Note that using bus and device number are simpler but the values can change every boot or when the device is unplugged.</p>

<p>When specifying a USB using vendor and product ID's, if more than one device has the same vendor and product ID, the first available device is assigned.</p>
 <h3><b>--user-mode-networking</b></h3>
<p>This option can only be used for the WSL provider on Windows. On all other platforms this option is ignored and user mode networking will always be <b>true</b> there because these providers always depend on gvproxy (our user mode networking tool for the VMs)</p>

<p>In contrast, The Windows/WSL backend defaults to <b>false</b>, and follows the standard WSL network setup. Changing this setting to <b>true</b> on Windows/WSL informs Podman to replace the WSL networking setup on start of this machine instance with a user-mode networking distribution. Since WSL shares the same kernel across distributions, all other running distributions reuses this network. Likewise, when the last machine instance with a <b>true</b> setting stops, the original networking setup is restored.</p>

<p>In some VPN configurations the VPN may drop traffic from alternate network interfaces, including VM network devices. By enabling user-mode networking VPNs observe all podman machine traffic as coming from the host, bypassing the problem.</p>
 <h3><b>--username</b></h3>
<p>Username to use for executing commands in remote VM. Default value is <b>core</b> for FCOS and <b>user</b> for Fedora (default on Windows hosts). Should match the one used inside the resulting VM image.</p>
 <h3><b>--volume</b>, <b>-v</b>=<i>source:target[:options]</i></h3>
<p>Mounts a volume from source to target.</p>

<p>Create a mount. If /host-dir:/machine-dir is specified as the <b>*source:target*</b>, Podman mounts <i>host-dir</i> in the host to <i>machine-dir</i> in the Podman machine.</p>

<p>Additional options may be specified as a comma-separated string. Recognized options are: * <b>ro</b>: mount volume read-only * <b>rw</b>: mount volume read/write (default) * <b>security_model=[model]</b>: specify 9p security model (see below)</p>

<p>Note: The following destinations are forbidden for volumes: <b>/bin</b>, <b>/boot</b>, <b>/dev</b>, <b>/etc</b>, <b>/home</b>, <b>/proc</b>, <b>/root</b>, <b>/run</b>, <b>/sbin</b>, <b>/sys</b>, <b>/tmp</b>, <b>/usr</b>, and <b>/var</b>. Subdirectories of these destinations are allowed but users should be careful to not mount to important directories as unexpected results may occur.</p>

<p>The 9p security model [determines] https://wiki.qemu.org/Documentation/9psetup#Starting_the_Guest_directly if and how the 9p filesystem translates some filesystem operations before actual storage on the host.</p>

<p>In order to allow symlinks to work, on MacOS the default security model is <br/> <i>none</i>.</p>

<p>The value of <i>mapped-xattr</i> specifies that 9p store symlinks and some file attributes as extended attributes on the host. This is suitable when the host and the guest do not need to interoperate on the shared filesystem, but has caveats for actual shared access; notably, symlinks on the host are not usable on the guest and vice versa. If interoperability is required, then choose <i>none</i> instead, but keep in mind that the guest is not able to do things that the user running the virtual machine cannot do, e.g. create files owned by another user. Using <i>none</i> is almost certainly the best choice for read-only volumes.</p>

<p>Example: <b>-v &quot;$HOME/git:$HOME/git:ro,security_model=none&quot;</b></p>

<p>Default volume mounts are defined in <i>containers.conf</i>. Unless changed, the default values is <b>$HOME:$HOME</b>.</p>

<p><b>Note on Windows Subsystem for Linux (WSL)</b> Since all drives are mounted at <b>/mnt</b> on startup by default in WSL, passing <b>--volume</b> is redundant and has no effect. The host home directory for a <b>C:</b> drive will be mounted at <b>/mnt/c/Users/&lt;my username&gt;</b>.</p>
 <h2>EXAMPLES</h2>
<p>Initialize the default Podman machine, pulling the content from the internet.</p>

<pre>$ podman machine init
</pre>

<p>Initialize a Podman machine for the specified name pulling the content from the internet.</p>

<pre>$ podman machine init myvm
</pre>

<p>Initialize and start a new Podman machine in one step.</p>

<pre>podman machine init --now
</pre>

<p>Initialize the default Podman machine pulling the content from the internet defaulting to rootful mode. The default is rootless.</p>

<pre>$ podman machine init --rootful
</pre>

<p>Initialize the default Podman machine overriding its disk size override, pulling the content from the internet.</p>

<pre>$ podman machine init --disk-size 50
</pre>

<p>Initialize the specified Podman machine overriding its memory size, pulling the content from the internet.</p>

<pre>$ podman machine init --memory=1024 myvm
</pre>

<p>Initialize the default Podman machine with the host directory <b>/Users</b> mounted into the VM at <b>/Users</b>.</p>

<pre>$ podman machine init -v /Users:/Users
</pre>

<p>Initialize the default Podman machine with a usb device passthrough specified with options. Only supported for QEMU Machines.</p>

<pre>$ podman machine init --usb vendor=13d3,product=5406
</pre>

<p>Initialize the default Podman machine with a usb device passthrough with specified with options. Only supported for QEMU Machines.</p>

<pre>$ podman machine init --usb bus=1,devnum=3
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-machine(1)</b>, <b>containers.conf(5)</b></p>
 <h2>HISTORY</h2>
<p>March 2021, Originally compiled by Ashley Cui acui@redhat.com ⟨mailto:acui@redhat.com⟩</p>
