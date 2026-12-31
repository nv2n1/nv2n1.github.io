---
title: "nm-initrd-generator(8)"
name: "nm-initrd-generator"
section: "8"
letter: "n"
url: "/docs/linux/man/8-nm-initrd-generator/"
description: "nm-initrd-generator – early boot NetworkManager configuration generator"
---

<p>nm-initrd-generator – early boot NetworkManager configuration generator</p> <h2>SYNOPSIS</h2>
<pre><code>nm-initrd-generator [OPTIONS...] -- [CMDLINE...]</code></pre><h2>DESCRIPTION</h2>
<p><b>nm-initrd-generator</b> scans the command line for options relevant to network configuration and creates configuration files for an early instance of NetworkManager run from the initial ramdisk during early boot.</p> <h2>OPTIONS</h2>
<p><b>-c</b> | <b>--connections-dir</b> <i>path</i></p>
<p>Output connection directory.</p>
<p><b>-p</b> | <b>--persistent-connections-dir</b> <i>path</i></p>
<p>Persistent connection directory. If it exists, rd.neednet will not cause a default connection to be generated in absence of other options.</p>
<p><b>-i</b> | <b>--initrd-data-dir</b> <i>path</i></p>
<p>Output directory for initrd data (e.g. hostname).</p>
<p><b>-d</b> | <b>--sysfs-dir</b> <i>path</i></p>
<p>The sysfs mount point.</p>
<p><b>-r</b> | <b>--run-config-dir</b> <i>path</i></p>
<p>Output directory for config files.</p>
<p><b>-s</b> | <b>--stdout</b></p>
<p>Dump connections to standard output. Useful for debugging.</p>
<p><i>CMDLINE</i></p>
<p>The options that appear on the kernel command line. The following options are recognized:</p><p><b>ip</b></p>
<p><b>rd.route</b></p>
<p><b>bridge</b></p>
<p><b>bond</b></p>
<p><b>team</b></p>
<p><b>vlan</b></p>
<p><b>ib.pkey</b></p>
<p><b>bootdev</b></p>
<p><b>nameserver</b></p>
<p><b>net.ifnames</b></p>
<p><b>rd.peerdns</b></p>
<p><b>rd.iscsi.ibft</b></p>
<p><b>rd.nvmf.nonbft</b></p>
<p><b>rd.bootif</b></p>
<p><b>rd.neednet</b></p>
<p><b>rd.ethtool</b></p>
<p><b>rd.net.dns</b></p>
<p><b>rd.net.dns-backend</b></p>
<p><b>rd.net.dns-resolve-mode</b></p>
<p><b>rd.net.timeout.dhcp</b></p>
<p><b>rd.net.dhcp.client-id</b></p>
<p><b>rd.net.dhcp.retry</b></p>
<p><b>rd.net.dhcp.vendor-class</b></p>
<p><b>rd.net.dhcp.dscp</b></p>
<p><b>rd.net.timeout.carrier</b></p>
<p><b>rd.znet</b></p>
<p><b>rd.znet_ifname</b></p>
<p><b>BOOTIF</b></p><p>Please consult the <b><a href="/docs/linux/man/7-dracut-cmdline/">dracut.cmdline</a></b>(7) manual for the documentation of the precise format of the values supported.</p> <h2>DIFFERENCES FROM THE NETWORK-LEGACY DRACUT MODULE</h2>
<p><b>nm-initrd-generator</b> generates a set of connections that are then configured by the NetworkManager instance running in the initrd. There are some differences in behavior compared to the network-legacy dracut module:</p>

<p>•When an interface is configured with a static address and a gateway, the network-legacy module waits that the gateway responds to arping requests before proceeding, while NetworkManager doesn't.</p>

<p>•network-legacy configures interfaces one by one in the order in which they are announced by udev. If multiple interfaces specify a hostname (from command line or from DHCP), the one from the last interface activated wins. With NetworkManager, hostnames from command line have higher precedence over ones from DHCP, and the last that appears in the command line wins.</p>

