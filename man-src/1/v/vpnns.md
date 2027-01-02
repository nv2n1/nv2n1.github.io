---
title: "vpnns(1)"
name: "vpnns"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vpnns/"
description: "vpnns – per-app VPN using namespaces"
---

<p>vpnns – per-app VPN using namespaces</p> <h2>SYNOPSIS</h2>
<p>vpnns [--name=identifier] -- command</p><p>vpnns [--name=identifier] [--script=path] --attach</p><h2>DESCRIPTION</h2>
<p><b>vpnns</b> isolates VPN-related network traffic and applications inside a separate network namespace. Applications intended to be used with the VPN cannot bypass the VPN to access the internet directly, and applications not intended to be used with the VPN cannot send traffic through the VPN tunnel.</p> <h2>USAGE</h2>
<p>This starts up an application in a fresh user/net/uts/mount namespace:</p> <p>vpnns -- google-chrome --user-data-dir=/tmp/vpntest</p>
<p>vpnns -- firefox -no-remote -P vpn</p>
<p>vpnns -- transmission-gtk</p> <p>Initially it will not have any network access as the only interface present in the netns is the loopback device. The application should still be able to talk to Xorg through UNIX sockets in <i>/tmp</i>.</p>
<p>The next step is to connect to a VPN and invoke <b>vpnns --attach</b> to pass the VPN traffic back and forth:</p> <p>openconnect --script &quot;vpnns --attach&quot; --script-tun vpn.example.com</p>
<p>openvpn --script-security 2 --config example.ovpn --dev &quot;|HOME=$HOME vpnns --attach&quot;</p> <p>These commands connect to an ocserv or openvpn gateway, then tell <b>vpnns</b> to set up a tunnel device, default route, and resolv.conf inside the namespace created above. On success, the web browser will have connectivity. When the VPN disconnects, the browser will lose all connectivity, preventing leaks.</p>
<p><b>vpnns</b> can be rerun multiple times if the connection fails or if the VPN client crashes. If run without arguments, it will open a shell inside the namespace.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-n, --name</b> <i>identifier</i></dt> 
<dd><b>vpnns</b> is designed to allow multiple instances to coexist on the same system. This feature could be useful for connecting to multiple VPNs at the same time. <i>identifier</i> defaults to &quot;default&quot; but can be overridden through the <b>--name</b> option.</dd> 
<dt><b>-s, --script</b> <i>path</i></dt> 
<dd>Invoke the program at <i>path</i> to set up and tear down the tunnel device's IP configuration, instead of letting <b>vpnns</b> handle it internally. <b>$TUNDEV</b> will be set to the device name (e.g. <i>tun0</i>). <b>$reason</b> will be set to either <b>connect</b> or <b>disconnect</b>. Any IP configuration variables such as <b>$INTERNAL_IP4_ADDRESS</b> set by the VPN client will be inherited, so it is possible for a modified <b>vpnc-script</b> to be used. This option only has an effect if <b>--attach</b> is also specified.</dd>
</dl> <h2>CAVEATS</h2>
<p><b>vpnns</b> is not a security tool. It cannot prevent malicious applications from bypassing the namespace restrictions.</p>
<p>While OpenConnect works with <b>vpnns</b> out of the box, OpenVPN currently (as of 2017-01-08) requires out-of-tree patches to support non-root operation.</p>
<p>If <i>/etc/resolv.conf</i> is a symbolic link to a file that is regenerated on network connection changes, the bind mount used by <b>vpnns</b> to override the DNS configuration can be inadvertently deleted. <b>vpnns</b> attempts to work around this by using overlayfs to override <i>/etc/resolv.conf</i>, but that does not work on all systems.</p>
<p>Some distributions patch their kernels to prevent unprivileged users from creating namespaces, resulting in a &quot;can't unshare namespaces: Operation not permitted&quot; error. This security feature can be disabled using the following command:</p> <p>sudo sysctl -w kernel.unprivileged_userns_clone=1</p> <p>To make the change permanent, edit <i>/etc/sysctl.conf</i>.</p> <h2>FILES</h2>
<dl> 
<dt>~/.vpnns-<i>identifier</i></dt> 
<dd>State directory for a given <b>vpnns</b> instance. By default, <b>vpnns</b> uses <i>~/.vpnns-default</i>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>ocproxy</b>(1), <b><a href="/docs/linux/man/8-openconnect/">openconnect</a></b>(8), <b><a href="/docs/linux/man/8-openvpn/">openvpn</a></b>(8)</p>
