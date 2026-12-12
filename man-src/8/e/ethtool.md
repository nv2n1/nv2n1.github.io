---
title: "ethtool(8)"
name: "ethtool"
section: "8"
letter: "e"
url: "/docs/linux/man/8-ethtool/"
description: "ethtool – query or control network driver and hardware settings"
---

<p>ethtool &#8211; query or control network driver and hardware settings</p>
<h2>Synopsis</h2>
<dl>
<dt> <code>ethtool</code> <i>devname</i></dt>
<dt> <code>ethtool -h|--help</code></dt>
<dt> <code>ethtool --version</code></dt>
<dt> <code>ethtool -a|--show-pause</code> <i>devname</i></dt>
<dt> <code>ethtool -A|--pause</code> <i>devname</i> [<code></dt>
<dd>autoneg</code>&nbsp;<code>on</code>|<code>off</code>] [<code>rx</code>&nbsp;<code>on</code>|<code>off</code>] [<code>tx</code>&nbsp;<code>on</code>|<code>off</code>]</dd>
<dt> <code>ethtool -c|--show-coalesce</code> <i>devname</i></dt>
<dt> <code>ethtool -C|--coalesce</code> <i>devname</i> [<code></dt>
<dd>adaptive-rx</code>&nbsp;<code>on</code>|<code>off</code>] [<code>adaptive-tx</code>&nbsp;<code>on</code>|<code>off</code>] [<code>rx-usecs</code>&nbsp;<i>N</i>] [<code>rx-frames</code>&nbsp;<i>N</i>] [<code>rx-usecs-irq</code>&nbsp;<i>N</i>] [<code>rx-frames-irq</code>&nbsp;<i>N</i>] [<code>tx-usecs</code>&nbsp;<i>N</i>] [<code>tx-frames</code>&nbsp;<i>N</i>] [<code>tx-usecs-irq</code>&nbsp;<i>N</i>] [<code>tx-frames-irq</code>&nbsp;<i>N</i>] [<code>stats-block-usecs</code>&nbsp;<i>N</i>] [<code>pkt-rate-low</code>&nbsp;<i>N</i>] [<code>rx-usecs-low</code>&nbsp;<i>N</i>] [<code>rx-frames-low</code>&nbsp;<i>N</i>] [<code>tx-usecs-low</code>&nbsp;<i>N</i>] [<code>tx-frames-low</code>&nbsp;<i>N</i>] [<code>pkt-rate-high</code>&nbsp;<i>N</i>] [<code>rx-usecs-high</code>&nbsp;<i>N</i>] [<code>rx-frames-high</code>&nbsp;<i>N</i>] [<code>tx-usecs-high</code>&nbsp;<i>N</i>] [<code>tx-frames-high</code>&nbsp;<i>N</i>] [<code>sample-interval</code>&nbsp;<i>N</i>]</dd>
<dt> <code>ethtool -g|--show-ring</code> <i>devname</i></dt>
<dt> <code>ethtool -G|--set-ring</code> <i>devname</i> [<code></dt>
<dd>rx</code>&nbsp;<i>N</i>] [<code>rx-mini</code>&nbsp;<i>N</i>] [<code>rx-jumbo</code>&nbsp;<i>N</i>] [<code>tx</code>&nbsp;<i>N</i>]</dd>
<dt> <code>ethtool -i|--driver</code> <i>devname</i></dt>
<dt> <code>ethtool -d|--register-dump</code> <i>devname</i> [<code></dt>
<dd>raw</code>&nbsp;<code>on</code>|<code>off</code>] [<code>hex</code>&nbsp;<code>on</code>|<code>off</code>] [<code>file</code> <i>name</i>]</dd>
<dt> <code>ethtool -e|--eeprom-dump</code> <i>devname</i> [<code></dt>
<dd>raw</code>&nbsp;<code>on</code>|<code>off</code>] [<code>offset</code>&nbsp;<i>N</i>] [<code>length</code>&nbsp;<i>N</i>]</dd>
<dt> <code>ethtool -E|--change-eeprom</code> <i>devname</i> [<code></dt>
<dd>magic</code>&nbsp;<i>N</i>] [<code>offset</code>&nbsp;<i>N</i>] [<code>length</code>&nbsp;<i>N</i>] [<code>value</code>&nbsp;<i>N</i>]</dd>
<dt> <code>ethtool -k|--show-features|--show-offload</code> <i>devname</i></dt>
<dt> <code>ethtool -K|--features|--offload</code> <i>devname feature</i> <code></dt>
<dd>on</code>|<code>off</code> &#8230;</dd>
<dt> <code>ethtool -p|--identify</code> <i>devname</i> [<i>N</i>]</dt>
<dt> <code>ethtool -P|--show-permaddr</code> <i>devname</i></dt>
<dt> <code>ethtool -r|--negotiate</code> <i>devname</i></dt>
<dt> <code>ethtool -S|--statistics</code> <i>devname</i></dt>
<dt> <code>ethtool --phy-statistics</code> <i>devname</i></dt>
<dt> <code>ethtool -t|--test</code> <i>devname</i> [<code>offline</code>|<code>online</code>|<code>external_lb</code>]</dt>
<dt> <code>ethtool -s</code> <i>devname</i> [<code></dt>
<dd>speed</code>&nbsp;<i>N</i>] [<code>duplex</code>&nbsp;<code>half</code>|<code>full</code>] [<code>port</code>&nbsp;<code>tp</code>|<code>aui</code>|<code>bnc</code>|<code>mii</code>] [<code>mdix</code>&nbsp;<code>auto</code>|<code>on</code>|<code>off</code>] [<code>autoneg</code>&nbsp;<code>on</code>|<code>off</code>] [<code>advertise</code>&nbsp;<i>N</i>] [<code>phyad</code>&nbsp;<i>N</i>] [<code>xcvr</code>&nbsp;<code>internal</code>|<code>external</code>] [<code>wol</code>&nbsp;<code>p</code>|<code>u</code>|<code>m</code>|<code>b</code>|<code>a</code>|<code>g</code>|<code>s</code>|<code>d</code>&#8230;] [<code>sopass</code>&nbsp;<i>xx</i><code>:</code><i>yy</i><code>:</code><i>zz</i><code>:</code><i>aa</i><code>:</code><i>bb</i><code>:</code><i>cc</i>] [<code>msglvl</code> <i>N</i>&nbsp;| <code>msglvl</code><i>&nbsp;type</i> <code>on</code>|<code>off</code> &#8230;]</dd>
<dt> <code>ethtool -n|-u|--show-nfc|--show-ntuple</code> <i>devname</i> [&nbsp;<code>rx-flow-hash</code>&nbsp;<code>tcp4</code>|<code>udp4</code>|<code>ah4</code>|<code>esp4</code>|<code>sctp4</code>|<code>tcp6</code>|<code>udp6</code>|<code>ah6</code>|<code>esp6</code>|<code>sctp6</code><code>&nbsp;|</code></dt>
<dd><code>rule</code><i>&nbsp;N</i> ]</dd>
<dt> <code>ethtool -N|-U|--config-nfc|--config-ntuple</code> <i>devname</i> <code>rx-flow-hash</code>&nbsp;<code>tcp4</code>|<code>udp4</code>|<code>ah4</code>|<code>esp4</code>|<code>sctp4</code>|<code>tcp6</code>|<code>udp6</code>|<code>ah6</code>|<code>esp6</code>|<code>sctp6</code><code>&nbsp;:</code><code>m</code>|<code>v</code>|<code>t</code>|<code>s</code>|<code>d</code>|<code>f</code>|<code>n</code>|<code>r</code>&#8230;<code>&nbsp;|</code></dt>
<dd><code>flow-type <code>ether</code>|<code>ip4</code>|<code>tcp4</code>|<code>udp4</code>|<code>sctp4</code>|<code>ah4</code>|<code>esp4</code>|<code>ip6</code>|<code>tcp6</code>|<code>udp6</code>|<code>ah6</code>|<code>esp6</code>|<code>sctp6</code></code> [<code>src</code>&nbsp;<i>xx</i><code>:</code><i>yy</i><code>:</code><i>zz</i><code>:</code><i>aa</i><code>:</code><i>bb</i><code>:</code><i>cc</i>&nbsp;[<code>m</code>&nbsp;<i>xx</i><code>:</code><i>yy</i><code>:</code><i>zz</i><code>:</code><i>aa</i><code>:</code><i>bb</i><code>:</code><i>cc</i>]] [<code>dst</code>&nbsp;<i>xx</i><code>:</code><i>yy</i><code>:</code><i>zz</i><code>:</code><i>aa</i><code>:</code><i>bb</i><code>:</code><i>cc</i>&nbsp;[<code>m</code>&nbsp;<i>xx</i><code>:</code><i>yy</i><code>:</code><i>zz</i><code>:</code><i>aa</i><code>:</code><i>bb</i><code>:</code><i>cc</i>]] [<code></dd>
<dd>proto</code>&nbsp;<i>N</i>&nbsp;[<code>m</code>&nbsp;<i>N</i>]] [<code>src-ip</code>&nbsp;<i>ip-address</i>&nbsp;[<code>m</code>&nbsp;<i>ip-address</i>]] [<code>dst-ip</code>&nbsp;<i>ip-address</i>&nbsp;[<code>m</code>&nbsp;<i>ip-address</i>]] [<code>tos</code>&nbsp;<i>N</i>&nbsp;[<code>m</code>&nbsp;<i>N</i>]] [<code>tclass</code>&nbsp;<i>N</i>&nbsp;[<code>m</code>&nbsp;<i>N</i>]] [<code>l4proto</code>&nbsp;<i>N</i>&nbsp;[<code>m</code>&nbsp;<i>N</i>]] [<code>src-port</code>&nbsp;<i>N</i>&nbsp;[<code>m</code>&nbsp;<i>N</i>]] [<code>dst-port</code>&nbsp;<i>N</i>&nbsp;[<code>m</code>&nbsp;<i>N</i>]] [<code>spi</code>&nbsp;<i>N</i>&nbsp;[<code>m</code>&nbsp;<i>N</i>]] [<code>l4data</code>&nbsp;<i>N</i>&nbsp;[<code>m</code>&nbsp;<i>N</i>]] [<code>vlan-etype</code>&nbsp;<i>N</i>&nbsp;[<code>m</code>&nbsp;<i>N</i>]] [<code>vlan</code>&nbsp;<i>N</i>&nbsp;[<code>m</code>&nbsp;<i>N</i>]] [<code>user-def</code>&nbsp;<i>N</i>&nbsp;[<code>m</code>&nbsp;<i>N</i>]] [<code>dst-mac</code>&nbsp;<i>xx</i><code>:</code><i>yy</i><code>:</code><i>zz</i><code>:</code><i>aa</i><code>:</code><i>bb</i><code>:</code><i>cc</i>&nbsp;[<code>m</code>&nbsp;<i>xx</i><code>:</code><i>yy</i><code>:</code><i>zz</i><code>:</code><i>aa</i><code>:</code><i>bb</i><code>:</code><i>cc</i>]] [<code>action</code>&nbsp;<i>N</i>] [<code>loc</code>&nbsp;<i>N</i>] |<br/>
 <code>delete</code><i>&nbsp;N</i></dd>
<dt> <code>ethtool -w|--get-dump</code> <i>devname</i> [<code>data</code> <i>filename</i>]</dt>
<dt> <code>ethtool -W|--set-dump</code> <i>devname N</i></dt>
<dt> <code>ethtool -T|--show-time-stamping</code> <i>devname</i></dt>
<dt> <code>ethtool -x|--show-rxfh-indir|--show-rxfh</code> <i>devname</i></dt>
<dt> <code>ethtool -X|--set-rxfh-indir|--rxfh</code> <i>devname</i> [<code>hkey</code>&nbsp;<i>xx</i><code>:</code><i>yy</i><code>:</code><i>zz</i><code>:</code><i>aa</i><code>:</code><i>bb</i><code>:</code><i>cc</i>:&#8230;] [&nbsp;<code>equal</code> <i>N</i>&nbsp;| <code>weight&nbsp;</code><i>W0</i> <i>W1</i> &#8230; |<code>&nbsp;default</code>&nbsp;]</dt>
<dt> <code>ethtool -f|--flash</code> <i>devname file</i> [<i>N</i>]</dt>
<dt> <code>ethtool -l|--show-channels</code> <i>devname</i></dt>
<dt> <code>ethtool -L|--set-channels</code> <i>devname</i> [<code></dt>
<dd>rx</code>&nbsp;<i>N</i>] [<code>tx</code>&nbsp;<i>N</i>] [<code>other</code>&nbsp;<i>N</i>] [<code>combined</code>&nbsp;<i>N</i>]</dd>
<dt> <code>ethtool -m|--dump-module-eeprom|--module-info</code> <i>devname</i> [<code></dt>
<dd>raw</code>&nbsp;<code>on</code>|<code>off</code>] [<code>hex</code>&nbsp;<code>on</code>|<code>off</code>] [<code>offset</code>&nbsp;<i>N</i>] [<code>length</code>&nbsp;<i>N</i>]</dd>
<dt> <code>ethtool --show-priv-flags</code> <i>devname</i></dt>
<dt> <code>ethtool --set-priv-flags</code> <i>devname flag</i> <code></dt>
<dd>on</code>|<code>off</code> &#8230;</dd>
<dt> <code>ethtool --show-eee</code> <i>devname</i></dt>
<dt> <code>ethtool --set-eee</code> <i>devname</i> [<code></dt>
<dd>eee</code>&nbsp;<code>on</code>|<code>off</code>] [<code>tx-lpi</code>&nbsp;<code>on</code>|<code>off</code>] [<code>tx-timer</code>&nbsp;<i>N</i>] [<code>advertise</code>&nbsp;<i>N</i>] </dd>
<h2>Description</h2>
<p><code>ethtool</code> is used to query and control network device driver and hardware settings, particularly for wired Ethernet devices. <i>devname</i> is the name of the network device on which ethtool should operate. </p>
<h2>Options</h2>
<p><code>ethtool</code> with a single argument specifying the device name prints current settings of the specified device.</p>
<dl>
<dt><code>-h --help</code></dt>
<dd>Shows a short help message.</dd>
<dt><code>--version</code></dt>
<dd>Shows the ethtool version number.</dd>
<dt><code>-a --show-pause</code></dt>
<dd>Queries the specified Ethernet device for pause parameter information.</dd>
<dt><code>-A --pause</code></dt>
<dd>Changes the pause parameters of the specified Ethernet device.</dd>
<dl>
<dl>
<dt> <code>autoneg</code>&nbsp;<code>on</code>|<code>off</code></dt>
<dd>Specifies whether pause autonegotiation should be enabled.</dd>
<dt> <code>rx</code>&nbsp;<code>on</code>|<code>off</code></dt>
<dd>Specifies whether RX pause should be enabled.</dd>
<dt> <code>tx</code>&nbsp;<code>on</code>|<code>off</code></dt>
<dd>Specifies whether TX pause should be enabled.</dd></dl>
</dl>
<dt><code>-c --show-coalesce</code></dt>
<dd>Queries the specified network device for coalescing information.</dd>
<dt><code>-C --coalesce</code></dt>
<dd>Changes the coalescing settings of the specified network device.</dd>
<dt><code>-g --show-ring</code></dt>
<dd>Queries the specified network device for rx/tx ring parameter information.</dd>
<dt><code>-G --set-ring</code></dt>
<dd>Changes the rx/tx ring parameters of the specified network device.</dd>
<dl>
<dl>
<dt><code>rx</code><i>&nbsp;N</i></dt>
<dd>Changes the number of ring entries for the Rx ring.</dd>
<dt><code>rx-mini</code><i>&nbsp;N</i></dt>
<dd>Changes the number of ring entries for the Rx Mini ring.</dd>
<dt><code>rx-jumbo</code><i>&nbsp;N</i></dt>
<dd>Changes the number of ring entries for the Rx Jumbo ring.</dd>
<dt><code>tx</code><i>&nbsp;N</i></dt>
<dd>Changes the number of ring entries for the Tx ring.</dd></dl>
</dl>
<dt><code>-i --driver</code></dt>
<dd>Queries the specified network device for associated driver information.</dd>
<dt><code>-d --register-dump</code></dt>
<dd>Retrieves and prints a register dump for the specified network device. The register format for some devices is known and decoded others are printed in hex. When <i>raw </i> is enabled, then ethtool dumps the raw register data to stdout. If <i>file</i> is specified, then use contents of previous raw register dump, rather than reading from the device.</dd>
<dt><code>-e --eeprom-dump</code></dt>
<dd>Retrieves and prints an EEPROM dump for the specified network device. When raw is enabled, then it dumps the raw EEPROM data to stdout. The length and offset parameters allow dumping certain portions of the EEPROM. Default is to dump the entire EEPROM.</dd>
<dl>
<dl>
<dt><code>raw</code><i>&nbsp;on|off</i></dt>
<dt><code>offset</code><i>&nbsp;N</i></dt>
<dt><code>length</code><i>&nbsp;N</i></dt>
</dl>
</dl>
<dt><code>-E --change-eeprom</code></dt>
<dd>If value is specified, changes EEPROM byte for the specified network device. offset and value specify which byte and it&#8217;s new value. If value is not specified, stdin is read and written to the EEPROM. The length and offset parameters allow writing to certain portions of the EEPROM. Because of the persistent nature of writing to the EEPROM, a device-specific magic key must be specified to prevent the accidental writing to the EEPROM.</dd>
<dt><code>-k --show-features --show-offload</code></dt>
<dd>Queries the specified network device for the state of protocol offload and other features.</dd>
<dt><code>-K --features --offload</code></dt>
<dd>Changes the offload parameters and other features of the specified network device. The following feature names are built-in and others may be defined by the kernel.</dd>
<dl>
<dl>
<dt> <code>rx</code>&nbsp;<code>on</code>|<code>off</code></dt>
<dd>Specifies whether RX checksumming should be enabled.</dd>
<dt> <code>tx</code>&nbsp;<code>on</code>|<code>off</code></dt>
<dd>Specifies whether TX checksumming should be enabled.</dd>
<dt> <code>sg</code>&nbsp;<code>on</code>|<code>off</code></dt>
<dd>Specifies whether scatter-gather should be enabled.</dd>
<dt> <code>tso</code>&nbsp;<code>on</code>|<code>off</code></dt>
<dd>Specifies whether TCP segmentation offload should be enabled.</dd>
<dt> <code>ufo</code>&nbsp;<code>on</code>|<code>off</code></dt>
<dd>Specifies whether UDP fragmentation offload should be enabled</dd>
<dt> <code>gso</code>&nbsp;<code>on</code>|<code>off</code></dt>
<dd>Specifies whether generic segmentation offload should be enabled</dd>
<dt> <code>gro</code>&nbsp;<code>on</code>|<code>off</code></dt>
<dd>Specifies whether generic receive offload should be enabled</dd>
<dt> <code>lro</code>&nbsp;<code>on</code>|<code>off</code></dt>
<dd>Specifies whether large receive offload should be enabled</dd>
<dt> <code>rxvlan</code>&nbsp;<code>on</code>|<code>off</code></dt>
<dd>Specifies whether RX VLAN acceleration should be enabled</dd>
<dt> <code>txvlan</code>&nbsp;<code>on</code>|<code>off</code></dt>
<dd>Specifies whether TX VLAN acceleration should be enabled</dd>
<dt> <code>ntuple</code>&nbsp;<code>on</code>|<code>off</code></dt>
<dd>Specifies whether Rx ntuple filters and actions should be enabled</dd>
<dt> <code>rxhash</code>&nbsp;<code>on</code>|<code>off</code></dt>
<dd>Specifies whether receive hashing offload should be enabled</dd></dl>
</dl>
<dt><code>-p --identify</code></dt>
<dd>Initiates adapter-specific action intended to enable an operator to easily identify the adapter by sight. Typically this involves blinking one or more LEDs on the specific network port.</dd>
<dl>
<dl>
<dt> [&nbsp;<i>N</i>]</dt>
<dd>Length of time to perform phys-id, in seconds.</dd></dl>
</dl>
<dt><code>-P --show-permaddr</code></dt>
<dd>Queries the specified network device for permanent hardware address.</dd>
<dt><code>-r --negotiate</code></dt>
<dd>Restarts auto-negotiation on the specified Ethernet device, if auto-negotiation is enabled.</dd>
<dt><code>-S --statistics</code></dt>
<dd>Queries the specified network device for NIC- and driver-specific statistics.</dd>
<dt><code>--phy-statistics</code></dt>
<dd>Queries the specified network device for PHY specific statistics.</dd>
<dt><code>-t --test</code></dt>
<dd>Executes adapter selftest on the specified network device. Possible test modes are:</dd>
<dl>
<dl>
<dt><code>offline</code></dt>
<dd>Perform full set of tests, possibly interrupting normal operation during the tests,</dd>
<dt><code>online</code></dt>
<dd>Perform limited set of tests, not interrupting normal operation,</dd>
<dt><code>external_lb</code></dt>
<dd>Perform full set of tests, as for <code>offline</code>, and additionally an external-loopback test.</dd></dl>
</dl>
<dt><code>-s --change</code></dt>
<dd>Allows changing some or all settings of the specified network device. All following options only apply if <code>-s</code> was specified.</dd>
<dl>
<dl>
<dt><code>speed</code><i>&nbsp;N</i></dt>
<dd>Set speed in Mb/s. <code>ethtool</code> with just the device name as an argument will show you the supported device speeds.</dd>
<dt> <code>duplex</code>&nbsp;<code>half</code>|<code>full</code></dt>
<dd>Sets full or half duplex mode.</dd>
<dt> <code>port</code>&nbsp;<code>tp</code>|<code>aui</code>|<code>bnc</code>|<code>mii</code></dt>
<dd>Selects device port.</dd>
<dt> <code>mdix</code>&nbsp;<code>auto</code>|<code>on</code>|<code>off</code></dt>
<dd>Selects MDI-X mode for port. May be used to override the automatic detection feature of most adapters. An argument of <code>auto</code> means automatic detection of MDI status, <code>on</code> forces MDI-X (crossover) mode, while <code>off</code> means MDI (straight through) mode. The driver should guarantee that this command takes effect immediately, and if necessary may reset the link to cause the change to take effect.</dd>
<dt> <code>autoneg</code>&nbsp;<code>on</code>|<code>off</code></dt>
<dd>Specifies whether autonegotiation should be enabled. Autonegotiation is enabled by default, but in some network devices may have trouble with it, so you can disable it if really necessary.</dd>
<dt><code>advertise</code><i>&nbsp;N</i></dt>
<dd>Sets the speed and duplex advertised by autonegotiation. The argument is a hexadecimal value using one or a combination of the following values: </dd>
<table>
<tr VALIGN=top>
<td><code>0x001</code></td>
<td>10baseT Half</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td><code>0x002</code></td>
<td>10baseT Full</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td><code>0x004</code></td>
<td>100baseT Half</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td><code>0x008</code></td>
<td>100baseT Full</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td><code>0x010</code></td>
<td>1000baseT Half</td>
<td><code>(not supported by IEEE standards)</code>
</td>
</tr>
<tr VALIGN=top>
<td><code>0x020</code></td>
<td>1000baseT Full</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td><code>0x20000</code></td>
<td>1000baseKX Full</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td><code>0x20000000000</code></td>
<td>1000baseX Full</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td><code>0x8000</code></td>
<td>2500baseX Full</td>
<td><code>(not supported by IEEE standards)</code>
</td>
</tr>
<tr VALIGN=top>
<td><code>0x1000</code></td>
<td>10000baseT Full</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td><code>0x40000</code></td>
<td>10000baseKX4 Full</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td><code>0x80000</code></td>
<td>10000baseKR Full</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td><code>0x40000000000</code></td>
<td>10000baseCR Full</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td><code>0x80000000000</code></td>
<td>10000baseSR Full</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td><code>0x100000000000</code></td>
<td>10000baseLR Full</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td><code>0x200000000000</code></td>
<td>10000baseLRM Full</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td><code>0x400000000000</code></td>
<td>10000baseER Full</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td><code>0x200000</code></td>
<td>20000baseMLD2 Full</td>
<td><code>(not supported by IEEE standards)</code>
</td>
</tr>
<tr VALIGN=top>
<td><code>0x400000</code></td>
<td>20000baseKR2 Full</td>
<td><code>(not supported by IEEE standards)</code>
</td>
</tr>
<tr VALIGN=top>
<td><code>0x80000000</code></td>
<td>25000baseCR Full</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td><code>0x100000000</code></td>
<td>25000baseKR Full</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td><code>0x200000000</code></td>
<td>25000baseSR Full</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td><code>0x800000</code></td>
<td>40000baseKR4 Full</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td><code>0x1000000</code></td>
<td>40000baseCR4 Full</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td><code>0x2000000</code></td>
<td>40000baseSR4 Full</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td><code>0x4000000</code></td>
<td>40000baseLR4 Full</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td><code>0x400000000</code></td>
<td>50000baseCR2 Full</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td><code>0x800000000</code></td>
<td>50000baseKR2 Full</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td><code>0x10000000000</code></td>
<td>50000baseSR2 Full</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td><code>0x1000000000</code></td>
<td>100000baseKR4 Full</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td><code>0x2000000000</code></td>
<td>100000baseSR4 Full</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td><code>0x4000000000</code></td>
<td>100000baseCR4 Full</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td><code>0x8000000000</code></td>
<td>100000baseLR4_ER4 Full</td>
<td>
</td>
</tr>
</table>
<dt><code>phyad</code><i>&nbsp;N</i></dt>
<dd>PHY address.</dd>
<dt> <code>xcvr</code>&nbsp;<code>internal</code>|<code>external</code></dt>
<dd>Selects transceiver type. Currently only internal and external can be specified, in the future further types might be added.</dd>
<dt><code>wol</code>&nbsp;<code>p</code>|<code>u</code>|<code>m</code>|<code>b</code>|<code>a</code>|<code>g</code>|<code>s</code>|<code>d</code>&#8230;</dt>
<dd>Sets Wake-on-LAN options. Not all devices support this. The argument to this option is a string of characters specifying which options to enable. </dd>
<table>
<tr VALIGN=top>
<td><code>p</code></td>
<td>Wake on PHY activity
</td>
</tr>
<tr VALIGN=top>
<td><code>u</code></td>
<td>Wake on unicast messages
</td>
</tr>
<tr VALIGN=top>
<td><code>m</code></td>
<td>Wake on multicast messages
</td>
</tr>
<tr VALIGN=top>
<td><code>b</code></td>
<td>Wake on broadcast messages
</td>
</tr>
<tr VALIGN=top>
<td><code>a</code></td>
<td>Wake on ARP
</td>
</tr>
<tr VALIGN=top>
<td><code>g</code></td>
<td>Wake on MagicPacket&trade;
</td>
</tr>
<tr VALIGN=top>
<td><code>s</code></td>
<td>Enable SecureOn&trade; password for MagicPacket&trade;
</td>
</tr>
<tr VALIGN=top>
<td><code>d</code></td>
<td> Disable (wake on nothing). This option clears all previous options.
</td>
</tr>
</table>
<dt><code>sopass <i>xx</i><code>:</code><i>yy</i><code>:</code><i>zz</i><code>:</code><i>aa</i><code>:</code><i>bb</i><code>:</code><i>cc</i></code></dt>
<dd>Sets the SecureOn&trade; password. The argument to this option must be 6 bytes in Ethernet MAC hex format (<i>xx</i><code>:</code><i>yy</i><code>:</code><i>zz</i><code>:</code><i>aa</i><code>:</code><i>bb</i><code>:</code><i>cc</i>).</dd></dl>
<p> <code>msglvl</code><i>&nbsp;N</i><br/>
 <code>msglvl</code><i>&nbsp;type</i> <code>on</code>|<code>off</code> &#8230;</p>
<dl>
<dd>Sets the driver message type flags by name or number. <i>type</i> names the type of message to enable or disable; <i>N</i> specifies the new flags numerically. The defined type names and numbers are: </dd>
<table>
<tr VALIGN=top>
<td><code>drv</code></td>
<td>0x0001 General driver status</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td><code>probe</code></td>
<td>0x0002 Hardware probing</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td><code>link</code></td>
<td>0x0004 Link state</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td><code>timer</code></td>
<td>0x0008 Periodic status check</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td><code>ifdown</code></td>
<td>0x0010 Interface being brought down</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td><code>ifup</code></td>
<td>0x0020 Interface being brought up</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td><code>rx_err</code></td>
<td>0x0040 Receive error</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td><code>tx_err</code></td>
<td>0x0080 Transmit error</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td><code>tx_queued</code></td>
<td>0x0100 Transmit queueing</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td><code>intr</code></td>
<td>0x0200 Interrupt handling</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td><code>tx_done</code></td>
<td>0x0400 Transmit completion</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td><code>rx_status</code></td>
<td>0x0800 Receive completion</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td><code>pktdata</code></td>
<td>0x1000 Packet contents</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td><code>hw</code></td>
<td>0x2000 Hardware status</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td><code>wol</code></td>
<td>0x4000 Wake-on-LAN status</td>
<td>
</td>
</tr>
</table>
<p> The precise meanings of these type flags differ between drivers.</dl>
</dl>
<dt><code>-n -u --show-nfc --show-ntuple</code></dt>
<dd>Retrieves receive network flow classification options or rules.</dd>
<dl>
<dl>
<dt><code>rx-flow-hash</code>&nbsp;<code>tcp4</code>|<code>udp4</code>|<code>ah4</code>|<code>esp4</code>|<code>sctp4</code>|<code>tcp6</code>|<code>udp6</code>|<code>ah6</code>|<code>esp6</code>|<code>sctp6</code></dt>
<dd>Retrieves the hash options for the specified flow type. </dd>
<table>
<tr VALIGN=top>
<td><code>tcp4</code></td>
<td>TCP over IPv4
</td>
</tr>
<tr VALIGN=top>
<td><code>udp4</code></td>
<td>UDP over IPv4
</td>
</tr>
<tr VALIGN=top>
<td><code>ah4</code></td>
<td>IPSEC AH over IPv4
</td>
</tr>
<tr VALIGN=top>
<td><code>esp4</code></td>
<td>IPSEC ESP over IPv4
</td>
</tr>
<tr VALIGN=top>
<td><code>sctp4</code></td>
<td>SCTP over IPv4
</td>
</tr>
<tr VALIGN=top>
<td><code>tcp6</code></td>
<td>TCP over IPv6
</td>
</tr>
<tr VALIGN=top>
<td><code>udp6</code></td>
<td>UDP over IPv6
</td>
</tr>
<tr VALIGN=top>
<td><code>ah6</code></td>
<td>IPSEC AH over IPv6
</td>
</tr>
<tr VALIGN=top>
<td><code>esp6</code></td>
<td>IPSEC ESP over IPv6
</td>
</tr>
<tr VALIGN=top>
<td><code>sctp6</code></td>
<td>SCTP over IPv6
</td>
</tr>
</table>
<dt><code>rule</code><i>&nbsp;N</i></dt>
<dd>Retrieves the RX classification rule with the given ID.</dd></dl>
</dl>
<dt><code>-N -U --config-nfc --config-ntuple</code></dt>
<dd>Configures receive network flow classification options or rules.</dd>
<dl>
<dl>
<dt><code>rx-flow-hash</code>&nbsp;<code>tcp4</code>|<code>udp4</code>|<code>ah4</code>|<code>esp4</code>|<code>sctp4</code>|<code>tcp6</code>|<code>udp6</code>|<code>ah6</code>|<code>esp6</code>|<code>sctp6</code><code>:</code><code>m</code>|<code>v</code>|<code>t</code>|<code>s</code>|<code>d</code>|<code>f</code>|<code>n</code>|<code>r</code>&#8230;</dt>
<dd>Configures the hash options for the specified flow type. </dd>
<table>
<tr VALIGN=top>
<td><code>m</code></td>
<td>Hash on the Layer 2 destination address of the rx packet.
</td>
</tr>
<tr VALIGN=top>
<td><code>v</code></td>
<td>Hash on the VLAN tag of the rx packet.
</td>
</tr>
<tr VALIGN=top>
<td><code>t</code></td>
<td>Hash on the Layer 3 protocol field of the rx packet.
</td>
</tr>
<tr VALIGN=top>
<td><code>s</code></td>
<td>Hash on the IP source address of the rx packet.
</td>
</tr>
<tr VALIGN=top>
<td><code>d</code></td>
<td>Hash on the IP destination address of the rx packet.
</td>
</tr>
<tr VALIGN=top>
<td><code>f</code></td>
<td>Hash on bytes 0 and 1 of the Layer 4 header of the rx packet.
</td>
</tr>
<tr VALIGN=top>
<td><code>n</code></td>
<td>Hash on bytes 2 and 3 of the Layer 4 header of the rx packet.
</td>
</tr>
<tr VALIGN=top>
<td><code>r</code></td>
<td> Discard all packets of this flow type. When this option is set, all other options are ignored.
</td>
</tr>
</table>
<dt><code>flow-type <code>ether</code>|<code>ip4</code>|<code>tcp4</code>|<code>udp4</code>|<code>sctp4</code>|<code>ah4</code>|<code>esp4</code>|<code>ip6</code>|<code>tcp6</code>|<code>udp6</code>|<code>ah6</code>|<code>esp6</code>|<code>sctp6</code></code></dt>
<dd>Inserts or updates a classification rule for the specified flow type. </dd>
<table>
<tr VALIGN=top>
<td><code>ether</code></td>
<td>Ethernet
</td>
</tr>
<tr VALIGN=top>
<td><code>ip4</code></td>
<td>Raw IPv4
</td>
</tr>
<tr VALIGN=top>
<td><code>tcp4</code></td>
<td>TCP over IPv4
</td>
</tr>
<tr VALIGN=top>
<td><code>udp4</code></td>
<td>UDP over IPv4
</td>
</tr>
<tr VALIGN=top>
<td><code>sctp4</code></td>
<td>SCTP over IPv4
</td>
</tr>
<tr VALIGN=top>
<td><code>ah4</code></td>
<td>IPSEC AH over IPv4
</td>
</tr>
<tr VALIGN=top>
<td><code>esp4</code></td>
<td>IPSEC ESP over IPv4
</td>
</tr>
<tr VALIGN=top>
<td><code>ip6</code></td>
<td>Raw IPv6
</td>
</tr>
<tr VALIGN=top>
<td><code>tcp6</code></td>
<td>TCP over IPv6
</td>
</tr>
<tr VALIGN=top>
<td><code>udp6</code></td>
<td>UDP over IPv6
</td>
</tr>
<tr VALIGN=top>
<td><code>sctp6</code></td>
<td>SCTP over IPv6
</td>
</tr>
<tr VALIGN=top>
<td><code>ah6</code></td>
<td>IPSEC AH over IPv6
</td>
</tr>
<tr VALIGN=top>
<td><code>esp6</code></td>
<td>IPSEC ESP over IPv6
</td>
</tr>
</table>
</dl>
<p> For all fields that allow both a value and a mask to be specified, the mask may be specified immediately after the value using the <code>m</code> keyword, or separately using the field name keyword with <code>-mask</code> appended, e.g. <code>src-mask</code>.</p>
<dl>
<dt><code>src</code>&nbsp;<i>xx</i><code>:</code><i>yy</i><code>:</code><i>zz</i><code>:</code><i>aa</i><code>:</code><i>bb</i><code>:</code><i>cc</i>&nbsp;[<code>m</code>&nbsp;<i>xx</i><code>:</code><i>yy</i><code>:</code><i>zz</i><code>:</code><i>aa</i><code>:</code><i>bb</i><code>:</code><i>cc</i>]</dt>
<dd>Includes the source MAC address, specified as 6 bytes in hexadecimal separated by colons, along with an optional mask. Valid only for flow-type ether.</dd>
<dt><code>dst</code>&nbsp;<i>xx</i><code>:</code><i>yy</i><code>:</code><i>zz</i><code>:</code><i>aa</i><code>:</code><i>bb</i><code>:</code><i>cc</i>&nbsp;[<code>m</code>&nbsp;<i>xx</i><code>:</code><i>yy</i><code>:</code><i>zz</i><code>:</code><i>aa</i><code>:</code><i>bb</i><code>:</code><i>cc</i>]</dt>
<dd>Includes the destination MAC address, specified as 6 bytes in hexadecimal separated by colons, along with an optional mask. Valid only for flow-type ether.</dd>
<dt><code>proto</code><i>&nbsp;N</i><code>R&nbsp;[Pm</code><i>&nbsp;N</i><code>R]P</code></dt>
<dd>Includes the Ethernet protocol number (ethertype) and an optional mask. Valid only for flow-type ether.</dd>
<dt><code>src-ip</code>&nbsp;<i>ip-address</i>&nbsp;[<code>m</code>&nbsp;<i>ip-address</i>]</dt>
<dd>Specify the source IP address of the incoming packet to match along with an optional mask. Valid for all IP based flow-types.</dd>
<dt><code>dst-ip</code>&nbsp;<i>ip-address</i>&nbsp;[<code>m</code>&nbsp;<i>ip-address</i>]</dt>
<dd>Specify the destination IP address of the incoming packet to match along with an optional mask. Valid for all IP based flow-types.</dd>
<dt><code>tos</code><i>&nbsp;N</i><code>R&nbsp;[Pm</code><i>&nbsp;N</i><code>R]P</code></dt>
<dd>Specify the value of the Type of Service field in the incoming packet to match along with an optional mask. Applies to all IPv4 based flow-types.</dd>
<dt><code>tclass</code><i>&nbsp;N</i><code>R&nbsp;[Pm</code><i>&nbsp;N</i><code>R]P</code></dt>
<dd>Specify the value of the Traffic Class field in the incoming packet to match along with an optional mask. Applies to all IPv6 based flow-types.</dd>
<dt><code>l4proto</code><i>&nbsp;N</i><code>R&nbsp;[Pm</code><i>&nbsp;N</i><code>R]P</code></dt>
<dd>Includes the layer 4 protocol number and optional mask. Valid only for flow-types ip4 and ip6.</dd>
<dt><code>src-port</code><i>&nbsp;N</i><code>R&nbsp;[Pm</code><i>&nbsp;N</i><code>R]P</code></dt>
<dd>Specify the value of the source port field (applicable to TCP/UDP packets) in the incoming packet to match along with an optional mask. Valid for flow-types ip4, tcp4, udp4, and sctp4 and their IPv6 equivalents.</dd>
<dt><code>dst-port</code><i>&nbsp;N</i><code>R&nbsp;[Pm</code><i>&nbsp;N</i><code>R]P</code></dt>
<dd>Specify the value of the destination port field (applicable to TCP/UDP packets)in the incoming packet to match along with an optional mask. Valid for flow-types ip4, tcp4, udp4, and sctp4 and their IPv6 equivalents.</dd>
<dt><code>spi</code><i>&nbsp;N</i><code>R&nbsp;[Pm</code><i>&nbsp;N</i><code>R]P</code></dt>
<dd>Specify the value of the security parameter index field (applicable to AH/ESP packets)in the incoming packet to match along with an optional mask. Valid for flow-types ip4, ah4, and esp4 and their IPv6 equivalents.</dd>
<dt><code>l4data</code><i>&nbsp;N</i><code>R&nbsp;[Pm</code><i>&nbsp;N</i><code>R]P</code></dt>
<dd>Specify the value of the first 4 Bytes of Layer 4 in the incoming packet to match along with an optional mask. Valid for ip4 and ip6 flow-types.</dd>
<dt><code>vlan-etype</code><i>&nbsp;N</i><code>R&nbsp;[Pm</code><i>&nbsp;N</i><code>R]P</code></dt>
<dd>Includes the VLAN tag Ethertype and an optional mask.</dd>
<dt><code>vlan</code><i>&nbsp;N</i><code>R&nbsp;[Pm</code><i>&nbsp;N</i><code>R]P</code></dt>
<dd>Includes the VLAN tag and an optional mask.</dd>
<dt><code>user-def</code><i>&nbsp;N</i><code>R&nbsp;[Pm</code><i>&nbsp;N</i><code>R]P</code></dt>
<dd>Includes 64-bits of user-specific data and an optional mask.</dd>
<dt><code>dst-mac</code>&nbsp;<i>xx</i><code>:</code><i>yy</i><code>:</code><i>zz</i><code>:</code><i>aa</i><code>:</code><i>bb</i><code>:</code><i>cc</i>&nbsp;[<code>m</code>&nbsp;<i>xx</i><code>:</code><i>yy</i><code>:</code><i>zz</i><code>:</code><i>aa</i><code>:</code><i>bb</i><code>:</code><i>cc</i>]</dt>
<dd>Includes the destination MAC address, specified as 6 bytes in hexadecimal separated by colons, along with an optional mask. Valid for all IP based flow-types.</dd>
<dt><code>action</code><i>&nbsp;N</i></dt>
<dd>Specifies the Rx queue to send packets to, or some other action. </dd>
<table>
<tr VALIGN=top>
<td><code>-1</code></td>
<td>Drop the matched flow
</td>
</tr>
<tr VALIGN=top>
<td><code>0 or higher</code></td>
<td>Rx queue to route the flow
</td>
</tr>
</table>
<dt><code>loc</code><i>&nbsp;N</i></dt>
<dd>Specify the location/ID to insert the rule. This will overwrite any rule present in that location and will not go through any of the rule ordering process.</dd>
<dt><code>delete</code><i>&nbsp;N</i></dt>
<dd>Deletes the RX classification rule with the given ID.</dd></dl>
</dl>
<dt><code>-w --get-dump</code></dt>
<dd>Retrieves and prints firmware dump for the specified network device. By default, it prints out the dump flag, version and length of the dump data. When <i>data</i> is indicated, then ethtool fetches the dump data and directs it to a <i>file.</i></dd>
<dt><code>-W --set-dump</code></dt>
<dd>Sets the dump flag for the device.</dd>
<dt><code>-T --show-time-stamping</code></dt>
<dd>Show the device&#8217;s time stamping capabilities and associated PTP hardware clock.</dd>
<dt><code>-x --show-rxfh-indir --show-rxfh</code></dt>
<dd>Retrieves the receive flow hash indirection table and/or RSS hash key.</dd>
<dt><code>-X --set-rxfh-indir --rxfh</code></dt>
<dd>Configures the receive flow hash indirection table and/or RSS hash key.</dd>
<dl>
<dl>
<dt><code>hkey</code></dt>
<dd>Sets RSS hash key of the specified network device. RSS hash key should be of device supported length. Hash key format must be in xx:yy:zz:aa:bb:cc format meaning both the nibbles of a byte should be mentioned even if a nibble is zero.</dd>
<dt><code>equal&nbsp;</code><i>N</i></dt>
<dd>Sets the receive flow hash indirection table to spread flows evenly between the first <i>N</i> receive queues.</dd>
<dt><code>weight</code> <i>W0 W1</i> &#8230;</dt>
<dd>Sets the receive flow hash indirection table to spread flows between receive queues according to the given weights. The sum of the weights must be non-zero and must not exceed the size of the indirection table.</dd>
<dt><code>default</code></dt>
<dd>Sets the receive flow hash indirection table to its default value.</dd></dl>
</dl>
<dt><code>-f --flash</code></dt>
<dd>Write a firmware image to flash or other non-volatile memory on the device.</dd>
<dl>
<dl>
<dt><i>file</i></dt>
<dd>Specifies the filename of the firmware image. The firmware must first be installed in one of the directories where the kernel firmware loader or firmware agent will look, such as /lib/firmware.</dd>
<dt><i>N</i></dt>
<dd>If the device stores multiple firmware images in separate regions of non-volatile memory, this parameter may be used to specify which region is to be written. The default is 0, requesting that all regions are written. All other values are driver-dependent.</dd></dl>
</dl>
<dt><code>-l --show-channels</code></dt>
<dd>Queries the specified network device for the numbers of channels it has. A channel is an IRQ and the set of queues that can trigger that IRQ.</dd>
<dt><code>-L --set-channels</code></dt>
<dd>Changes the numbers of channels of the specified network device.</dd>
<dl>
<dl>
<dt><code>rx</code><i>&nbsp;N</i></dt>
<dd>Changes the number of channels with only receive queues.</dd>
<dt><code>tx</code><i>&nbsp;N</i></dt>
<dd>Changes the number of channels with only transmit queues.</dd>
<dt><code>other</code><i>&nbsp;N</i></dt>
<dd>Changes the number of channels used only for other purposes e.g. link interrupts or SR-IOV co-ordination.</dd>
<dt><code>combined</code><i>&nbsp;N</i></dt>
<dd>Changes the number of multi-purpose channels.</dd></dl>
</dl>
<dt><code>-m --dump-module-eeprom --module-info</code></dt>
<dd>Retrieves and if possible decodes the EEPROM from plugin modules, e.g SFP+, QSFP. If the driver and module support it, the optical diagnostic information is also read and decoded.</dd>
<dt><code>--show-priv-flags</code></dt>
<dd>Queries the specified network device for its private flags. The names and meanings of private flags (if any) are defined by each network device driver.</dd>
<dt><code>--set-priv-flags</code></dt>
<dd>Sets the device&#8217;s private flags as specified.</dd>
<dl>
<dd><i>flag</i> <code>on</code>|<code>off</code> Sets the state of the named private flag.</dd></dl>
<dt><code>--show-eee</code></dt>
<dd>Queries the specified network device for its support of Energy-Efficient Ethernet (according to the IEEE 802.3az specifications)</dd>
<dt><code>--set-eee</code></dt>
<dd>Sets the device EEE behaviour.</dd>
<dl>
<dl>
<dt> <code>eee</code>&nbsp;<code>on</code>|<code>off</code></dt>
<dd>Enables/disables the device support of EEE.</dd>
<dt> <code>tx-lpi</code>&nbsp;<code>on</code>|<code>off</code></dt>
<dd>Determines whether the device should assert its Tx LPI.</dd>
<dt><code>advertise</code><i>&nbsp;N</i></dt>
<dd>Sets the speeds for which the device should advertise EEE capabilities. Values are as for <code>--change advertise</code></dd>
<dt><code>tx-timer</code><i>&nbsp;N</i></dt>
<dd>Sets the amount of time the device should stay in idle mode prior to asserting its Tx LPI (in microseconds). This has meaning only when Tx LPI is enabled.</dd></dl>
</dl>
</dl>
<h2>Bugs</h2>
<p>Not supported (in part or whole) on all network drivers.</p>
<h2>Author</h2>
<p><code>ethtool</code> was written by David Miller. </p>
<p> Modifications by Jeff Garzik, Tim Hockin, Jakub Jelinek, Andre Majorel, Eli Kupermann, Scott Feldman, Andi Kleen, Alexander Duyck, Sucheta Chakraborty, Jesse Brandeburg, Ben Hutchings.</p>
<h2>Availability</h2>
<p><code>ethtool</code> is available from <a rel="nofollow" href="http://www.kernel.org/pub/software/network/ethtool/">http://www.kernel.org/pub/software/network/ethtool/</a> �e�?</p>
</dl>