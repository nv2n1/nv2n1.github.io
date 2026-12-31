---

title: "virt-what(1)"
name: "virt-what"
section: "1"
letter: "v"
url: "/docs/linux/man/1-virt-what/"
description: "virt-what – detect if we are running in a virtual machine"
---

<p>virt-what – detect if we are running in a virtual machine</p> <h2>SUMMARY</h2>
<p>virt-what [options]</p> <h2>DESCRIPTION</h2>
<p>&quot;virt-what&quot; is a shell script which can be used to detect if the program is running in a virtual machine.</p>
<p>The program prints out a list of &quot;facts&quot; about the virtual machine, derived from heuristics. One fact is printed per line.</p>
<p>If nothing is printed and the script exits with code 0 (no error), then it can mean <i>either</i> that the program is running on bare-metal <i>or</i> the program is running inside a type of virtual machine which we don't know about or cannot detect.</p> <h2>FACTS</h2>
<dl> 
<dt><b>alibaba_cloud</b></dt> 
 
<dt><b>alibaba_cloud-ebm</b></dt> 
<dd>This is a cloud computing service based on Alibaba Cloud. <p>Status: contributed by Weisson.</p> </dd> 
<dt><b>aws</b></dt> 
<dd>Amazon Web Services. <p>Note that virt-what will print this fact for baremetal AWS instances, which you might not consider to be true virtualization. In this case other facts (eg. &quot;kvm&quot; or &quot;xen&quot;) would <i>not</i> be present.</p> <p>Status: contributed by Qi Guo, Vitaly Kuznetsov, confirmed by RWMJ.</p> </dd> 
<dt><b>bhyve</b></dt> 
<dd>This is a bhyve (FreeBSD hypervisor) guest. <p>Status: contributed by Leonardo Brondani Schenkel.</p> </dd> 
<dt><b>crio</b></dt> 
<dd>The guest is running in a CRI-O container. <p>Status: suggested by Alessandro Taufer, confirmed by RWMJ &amp; Xiaodai Wang</p> </dd> 
<dt><b>docker</b></dt> 
<dd>This is a Docker container. <p>Status: confirmed by Charles Nguyen</p> </dd> 
<dt><b>google_cloud</b></dt> 
<dd>This is running on Google Cloud Platform / Google Compute Engine. <p>Status: confirmed by RWMJ</p> </dd> 
<dt><b>hyperv</b></dt> 
<dd>This is Microsoft Hyper-V hypervisor. <p>Status: confirmed by RWMJ</p> </dd> 
<dt><b>ibm_power-kvm</b></dt> 
<dd>This is an IBM POWER KVM guest. <p>Status: contributed by Adrian Likins.</p> </dd> 
<dt><b>ibm_power-lpar_shared</b></dt> 
 
