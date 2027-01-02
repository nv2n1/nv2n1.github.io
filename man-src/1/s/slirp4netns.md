---
title: "slirp4netns(1)"
name: "slirp4netns"
section: "1"
letter: "s"
url: "/docs/linux/man/1-slirp4netns/"
description: "slirp4netns – User-mode networking for unprivileged network namespaces"
---

<p>slirp4netns – User-mode networking for unprivileged network namespaces</p>

 <h2>SYNOPSIS</h2>
<pre><code>slirp4netns [OPTION]... PID|PATH|FD [TAPNAME]</code></pre><h2>DESCRIPTION</h2>
<p>slirp4netns provides user-mode networking (&quot;slirp&quot;) for network namespaces.</p>

<p>Unlike <b><a href="/docs/linux/man/4-veth/">veth</a>(4)</b>, slirp4netns does not require the root privileges on the host.</p>

<p>Default configuration:</p>
 <ul> <li>MTU: 1500</li> <li>CIDR: 10.0.2.0/24</li> <li>Gateway/Host: 10.0.2.2 (network address + 2)</li> <li>DNS: 10.0.2.3 (network address + 3)</li> <li>DHCP begin: 10.0.2.15 (network address + 15)</li> <li>DHCP end: 10.0.2.30 (network address + 30)</li> <li>IPv6 CIDR: fd00::/64</li> <li>IPv6 Gateway/Host: fd00::2</li> <li>IPv6 DNS: fd00::3  </li>
</ul> 
 <h2>OPTIONS</h2>
<p><b>-c</b>, <b>--configure</b> bring up the TAP interface. IP will be set to 10.0.2.100 (network address + 100) by default. IPv6 will be set to a random address. Starting with v0.4.0, the loopback interface (<b>lo</b>) is brought up as well.</p>

<p><b>-e</b>, <b>--exit-fd=FD</b> specify the FD for terminating slirp4netns. When the FD is specified, slirp4netns exits when a <b><a href="/docs/linux/man/2-poll/">poll</a>(2)</b> event happens on the FD.</p>

<p><b>-r</b>, <b>--ready-fd=FD</b> specify the FD to write to when the initialization steps are finished. When the FD is specified, slirp4netns writes <b>&quot;1&quot;</b> to the FD and close the FD. Prior to v0.4.0, the FD was written after the network configuration (<b>-c</b>) but before the API socket configuration (<b>-a</b>).</p>

<p><b>-m</b>, <b>--mtu=MTU</b> (since v0.2.0) specify MTU (max=65521).</p>

<p><b>-6</b>, <b>--enable-ipv6</b> (since v0.2.0, EXPERIMENTAL) enable IPv6</p>

<p><b>-a</b>, <b>--api-socket</b> (since v0.3.0) API socket path</p>

<p><b>--cidr</b> (since v0.3.0) specify CIDR, e.g. 10.0.2.0/24</p>

<p><b>--disable-host-loopback</b> (since v0.3.0) prohibit connecting to 127.0.0.1:* on the host namespace</p>

<p><b>--netns-type=TYPE</b> (since v0.4.0) specify network namespace type ([path|pid|tapfd], default=pid)</p>
<p>If the namespace type is tapfd, the first positional argument is expected to be an inherited file descriptor that corresponds to a <b>/dev/net/tun</b> connection. This conflicts with <b>--configure</b> and a <b>TAPNAME</b> is ignored.</p>

<p><b>--userns-path=PATH</b> (since v0.4.0) specify user namespace path</p>

<p><b>--enable-sandbox</b> (since v0.4.0) enter the user namespace and create a new mount namespace where only /etc and /run are mounted from the host.</p>

<p>Requires <b>/etc/resolv.conf</b> not to be a symlink to a file outside /etc and /run.</p>

<p>When running as the root, the process does not enter the user namespace but all the capabilities except <b>CAP_NET_BIND_SERVICE</b> are dropped.</p>

