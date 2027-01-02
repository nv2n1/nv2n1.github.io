---
title: "quickemu_conf(5)"
name: "quickemu_conf"
section: "5"
letter: "q"
url: "/docs/linux/man/5-quickemu_conf/"
description: "quickemu_conf – Options and parameters in the quickemu <vm>.conf"
---

<p>quickemu_conf – Options and parameters in the quickemu &lt;vm&gt;.conf</p> <h2>DESCRIPTION</h2>
<p><b>quickemu</b> will create and run highly optimised desktop virtual machines for Linux, macOS and Windows. It uses sensible defaults, but many configuration options can be overridden in the required configuration file, which will as a minimum specify the path to the installation ISO and QEMU disk for the installed VM</p> <h2>OPTIONS</h2>
<p>These are the options and defaults for the &lt;vm&gt;.conf file</p>
<dl> 
 
<dd> <pre># Lowercase variables are used in the VM config file only
boot=&quot;efi&quot;
cpu_cores=&quot;&quot;
disk_img=&quot;&quot;
disk_size=&quot;&quot;
display=&quot;&quot;
extra_args=&quot;&quot;
fixed_iso=&quot;&quot;
floppy=&quot;&quot;
guest_os=&quot;linux&quot;
img=&quot;&quot;
iso=&quot;&quot;
macaddr=&quot;&quot;
macos_release=&quot;&quot;
network=&quot;&quot;
port_forwards=()
preallocation=&quot;off&quot;
ram=&quot;&quot;
secureboot=&quot;off&quot;
tpm=&quot;off&quot;
usb_devices=()
viewer=&quot;spicy&quot;
ssh_port=&quot;&quot;
spice_port=&quot;&quot;
public_dir=&quot;&quot;
monitor=&quot;socket&quot;
monitor_telnet_port=&quot;4440&quot;
monitor_telnet_host=&quot;localhost&quot;
monitor_cmd=&quot;&quot;
serial=&quot;socket&quot;
serial_telnet_port=&quot;6660&quot;
serial_telnet_host=&quot;localhost&quot;
# options: ehci(USB2.0), xhci(USB3.0)
usb_controller=&quot;ehci&quot;
# options: ps2, usb, virtio
keyboard=&quot;usb&quot;
keyboard_layout=&quot;en-us&quot;
# options: ps2, usb, tablet, virtio
mouse=&quot;tablet&quot;
    </pre> </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
 
<dd> <pre>guest_os=&quot;linux&quot;
disk_img=&quot;debian-bullseye/disk.qcow2&quot;
iso=&quot;debian-bullseye/firmware-11.0.0-amd64-DVD-1.iso&quot;
    </pre> </dd>
</dl>
<p>The default macOS configuration looks like this:</p>
<dl> 
 
<dd> <pre>guest_os=&quot;macos&quot;
img=&quot;macos-catalina/RecoveryImage.img&quot;
disk_img=&quot;macos-catalina/disk.qcow2&quot;
macos_release=&quot;catalina&quot;
    </pre> </dd>
</dl>
<ul> <li>guest_os=&quot;macos&quot; instructs Quickemu to optimise for macOS.</li> <li>macos_release=&quot;catalina&quot; instructs Quickemu to optimise for a particular macOS release.</li>
</ul> <ul> <li>For example VirtIO Network and Memory Ballooning are available in Big Sur and newer, but not previous releases.</li> <li>And VirtIO Block Media (disks) are supported/stable in Catalina and newer.</li>
</ul> <p>The default Windows 11 configuration looks like this:</p>
<dl> 
 
<dd> <pre>guest_os=&quot;windows&quot;
disk_img=&quot;windows-11/disk.qcow2&quot;
iso=&quot;windows-11/Win11_EnglishInternational_x64.iso&quot;
fixed_iso=&quot;windows-11/virtio-win.iso&quot;
tpm=&quot;on&quot;
secureboot=&quot;on&quot;
    </pre> </dd>