<dt><b>ibm_power-lpar_dedicated</b></dt> 
<dd>This is an IBM POWER LPAR (hardware partition) in either shared or dedicated mode. <p>Status: contributed by Adrian Likins.</p> </dd> 
<dt><b>ibm_systemz</b></dt> 
<dd>This is an IBM SystemZ (or other S/390) hardware partitioning system. Additional facts listed below may also be printed.</dd> 
<dt><b>ibm_systemz-direct</b></dt> 
<dd>This is Linux running directly on an IBM SystemZ hardware partitioning system. <p>This is expected to be a highly unusual configuration - if you see this result you should treat it with suspicion.</p> <p>Status: not confirmed</p> </dd> 
<dt><b>ibm_systemz-lpar</b></dt> 
<dd>This is Linux running directly on an LPAR on an IBM SystemZ hardware partitioning system. <p>Status: confirmed by Thomas Huth</p> </dd> 
<dt><b>ibm_systemz-zvm</b></dt> 
<dd>This is a z/VM guest running in an LPAR on an IBM SystemZ hardware partitioning system. <p>Status: confirmed by RWMJ using a Fedora guest running in z/VM</p> </dd> 
<dt><b>ibm_systemz-kvm</b></dt> 
<dd>This is a KVM guest running on an IBM System Z hardware system. <p>Status: contributed by Thomas Huth</p> </dd> 
<dt><b>illumos-lx</b></dt> 
<dd>The guest is running on Illumos with a Linux syscall emulation layer. <p>Status: contributed by Steve Mokris</p> </dd> 
<dt><b>ldoms</b></dt> 
<dd>The guest appears to be running on a Linux SPARC system with Oracle VM Server for SPARC (Logical Domains) support. <p>Status: contributed by Darren Kenny</p> </dd> 
<dt><b>ldoms-control</b></dt> 
<dd>The is the Oracle VM Server for SPARC (Logical Domains) control domain. <p>Status: contributed by Darren Kenny</p> </dd> 
<dt><b>ldoms-guest</b></dt> 
<dd>The is the Oracle VM Server for SPARC (Logical Domains) guest domain. <p>Status: contributed by Darren Kenny</p> </dd> 
<dt><b>ldoms-io</b></dt> 
<dd>The is the Oracle VM Server for SPARC (Logical Domains) I/O domain. <p>Status: contributed by Darren Kenny</p> </dd> 
<dt><b>ldoms-root</b></dt> 
<dd>The is the Oracle VM Server for SPARC (Logical Domains) Root domain. <p>Status: contributed by Darren Kenny</p> </dd> 
<dt><b>linux_vserver</b></dt> 
<dd>This is printed for backwards compatibility with older virt-what which could not distinguish between a Linux VServer container guest and host.</dd> 
<dt><b>linux_vserver-guest</b></dt> 
<dd>This process is running in a Linux VServer container. <p>Status: contributed by Barış Metin</p> </dd> 
<dt><b>linux_vserver-host</b></dt> 
<dd>This process is running as the Linux VServer host (VxID 0). <p>Status: contributed by Barış Metin and Elan Ruusamäe</p> </dd> 
<dt><b>lxc</b></dt> 
<dd>This process is running in a Linux LXC container. <p>Status: contributed by Marc Fournier</p> </dd> 
<dt><b>kvm</b></dt> 
<dd>This guest is running on the KVM hypervisor using hardware acceleration. <p>Note that if the hypervisor is using software acceleration you should <i>not</i> see this, but should see the &quot;qemu&quot; fact instead.</p> <p>Status: confirmed by RWMJ.</p> </dd> 
<dt><b>lkvm</b></dt> 
<dd>This guest is running on the KVM hypervisor using hardware acceleration, and the userspace component of the hypervisor is lkvm (a.k.a kvmtool). <p>Status: contributed by Andrew Jones</p> </dd> 
<dt><b>nutanix_ahv</b></dt> 
<dd>The guest is running inside Nutanix Acropolis Hypervisor (AHV). <p>Status: confirmed by RWMJ.</p> </dd> 
<dt><b>oci</b></dt> 
<dd>The guest is running in an OCI container. <p>Status: contributed by Alessandro Valentini, confirmed by RWMJ</p> </dd> 
<dt><b>openvz</b></dt> 
<dd>The guest appears to be running inside an OpenVZ or Virtuozzo container. <p>Status: contributed by Evgeniy Sokolov</p> </dd> 
<dt><b>ovirt</b></dt> 
<dd>The guest is running on an oVirt node. (See also &quot;rhev&quot; below). <p>Status: contributed by RWMJ, not confirmed</p> </dd> 
<dt><b>parallels</b></dt> 
<dd>The guest is running inside Parallels Virtual Platform (Parallels Desktop, Parallels Server). <p>Status: contributed by Justin Clift</p> </dd> 
<dt><b>podman</b></dt> 
<dd>This is a Podman container. (See also &quot;oci&quot; above.) <p>Status: contributed by Jordan Webb</p> </dd> 
<dt><b>powervm_lx86</b></dt> 
<dd>The guest is running inside IBM PowerVM Lx86 Linux/x86 emulator. <p>Status: data originally supplied by Jeffrey Scheel, confirmed by Yufang Zhang and RWMJ</p> </dd> 
<dt><b>qemu</b></dt> 
<dd>This is QEMU hypervisor using software emulation. <p>Note that for KVM (hardware accelerated) guests you should <i>not</i> see this.</p> <p>Status: confirmed by RWMJ.</p> </dd> 
<dt><b>rhev</b></dt> 
<dd>The guest is running on a Red Hat Enterprise Virtualization (RHEV) node. <p>Status: confirmed by RWMJ</p> </dd> 
<dt><b>redhat</b></dt> 
<dd>The guest is running on the Red Hat hypervisor. <p>Status: confirmed by RWMJ</p> </dd> 
<dt><b>uml</b></dt> 
<dd>This is a User-Mode Linux (UML) guest. <p>Status: contributed by Laurent Léonard</p> </dd> 
<dt><b>upcloud</b></dt> 
<dd>This is running on UpCloud. <p>Status: contributed by Ville Skyttä</p> </dd> 
<dt><b>virt</b></dt> 
<dd>Some sort of virtualization appears to be present, but we are not sure what it is. In some very rare corner cases where we know that virtualization is hard to detect, we will try a timing attack to see if certain machine instructions are running much more slowly than they should be, which would indicate virtualization. In this case, the generic fact &quot;virt&quot; is printed.</dd> 
<dt><b>virtage</b></dt> 
<dd>This is Hitachi Virtualization Manager (HVM) Virtage hardware partitioning system. <p>Status: data supplied by Bhavna Sarathy, not confirmed</p> </dd> 
<dt><b>virtualbox</b></dt> 
<dd>This is a VirtualBox guest. <p>Status: contributed by Laurent Léonard</p> </dd> 
<dt><b>virtualpc</b></dt> 
<dd>The guest appears to be running on Microsoft VirtualPC. <p>Status: not confirmed</p> </dd> 
<dt><b>vmm</b></dt> 
<dd>This is a vmm (OpenBSD hypervisor) guest. <p>Status: contributed by Jasper Lievisse Adriaanse.</p> </dd> 
<dt><b>vmware</b></dt> 
<dd>The guest appears to be running on VMware hypervisor. <p>Status: confirmed by RWMJ</p> </dd> 
<dt><b>xen</b></dt> 
<dd>The guest appears to be running on Xen hypervisor. <p>Status: confirmed by RWMJ</p> </dd> 
<dt><b>xen-dom0</b></dt> 
<dd>This is the Xen dom0 (privileged domain). <p>Status: confirmed by RWMJ</p> </dd> 
<dt><b>xen-domU</b></dt> 
<dd>This is a Xen domU (paravirtualized guest domain). <p>Status: confirmed by RWMJ</p> </dd> 
<dt><b>xen-hvm</b></dt> 
<dd>This is a Xen guest fully virtualized (HVM). <p>Status: confirmed by RWMJ</p> </dd>
</dl> <h2>EXIT STATUS</h2>
<p>Programs that use or wrap &quot;virt-what&quot; should check that the exit status is 0 before they attempt to parse the output of the command.</p>
<p>A non-zero exit status indicates some error, for example, an unrecognized command line argument. If the exit status is non-zero then the output &quot;facts&quot; (if any were printed) cannot be guaranteed and should be ignored.</p>
<p>The exit status does <i>not</i> have anything to do with whether the program is running on baremetal or under virtualization, nor with whether &quot;virt-what&quot; managed detection &quot;correctly&quot; (which is basically unknowable given the large variety of virtualization systems out there and that some systems deliberately emulate others).</p> <h2>RUNNING VIRT-WHAT FROM OTHER PROGRAMS</h2>
<p>&quot;virt-what&quot; is designed so that you can easily run it from other programs or wrap it up in a library.</p>
<p>Your program should check the exit status (see the section above).</p>
<p>Some programming languages (notably Python: issue 1652) erroneously mask the &quot;SIGPIPE&quot; signal and do not restore it when executing subprocesses. &quot;virt-what&quot; is a shell script and some shell commands do not work correctly when you do this. You may see warnings from &quot;virt-what&quot; similar to this:</p>