<p><b>--enable-seccomp</b> (since v0.4.0, EXPERIMENTAL) enable <b><a href="/docs/linux/man/2-seccomp/">seccomp</a>(2)</b> to limit syscalls. Typically used in conjunction with <b>--enable-sandbox</b>.</p>

<p><b>--outbound-addr=IPv4</b> (since v1.1.0, EXPERIMENTAL) specify outbound ipv4 address slirp should bind to</p>

<p><b>--outbound-addr=INTERFACE</b> (since v1.1.0, EXPERIMENTAL) specify outbound interface slirp should bind to (ipv4 traffic only)</p>

<p><b>--outbound-addr=IPv6</b> (since v1.1.0, EXPERIMENTAL) specify outbound ipv6 address slirp should bind to</p>

<p><b>--outbound-addr6=INTERFACE</b> (since v1.1.0, EXPERIMENTAL) specify outbound interface slirp should bind to (ipv6 traffic only)</p>

<p><b>--disable-dns</b> (since v1.1.0) disable built-in DNS (10.0.2.3 by default)</p>

<p><b>--macaddress</b> (since v1.1.9) specify MAC address of the TAP interface (only valid with -c)</p>

<p><b>--target-type=TYPE</b> (since v1.2.0) specify the target type ([netns|bess], default=netns).</p>

<p>The <b>bess</b> mode (since v1.2.0, EXPERIMENTAL) is expected to be used with User Mode Linux. The <b>bess</b> mode conflicts with <b>--configure</b>, <b>--netns-type</b>, and <b>--userns-path</b>.</p>

<p><b>-h</b>, <b>--help</b> (since v0.2.0) show help and exit</p>

<p><b>-v</b>, <b>--version</b> (since v0.2.0) show version and exit</p>

 <h2>EXAMPLE</h2>
<p><b>Terminal 1</b>: Create user/network/mount namespaces</p>

 
<pre>(host)$ unshare --user --map-root-user --net --mount
(namespace)$ echo $$ &gt; /tmp/pid
</pre> 
<p>In this documentation, we use <b>(host)$</b> as the prompt of the host shell, <b>(namespace)$</b> as the prompt of the shell running in the namespaces.</p>

<p>If <b>unshare</b> fails, try the following commands (known to be needed on Debian, Arch, and old CentOS 7.X):</p>

 
<pre>(host)$ sudo sh -c 'echo &quot;user.max_user_namespaces=28633&quot; &gt;&gt; /etc/sysctl.d/userns.conf'
(host)$ if [ -f /proc/sys/kernel/unprivileged_userns_clone ]; then sudo sh -c 'echo &quot;kernel.unprivileged_userns_clone=1&quot; &gt;&gt; /etc/sysctl.d/userns.conf'; fi
(host)$ sudo sysctl --system
</pre> 
<p><b>Terminal 2</b>: Start slirp4netns</p>

 
<pre>(host)$ slirp4netns --configure --mtu=65520 $(cat /tmp/pid) tap0
starting slirp, MTU=65520
</pre> 
<p><b>Terminal 1</b>: Make sure <b>tap0</b> is configured and connected to the Internet</p>

 
<pre>(namespace)$ ip a
1: lo: &lt;LOOPBACK&gt; mtu 65536 qdisc noop state DOWN group default qlen 1000
    link/loopback 00:00:00:00:00:00 brd 00:00:00:00:00:00
3: tap0: &lt;BROADCAST,UP,LOWER_UP&gt; mtu 65520 qdisc fq_codel state UNKNOWN group default qlen 1000
    link/ether c2:28:0c:0e:29:06 brd ff:ff:ff:ff:ff:ff
    inet 10.0.2.100/24 brd 10.0.2.255 scope global tap0
       valid_lft forever preferred_lft forever
    inet6 fe80::c028:cff:fe0e:2906/64 scope link 
       valid_lft forever preferred_lft forever
