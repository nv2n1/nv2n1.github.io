---

title: "systemd-detect-virt(1)"
name: "systemd-detect-virt"
section: "1"
letter: "s"
url: "/docs/linux/man/1-systemd-detect-virt/"
description: "systemd-detect-virt – Detect execution in a virtualized environment"
---

<p>systemd-detect-virt – Detect execution in a virtualized environment</p> <h2>SYNOPSIS</h2>
<pre><code>systemd-detect-virt [OPTIONS...]</code></pre><h2>DESCRIPTION</h2>
<p><b>systemd-detect-virt</b> detects execution in a virtualized environment. It identifies the virtualization technology and can distinguish full machine virtualization from container virtualization. systemd-detect-virt exits with a return value of 0 (success) if a virtualization technology is detected, and non-zero (error) otherwise. By default, any type of virtualization is detected, and the options <b>--container</b> and <b>--vm</b> can be used to limit what types of virtualization are detected.</p>
<p>When executed without <b>--quiet</b> will print a short identifier for the detected virtualization technology. The following technologies are currently identified:</p>
<p><b>Table 1. Known virtualization technologies (both VM, i.e. full hardware virtualization, and container, i.e. shared kernel virtualization)</b></p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Type</b></td> <td><b>ID</b></td> <td><b>Product</b></td> </tr> <tr> <td rowspan="18" style="vertical-align: top;">VM</td> <td><i>qemu</i></td> <td>QEMU software virtualization, without KVM</td> </tr> <tr> <td><i>kvm</i></td> <td>Linux KVM kernel virtual machine, in combination with QEMU. Not used for other virtualizers using the KVM interfaces, such as Oracle VirtualBox or Amazon EC2 Nitro, see below.</td> </tr> <tr> <td><i>amazon</i></td> <td>Amazon EC2 Nitro using Linux KVM</td> </tr> <tr> <td><i>zvm</i></td> <td>s390 z/VM</td> </tr> <tr> <td><i>vmware</i></td> <td>VMware Workstation or Server, and related products</td> </tr> <tr> <td><i>microsoft</i></td> <td>Hyper-V, also known as Viridian or Windows Server Virtualization</td> </tr> <tr> <td><i>oracle</i></td> <td>Oracle VM VirtualBox (historically marketed by innotek and Sun Microsystems), for legacy and KVM hypervisor</td> </tr> <tr> <td><i>powervm</i></td> <td>IBM PowerVM hypervisor — comes as firmware with some IBM POWER servers</td> </tr> <tr> <td><i>xen</i></td> <td>Xen hypervisor (only domU, not dom0)</td> </tr> <tr> <td><i>bochs</i></td> <td>Bochs Emulator</td> </tr> <tr> <td><i>uml</i></td> <td>User-mode Linux</td> </tr> <tr> <td><i>parallels</i></td> <td>Parallels Desktop, Parallels Server</td> </tr> <tr> <td><i>bhyve</i></td> <td>bhyve, FreeBSD hypervisor</td> </tr> <tr> <td><i>qnx</i></td> <td>QNX hypervisor</td> </tr> <tr> <td><i>acrn</i></td> <td><b>ACRN hypervisor</b>[1]</td> </tr> <tr> <td><i>apple</i></td> <td><b>Apple virtualization framework</b>[2]</td> </tr> <tr> <td><i>sre</i></td> <td><b>LMHS SRE hypervisor</b>[3]</td> </tr> <tr> <td><i>google</i></td> <td><b>Google Compute Engine</b>[4]</td> </tr> <tr> <td rowspan="10" style="vertical-align: top;">Container</td> <td><i>openvz</i></td> <td>OpenVZ/Virtuozzo</td> </tr> <tr> <td><i>lxc</i></td> <td>Linux container implementation by LXC</td> </tr> <tr> <td><i>lxc-libvirt</i></td> <td>Linux container implementation by libvirt</td> </tr> <tr> <td><i>systemd-nspawn</i></td> <td>systemd's minimal container implementation, see <b><a href="/docs/linux/man/1-systemd-nspawn/">systemd-nspawn</a></b>(1)</td> </tr> <tr> <td><i>docker</i></td> <td>Docker container manager</td> </tr> <tr> <td><i>podman</i></td> <td><b>Podman</b>[5] container manager</td> </tr> <tr> <td><i>rkt</i></td> <td>rkt app container runtime</td> </tr> <tr> <td><i>wsl</i></td> <td><b>Windows Subsystem for Linux</b>[6]</td> </tr> <tr> <td><i>proot</i></td> <td><b>proot</b>[7] userspace chroot/bind mount emulation</td> </tr> <tr> <td><i>pouch</i></td> <td><b>Pouch</b>[8] Container Engine</td> </tr>
</table>