</dl>
<ul> <li>guest_os=&quot;windows&quot; instructs quickemu to optimise for Windows.</li> <li>fixed_iso= specifies the ISO image that provides VirtIO drivers.</li> <li>tpm=&quot;on&quot; instructs quickemu to create a software emulated TPM device using swtpm.</li>
</ul> <h3>BIOS and EFI</h3>
<p>Since Quickemu 2.1.0 efi is the default boot option. If you want to override this behaviour then add the following line to you VM configuration to enable legacy BIOS.</p>
<dl> 
<dt>•</dt> 
<dd>boot=&quot;legacy&quot; - Enable Legacy BIOS boot</dd>
</dl> <h3>Tuning CPU cores, RAM &amp; disks</h3>
<p>By default, Quickemu will calculate the number of CPUs cores and RAM to allocate to a VM based on the specifications of your host computer. You can override this default behaviour and tune the VM configuration to your liking.</p>
<p>Add additional lines to your virtual machine configuration:</p>
<ul> <li>cpu_cores=&quot;4&quot; - Specify the number of CPU cores allocated to the VM</li> <li>ram=&quot;4G&quot; - Specify the amount of RAM to allocate to the VM</li> <li>disk_size=&quot;16G&quot; - Specify the size of the virtual disk allocated to the VM</li>
</ul> <h3>Disk preallocation</h3>
<p>Preallocation mode (allowed values: off (default), metadata, falloc, full). An image with preallocated metadata is initially larger but can improve performance when the image needs to grow.</p>
<p>Specify what disk preallocation should be used, if any, when creating the system disk image by adding a line like this to your VM configuration.</p>
<dl> 
<dt>•</dt> 
<dd>preallocation=&quot;metadata&quot;</dd>
</dl> <h3>CD-ROM disks</h3>
<p>If you want to expose an ISO image from the host to guest add the following line to the VM configuration:</p>
<dl> 
<dt>•</dt> 
<dd>fixed_iso=&quot;/path/to/image.iso&quot;</dd>
</dl> <h3>Floppy disks</h3>
<p>If you're like <a href="https://popey.com">Alan Pope</a> you'll probably want to mount a floppy disk image in the guest. To do so add the following line to the VM configuration:</p>
<dl> 
<dt>•</dt> 
<dd>floppy=&quot;/path/to/floppy.img&quot;</dd>
</dl> <h3>File Sharing</h3>
<p>All File Sharing options will only expose ~/Public (or localised variations) for the current user to the guest VMs.</p> <h3>Samba 🐧 🍏 🪟</h3>
<p>If smbd is available on the host, Quickemu will automatically enable the built-in QEMU support for exposing a Samba share from the host to the guest.</p>
<p>You can install the minimal Samba components on Ubuntu using:</p>
<dl> 
 
<dd> <pre>sudo apt install --no-install-recommends samba
    </pre> </dd>
</dl>
<p>If everything is set up correctly, the smbd address will be printed when the virtual machine is started. For example:</p>
<dl> 
 
<dd> <pre> - smbd:     On guest: smb://10.0.2.4/qemu
    </pre> </dd>
</dl>
<p>If using a Windows guest, right-click on &quot;This PC&quot;, click &quot;Add a network location&quot;, and paste this address, removing smb: and replacing forward slashes with backslashes (in this example \\10.0.2.4\qemu).</p> <h3>SPICE WebDAV 🐧 🪟</h3>
<dl> 
<dt>•</dt> 
<dd>TBD</dd>
</dl> <h3>VirtIO-9P 🐧 🍏</h3>
<dl> 
<dt>•</dt> 
<dd>TBD</dd>
</dl> <h3>Networking</h3> <h3>Port forwarding</h3>
<p>Add an additional line to your virtual machine configuration. For example:</p>
<dl> 
<dt>•</dt> 
<dd>port_forwards=(&quot;8123:8123&quot; &quot;8888:80&quot;)</dd>
</dl>
<p>In the example above:</p>
<ul> <li>Port 8123 on the host is forwarded to port 8123 on the guest.</li> <li>Port 8888 on the host is forwarded to port 80 on the guest.</li>
</ul> <h3>Disable networking</h3>
<p>To completely disable all network interfaces in a guest VM add this additional line to your virtual machine configuration:</p>
<dl> 
<dt>•</dt> 
<dd>network=&quot;none&quot;</dd>
</dl> <h3>Restricted networking</h3>
<p>You can isolate the guest from the host (and broader network) using the restrict option, which will restrict networking to just the guest and any virtual devices.</p>
<p>This can be used to prevent software running inside the guest from phoning home while still providing a network inside the guest. Add this additional line to your virtual machine configuration:</p>
<dl> 
<dt>•</dt> 
<dd>network=&quot;restrict&quot;</dd>
</dl> <h3>Bridged networking</h3>
<p>Connect your virtual machine to a preconfigured network bridge. Add an additional line to your virtual machine configuration:</p>
<dl> 
<dt>•</dt> 
<dd>network=&quot;br0&quot;</dd>
</dl>
<p>If you want to have a persistent MAC address for your bridged network interface in the guest VM you can add macaddr to the virtual machine configuration. QEMU requires that the MAC address is in the range: <b>52:54:00:AB:00:00 - 52:54:00:AB:FF:FF</b></p>
<p>So you can generate your own MAC addresses with:</p>
<dl> 
<dt>•</dt> 
<dd>macaddr=&quot;52:54:00:AB:51:AE&quot;</dd>
</dl> <h3>USB redirection</h3>
<p>Quickemu supports USB redirection via SPICE pass-through and host pass-through. Quickemu supports USB redirection via SPICE pass-through and host pass-through.</p>
<p><b>NOTE!</b> When a USB device is redirected from the host, it will not be usable by host operating system until the guest redirection is stopped. Therefore, do not redirect the input devices, such as the keyboard and mouse, as it will be difficult (or impossible) to revert the situation.</p> <h3>SPICE redirection (recommended)</h3>
<p>Using SPICE for USB pass-through is easiest as it doesn't require any elevated permission:</p>
<p>Both spicy from <a href="https://www.spice-space.org/spice-gtk.html">spice-gtk</a> (<i>Input -&gt; Select USB Devices for redirection</i>) and remote-viewer from <a href="https://gitlab.com/virt-viewer/virt-viewer">virt-viewer</a> (<i>File -&gt; USB device selection</i>) support this feature.</p>
<ul> <li>Start Quickemu with --display spice and then</li> <li>Select Input -&gt; Select USB Device for redirection from the menu to choose which device(s) you want to attach to the guest.</li> <li>**spicy (default)</li>
</ul> <dl> 
<dt>•</dt> 
<dd>**Select Input -&gt; Select USB Device for redirection from the menu to choose which device(s) you want to attach to the guest.</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>**remote-viewer</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>**Select File -&gt; USB device selection from the menu to choose which device(s) you want to attach to the guest.</dd>
</dl> <p>To ensure that this functionality works as expected, make sure that you have installed the necessary SPICE Guest Tools on the virtual machine.</p> <h3>Enabling SPICE redirection on NixOS</h3>
<p>On NixOS, if you encounter this error:</p>
<dl> 
 
