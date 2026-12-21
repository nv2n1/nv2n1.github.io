---
title: "systemd-network-generator(8)"
name: "systemd-network-generator"
section: "8"
letter: "s"
url: "/docs/linux/man/8-systemd-network-generator/"
description: "systemd-network-generator.service, systemd-network-generator – Generate network configuration from the kernel command line"
---

<p>systemd-network-generator.service, systemd-network-generator – Generate network configuration from the kernel command line</p> <h2>SYNOPSIS</h2>
<p>systemd-network-generator.service</p><p>/usr/lib/systemd/systemd-network-generator</p><h2>DESCRIPTION</h2>
<p>systemd-network-generator.service is a system service that translates <i>ip=</i> and related settings on the kernel command line (see below) into <b>systemd.network</b>(5), <b>systemd.netdev</b>(5), and <b>systemd.link</b>(5) configuration files understood by <b>systemd-networkd.service</b>(8) and <b>systemd-udevd.service</b>(8).</p>
<p>Files are generated in /run/systemd/network/.</p>
<p>Note: despite the name, this generator executes as a normal systemd service and is <i>not</i> an implementation of the <b>systemd.generator</b>(7) concept.</p> <h2>KERNEL COMMAND LINE OPTIONS</h2>
<p>This tool understands the following options:</p>
<p><i>ip=</i>, <i>nameserver=</i>, <i>rd.route=</i>, <i>rd.peerdns=</i></p>
<p>Translated into <b>systemd.network</b>(5) files.</p><p>In addition to the parameters <b>dracut.cmdline</b>(7) defines the <i>ip=</i> option accepts the special value &quot;link-local&quot;. If selected, the network interfaces will be configured for link-local addressing (IPv4LL, IPv6LL) only, DHCP or IPv6RA will not be enabled.</p>
<p>Added in version 245.</p> <p><i>ifname=</i>, <i>net.ifname_policy=</i></p>
<p>Translated into <b>systemd.link</b>(5) files.</p><p>Added in version 245.</p> <p><i>vlan=</i>, <i>bond=</i>, <i>bridge=</i>, <i>bootdev=</i></p>
<p>Translated into <b>systemd.netdev</b>(5) files.</p><p>Added in version 245.</p> <p><i>BOOTIF=</i>, <i>rd.bootif=</i></p>
<p>When <i>BOOTIF</i> is specified in the interface field of <i>ip=</i>, it is treated as a special placeholder rather than a real interface name. Then, in combination with the MAC address provided by <i>BOOTIF=</i>, this is translated into a <b>systemd.network</b>(5) file which matches on the provided MAC address. When <i>rd.bootif=0</i> is passed, this functionality is disabled, and the <i>BOOTIF=</i> option is ignored.</p><p>See <b>dracut.cmdline</b>(7) for details on the usage of these options.</p>
<p>Added in version 261.</p> <p>See <b>dracut.cmdline</b>(7) and <b>systemd-udevd.service</b>(8) for option syntax and details.</p> <h2>CREDENTIALS</h2>
<p><b>systemd-network-generator</b> supports the service credentials logic as implemented by <i>ImportCredential=</i>/<i>LoadCredential=</i>/<i>SetCredential=</i> (see <b>systemd.exec</b>(5) for details). The following credentials are used when passed in:</p>
<p><i>network.conf.*</i>, <i>network.link.*</i>, <i>network.netdev.*</i>, <i>network.network.*</i></p>
<p>These credentials should contain valid <b>networkd.conf</b>(5), <b>systemd.link</b>(5), <b>systemd.netdev</b>(5), <b>systemd.network</b>(5) configuration data. From each matching credential a separate file is created. Example: a passed credential network.link.50-foobar will be copied into a configuration file 50-foobar.link.</p><p>Note that the resulting files are created world-readable, it is hence recommended to not include secrets in these credentials, but to supply them via separate credentials directly to <b>systemd-networkd.service</b>(8).</p>
<p>Added in version 256.</p> <p>Note that by default the <b>systemd-networkd.service</b>(8) service is set up to inherit the these credentials from the service manager.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>systemd-networkd.service</b>(8), <b><a href="/docs/linux/man/8-dracut/">dracut</a></b>(8)</p>
