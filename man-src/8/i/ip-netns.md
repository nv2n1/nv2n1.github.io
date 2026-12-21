---
title: "ip-netns(8)"
name: "ip-netns"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ip-netns/"
description: "ip-netns – process network namespace management"
---

<p>ip-netns – process network namespace management</p> <h2>SYNOPSIS</h2>
<p>ip [ OPTIONS ] netns { COMMAND | help }</p><p>ip netns [ list ]</p><p>ip netns add NETNSNAME</p><p>ip netns attach NETNSNAME PID</p><p>ip [-all] netns del [ NETNSNAME ]</p><p>ip netns set NETNSNAME NETNSID</p><p>NETNSID := auto | POSITIVE-INT</p><p>ip netns identify [ PID ]</p><p>ip netns pids NETNSNAME</p><p>ip [-all] netns exec [ NETNSNAME ] command...</p><p>ip netns monitor</p><p>ip netns list-id [ target-nsid POSITIVE-INT ] [ nsid POSITIVE-INT ]</p><h2>DESCRIPTION</h2>
<p>A network namespace is logically another copy of the network stack, with its own routes, firewall rules, and network devices.</p>
<p>By default a process inherits its network namespace from its parent. Initially all the processes share the same default network namespace from the init process.</p>
<p>By convention a named network namespace is an object at <b>/run/netns/</b>NAME that can be opened. The file descriptor resulting from opening <b>/run/netns/</b>NAME refers to the specified network namespace. Holding that file descriptor open keeps the network namespace alive. The file descriptor can be used with the <b><a href="/docs/linux/man/2-setns/">setns</a>(2)</b> system call to change the network namespace associated with a task.</p>
<p>For applications that are aware of network namespaces, the convention is to look for global network configuration files first in <b>/etc/netns/</b>NAME<b>/</b> then in <b>/etc/</b>. For example, if you want a different version of <b>/etc/resolv.conf</b> for a network namespace used to isolate your vpn you would name it <b>/etc/netns/myvpn/resolv.conf.</b></p>
<p><b>ip netns exec</b> automates handling of this configuration, file convention for network namespace unaware applications, by creating a mount namespace and bind mounting all of the per network namespace configure files into their traditional location in /etc.</p>

<dl> 
<dt><b>ip netns list - show all of the named network namespaces</b></dt> 
<dd> <p>This command displays all of the network namespaces in /run/netns</p>  </dd> 
<dt><b>ip netns add NAME - create a new named network namespace</b></dt> 
<dd> <p>If NAME is available in /run/netns this command creates a new network namespace and assigns NAME.</p>  </dd> 
<dt><b>ip netns attach NAME PID - assign a name to the network namespace of the process</b></dt> 
<dd> <p>If NAME is available in /run/netns this command attaches the network namespace of the process PID to NAME as if it were created with ip netns.</p>  </dd> 
<dt><b>ip [-all] netns delete [ NAME ] - delete the name of a network namespace(s)</b></dt> 
<dd> <p>If NAME is present in /run/netns it is umounted and the mount point is removed. If this is the last user of the network namespace the network namespace will be freed and all physical devices will be moved to the default one, otherwise the network namespace persists until it has no more users. ip netns delete may fail if the mount point is in use in another mount namespace.</p> <p>If <b>-all</b> option was specified then all the network namespace names will be removed.</p> <p>It is possible to lose the physical device when it was moved to netns and then this netns was deleted with a running process:</p>  </dd>
</dl>
<p>$ ip netns add net0</p>
<p>$ ip link set dev eth0 netns net0</p>
<p>$ ip netns exec net0 SOME_PROCESS_IN_BACKGROUND</p>
<p>$ ip netns del net0</p>

<p>and eth0 will appear in the default netns only after SOME_PROCESS_IN_BACKGROUND will exit or will be killed. To prevent this the processes running in net0 should be killed before deleting the netns:</p> <p>$ ip netns pids net0 | xargs kill</p>
<p>$ ip netns del net0</p>

<dl> 
<dt><b>ip netns set NAME NETNSID - assign an id to a peer network namespace</b></dt> 
<dd> <p>This command assigns a id to a peer network namespace. This id is valid only in the current network namespace. If the keyword &quot;auto&quot; is specified an available nsid will be chosen. This id will be used by the kernel in some netlink messages. If no id is assigned when the kernel needs it, it will be automatically assigned by the kernel. Once it is assigned, it's not possible to change it.</p>  </dd> 
<dt><b>ip netns identify [PID] - Report network namespaces names for process</b></dt> 
<dd> <p>This command walks through /run/netns and finds all the network namespace names for network namespace of the specified process, if PID is not specified then the current process will be used.</p>  </dd> 
<dt><b>ip netns pids NAME - Report processes in the named network namespace</b></dt> 
<dd> <p>This command walks through proc and finds all of the process who have the named network namespace as their primary network namespace.</p>  </dd> 
<dt><b>ip [-all] netns exec [ NAME ] cmd ... - Run cmd in the named network namespace</b></dt> 
<dd> <p>This command allows applications that are network namespace unaware to be run in something other than the default network namespace with all of the configuration for the specified network namespace appearing in the customary global locations. A network namespace and bind mounts are used to move files from their network namespace specific location to their default locations without affecting other processes.</p> <p>If <b>-all</b> option was specified then <b>cmd</b> will be executed synchronously on the each named network namespace even if <b>cmd</b> fails on some of them. Network namespace name is printed on each <b>cmd</b> executing.</p>  </dd> 
<dt><b>ip netns monitor - Report as network namespace names are added and deleted</b></dt> 
<dd> <p>This command watches network namespace name addition and deletion events and prints a line for each event it sees.</p>  </dd> 
<dt><b>ip netns list-id [target-nsid POSITIVE-INT] [nsid POSITIVE-INT] - list network namespace ids (nsid)</b></dt> 
<dd> <p>Network namespace ids are used to identify a peer network namespace. This command displays nsids of the current network namespace and provides the corresponding iproute2 netns name (from /run/netns) if any.</p> <p>The <b>target-nsid</b> option enables to display nsids of the specified network namespace instead of the current network namespace. This <b>target-nsid</b> is a nsid from the current network namespace.</p> <p>The <b>nsid</b> option enables to display only this nsid. It is a nsid from the current network namespace. In combination with the <b>target-nsid</b> option, it enables to convert a specific nsid from the current network namespace to a nsid of the <b>target-nsid</b> network namespace.</p>  </dd>
</dl> <h2>EXAMPLES</h2>
<p>ip netns list</p>
<p>Shows the list of current named network namespaces</p>
<p>ip netns add vpn</p>
<p>Creates a network namespace and names it vpn</p>
<p>ip netns exec vpn ip link set lo up</p>
<p>Bring up the loopback interface in the vpn network namespace.</p>
<p>ip netns add foo <br/> ip netns add bar <br/> ip netns set foo 12 <br/> ip netns set bar 13 <br/> ip -n foo netns set foo 22 <br/> ip -n foo netns set bar 23 <br/> ip -n bar netns set foo 32 <br/> ip -n bar netns set bar 33 <br/> ip netns list-id target-nsid 12</p>
<p>Shows the list of nsids from the network namespace foo.</p><p>ip netns list-id target-nsid 12 nsid 13</p><p>Get nsid of bar from the network namespace foo (result is 23).</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-ip/">ip</a></b>(8)</p>
 <h2>AUTHOR</h2>
<p>Original Manpage by Eric W. Biederman <br/> Manpage revised by Nicolas Dichtel &lt;nicolas.dichtel@6wind.com&gt;</p>