<p>If multiple virtualization solutions are used, only the &quot;innermost&quot; is detected and identified. That means if both machine and container virtualization are used in conjunction, only the latter will be identified (unless <br/> <b>--vm</b> is passed).</p>
<p>Windows Subsystem for Linux is not a Linux container, but an environment for running Linux userspace applications on top of the Windows kernel using a Linux-compatible interface. WSL is categorized as a container for practical purposes. Multiple WSL environments share the same kernel and services should generally behave like when being run in a container.</p>
<p>When executed with <b>--cvm</b>, instead of printing the virtualization technology, it will display the confidential virtual machine technology, if any. The following technologies are currently identified:</p>
<p><b>Table 2. Known confidential virtualization technologies</b></p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Arch</b></td> <td><b>ID</b></td> <td><b>Technology</b></td> </tr> <tr> <td rowspan="4" style="vertical-align: top;">x86_64</td> <td><i>sev</i></td> <td>AMD Secure Encrypted Virtualization</td> </tr> <tr> <td><i>sev-es</i></td> <td>AMD Secure Encrypted Virtualization - Encrypted State</td> </tr> <tr> <td><i>sev-snp</i></td> <td>AMD Secure Encrypted Virtualization - Secure Nested Paging</td> </tr> <tr> <td><i>tdx</i></td> <td>Intel Trust Domain Extensions</td> </tr> <tr> <td>s390x</td> <td><i>protvirt</i></td> <td>IBM Protected Virtualization (Secure Execution)</td> </tr> <tr> <td>arm64</td> <td><i>cca</i></td> <td>Arm Confidential Compute Architecture</td> </tr>
</table>
 <h2>OPTIONS</h2>
<p>The following options are understood: <br/>
</p>
<p><b>-c</b>, <b>--container</b></p>
<p>Only detects container virtualization (i.e. shared kernel virtualization).</p>
<p><b>-v</b>, <b>--vm</b></p>
<p>Only detects hardware virtualization.</p>
<p><b>-r</b>, <b>--chroot</b></p>
<p>Detect whether invoked in a <b><a href="/docs/linux/man/2-chroot/">chroot</a></b>(2) environment. In this mode, no output is written, but the return value indicates whether the process was invoked in a <b>chroot()</b> environment or not.</p><p>Added in version 228.</p> <p><b>--private-users</b></p>
<p>Detect whether invoked in a user namespace. In this mode, no output is written, but the return value indicates whether the process was invoked inside of a user namespace or not. See <b><a href="/docs/linux/man/7-user_namespaces/">user_namespaces</a></b>(7) for more information.</p><p>Added in version 232.</p> <p><b>--cvm</b></p>
<p>Detect whether invoked in a confidential virtual machine. The result of this detection may be used to disable features that should not be used in confidential VMs. It must not be used to release security sensitive information. The latter must only be released after attestation of the confidential environment.</p><p>Added in version 254.</p> <p><b>-q</b>, <b>--quiet</b></p>
<p>Suppress output of the virtualization technology identifier.</p>
<p><b>--list</b></p>
<p>Output all currently known and detectable container and VM environments.</p><p>Added in version 239.</p> <p><b>--list-cvm</b></p>
<p>Output all currently known and detectable confidential virtualization technologies.</p><p>Added in version 254.</p> <p><b>-h</b>, <b>--help</b></p>
<p>Print a short help text and exit.</p>
<p><b>--version</b></p>
<p>Print a short version string and exit.</p> <h2>EXIT STATUS</h2>
<p>If a virtualization technology is detected, 0 is returned, a non-zero code otherwise.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/1-systemd-nspawn/">systemd-nspawn</a></b>(1), <b><a href="/docs/linux/man/2-chroot/">chroot</a></b>(2), <b><a href="/docs/linux/man/7-namespaces/">namespaces</a></b>(7)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>ACRN hypervisor</dd>
</dl>
<p>https://projectacrn.org</p>
<dl> 
<dt> 2.</dt> 
<dd>Apple virtualization framework</dd>
</dl>
<p>https://developer.apple.com/documentation/virtualization</p>
<dl> 
<dt> 3.</dt> 
<dd>LMHS SRE hypervisor</dd>
</dl>
<p>https://www.lockheedmartin.com/en-us/products/Hardened-Security-for-Intel-Processors.html</p>
<dl> 
<dt> 4.</dt> 
<dd>Google Compute Engine</dd>
</dl>
<p>https://cloud.google.com/compute</p>
<dl> 
<dt> 5.</dt> 
<dd>Podman</dd>
</dl>
<p>https://podman.io</p>
<dl> 
<dt> 6.</dt> 
<dd>Windows Subsystem for Linux</dd>
</dl>
<p>https://docs.microsoft.com/en-us/windows/wsl/about</p>
<dl> 
<dt> 7.</dt> 
<dd>proot</dd>
</dl>
<p>https://proot-me.github.io/</p>
<dl> 
<dt> 8.</dt> 
<dd>Pouch</dd>
</dl>
<p>https://github.com/alibaba/pouch</p>
