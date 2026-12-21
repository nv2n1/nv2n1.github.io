---
title: "ip-vrf(8)"
name: "ip-vrf"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ip-vrf/"
description: "ip-vrf – run a command against a vrf"
---

<p>ip-vrf – run a command against a vrf</p> <h2>SYNOPSIS</h2>
<p>ip vrf { COMMAND | help }</p><p>ip vrf show [ NAME ]</p><p>ip vrf identify [ PID ]</p><p>ip vrf pids NAME</p><p>ip vrf exec [ NAME ] command...</p><h2>DESCRIPTION</h2>
<p>A VRF provides traffic isolation at layer 3 for routing, similar to how a VLAN is used to isolate traffic at layer 2. Fundamentally, a VRF is a separate routing table. Network devices are associated with a VRF by enslaving the device to the VRF. At that point network addresses assigned to the device are local to the VRF with host and connected routes moved to the table associated with the VRF.</p>
<p>A process can specify a VRF using several APIs -- binding the socket to the VRF device using SO_BINDTODEVICE, setting the VRF association using IP_UNICAST_IF or IPV6_UNICAST_IF, or specifying the VRF for a specific message using IP_PKTINFO or IPV6_PKTINFO.</p>
<p>By default a process is not bound to any VRF. An association can be set explicitly by making the program use one of the APIs mentioned above or implicitly using a helper to set SO_BINDTODEVICE for all IPv4 and IPv6 sockets (AF_INET and AF_INET6) when the socket is created. This ip-vrf command is a helper to run a command against a specific VRF with the VRF association inherited parent to child.</p>

<dl> 
<dt><b>ip vrf show [ NAME ] - Show all configured VRF</b></dt> 
<dd> <p>This command lists all VRF and their corresponding table ids. If NAME is given, then only that VRF and table id is shown. The latter command is useful for scripting where the table id for a VRF is needed.</p>  </dd> 
<dt><b>ip vrf exec [ NAME ] cmd ... - Run cmd against the named VRF</b></dt> 
<dd> <p>This command allows applications that are VRF unaware to be run against a VRF other than the default VRF (main table). A command can be run against the default VRF by passing the &quot;default&quot; as the VRF name. This is useful if the current shell is associated with another VRF (e.g, Management VRF).</p> <p>This command requires the system to be booted with cgroup v2 (e.g. with systemd, add systemd.unified_cgroup_hierarchy=1 to the kernel command line).</p> <p>This command also requires to be run as root. Alternatively it can be run by an unprivileged user if the following <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7) are given:</p>  </dd>
</dl> <dl> 
<dt><b>CAP_BPF</b></dt> 
<dd>To load the BPF program.</dd> 
<dt><b>CAP_NET_ADMIN</b></dt> 
<dd>To set the socket into the cgroup.</dd> 
<dt><b>CAP_DAC_OVERRIDE</b></dt> 
<dd>To create the cgroup subdir in /sys.</dd>
<dd>If these capabilities are added and if <b><a href="/docs/linux/man/8-ip/">ip</a></b>(8) is built with <b><a href="/docs/linux/man/3-libcap/">libcap</a></b>(3) then these capabilities will be dropped before <b>cmd</b> is executed by <b>ip vrf exec.</b> For every other unprivileged invocation of <b><a href="/docs/linux/man/8-ip/">ip</a></b>(8) all capabilities will be dropped. <p><b>NOTE:</b> capabilities will <b>NOT</b> be dropped if <b>CAP_NET_ADMIN</b> is set to <b>INHERITABLE</b> to avoid breaking programs with ambient capabilities that call ip.</p>  </dd></dl>
<dl> 
<dt><b>ip vrf identify [PID] - Report VRF association for process</b></dt> 
<dd> <p>This command shows the VRF association of the specified process. If PID is not specified then the id of the current process is used.</p>  </dd> 
<dt><b>ip vrf pids NAME - Report processes associated with the named VRF</b></dt> 
<dd> <p>This command shows all process ids that are associated with the given VRF.</p>  </dd>
</dl> <h2>CAVEATS</h2>
<p>This command requires a kernel compiled with CGROUPS and CGROUP_BPF enabled.</p>
<p>The VRF helper *only* affects network layer sockets.</p>
 <h2>EXAMPLES</h2>
<p>ip vrf exec red ssh 10.100.1.254</p>
<p>Executes ssh to 10.100.1.254 against the VRF red table.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-ip/">ip</a></b>(8), <b><a href="/docs/linux/man/8-ip-link/">ip-link</a></b>(8), <b><a href="/docs/linux/man/8-ip-address/">ip-address</a></b>(8), <b><a href="/docs/linux/man/8-ip-route/">ip-route</a></b>(8), <b>ip-neighbor</b>(8)</p>
 <h2>AUTHOR</h2>
<p>Original Manpage by David Ahern</p>