<pre> echo: write error: Broken pipe
</pre>
<p>The solution is to set the &quot;SIGPIPE&quot; signal handler back to &quot;SIG_DFL&quot; before running &quot;virt-what&quot;.</p> <h2>IMPORTANT NOTE</h2>
<p>Most of the time, using this program is the <i>wrong</i> thing to do. Instead you should detect the specific features you actually want to use. (As an example, if you wanted to issue Xen hypervisor commands you would look for the &quot;/proc/xen/privcmd&quot; file).</p>
<p>However people keep asking for this, so we provide it. There are a few legitimate uses:</p>
<dl> 
<dt>Bug reporting tool</dt> 
<dd>If you think that virtualization could affect how your program runs, then you might use &quot;virt-what&quot; to report this in a bug reporting tool.</dd> 
<dt>Status display and monitoring tools</dt> 
<dd>You might include this information in status and monitoring programs.</dd> 
<dt>System tuning (sometimes)</dt> 
<dd>You might use this program to tune an operating system so it runs better as a virtual machine of a particular hypervisor. However if installing paravirtualized drivers, it's better to check for the specific features your drivers need (eg. for the presence of PCI devices).</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>virt-what-cvm</b>(1), &lt;http://people.redhat.com/~rjones/virt-what/&gt;, &lt;http://www.vmware.com/&gt;, &lt;http://www.microsoft.com/windows/products/winfamily/virtualpc&gt;, &lt;http://xensource.com/&gt;, &lt;http://bellard.org/qemu/&gt;, &lt;http://kvm.qumranet.com/&gt;, &lt;http://openvz.org/&gt;</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones &lt;rjones @ redhat . com&gt;</p> <h2>COPYRIGHT</h2>
<p>(C) Copyright 2008-2024 Red Hat Inc., &lt;http://people.redhat.com/~rjones/virt-what/&gt;</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 675 Mass Ave, Cambridge, MA 02139, USA.</p> <h2>REPORTING BUGS</h2>
<p>Bugs can be viewed on the Red Hat Bugzilla page: &lt;https://bugzilla.redhat.com/&gt;.</p>
<p>If you find a bug in virt-what, please follow these steps to report it:</p>
<dl> 
<dt>1. Check for existing bug reports</dt> 
<dd>Go to &lt;https://bugzilla.redhat.com/&gt; and search for similar bugs. Someone may already have reported the same bug, and they may even have fixed it.</dd> 
<dt>2. Capture debug and error messages</dt> 
<dd>Run  <pre> virt-what &gt; virt-what.log 2&gt;&amp;1
    </pre> <p>and keep <i>virt-what.log</i>. It may contain error messages which you should submit with your bug report.</p> </dd> 
<dt>3. Get version of virt-what.</dt> 
<dd>Run  <pre> virt-what --version
    </pre> </dd> 
<dt>4. Submit a bug report.</dt> 
<dd>Go to &lt;https://bugzilla.redhat.com/&gt; and enter a new bug. Please describe the problem in as much detail as possible. <p>Remember to include the version numbers (step 3) and the debug messages file (step 2) and as much other detail as possible.</p> </dd> 
<dt>5. Assign the bug to rjones @ redhat.com</dt> 
<dd>Assign or reassign the bug to <b>rjones @ redhat.com</b> (without the spaces). You can also send me an email with the bug number if you want a faster response.</dd>
</dl>