<dd> <pre>Error setting facl: Operation not permitted
    </pre> </dd>
</dl>
<p>Try setting <a href="https://search.nixos.org/options?channel=23.11&amp;show=virtualisation.spiceUSBRedirection.enable&amp;from=0&amp;size=50&amp;sort=relevance&amp;type=packages&amp;query=spiceusbredirec">the following option</a>:</p>
<dl> 
 
<dd> <pre>virtualisation.spiceUSBRedirection.enable = true;
    </pre> </dd>
</dl> <h3>Host redirection (<b>NOT</b> <b>Recommended</b>)</h3>
<p><b>USB host redirection is not recommended</b>, it is provided purely for backwards compatibility to older versions of Quickemu. Using SPICE is preferred, see above.</p>
<p>Add an additional line to your virtual machine configuration. For example:</p>
<dl> 
<dt>•</dt> 
<dd>usb_devices=(&quot;046d:082d&quot; &quot;046d:085e&quot;)</dd>
</dl>
<p>In the example above:</p>
<ul> <li>The USB device with vendor_id 046d and product_id 082d will be exposed to the guest.</li> <li>The USB device with vendor_id 046d and product_id 085e will be exposed to the guest.</li>
</ul>
<p>If the USB devices are not writable, quickemu will display the appropriate commands to modify the USB device(s) access permissions, like this:</p>
<dl> 
 
<dd> <pre> - USB:      Host pass-through requested:
              - Sennheiser Communications EPOS GTW 270 on bus 001 device 005 needs permission changes:
                sudo chown -v root:user /dev/bus/usb/001/005
                ERROR! USB permission changes are required 👆
    </pre> </dd>
</dl> <h3>TPM</h3>
<p>Since Quickemu 2.2.0 a software emulated TPM device can be added to guest virtual machines. Just add tpm=&quot;on&quot; to your VM configuration. quickget will automatically add this line to Windows 11 virtual machines.</p> <h2>AUTHORS</h2>
<p>Written by Martin Wimpress.</p> <h2>BUGS</h2>
<p>Submit bug reports online at: <a href="https://github.com/quickemu-project/quickemu/issues">https://github.com/quickemu-project/quickemu/issues</a></p> <h2>SEE ALSO</h2>
<p>Full sources at: <a href="https://github.com/quickemu-project/quickemu">https://github.com/quickemu-project/quickemu</a></p>
<p>quickget(1), quickemu(1), quickgui(1)</p> <h2>AUTHORS</h2>
<p>Martin Wimpress.</p>