(namespace)$ echo &quot;nameserver 10.0.2.3&quot; &gt; /tmp/resolv.conf
(namespace)$ mount --bind /tmp/resolv.conf /etc/resolv.conf
(namespace)$ curl https://example.com
</pre> 
<p>Bind-mounting <b>/etc/resolv.conf</b> is only needed when <b>/etc/resolv.conf</b> on the host refers to loopback addresses (<b>127.0.0.X</b>, typically <b><a href="/docs/linux/man/8-dnsmasq/">dnsmasq</a>(8)</b> or <b><a href="/docs/linux/man/8-systemd-resolved-service/">systemd-resolved.service</a>(8)</b>) that cannot be accessed from the namespace.</p>

<p>If your <b>/etc/resolv.conf</b> on the host is managed by <b><a href="/docs/linux/man/8-networkmanager/">networkmanager</a>(8)</b> or <b><a href="/docs/linux/man/8-systemd-resolved-service/">systemd-resolved.service</a>(8)</b>, you might need to mount a new filesystem on <b>/etc</b> instead, so as to prevent the new <b>/etc/resolv.conf</b> from being unmounted unexpectedly when <b>/etc/resolv.conf</b> on the host is regenerated.</p>

 
<pre>(namespace)$ mkdir /tmp/a /tmp/b
(namespace)$ mount --rbind /etc /tmp/a
(namespace)$ mount --rbind /tmp/b /etc
(namespace)$ mkdir /etc/.ro
(namespace)$ mount --move /tmp/a /etc/.ro
(namespace)$ cd /etc
(namespace)$ for f in .ro/*; do ln -s $f $(basename $f); done
(namespace)$ rm resolv.conf
(namespace)$ echo &quot;nameserver 10.0.2.3&quot; &gt; resolv.conf
(namespace)$ curl https://example.com
</pre> 
<p>These steps can be simplified with <b>rootlesskit --copy-up=/etc</b> if <b>rootlesskit</b> is installed:</p>

 
<pre>(host)$ rootlesskit --net=slirp4netns --copy-up=/etc bash
(namespace)$ cat /etc/resolv.conf
nameserver 10.0.2.3
</pre> 
 <h2>ROUTING PING PACKETS</h2>
<p>To route ping packets, you may need to set up <b>net.ipv4.ping_group_range</b> properly as the root.</p>

<p>e.g.</p>

 
<pre>(host)$ sudo sh -c 'echo &quot;net.ipv4.ping_group_range=0   2147483647&quot; &gt; /etc/sysctl.d/ping_group_range.conf'
(host)$ sudo sysctl --system
</pre> 
 <h2>FILTERING CONNECTIONS</h2>
<p>By default, ports listening on <b>INADDR_LOOPBACK</b> (<b>127.0.0.1</b>) on the host are accessible from the child namespace via the gateway (default: <b>10.0.2.2</b>). <b>--disable-host-loopback</b> can be used to prohibit connecting to <b>INADDR_LOOPBACK</b> on the host.</p>

<p>However, a host loopback address might be still accessible via the built-in DNS (default: <b>10.0.2.3</b>) if <b>/etc/resolv.conf</b> on the host refers to a loopback address. You may want to set up iptables for limiting access to the built-in DNS in such a case.</p>

 
<pre>(host)$ nsenter -t $(cat /tmp/pid) -U --preserve-credentials -n
(namespace)$ iptables -A OUTPUT -d 10.0.2.3 -p udp --dport 53 -j ACCEPT
(namespace)$ iptables -A OUTPUT -d 10.0.2.3 -j DROP
</pre> 
 <h2>API SOCKET</h2>
<p>slirp4netns can provide QMP-like API server over an UNIX socket file:</p>

 
<pre>(host)$ slirp4netns --api-socket /tmp/slirp4netns.sock ...
</pre> 
<p><b>add_hostfwd</b>: Expose a port (IPv4 only)</p>

 
<pre>(namespace)$ json='{&quot;execute&quot;: &quot;add_hostfwd&quot;, &quot;arguments&quot;: {&quot;proto&quot;: &quot;tcp&quot;, &quot;host_addr&quot;: &quot;0.0.0.0&quot;, &quot;host_port&quot;: 8080, &quot;guest_addr&quot;: &quot;10.0.2.100&quot;, &quot;guest_port&quot;: 80}}'
(namespace)$ echo -n $json | nc -U /tmp/slirp4netns.sock
{&quot;return&quot;: {&quot;id&quot;: 42}}
</pre> 
<p>If <b>host_addr</b> is not specified, then it defaults to &quot;0.0.0.0&quot;.</p>

<p>If <b>guest_addr</b> is not specified, then it will be set to the default address that corresponds to <b>--configure</b>.</p>

<p><b>list_hostfwd</b>: List exposed ports</p>

 
<pre>(namespace)$ json='{&quot;execute&quot;: &quot;list_hostfwd&quot;}'
(namespace)$ echo -n $json | nc -U /tmp/slirp4netns.sock
{&quot;return&quot;: {&quot;entries&quot;: [{&quot;id&quot;: 42, &quot;proto&quot;: &quot;tcp&quot;, &quot;host_addr&quot;: &quot;0.0.0.0&quot;, &quot;host_port&quot;: 8080, &quot;guest_addr&quot;: &quot;10.0.2.100&quot;, &quot;guest_port&quot;: 80}]}}
</pre> 
<p><b>remove_hostfwd</b>: Remove an exposed port</p>

 
<pre>(namespace)$ json='{&quot;execute&quot;: &quot;remove_hostfwd&quot;, &quot;arguments&quot;: {&quot;id&quot;: 42}}'
(namespace)$ echo -n $json | nc -U /tmp/slirp4netns.sock
{&quot;return&quot;: {}}
</pre> 
<p>Remarks:</p>
 <ul> <li>Client needs to <b><a href="/docs/linux/man/2-shutdown/">shutdown</a>(2)</b> the socket with <b>SHUT_WR</b> after sending every request. i.e. No support for keep-alive and timeout.</li> <li>slirp4netns &quot;stops the world&quot; during processing API requests.</li> <li>A request must be less than 4096 bytes.</li> <li>JSON responses may contain <b>error</b> instead of <b>return</b>.  </li>
</ul> 
 <h2>DEFINED NAMESPACE PATHS</h2>
<p>A user can define a network namespace path as opposed to the default process ID:</p>

 
<pre>(host)$ slirp4netns --netns-type=path ... /path/to/netns tap0
</pre> 
<p>Currently, the <b>netns-type=TYPE</b> argument supports <b>path</b> or <b>pid</b> args with the default being <b>pid</b>.</p>

<p>Additionally, a <b>--userns-path=PATH</b> argument can be included to override any user namespace path defaults</p>

 
<pre>(host)$ slirp4netns --netns-type=path --userns-path=/path/to/userns /path/to/netns tap0
</pre> 
 <h2>OUTBOUND ADDRESSES</h2>
<p>A user can defined preferred outbound ipv4 and ipv6 address in multi IP scenarios.</p>

 
<pre>(host)$ slirp4netns --outbound-addr=10.2.2.10 --outbound-addr6=fe80::10 ...
</pre> 
<p>Optionally you can use interface names instead of ip addresses.</p>

 
<pre>(host)$ slirp4netns --outbound-addr=eth0 --outbound-addr6=eth0 ...
</pre> 
 <h2>INTER-NAMESPACE COMMUNICATION</h2>
<p>The easiest way to allow inter-namespace communication is to nest network namespaces inside the slirp4netns's network namespace.</p>

 
<pre>(host)$ nsenter -t $(cat /tmp/pid) -U --preserve-credentials -n -m
(namespace)$ mount -t tmpfs none /run
(namespace)$ ip netns add foo
(namespace)$ ip netns add bar
(namespace)$ ip link add veth-foo type veth peer name veth-bar
(namespace)$ ip link set veth-foo netns foo
(namespace)$ ip link set veth-bar netns bar
(namespace)$ ip netns exec foo ip link set veth-foo name eth0
(namespace)$ ip netns exec bar ip link set veth-bar name eth0
(namespace)$ ip netns exec foo ip link set lo up
(namespace)$ ip netns exec bar ip link set lo up
(namespace)$ ip netns exec foo ip link set eth0 up
(namespace)$ ip netns exec bar ip link set eth0 up
(namespace)$ ip netns exec foo ip addr add 192.168.42.100/24 dev eth0
(namespace)$ ip netns exec bar ip addr add 192.168.42.101/24 dev eth0
(namespace)$ ip netns exec bar ping 192.168.42.100
</pre> 
<p>However, this method does not work when you want to allow communication across multiple slirp4netns instances. To allow communication across multiple slirp4netns instances, you need to combine another network stack such as <b>vde_plug(1)</b> with slirp4netns.</p>

 
<pre>(host)$ vde_plug --daemon switch:///tmp/switch null://
(host)$ nsenter -t $(cat /tmp/pid-instance0) -U --preserve-credentials -n
(namespace-instance0)$ vde_plug --daemon vde:///tmp/switch tap://vde
(namespace-instance0)$ ip link set vde up
(namespace-instance0)$ ip addr add 192.168.42.100/24 dev vde
(namespace-instance0)$ exit
(host)$ nsenter -t $(cat /tmp/pid-instance1) -U --preserve-credentials -n
(namespace-instance1)$ vde_plug --daemon vde:///tmp/switch tap://vde
(namespace-instance1)$ ip link set vde up
(namespace-instance1)$ ip addr add 192.168.42.101/24 dev vde
(namespace-instance1)$ ping 192.168.42.100
</pre> 
 <h2>INTER-HOST COMMUNICATION</h2>
<p>VXLAN is known to work. See Usernetes project for the example of multi-node rootless Kubernetes cluster with VXLAN: <b>https://github.com/rootless-containers/usernetes</b></p>

 <h2>BESS MODE (FOR USER MODE LINUX)</h2>
<p>slirp4netns (since v1.2.0) can be also used as a BESS-compatible server to provide network connectivity to User Mode Linux.</p>

<p><b>Terminal 1</b>: Start slirp4netns</p>

 
<pre>(host)$ slirp4netns --target-type=bess /tmp/bess.sock
</pre> 
<p><b>Terminal 2</b>: Start User Mode Linux</p>

 
<pre>(host)$ linux.uml vec0:transport=bess,dst=/tmp/bess.sock,depth=128,gro=1 root=/dev/root rootfstype=hostfs init=/bin/bash mem=2G
(UML)$ ip addr add 10.0.2.100/24 dev vec0
(UML)$ ip link set vec0 up
(UML)$ ip route add default via 10.0.2.2
</pre> 
<p>Currently, only a single instance of User Mode Linux can be connected to the slirp4netns BESS server.</p>

<p>See also User Mode Linux documentation: <b>https://www.kernel.org/doc/html/latest/virt/uml/user_mode_linux_howto_v2.html#bess-socket-transport</b></p>

 <h2>BUGS</h2>
<p>Kernel 4.20 bumped up the default value of <b>/proc/sys/net/ipv4/tcp_rmem</b> from 87380 to 131072. This is known to slow down slirp4netns port forwarding: <b>https://github.com/rootless-containers/slirp4netns/issues/128</b>.</p>

<p>As a workaround, you can adjust the value of <b>/proc/sys/net/ipv4/tcp_rmem</b> inside the namespace. No real root privilege is needed to modify the file since kernel 4.15.</p>

 
<pre>(host)$ nsenter -t $(cat /tmp/pid) -U --preserve-credentials -n -m
(namespace)$ c=$(cat /proc/sys/net/ipv4/tcp_rmem); echo $c | sed -e s/131072/87380/g &gt; /proc/sys/net/ipv4/tcp_rmem
</pre> 
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-network_namespaces/">network_namespaces</a>(7)</b>, <b><a href="/docs/linux/man/7-user_namespaces/">user_namespaces</a>(7)</b>, <b><a href="/docs/linux/man/4-veth/">veth</a>(4)</b></p>

 <h2>AVAILABILITY</h2>
<p>The slirp4netns command is available from <b>https://github.com/rootless-containers/slirp4netns</b> under GNU GENERAL PUBLIC LICENSE Version 2 (or later).</p>