<p>•NetworkManager supports the <b>ib.pkey</b>=<i>PARENT</i>.<i>PKEY</i> argument to set up an Infiniband partition on IPoIB parent device <i>PARENT</i> using the specified partition key <i>PKEY</i>. The partition key must be in hexadecimal notation without leading &quot;0x&quot;, for example &quot;ib.pkey=ib0.8004&quot;.</p>

<p>•NetworkManager supports the <b>rd.ethtool</b>=<i>INTERFACE</i>:<i>AUTONEG</i>:<i>SPEED</i> kernel command line option to set up ethtool NIC configuration parameters <i>AUTONEG</i> and <i>SPEED</i>. The <i>INTERFACE</i> being configured must be specified, and the other parameters are optional and can be left blank. When <i>SPEED</i> is set, duplex mode is automatically set to 'full'. <i>INTERFACE</i> accepts string values, <i>AUTONEG</i> accepts boolean values (true and false / on or off / 0 or 1), and <i>SPEED</i> accepts positive integer values.</p>

<p>•NetworkManager supports the <b>rd.net.dns-backend</b>=<i>VALUE</i> kernel command line option to configure the DNS processing mode. See the description of the &quot;dns&quot; key in the &quot;main section&quot; paragraph of <b><a href="/docs/linux/man/5-networkmanager-conf/">NetworkManager.conf</a></b>(5). For example: rd.net.dns-backend=systemd-resolved, rd.net.dns-backend=dnsconfd</p>

<p>•NetworkManager supports the <b>rd.net.dns</b>=<i>SERVER</i> kernel command line option to configure a global (non interface-specific) DNS server. The option can be specified multiple time to add more than one server. Each server can be specified as a plain IP or as an URI according to the description in the &quot;global-dns-domains sections&quot; paragraph of <b><a href="/docs/linux/man/5-networkmanager-conf/">NetworkManager.conf</a></b>(5). For example: rd.net.dns=2001:db8::1, rd.net.dns=dns+tls://192.0.2.0, rd.net.dns=dns+tls://[2001:db8::2]:5353#example.org. In addition, it supports configuring the &quot;resolve-mode&quot; key in the global DNS configuration via the <b>rd.net.dns-resolve-mode</b> command line option.</p>

<p>•NetworkManager supports the <b>rd.net.dhcp.dscp</b>={<i>CS0</i>|<i>CS4</i>|<i>CS6</i>} kernel command line option to set a specific DSCP (TOS) value in the IP header of DHCP messages.</p>

<p>•NetworkManager supports the <b>rd.net.dhcp.client-id</b>=<i>interface</i>:<i>client-id</i> kernel command line option to set a specific DHCPv4 client identifier for the given interface. The client-id can be specified either as a sequence of bytes in hexadecimal format separated by dashes, or as the character '@' followed by a non-empty string. When using the second format, NetworkManager prepends a zero byte to the given string, according to section 9.14 of RFC 2132. See the &quot;ipv4.dhcp-client-id&quot; section of <b><a href="/docs/linux/man/5-nm-settings-nmcli/">nm-settings-nmcli</a></b>(5) for more details. Examples: rd.net.dhcp.client-id=eth0:01-52-54-00-45-87-42, rd.net.dhcp.client-id=enp1s0:@example.com.</p> <h2>EXIT STATUS</h2>
<p><b>nm-initrd-generator</b> exits with status 0. It ignores unrecognized options and prints an error message if it encounters a malformed option.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-dracut-cmdline/">dracut.cmdline</a></b>(7), <b><a href="/docs/linux/man/8-networkmanager/">NetworkManager</a></b>(8), <b><a href="/docs/linux/man/5-nm-settings-nmcli/">nm-settings-nmcli</a></b>(5).</p>
