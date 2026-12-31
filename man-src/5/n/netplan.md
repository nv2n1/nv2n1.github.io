---
title: "netplan(5)"
name: "netplan"
section: "5"
letter: "n"
url: "/docs/linux/man/5-netplan/"
description: "netplan – YAML network configuration abstraction for various backends"
---

<p>netplan – YAML network configuration abstraction for various backends</p> <h2>SYNOPSIS</h2>
<pre><code>netplan [COMMAND|help]</code></pre><h2>COMMANDS</h2>
<p>See <b>netplan help</b> for a list of available commands on this system.</p> <h2>DESCRIPTION</h2>
<p>Distribution installers, cloud instantiation, image builds for particular devices, or any other way to deploy an operating system put its desired network configuration into YAML configuration file(s). During early boot, the Netplan &quot;network renderer&quot; runs which reads /{lib,etc,run}/netplan/*.yaml and writes configuration to /run to hand off control of devices to the specified networking daemon.</p>
<ul> <li>Configured devices get handled by systemd-networkd by default, unless explicitly marked as managed by a specific renderer (NetworkManager)</li> <li>Devices not covered by the network configuration do not get touched at all.</li> <li>Usable in initramfs (few dependencies and fast)</li> <li>No persistent generated configuration, only original YAML configuration</li> <li>Parser supports multiple configuration files to allow applications like libvirt or lxd to package expected network configuration (virbr0, lxdbr0), or to change the global default policy to use NetworkManager for everything.</li> <li>Retains the flexibility to change back ends/policy later or adjust to removing NetworkManager, as generated configuration is ephemeral.</li>
</ul> <h3>General structure</h3>
<p>Netplan configuration files use the <a href="http://yaml.org/spec/1.1/current.html">YAML</a> format. All /{lib,etc,run}/netplan/*.yaml are considered. Lexicographically later files (regardless of in which directory they are) amend (new mapping keys) or override (same mapping keys) previous ones. A file in /run/netplan completely shadows a file with same name in /etc/netplan, and a file in either of those directories shadows a file with the same name in /lib/netplan.</p>
<p>The top-level node in a Netplan configuration file is a network: mapping that contains version: 2 (the YAML currently being used by curtin, MAAS, etc. is version 1), and then device definitions grouped by their type, such as ethernets:, modems:, wifis:, or bridges:. These are the types that our renderer can understand and are supported by our back ends.</p>
<p>Each type block contains device definitions as a map where the keys (called &quot;configuration IDs&quot;) are defined as below.</p> <h3>Device configuration IDs</h3>
<p>The key names below the per-device-type definition maps (like ethernets:) are called &quot;ID&quot;s. They must be unique throughout the entire set of configuration files. Their primary purpose is to serve as anchor names for composite devices, for example to enumerate the members of a bridge that is currently being defined.</p>
<p>(Since 0.97) If an interface is defined with an ID in a configuration file; it will be brought up by the applicable renderer. To not have Netplan touch an interface at all, it should be completely omitted from the Netplan configuration files.</p>
<p>There are two physically/structurally different classes of device definitions, and the ID field has a different interpretation for each:</p>
<p>Physical devices</p> <p>(Examples: Ethernet, modem, Wi-Fi) These can dynamically come and go between reboots and even during runtime (hot plugging). In the generic case, they can be selected by match: rules on desired properties, such as name/name pattern, MAC address, driver, or device paths. In general these will match any number of devices (unless they refer to properties which are unique such as the full path or MAC address), so without further knowledge about the hardware these will always be considered as a group.</p>
<p>It is valid to specify no match rules at all, in which case the ID field is simply the interface name to be matched. This is mostly useful if you want to keep simple cases simple, and it's how network device configuration has been done for a long time.</p>
<p>If there are match: rules, then the ID field is a purely opaque name which is only being used for references from definitions of compound devices in the configuration.</p> <p>Virtual devices</p> <p>(Examples: veth, bridge, bond, vrf) These are fully under the control of the configuration file(s) and the network stack. I. e. these devices are being created instead of matched. Thus match: and set-name: are not applicable for these, and the ID field is the name of the created virtual device.</p> <h2>YAML configuration</h2> <h3>Top-level configuration structure</h3>
<p>The general structure of a Netplan YAML file is shown below.</p>
<dl> 
 
<dd> <pre>network<b>:</b>
  version<b>:</b> NUMBER
  renderer<b>:</b> STRING
  bonds<b>:</b> MAPPING
  bridges<b>:</b> MAPPING
  dummy-devices<b>:</b> MAPPING
  ethernets<b>:</b> MAPPING
  modems<b>:</b> MAPPING
  tunnels<b>:</b> MAPPING
  virtual-ethernets<b>:</b> MAPPING
  vlans<b>:</b> MAPPING
  vrfs<b>:</b> MAPPING
  wifis<b>:</b> MAPPING
  nm-devices<b>:</b> MAPPING
    </pre> </dd>
</dl>
<dl> 
<dt>•</dt> 
<dd><b></b><b>version</b><b></b> (number)</dd>
</dl> <p>Defines what version of the configuration format is used. The only value supported is 2. Defaults to 2 if not defined.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>renderer</b><b></b> (scalar)</dd>
</dl> <p>Defines what network configuration tool will be used to set up your configuration. Valid values are networkd and NetworkManager. Defaults to networkd if not defined.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>bonds</b><b></b> (mapping)</dd>
</dl> <p>Creates and configures link aggregation (bonding) devices.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>bridges</b><b></b> (mapping)</dd>
</dl> <p>Creates and configures bridge devices.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>dummy-devices</b><b></b> (mapping) – since 0.107</dd>
</dl> <p>Creates and configures virtual devices.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>ethernets</b><b></b> (mapping)</dd>
</dl> <p>Configures physical Ethernet interfaces.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>modems</b><b></b> (mapping)</dd>
</dl> <p>Configures modems</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>tunnels</b><b></b> (mapping)</dd>
</dl> <p>Creates and configures different types of virtual tunnels.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>virtual-ethernets</b><b></b> (mapping) – since 0.107</dd>
</dl> <p>Creates and configures Virtual Ethernet (veth) devices.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>vlans</b><b></b> (mapping)</dd>
</dl> <p>Creates and configures VLANs.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>vrfs</b><b></b> (mapping)</dd>
</dl> <p>Configures Virtual Routing and Forwarding (VRF) devices.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>wifis</b><b></b> (mapping)</dd>
</dl> <p>Configures physical Wi-Fi interfaces as client, adhoc or access point.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>nm-devices</b><b></b> (mapping)</dd>
</dl> <p>nm-devices are used in situations where Netplan doesn't support the connection type. The raw configuration expected by NetworkManager can be defined and will be passed as is (passthrough) to the .nmconnection file. Users will not normally use this type of device.</p> <p>All the properties for all the device types will be described in the next sections.</p> <h3>Properties for physical device types</h3>
<p>These properties are used with physical devices such as Ethernet and Wi-Fi network interfaces.</p>
<p><b>Note:</b> Some options will not work reliably for devices matched by name only and rendered by networkd, due to interactions with device renaming in udev. Match devices by MAC when setting options like: wakeonlan or *-offload.</p>
<dl> 
<dt>•</dt> 
<dd><b></b><b>match</b><b></b> (mapping)</dd>
</dl> <p>This selects a subset of available physical devices by various hardware properties. The following configuration will then apply to all matching devices, as soon as they appear. <i>All</i> specified properties must match.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>name</b><b></b> (scalar)</dd>
</dl> <p>Current interface name. Globs are supported, and the primary use case for matching on names, as selecting one fixed name can be more easily achieved with having no match: at all and just using the ID (see above). (NetworkManager: as of v1.14.0)</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>macaddress</b><b></b> (scalar)</dd>
</dl> <p>6-byte permanent MAC address of the device in the form XX:XX:XX:XX:XX:XX or 20 bytes for InfiniBand devices (IPoIB). Globs are not allowed. This doesn't match virtual MAC addresses for veth, bridge, bond, vlan, ...</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>driver</b><b></b> (scalar or sequence of scalars) – sequence since 0.104</dd>
</dl> <p>Kernel driver name, corresponding to the DRIVER udev property. A sequence of globs is supported, any of which must match. Matching on driver is <i>only</i> supported with networkd.</p> <p>Examples:</p>
<dl> 
<dt>•</dt> 
<dd>All cards on second PCI bus:</dd>
<dd> <pre>network<b>:</b>
  ethernets<b>:</b>
    myinterface<b>:</b>
      match<b>:</b>
        name<b>:</b> enp2*
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Fixed MAC address:</dd>
<dd> <pre>network<b>:</b>
  ethernets<b>:</b>
    interface0<b>:</b>
      match<b>:</b>
        macaddress<b>:</b> 11:22:33:AA:BB:FF
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>First card of driver ixgbe:</dd>
<dd> <pre>network<b>:</b>
  ethernets<b>:</b>
    nic0<b>:</b>
      match<b>:</b>
        driver<b>:</b> ixgbe
        name<b>:</b> en*s0
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>First card with a driver matching bcmgenet or smsc*:</dd>
<dd> <pre>network<b>:</b>
  ethernets<b>:</b>
    nic0<b>:</b>
      match<b>:</b>
        driver<b>:</b> <b>[</b>&quot;bcmgenet&quot;<b>,</b> &quot;smsc*&quot;<b>]</b>
        name<b>:</b> en*
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd><b></b><b>set-name</b><b></b> (scalar)</dd>
</dl> <p>When matching on unique properties such as path or MAC, or with additional assumptions such as &quot;there will only ever be one Wi-Fi device&quot;, match rules can be written so that they only match one device. Then this property can be used to give that device a more specific or desirable name than the default from udev ifnames. Any additional device that satisfies the match rules will then fail to get renamed and keep the original kernel name (and dmesg will show an error).</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>wakeonlan</b><b></b> (boolean)</dd>
</dl> <p>Enable wake on LAN. Off by default.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>emit-lldp</b><b></b> (boolean) – since 0.99</dd>
</dl> <p>(networkd back end only) Whether to emit LLDP packets. Off by default.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>receive-checksum-offload</b><b></b> (boolean) – since 0.104</dd>
</dl> <p>(networkd back end only) If set to true (false), the hardware offload for checksumming of ingress network packets is enabled (disabled). When unset, the kernel's default will be used.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>transmit-checksum-offload</b><b></b> (boolean) – since 0.104</dd>
</dl> <p>(networkd back end only) If set to true (false), the hardware offload for checksumming of egress network packets is enabled (disabled). When unset, the kernel's default will be used.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>tcp-segmentation-offload</b><b></b> (boolean) – since 0.104</dd>
</dl> <p>(networkd back end only) If set to true (false), the TCP Segmentation Offload (TSO) is enabled (disabled). When unset, the kernel's default will be used.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>tcp6-segmentation-offload</b><b></b> (boolean) – since 0.104</dd>
</dl> <p>(networkd back end only) If set to true (false), the TCP6 Segmentation Offload (tx-tcp6-segmentation) is enabled (disabled). When unset, the kernel's default will be used.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>generic-segmentation-offload</b><b></b> (boolean) – since 0.104</dd>
</dl> <p>(networkd back end only) If set to true (false), the Generic Segmentation Offload (GSO) is enabled (disabled). When unset, the kernel's default will be used.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>generic-receive-offload</b><b></b> (boolean) – since 0.104</dd>
</dl> <p>(networkd back end only) If set to true (false), the Generic Receive Offload (GRO) is enabled (disabled). When unset, the kernel's default will be used.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>large-receive-offload</b><b></b> (boolean) – since 0.104</dd>
</dl> <p>(networkd back end only) If set to true (false), the Large Receive Offload (LRO) is enabled (disabled). When unset, the kernel's default will be used.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>openvswitch</b><b></b> (mapping) – since 0.100</dd>
</dl> <p>This provides additional configuration for the openvswitch network device. If Open vSwitch is not available on the system, Netplan treats the presence of openvswitch configuration as an error.</p>
<p>Any supported network device that is declared with the openvswitch mapping (or any bond/bridge that includes an interface with an openvswitch configuration) will be created in openvswitch instead of the defined renderer. In the case of a vlan definition declared the same way, Netplan will create a fake VLAN bridge in openvswitch with the requested vlan properties.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>external-ids</b><b></b> (mapping) – since 0.100</dd>
</dl> <p>Passed-through directly to Open vSwitch</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>other-config</b><b></b> (mapping) – since 0.100</dd>
</dl> <p>Passed-through directly to Open vSwitch</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>lacp</b><b></b> (scalar) – since 0.100</dd>
</dl> <p>Valid for bond interfaces. Accepts active, passive or off (the default).</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>fail-mode</b><b></b> (scalar) – since 0.100</dd>
</dl> <p>Valid for bridge interfaces. Accepts secure or standalone (the default).</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>mcast-snooping</b><b></b> (boolean) – since 0.100</dd>
</dl> <p>Valid for bridge interfaces. False by default.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>protocols</b><b></b> (sequence of scalars) – since 0.100</dd>
</dl> <p>Valid for bridge interfaces or the network section. List of protocols to be used when negotiating a connection with the controller. Accepts OpenFlow10, OpenFlow11, OpenFlow12, OpenFlow13, OpenFlow14, and OpenFlow15.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>rstp</b><b></b> (boolean) – since 0.100</dd>
</dl> <p>Valid for bridge interfaces. False by default.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>controller</b><b></b> (mapping) – since 0.100</dd>
</dl> <p>Valid for bridge interfaces. Specify an external OpenFlow controller.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>addresses</b><b></b> (sequence of scalars)</dd>
</dl> <p>Set the list of addresses to use for the controller targets. The syntax of these addresses is as defined in <b></b><b>ovs-vsctl</b><b></b>(8). Example: addresses: [tcp:127.0.0.1:6653, &quot;ssl:[fe80::1234%eth0]:6653&quot;].</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>connection-mode</b><b></b> (scalar)</dd>
</dl> <p>Set the connection mode for the controller. Supported options are in-band and out-of-band. The default is in-band.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>ports</b><b></b> (sequence of sequence of scalars) – since 0.100</dd>
</dl> <p>Open vSwitch patch ports. Each port is declared as a pair of names which can be referenced as interfaces in dependent virtual devices (bonds, bridges).</p> <p>Example:</p>
<dl> 
 
<dd> <pre>openvswitch<b>:</b>
  ports<b>:</b>
    <b>-</b> <b>[</b>patch0-1<b>,</b> patch1-0<b>]</b>
    </pre> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b></b><b>ssl</b><b></b> (mapping) – since 0.100</dd>
</dl> <p>Valid for global openvswitch settings. Options for configuring SSL server endpoint for the switch.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>ca-cert</b><b></b> (scalar)</dd>
</dl> <p>Path to a file containing the CA certificate to be used.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>certificate</b><b></b> (scalar)</dd>
</dl> <p>Path to a file containing the server certificate.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>private-key</b><b></b> (scalar)</dd>
</dl> <p>Path to a file containing the private key for the server.</p> <h3>Properties for all device types</h3>
<dl> 
<dt>•</dt> 
<dd><b></b><b>renderer</b><b></b> (scalar)</dd>
</dl> <p>Use the given networking back end for this definition. Currently supported are networkd and NetworkManager. This property can be specified globally in network:, for a device type (in e.g. ethernets:) or for a particular device definition. Default is networkd.</p>
<p>(Since 0.99) The renderer property has one additional acceptable value for VLAN objects (i.e. defined in vlans:): sriov. If a VLAN is defined with the sriov renderer for an SR-IOV Virtual Function interface, this causes Netplan to set up a hardware VLAN filter for it. There can be only one defined per VF.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>dhcp4</b><b></b> (boolean)</dd>
</dl> <p>Enable DHCP for IPv4. Off by default.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>dhcp6</b><b></b> (boolean)</dd>
</dl> <p>Enable DHCP for IPv6. Off by default. This covers both stateless DHCP - where the DHCP server supplies information like DNS name servers but not the IP address - and stateful DHCP, where the server provides both the address and the other information.</p>
<p>If you are in an IPv6-only environment with completely stateless auto-configuration (SLAAC with RDNSS), this option can be set to cause the interface to be brought up. (Setting accept-ra alone is not sufficient.) Auto-configuration will still honour the contents of the router advertisement and only use DHCP if requested in the RA.</p>
<p>Note that <b></b><b>rdnssd</b><b></b>(8) is required to use RDNSS with networkd. No extra software is required for NetworkManager.</p> <ul> <li><b></b><b>ipv6-mtu</b><b></b> (scalar) – since 0.98 &gt; Set the IPv6 MTU (only supported with networkd back end). Note &gt; that needing to set this is an unusual requirement. &gt; &gt; <b>Requires feature: </b><b>ipv6-mtu</b><b></b></li> <li><b></b><b>ipv6-privacy</b><b></b> (boolean)</li>
</ul> <p>Enable IPv6 Privacy Extensions (RFC 4941) for the specified interface, and prefer temporary addresses. Defaults to false - no privacy extensions. There is currently no way to have a private address but prefer the public address.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>link-local</b><b></b> (sequence of scalars)</dd>
</dl> <p>Configure the link-local addresses to bring up. Valid options are ipv4 and ipv6, which respectively allow enabling IPv4 and IPv6 link local addressing. If this field is not defined, the default is to enable only IPv6 link-local addresses. If the field is defined but configured as an empty set, IPv6 link-local addresses are disabled as well as IPv4 link- local addresses.</p>
<p>This feature enables or disables link-local addresses for a protocol, but the actual implementation differs per back end. On networkd, this directly changes the behaviour and may add an extra address on an interface. When using the NetworkManager back end, enabling link-local has no effect if the interface also has DHCP enabled.</p> <p>Examples:</p>
<ul> <li>Enable only IPv4 link-local: link-local: [ ipv4 ]</li> <li>Enable all link-local addresses: link-local: [ ipv4, ipv6 ]</li> <li>Disable all link-local addresses: link-local: [ ]</li>
</ul> <dl> 
<dt>•</dt> 
<dd><b></b><b>ignore-carrier</b><b></b> (boolean) – since 0.104</dd>
</dl> <p>(networkd back end only) Allow the specified interface to be configured even if it has no carrier.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>critical</b><b></b> (boolean)</dd>
</dl> <p>Designate the connection as &quot;critical to the system&quot;, meaning that special care will be taken by to not release the assigned IP when the daemon is restarted. (not recognised by NetworkManager)</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>dhcp-identifier</b><b></b> (scalar)</dd>
</dl> <p>(networkd back end only) Sets the source of DHCP (v4) client identifier. If mac is specified, the MAC address of the link is used. If this option is omitted, or if duid is specified, networkd will generate an RFC4361-compliant client identifier for the interface by combining the link's IAID and DUID.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>dhcp4-overrides</b><b></b> (mapping)</dd>
</dl> <p>(networkd back end only) Overrides default DHCP behaviour; see the DHCP Overrides section below.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>dhcp6-overrides</b><b></b> (mapping)</dd>
</dl> <p>(networkd back end only) Overrides default DHCP behaviour; see the DHCP Overrides section below.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>accept-ra</b><b></b> (boolean)</dd>
</dl> <p>Accept Router Advertisement that would have the kernel configure IPv6 by itself. When enabled, accept Router Advertisements. When disabled, do not respond to Router Advertisements. If unset use the host kernel default setting.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>ra-overrides</b><b></b> (mapping) – since 1.1</dd>
</dl> <p>(networkd back end only) Overrides default IPv6 Router Advertisement (RA) behaviour; see the IPv6 Router Advertisement Overrides section below.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>addresses</b><b></b> (sequence of scalars and mappings)</dd>
</dl> <p>Add static addresses to the interface in addition to the ones received through DHCP or RA. Each sequence entry is in CIDR notation, i.e. of the form addr/prefixlen. addr is an IPv4 or IPv6 address as recognised by <b></b><b>inet_pton</b><b></b>(3) and prefixlen the number of bits of the subnet.</p>
<p>For virtual devices (bridges, bonds, VLAN) if there is no address configured and DHCP is disabled, the interface may still be brought online, but will not be addressable from the network.</p>
<p>In addition to the addresses themselves one can specify configuration parameters as mappings. Current supported options are:</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>lifetime</b><b></b> (scalar) – since 0.100</dd>
</dl> <p>Default: forever. This can be forever or 0 and corresponds to the PreferredLifetime option in the Address section of systemd-networkd. Currently supported on the networkd back end only.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>label</b><b></b> (scalar) – since 0.100</dd>
</dl> <p>An IP address label, equivalent to the ip address label command. Currently supported on the networkd back end only.</p> <p>Examples:</p>
<ul> <li>Simple: addresses: [192.168.14.2/24, &quot;2001:1::1/64&quot;]</li> <li>Advanced:</li>
</ul> <dl> 
 
<dd> <pre>network<b>:</b>
  ethernets<b>:</b>
    eth0<b>:</b>
      addresses<b>:</b>
        <b>-</b> &quot;10.0.0.15/24&quot;<b>:</b>
            lifetime<b>:</b> 0
            label<b>:</b> &quot;maas&quot;
        <b>-</b> &quot;2001:1::1/64&quot;
    </pre> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b></b><b>ipv6-address-generation</b><b></b> (scalar) – since 0.99</dd>
</dl> <p>Configure method for creating the address for use with RFC4862 IPv6 Stateless Address Auto-configuration. Possible values are eui64 or stable-privacy.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>ipv6-address-token</b><b></b> (scalar) – since 0.100</dd>
</dl> <p>Define an IPv6 address token for creating a static interface identifier for IPv6 Stateless Address Auto-configuration. This is mutually exclusive with ipv6-address-generation.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>gateway4</b><b></b>, <b></b><b>gateway6</b><b></b> (scalar)</dd>
</dl> <p>Deprecated, see Default routes. Set default gateway for IPv4/6, for manual address configuration. This requires setting addresses too. Gateway IP addresses must be in a form recognised by <b></b><b>inet_pton</b><b></b>(3). There should only be a single gateway per IP address family set in your global configuration, to make it unambiguous. If you need multiple default routes, please define them via routing-policy.</p> <p>Examples</p>
<ul> <li>IPv4: gateway4: 172.16.0.1</li> <li>IPv6: gateway6: &quot;2001:4::1&quot;</li>
</ul> <dl> 
<dt>•</dt> 
<dd><b></b><b>nameservers</b><b></b> (mapping)</dd>
</dl> <p>Set DNS servers and search domains, for manual address configuration. There are two supported fields: addresses: is a list of IPv4 or IPv6 addresses similar to gateway*, and search: is a list of search domains.</p> <p>Example:</p>
<dl> 
 
<dd> <pre>network<b>:</b>
  ethernets<b>:</b>
    id0<b>:</b>
      <b>[</b>...<b>]</b>
      nameservers<b>:</b>
        search<b>:</b> <b>[</b>lab<b>,</b> home<b>]</b>
        addresses<b>:</b> <b>[</b>8.8.8.8<b>,</b> &quot;FEDC::1&quot;<b>]</b>
    </pre> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b></b><b>macaddress</b><b></b> (scalar)</dd>
</dl> <p>Set the device's MAC address. The MAC address must be in the form &quot;XX:XX:XX:XX:XX:XX&quot;. The following special options are also accepted: permanent and random. In addition to these options, the NetworkManager renderer also accepts stable, stable-ssid (Wi-Fi only) and preserve.</p>
<p><b>Note:</b> This will not work reliably for devices matched by name only and rendered by networkd, due to interactions with device renaming in udev. Match devices by MAC when setting MAC addresses.</p> <p>Example:</p>
<dl> 
 
<dd> <pre>network<b>:</b>
  ethernets<b>:</b>
    id0<b>:</b>
      match<b>:</b>
        macaddress<b>:</b> 52:54:00:6b:3c:58
      <b>[</b>...<b>]</b>
      macaddress<b>:</b> 52:54:00:6b:3c:59
    </pre> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b></b><b>mtu</b><b></b> (scalar)</dd>
</dl> <p>Set the Maximum Transmission Unit for the interface. The default is 1500. Valid values depend on your network interface.</p>
<p><b>Note:</b> This will not work reliably for devices matched by name only and rendered by networkd, due to interactions with device renaming in udev. Match devices by MAC when setting MTU.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>optional</b><b></b> (boolean)</dd>
</dl> <p>An optional device is not required for booting. Normally, networkd will wait some time for device to become configured before proceeding with booting. However, if a device is marked as optional, networkd will not wait for it. This is <i>only</i> supported by networkd, and the default is false.</p> <p>Example:</p>
<dl> 
 
<dd> <pre>network<b>:</b>
  ethernets<b>:</b>
    eth7<b>:</b>
<i>      # this is plugged into a test network that is often</i>
<i>      # down - don't wait for it to come up during boot.</i>
      dhcp4<b>:</b> true
      optional<b>:</b> true
    </pre> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b></b><b>optional-addresses</b><b></b> (sequence of scalars)</dd>
</dl> <p>Specify types of addresses that are not required for a device to be considered online. This changes the behaviour of back ends at boot time to avoid waiting for addresses that are marked optional, and thus consider the interface as &quot;usable&quot; sooner. This does not disable these addresses, which will be brought up anyway.</p> <p>Example:</p>
<dl> 
 
<dd> <pre>network<b>:</b>
  ethernets<b>:</b>
    eth7<b>:</b>
      dhcp4<b>:</b> true
      dhcp6<b>:</b> true
      optional-addresses<b>:</b> <b>[</b> ipv4-ll<b>,</b> dhcp6 <b>]</b>
    </pre> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b></b><b>activation-mode</b><b></b> (scalar) – since 0.103</dd>
</dl> <p>Allows specifying the management policy of the selected interface. By default, Netplan brings up any configured interface if possible. Using the activation-mode setting users can override that behaviour by either specifying manual, to hand over control over the interface state to the administrator or (for networkd back end <i>only</i>) off to force the link in a down state at all times. Any interface with activation-mode defined is implicitly considered optional. Supported officially as of networkd v248+.</p> <p>Example:</p>
<dl> 
 
<dd> <pre>network<b>:</b>
  ethernets<b>:</b>
    eth1<b>:</b>
<i>      # this interface will not be put into an UP state automatically</i>
      dhcp4<b>:</b> true
      activation-mode<b>:</b> manual
    </pre> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b></b><b>routes</b><b></b> (sequence of mappings)</dd>
</dl> <p>Configure static routing for the device; see the Routing section below.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>routing-policy</b><b></b> (sequence of mappings)</dd>
</dl> <p>Configure policy routing for the device; see the Routing section below.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>neigh-suppress</b><b></b> (scalar) – since 0.105</dd>
</dl> <p>Takes a boolean. Configures whether ARP and ND neighbour suppression is enabled for this bridge port. When unset, the kernel's default will be used.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>hairpin</b><b></b> (scalar) – since <b>1.0</b></dd>
</dl> <p>Takes a boolean. Configures whether traffic may be sent back out of the bridge port on which it was received. When this flag is false, then the bridge does not forward traffic back out of the receiving port. When unset, the back end default is used.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>port-mac-learning</b><b></b> (scalar) – since <b>1.0</b></dd>
</dl> <p>Takes a boolean. Configures whether MAC address learning is enabled for this bridge port. When unset, the kernel default is used. Currently supported on the networkd back end only.</p> <h3>DHCP Overrides</h3>
<p>Several DHCP behaviour overrides are available. Most currently only have any effect when using the networkd back end, with the exception of use-routes and route-metric.</p>
<p>Overrides only have an effect if the corresponding dhcp4 or dhcp6 is set to true.</p>
<p>If both dhcp4 and dhcp6 are true, the networkd back end requires that dhcp4-overrides and dhcp6-overrides contain the same keys and values. If the values do not match, an error will be shown and the network configuration will not be applied.</p>
<p>When using the NetworkManager back end, different values may be specified for dhcp4-overrides and dhcp6-overrides, and will be applied to the DHCP client processes as specified in the Netplan YAML.</p>
<dl> 
<dt>•</dt> 
<dd><b></b><b>dhcp4-overrides</b><b></b>, <b></b><b>dhcp6-overrides</b><b></b> (mapping)</dd>
</dl> <p>The dhcp4-overrides and dhcp6-override mappings override the default DHCP behaviour.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>use-dns</b><b></b> (boolean)</dd>
</dl> <p>Default: true. When true, the DNS servers received from the DHCP server will be used and take precedence over any statically configured ones. Currently only has an effect on the networkd back end.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>use-ntp</b><b></b> (boolean)</dd>
</dl> <p>Default: true. When true, the NTP servers received from the DHCP server will be used by systemd-timesyncd and take precedence over any statically configured ones. Currently only has an effect on the networkd back end.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>send-hostname</b><b></b> (boolean)</dd>
</dl> <p>Default: true. When true, the machine hostname will be sent to the DHCP server. Currently only has an effect on the networkd back end.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>use-hostname</b><b></b> (boolean)</dd>
</dl> <p>Default: true. When true, the hostname received from the DHCP server will be set as the transient hostname of the system. Currently only has an effect on the networkd back end.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>use-mtu</b><b></b> (boolean)</dd>
</dl> <p>Default: true. When true, the MTU received from the DHCP server will be set as the MTU of the network interface. When false, the MTU advertised by the DHCP server will be ignored. Currently only has an effect on the networkd back end.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>hostname</b><b></b> (scalar)</dd>
</dl> <p>Use this value for the hostname which is sent to the DHCP server, instead of machine's hostname. Currently only has an effect on the networkd back end.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>use-routes</b><b></b> (boolean)</dd>
</dl> <p>Default: true. When true, the routes received from the DHCP server will be installed in the routing table normally. When set to false, routes from the DHCP server will be ignored: in this case, the user is responsible for adding static routes if necessary for correct network operation. This allows users to avoid installing a default gateway for interfaces configured via DHCP. Available for both the networkd and NetworkManager back ends.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>route-metric</b><b></b> (scalar)</dd>
</dl> <p>Use this value for default metric for automatically-added routes. Use this to prioritise routes for devices by setting a lower metric on a preferred interface. Available for both the networkd and NetworkManager back ends.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>use-domains</b><b></b> (scalar) – since 0.98</dd>
</dl> <p>Takes a boolean, or the special value route. When true, the domain name received from the DHCP server will be used as DNS search domain over this link, similar to the effect of the Domains= setting. If set to route, the domain name received from the DHCP server will be used for routing DNS queries only, but not for searching, similar to the effect of the Domains= setting when the argument is prefixed with ~ (tilde).</p>
<p><b>Requires feature: </b><b>dhcp-use-domains</b><b></b></p> <h3>IPv6 Router Advertisement Overrides</h3>
<p>Overrides for IPv6 Router Advertisement (RA) behaviour (only supported with networkd back end).</p>
<dl> 
<dt>•</dt> 
<dd><b></b><b>ra-overrides</b><b></b> (mapping) – since 1.1</dd>
</dl> <p>The ra-overrides mappings override the default IPv6 Router Advertisement behaviour.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>use-dns</b><b></b> (boolean)</dd>
</dl> <p>Default: true. When true, the DNS servers received from the Router Advertisement will be used. Currently only has an effect on the networkd back end.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>use-domains</b><b></b> (scalar)</dd>
</dl> <p>Takes a boolean, or the special value route. When true, the domain name received from the Router Advertisement will be used as DNS search domain over this link. If set to route, the domain name received from the IPv6 RA will be used for routing DNS queries only, but not for searching. Defaults to false.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>table</b><b></b> (scalar)</dd>
</dl> <p>The routing table number for routes received in the IPv6 RA. Allowed values are positive integers starting from 1. Some values are already in use to refer to specific routing tables: see {/etc,/usr/share}/iproute2/rt_tables.</p> <h3>Routing</h3>
<p>Complex routing is possible with Netplan. Standard static routes as well as policy routing using routing tables are supported via the networkd back end.</p>
<p>These options are available for all types of interfaces.</p> <h3>Default routes</h3>
<p>The most common need for routing concerns the definition of default routes to reach the wider internet. Those default routes can only defined once per IP family and routing table. A typical example would look like the following:</p>
<dl> 
 
<dd> <pre>network<b>:</b>
  ethernets<b>:</b>
    eth0<b>:</b>
      <b>[</b>...<b>]</b>
      routes<b>:</b>
        <b>-</b> to<b>:</b> default<i> # could be 0.0.0.0/0 optionally</i>
          via<b>:</b> 10.0.0.1
          metric<b>:</b> 100
          on-link<b>:</b> true
          advertised-mss<b>:</b> 1400
        <b>-</b> to<b>:</b> default<i> # could be ::/0 optionally</i>
          via<b>:</b> cf02:de:ad:be:ef::2
    eth1<b>:</b>
      <b>[</b>...<b>]</b>
      routes<b>:</b>
        <b>-</b> to<b>:</b> default
          via<b>:</b> 172.134.67.1
          metric<b>:</b> 100
          on-link<b>:</b> true
<i>          # Not on the main routing table,</i>
<i>          # does not conflict with the eth0 default route</i>
      table<b>:</b> 76
    </pre> </dd>
</dl>
<dl> 
<dt>•</dt> 
<dd><b></b><b>routes</b><b></b> (mapping)</dd>
</dl> <p>The routes block defines standard static routes for an interface. At least to must be specified. If type is local or nat a default scope of host is assumed. If type is unicast and no gateway (via) is given or type is broadcast, multicast or anycast a default scope of link is assumed. Otherwise, a global scope is the default setting.</p>
<p>For from, to and via, both IPv4 and IPv6 addresses are recognised, and must be in the form addr/prefixlen or addr.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>from</b><b></b> (scalar)</dd>
</dl> <p>Set a source IP address for traffic going through the route. (NetworkManager: as of v1.8.0)</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>to</b><b></b> (scalar)</dd>
</dl> <p>Destination address for the route.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>via</b><b></b> (scalar)</dd>
</dl> <p>Address to the gateway to use for this route.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>on-link</b><b></b> (boolean)</dd>
</dl> <p>When set to true, specifies that the route is directly connected to the interface. (NetworkManager: as of v1.12.0 for IPv4 and v1.18.0 for IPv6)</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>metric</b><b></b> (scalar)</dd>
</dl> <p>The relative priority of the route. Must be a positive integer value.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>type</b><b></b> (scalar)</dd>
</dl> <p>The type of route. Valid options are unicast (default), anycast, blackhole, broadcast, local, multicast, nat, prohibit, throw, unreachable or xresolve.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>scope</b><b></b> (scalar)</dd>
</dl> <p>The route scope, how wide-ranging it is to the network. Possible values are global, link, or host. Applies to IPv4 only.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>table</b><b></b> (scalar)</dd>
</dl> <p>The table number to use for the route. In some scenarios, it may be useful to set routes in a separate routing table. It may also be used to refer to routing policy rules which also accept a table parameter. Allowed values are positive integers starting from 1. Some values are already in use to refer to specific routing tables: see /etc/iproute2/rt_tables. (NetworkManager: as of v1.10.0)</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>mtu</b><b></b> (scalar) – since 0.101</dd>
</dl> <p>The MTU to be used for the route, in bytes. Must be a positive integer value.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>congestion-window</b><b></b> (scalar) – since 0.102</dd>
</dl> <p>The congestion window to be used for the route, represented by number of segments. Must be a positive integer value.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>advertised-receive-window</b><b></b> (scalar) – since 0.102</dd>
</dl> <p>The receive window to be advertised for the route, represented by number of segments. Must be a positive integer value.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>advertised-mss</b><b></b> (scalar) – since 1.1</dd>
</dl> <p>The Maximum MSS ('Maximal Segment Size') to advertise to these destinations when establishing TCP connections. If it is not given, Linux uses a default value calculated from the first hop device MTU. Must be a positive integer.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>routing-policy</b><b></b> (mapping)</dd>
</dl> <p>The routing-policy block defines extra routing policy for a network, where traffic may be handled specially based on the source IP, firewall marking, etc.</p>
<p>For from, to, both IPv4 and IPv6 addresses are recognised, and must be in the form addr/prefixlen or addr.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>from</b><b></b> (scalar)</dd>
</dl> <p>Set a source IP address to match traffic for this policy rule.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>to</b><b></b> (scalar)</dd>
</dl> <p>Match on traffic going to the specified destination.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>table</b><b></b> (scalar)</dd>
</dl> <p>The table number to match for the route. In some scenarios, it may be useful to set routes in a separate routing table. It may also be used to refer to routes which also accept a table parameter. Allowed values are positive integers starting from 1. Some values are already in use to refer to specific routing tables: see /etc/iproute2/rt_tables.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>priority</b><b></b> (scalar)</dd>
</dl> <p>Specify a priority for the routing policy rule, to influence the order in which routing rules are processed. A higher number means lower priority: rules are processed in order by increasing priority number. Specifying an explicit, unique, priority for each routing policy rule is strongly recommended and is mandatory on the NetworkManager back-end.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>mark</b><b></b> (scalar)</dd>
</dl> <p>Have this routing policy rule match on traffic that has been marked by the iptables firewall with this value. Allowed values are positive integers starting from 1.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>type-of-service</b><b></b> (scalar)</dd>
</dl> <p>Match this policy rule based on the type of service number applied to the traffic.</p> <p>(yaml-auth)= ## Authentication</p>
<p>Netplan supports advanced authentication settings for Ethernet and Wi-Fi interfaces, as well as individual Wi-Fi networks, by means of the auth block.</p>
<dl> 
<dt>•</dt> 
<dd><b></b><b>auth</b><b></b> (mapping)</dd>
</dl> <p>Specifies authentication settings for a device of type ethernets:, or an access-points: entry on a wifis: device.</p>
<p>The auth block supports the following properties:</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>key-management</b><b></b> (scalar)</dd>
</dl> <p>The supported key management modes are none (no key management); psk (WPA with pre-shared key, common for home Wi-Fi); psk-sha256 (WPA2 with pre-shared key, common for home Wi-Fi); eap (WPA with EAP, common for enterprise Wi-Fi); eap-sha256 (used with WPA3-Enterprise); eap-suite-b-192 (used with WPA3-Enterprise); sae (used by WPA3); and 802.1x (used primarily for wired Ethernet connections).</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>password</b><b></b> (scalar)</dd>
</dl> <p>The password string for EAP, or the pre-shared key for WPA-PSK.</p> <p>The following properties can be used if key-management is eap or 802.1x:</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>method</b><b></b> (scalar)</dd>
</dl> <p>The EAP method to use. The supported EAP methods are tls (TLS), peap (Protected EAP), leap (Lightweight EAP), pwd (EAP Password) and ttls (Tunnelled TLS).</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>identity</b><b></b> (scalar)</dd>
</dl> <p>The identity to use for EAP.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>anonymous-identity</b><b></b> (scalar)</dd>
</dl> <p>The identity to pass over the unencrypted channel if the chosen EAP method supports passing a different tunnelled identity.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>ca-certificate</b><b></b> (scalar)</dd>
</dl> <p>Path to a file with one or more trusted certificate authority (CA) certificates.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>client-certificate</b><b></b> (scalar)</dd>
</dl> <p>Path to a file containing the certificate to be used by the client during authentication.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>client-key</b><b></b> (scalar)</dd>
</dl> <p>Path to a file containing the private key corresponding to client-certificate.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>client-key-password</b><b></b> (scalar)</dd>
</dl> <p>Password to use to decrypt the private key specified in client-key if it is encrypted.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>phase2-auth</b><b></b> (scalar) – since 0.99</dd>
</dl> <p>Phase 2 authentication mechanism.</p> <h3>Properties for device type ethernets</h3>
<p><b></b><b>Status</b><b></b>: Optional.</p>
<p><b></b><b>Purpose</b><b></b>: Use the ethernets key to configure Ethernet interfaces.</p>
<p><b></b><b>Structure</b><b></b>: The key consists of a mapping of Ethernet interface IDs. Each ethernet has a number of configuration options. You don't need to define each interface by their name inside the ethernets mapping. You can use any ID that describes the interface and match the actual network card using the match key. The general configuration structure for Ethernet is shown below.</p>
<dl> 
 
<dd> <pre>network<b>:</b>
  ethernets<b>:</b>
    device-id<b>:</b>
      ...
    </pre> </dd>
</dl>
<p>device-id is the interface identifier. If you use the interface name as the ID, Netplan will match that interface.</p>
<p>Consider the example below. In this case, an interface called eth0 will be configured with DHCP.</p>
<dl> 
 
<dd> <pre>network<b>:</b>
  ethernets<b>:</b>
    eth0<b>:</b>
      dhcp4<b>:</b> true
    </pre> </dd>
</dl>
<p>The device-id can be any descriptive name your find meaningful. Although, if it doesn't match a real interface name, you must use the property match to identify the device you want to configure.</p>
<p>The example below defines an Ethernet connection called isp-interface (supposedly an external interface connected to the Internet Service Provider) and uses match to apply the configuration to the physical device with MAC address aa:bb:cc:00:11:22.</p>
<dl> 
 
<dd> <pre>network<b>:</b>
  ethernets<b>:</b>
    isp-interface<b>:</b>
      match<b>:</b>
        macaddress<b>:</b> aa:bb:cc:00:11:22
      dhcp4<b>:</b> true
    </pre> </dd>
</dl>
<p>Ethernet device definitions, beyond common ones described above, also support some additional properties that can be used for SR-IOV devices.</p>
<dl> 
<dt>•</dt> 
<dd><b></b><b>link</b><b></b> (scalar) – since 0.99</dd>
</dl> <p>(SR-IOV devices only) The link property declares the device as a Virtual Function of the selected Physical Function device, as identified by the given Netplan ID.</p> <p>Example:</p>
<dl> 
 
<dd> <pre>network<b>:</b>
  ethernets<b>:</b>
    enp1<b>:</b> <b>{</b>...<b>}</b>
    enp1s16f1<b>:</b>
      link<b>:</b> enp1
    </pre> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b></b><b>virtual-function-count</b><b></b> (scalar) – since 0.99</dd>
</dl> <p>(SR-IOV devices only) In certain special cases VFs might need to be configured outside of Netplan. For such configurations virtual-function-count can be optionally used to set an explicit number of Virtual Functions for the given Physical Function. If unset, the default is to create only as many VFs as are defined in the Netplan configuration. This should be used for special cases only.</p>
<p><b>Requires feature: </b><b>sriov</b><b></b></p> <dl> 
<dt>•</dt> 
<dd><b></b><b>embedded-switch-mode</b><b></b> (scalar) – since 0.104</dd>
</dl> <p>(SR-IOV devices only) Change the operational mode of the embedded switch of a supported SmartNIC PCI device (e.g. Mellanox ConnectX-5). Possible values are switchdev or legacy, if unspecified the vendor's default configuration is used.</p>
<p><b>Requires feature: </b><b>eswitch-mode</b><b></b></p> <dl> 
<dt>•</dt> 
<dd><b></b><b>delay-virtual-functions-rebind</b><b></b> (boolean) – since 0.104</dd>
</dl> <p>(SR-IOV devices only) Delay rebinding of SR-IOV virtual functions to its driver after changing the embedded-switch-mode setting to a later stage. Can be enabled when bonding/VF LAG is in use. Defaults to false.</p>
<p><b>Requires feature: </b><b>eswitch-mode</b><b></b></p> <dl> 
<dt>•</dt> 
<dd><b></b><b>infiniband-mode</b><b></b> (scalar) – since 0.105</dd>
</dl> <p>(InfiniBand devices only) Change the operational mode of a IPoIB device. Possible values are datagram or connected. If unspecified the kernel's default configuration is used.</p>
<p><b>Requires feature: </b><b>infiniband</b><b></b></p> <p>(yaml-modems)= ## Properties for device type modems</p>
<p><b>Status</b>: Optional.</p>
<p><b>Purpose</b>: Use the modems key to configure modem interfaces. GSM/CDMA modem configuration is only supported for the NetworkManager back end. systemd-networkd does not support modems.</p>
<p><b>Structure</b>: The key consists of a mapping of modem IDs. Each modem has a number of configuration options. The general configuration structure for Modems is shown below.</p>
<dl> 
 
<dd> <pre>network<b>:</b>
  version<b>:</b> 2
  renderer<b>:</b> NetworkManager
  modems<b>:</b>
    cdc-wdm1<b>:</b>
      mtu<b>:</b> 1600
      apn<b>:</b> ISP.CINGULAR
      username<b>:</b> ISP@CINGULARGPRS.COM
      password<b>:</b> CINGULAR1
      number<b>:</b> &quot;*99#&quot;
      network-id<b>:</b> 24005
      device-id<b>:</b> da812de91eec16620b06cd0ca5cbc7ea25245222
      pin<b>:</b> 2345
      sim-id<b>:</b> 89148000000060671234
      sim-operator-id<b>:</b> 310260
    </pre> </dd>
</dl>
<p><b>Requires feature: </b><b>modems</b><b></b></p>
<dl> 
<dt>•</dt> 
<dd><b></b><b>apn</b><b></b> (scalar) – since 0.99</dd>
</dl> <p>Set the carrier APN (Access Point Name). This can be omitted if auto-config is enabled.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>auto-config</b><b></b> (boolean) – since 0.99</dd>
</dl> <p>Specify whether to try and auto-configure the modem by doing a lookup of the carrier against the Mobile Broadband Provider database. This may not work for all carriers.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>device-id</b><b></b> (scalar) – since 0.99</dd>
</dl> <p>Specify the device ID (as given by the WWAN management service) of the modem to match. This can be found using mmcli.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>network-id</b><b></b> (scalar) – since 0.99</dd>
</dl> <p>Specify the Network ID (GSM LAI format). If this is specified, the device will not roam networks.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>number</b><b></b> (scalar) – since 0.99</dd>
</dl> <p>The number to dial to establish the connection to the mobile broadband network. (Deprecated for GSM)</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>password</b><b></b> (scalar) – since 0.99</dd>
</dl> <p>Specify the password used to authenticate with the carrier network. This can be omitted if auto-config is enabled.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>pin</b><b></b> (scalar) – since 0.99</dd>
</dl> <p>Specify the SIM PIN to allow it to operate if a PIN is set.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>sim-id</b><b></b> (scalar) – since 0.99</dd>
</dl> <p>Specify the SIM unique identifier (as given by the WWAN management service) which this connection applies to. If given, the connection will apply to any device also allowed by device-id which contains a SIM card matching the given identifier.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>sim-operator-id</b><b></b> (scalar) – since 0.99</dd>
</dl> <p>Specify the MCC/MNC string (such as 310260 or 21601) which identifies the carrier that this connection should apply to. If given, the connection will apply to any device also allowed by device-id and sim-id which contains a SIM card provisioned by the given operator.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>username</b><b></b> (scalar) – since 0.99</dd>
</dl> <p>Specify the username used to authenticate with the carrier network. This can be omitted if auto-config is enabled.</p> <h3>Properties for device type wifis</h3>
<p><b>Status</b>: Optional.</p>
<p><b>Purpose</b>: Use the wifis key to configure Wi-Fi access points.</p>
<p><b>Structure</b>: The key consists of a mapping of Wi-Fi IDs. Each wifi has a number of configuration options. The general configuration structure for Wi-Fi is shown below.</p>
<dl> 
 
<dd> <pre>network<b>:</b>
  version<b>:</b> 2
  wifis<b>:</b>
    wlp0s1<b>:</b>
      access-points<b>:</b>
        &quot;network_ssid_name&quot;<b>:</b>
          password<b>:</b> &quot;**********&quot;
    </pre> </dd>
</dl>
<p>Note that systemd-networkd does not have native support Wi-Fi, so you need wpasupplicant installed if you let the networkd renderer handle Wi-Fi.</p>
<dl> 
<dt>•</dt> 
<dd><b></b><b>access-points</b><b></b> (mapping)</dd>
</dl> <p>This provides pre-configured connections to NetworkManager. Note that users can of course select other access points/SSIDs. The keys of the mapping are the SSIDs, and the values are mappings with the following supported properties:</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>password</b><b></b> (scalar)</dd>
</dl> <p>Enable WPA/WPA2 authentication and set the passphrase for it. If neither this nor an auth block are given, the network is assumed to be open. The setting</p>
<dl> 
 
<dd> <pre>password<b>:</b> &quot;S3kr1t&quot;
    </pre> </dd>
</dl>
<p>is equivalent to</p>
<dl> 
 
<dd> <pre>auth<b>:</b>
  key-management<b>:</b> psk
  password<b>:</b> &quot;S3kr1t&quot;
    </pre> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b></b><b>mode</b><b></b> (scalar)</dd>
</dl> <p>Possible access point modes are infrastructure (the default), ap (create an access point to which other devices can connect), and adhoc (peer to peer networks without a central access point). ap is only supported with NetworkManager.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>bssid</b><b></b> (scalar) – since 0.99</dd>
</dl> <p>If specified, directs the device to only associate with the given access point.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>band</b><b></b> (scalar) – since 0.99</dd>
</dl> <p>Possible bands are 5GHz (for 5GHz 802.11a) and 2.4GHz (for 2.4GHz 802.11), do not restrict the 802.11 frequency band of the network if unset (the default).</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>channel</b><b></b> (scalar) – since 0.99</dd>
</dl> <p>Wireless channel to use for the Wi-Fi connection. Because channel numbers overlap between bands, this property takes effect only if the band property is also set.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>hidden</b><b></b> (boolean) – since 0.100</dd>
</dl> <p>Set to true to change the SSID scan technique for connecting to hidden Wi-Fi networks. Note this may have slower performance compared to false (the default) when connecting to publicly broadcast SSIDs.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>wakeonwlan</b><b></b> (sequence of scalars) – since 0.99</dd>
</dl> <p>This enables WakeOnWLan on supported devices. Not all drivers support all options. May be any combination of any, disconnect, magic_pkt, gtk_rekey_failure, eap_identity_req, four_way_handshake, rfkill_release or tcp (NetworkManager only). Or the exclusive default flag (the default).</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>regulatory-domain</b><b></b> (scalar) – since 0.105</dd>
</dl> <p>This can be used to define the radio's regulatory domain, to make use of additional Wi-Fi channels outside the &quot;world domain&quot;. Takes an ISO/ IEC 3166 country code (like GB) or 00 to reset to the &quot;world domain&quot;. See <a href="https://git.kernel.org/pub/scm/linux/kernel/git/sforshee/wireless-regdb.git/tree/db.txt">wireless-regdb</a> for available values.</p>
<p><b>Requires dependency: </b><b>iw</b><b></b>, if it is to be used outside the networkd (wpasupplicant) back end.</p> <h3>Properties for device type bridges</h3>
<p><b>Status</b>: Optional.</p>
<p><b>Purpose</b>: Use the bridges key to create Bridge interfaces.</p>
<p><b>Structure</b>: The key consists of a mapping of Bridge interface names. Each bridge has an optional list of interfaces that will be bridged together. The interfaces listed in the interfaces key (enp5s0 and enp5s1 below) must also be defined in your Netplan configuration. The general configuration structure for Bridges is shown below.</p>
<dl> 
 
<dd> <pre>network<b>:</b>
  bridges<b>:</b>
    br0<b>:</b>
      interfaces<b>:</b>
        <b>-</b> enp5s0
        <b>-</b> enp5s1
      dhcp4<b>:</b> true
      ...
    </pre> </dd>
</dl>
<p>When applied, a virtual interface of type bridge called br0 will be created in the system.</p>
<p>The specific settings for bridges are defined below.</p>
<dl> 
<dt>•</dt> 
<dd><b></b><b>interfaces</b><b></b> (sequence of scalars)</dd>
</dl> <p>All devices matching this ID list will be added to the bridge. This may be an empty list, in which case the bridge will be brought online with no member interfaces.</p> <p>Example:</p>
<dl> 
 
<dd> <pre>network<b>:</b>
  ethernets<b>:</b>
    switchports<b>:</b>
      match<b>:</b> <b>{</b>name<b>:</b> &quot;enp2*&quot;<b>}</b>
  <b>[</b>...<b>]</b>
  bridges<b>:</b>
    br0<b>:</b>
      interfaces<b>:</b> <b>[</b>switchports<b>]</b>
    </pre> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b></b><b>parameters</b><b></b> (mapping)</dd>
</dl> <p>Customisation parameters for special bridging options. Time intervals may need to be expressed as a number of seconds or milliseconds: the default value type is specified below. If necessary, time intervals can be qualified using a time suffix (such as s for seconds, ms for milliseconds) to allow for more control over its behaviour.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>ageing-time</b><b></b>, <b></b><b>aging-time</b><b></b> (scalar)</dd>
</dl> <p>Set the period of time to keep a MAC address in the forwarding database after a packet is received. This maps to the AgeingTimeSec= property when the networkd renderer is used. If no time suffix is specified, the value will be interpreted as seconds.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>priority</b><b></b> (scalar)</dd>
</dl> <p>Set the priority value for the bridge. This value should be a number between 0 and 65535. Lower values mean higher priority. The bridge with the higher priority will be elected as the root bridge.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>port-priority</b><b></b> (mapping)</dd>
</dl> <p>Set the port priority per interface. The priority value is a number between 0 and 63. This metric is used in the designated port and root port selection algorithms.</p> <p>Example:</p>
<dl> 
 
<dd> <pre>network<b>:</b>
  ethernets<b>:</b>
    eth0<b>:</b>
      dhcp4<b>:</b> false
    eth1<b>:</b>
      dhcp4<b>:</b> false
  bridges<b>:</b>
    br0<b>:</b>
      interfaces<b>:</b> <b>[</b>eth0<b>,</b> eth1<b>]</b>
      parameters<b>:</b>
        port-priority<b>:</b>
          eth0<b>:</b> 10
          eth1<b>:</b> 20
    </pre> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b></b><b>forward-delay</b><b></b> (scalar)</dd>
</dl> <p>Specify the period of time the bridge will remain in Listening and Learning states before getting to the Forwarding state. This field maps to the ForwardDelaySec= property for the networkd renderer. If no time suffix is specified, the value will be interpreted as seconds.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>hello-time</b><b></b> (scalar)</dd>
</dl> <p>Specify the interval between two hello packets being sent out from the root and designated bridges. Hello packets communicate information about the network topology. When the networkd renderer is used, this maps to the HelloTimeSec= property. If no time suffix is specified, the value will be interpreted as seconds.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>max-age</b><b></b> (scalar)</dd>
</dl> <p>Set the maximum age of a hello packet. If the last hello packet is older than that value, the bridge will attempt to become the root bridge. This maps to the MaxAgeSec= property when the networkd renderer is used. If no time suffix is specified, the value will be interpreted as seconds.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>path-cost</b><b></b> (mapping)</dd>
</dl> <p>Set the per-interface cost of a path on the bridge. Faster interfaces should have a lower cost. This allows a finer control on the network topology so that the fastest paths are available whenever possible.</p> <p>Example:</p>
<dl> 
 
<dd> <pre>network<b>:</b>
  ethernets<b>:</b>
    eth0<b>:</b>
      dhcp4<b>:</b> false
    eth1<b>:</b>
      dhcp4<b>:</b> false
  bridges<b>:</b>
    br0<b>:</b>
      interfaces<b>:</b> <b>[</b>eth0<b>,</b> eth1<b>]</b>
      parameters<b>:</b>
        path-cost<b>:</b>
          eth0<b>:</b> 100
          eth1<b>:</b> 200
    </pre> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b></b><b>stp</b><b></b> (boolean)</dd>
</dl> <p>Define whether the bridge should use Spanning Tree Protocol. The default value is true, which means that Spanning Tree should be used.</p> <h3>Properties for device type dummy-devices</h3>
<p><b>Status</b>: Optional.</p>
<p><b>Purpose</b>: Use the dummy-devices key to create virtual interfaces.</p>
<p><b>Structure</b>: The key consists of a mapping of interface names. Dummy devices are virtual devices that can be used to route packets to without actually transmitting them.</p>
<dl> 
 
<dd> <pre>network<b>:</b>
  dummy-devices<b>:</b>
    dm0<b>:</b>
      addresses<b>:</b>
        <b>-</b> 192.168.0.123/24
      ...
    </pre> </dd>
</dl>
<p>When applied, a virtual interface called dm0 will be created in the system.</p>
<p>See the &quot;Properties for all device types&quot; section for the list of properties that can be used with this type of interface.</p> <h3>Properties for device type bonds</h3>
<p><b>Status</b>: Optional.</p>
<p><b>Purpose</b>: Use the bonds key to create Bond (Link Aggregation) interfaces.</p>
<p><b>Structure</b>: The key consists of a mapping of Bond interface names. Each bond has an optional list of interfaces that will be part of the aggregation. The interfaces listed in the interfaces key must also be defined in your Netplan configuration. The general configuration structure for Bonds is shown below.</p>
<dl> 
 
<dd> <pre>network<b>:</b>
  bonds<b>:</b>
    bond0<b>:</b>
      interfaces<b>:</b>
        <b>-</b> enp5s0
        <b>-</b> enp5s1
        <b>-</b> enp5s2
      parameters<b>:</b>
        mode<b>:</b> active-backup
      ...
    </pre> </dd>
</dl>
<p>When applied, a virtual interface of type bond called bond0 will be created in the system.</p>
<p>The specific settings for bonds are defined below.</p>
<dl> 
<dt>•</dt> 
<dd><b></b><b>interfaces</b><b></b> (sequence of scalars)</dd>
</dl> <p>All devices matching this ID list will be added to the bond.</p> <p>Example:</p>
<dl> 
 
<dd> <pre>network<b>:</b>
  ethernets<b>:</b>
    switchports<b>:</b>
      match<b>:</b> <b>{</b>name<b>:</b> &quot;enp2*&quot;<b>}</b>
  <b>[</b>...<b>]</b>
  bonds<b>:</b>
    bond0<b>:</b>
      interfaces<b>:</b> <b>[</b>switchports<b>]</b>
    </pre> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b></b><b>parameters</b><b></b> (mapping)</dd>
</dl> <p>Customisation parameters for special bonding options. Time intervals may need to be expressed as a number of seconds or milliseconds: the default value type is specified below. If necessary, time intervals can be qualified using a time suffix (such as s for seconds, ms for milliseconds) to allow for more control over its behaviour.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>mode</b><b></b> (scalar)</dd>
</dl> <p>Set the bonding mode used for the interfaces. The default is balance-rr (round robin). Possible values are balance-rr, active-backup, balance-xor, broadcast, 802.3ad, balance-tlb and balance-alb. For Open vSwitch active-backup and the additional modes balance-tcp and balance-slb are supported.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>lacp-rate</b><b></b> (scalar)</dd>
</dl> <p>Set the rate at which LACPDUs are transmitted. This is only useful in 802.3ad mode. Possible values are slow (30 seconds, default), and fast (every second).</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>mii-monitor-interval</b><b></b> (scalar)</dd>
</dl> <p>Specifies the interval for MII monitoring (verifying if an interface of the bond has carrier). The default is 0; which disables MII monitoring. This is equivalent to the MIIMonitorSec= field for the networkd back end. If no time suffix is specified, the value will be interpreted as milliseconds.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>min-links</b><b></b> (scalar)</dd>
</dl> <p>The minimum number of links up in a bond to consider the bond interface to be up.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>transmit-hash-policy</b><b></b> (scalar)</dd>
</dl> <p>Specifies the transmit hash policy for the selection of ports. This is only useful in balance-xor, 802.3ad and balance-tlb modes. Possible values are layer2, layer3+4, layer2+3, encap2+3 and encap3+4.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>ad-select</b><b></b> (scalar)</dd>
</dl> <p>Set the aggregation selection mode. Possible values are stable, bandwidth and count. This option is only used in 802.3ad mode.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>all-members-active</b><b></b> (boolean) – since 0.106</dd>
</dl> <p>If the bond should drop duplicate frames received on inactive ports, set this option to false. If they should be delivered, set this option to true. The default value is false and is the desirable behaviour in most situations.</p>
<p>Alias: <b></b><b>all-slaves-active</b><b></b></p> <dl> 
<dt>•</dt> 
<dd><b></b><b>arp-interval</b><b></b> (scalar)</dd>
</dl> <p>Set the interval value for how frequently ARP link monitoring should happen. The default value is 0, which disables ARP monitoring. For the networkd back end, this maps to the ARPIntervalSec= property. If no time suffix is specified, the value will be interpreted as milliseconds.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>arp-ip-targets</b><b></b> (sequence of scalars)</dd>
</dl> <p>IP addresses of other hosts on the link which should be sent ARP requests in order to validate that a port is up. This option is only used when arp-interval is set to a value other than 0. At least one IP address must be given for ARP link monitoring to function. Only IPv4 addresses are supported. You can specify up to 16 IP addresses. The default value is an empty list.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>arp-validate</b><b></b> (scalar)</dd>
</dl> <p>Configure how ARP replies are to be validated when using ARP link monitoring. Possible values are none, active, backup, and all.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>arp-all-targets</b><b></b> (scalar)</dd>
</dl> <p>Specify whether to use any ARP IP target being up as sufficient for a port to be considered up; or if all the targets must be up. This is only used for active-backup mode when arp-validate is enabled. Possible values are any and all.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>up-delay</b><b></b> (scalar)</dd>
</dl> <p>Specify the delay before enabling a link once the link is physically up. The default value is 0. This maps to the UpDelaySec= property for the networkd renderer. This option is only valid for the miimon link monitor. If no time suffix is specified, the value will be interpreted as milliseconds.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>down-delay</b><b></b> (scalar)</dd>
</dl> <p>Specify the delay before disabling a link once the link has been lost. The default value is 0. This maps to the DownDelaySec= property for the networkd renderer. This option is only valid for the miimon link monitor. If no time suffix is specified, the value will be interpreted as milliseconds.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>fail-over-mac-policy</b><b></b> (scalar)</dd>
</dl> <p>Set whether to set all ports to the same MAC address when adding them to the bond, or how else the system should handle MAC addresses. The possible values are none, active and follow.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>gratuitous-arp</b><b></b> (scalar)</dd>
</dl> <p>Specify how many ARP packets to send after failover. Once a link is up on a new port, a notification is sent and possibly repeated if this value is set to a number greater than 1. The default value is 1 and valid values are between 1 and 255. This only affects active-backup mode.</p>
<p>For historical reasons, the misspelling gratuitious-arp is also accepted and has the same function.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>packets-per-member</b><b></b> (scalar) – since 0.106</dd>
</dl> <p>In balance-rr mode, specifies the number of packets to transmit on a port before switching to the next. When this value is set to 0, ports are chosen at random. Allowable values are between 0 and 65535. The default value is 1. This setting is only used in balance-rr mode.</p>
<p>Alias: <b></b><b>packets-per-slave</b><b></b></p> <dl> 
<dt>•</dt> 
<dd><b></b><b>primary-reselect-policy</b><b></b> (scalar)</dd>
</dl> <p>Set the reselection policy for the primary port. On failure of the active port, the system will use this policy to decide how the new active port will be chosen and how recovery will be handled. The possible values are always, better and failure.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>resend-igmp</b><b></b> (scalar)</dd>
</dl> <p>In modes balance-rr, active-backup, balance-tlb and balance-alb, a failover can switch IGMP traffic from one port to another.</p>
<p>This parameter specifies how many IGMP membership reports are issued on a failover event. Values range from 0 to 255. 0 disables sending membership reports. Otherwise, the first membership report is sent on failover and subsequent reports are sent at 200ms intervals.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>learn-packet-interval</b><b></b> (scalar)</dd>
</dl> <p>Specify the interval between sending learning packets to each port. The value range is between 1 and 0x7fffffff. The default value is 1. This option only affects balance-tlb and balance-alb modes. Using the networkd renderer, this field maps to the LearnPacketIntervalSec= property. If no time suffix is specified, the value will be interpreted as seconds.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>primary</b><b></b> (scalar)</dd>
</dl> <p>Specify a device to be used as a primary port, or preferred device to use as a port for the bond (i.e. the preferred device to send data through), whenever it is available. This only affects active-backup, balance-alb and balance-tlb modes.</p> <p>(yaml-tunnels)= ## Properties for device type tunnels</p>
<p><b>Status</b>: Optional.</p>
<p><b>Purpose</b>: Use the tunnels key to create virtual tunnel interfaces.</p>
<p><b>Structure</b>: The key consists of a mapping of tunnel interface names. Each tunnel requires the identification of the tunnel mode (see the section mode below for the list of supported modes). The general configuration structure for Tunnels is shown below.</p>
<dl> 
 
<dd> <pre>network<b>:</b>
  tunnels<b>:</b>
    tunnel0<b>:</b>
      mode<b>:</b> SCALAR
      ...
    </pre> </dd>
</dl>
<p>When applied, a virtual interface called tunnel0 will be created in the system. Its operation mode is defined by the property mode.</p>
<p>Tunnels allow traffic to pass as if it was between systems on the same local network, although systems may be far from each other but reachable via the Internet. They may be used to support IPv6 traffic on a network where the ISP does not provide the service, or to extend and &quot;connect&quot; separate local networks. See <a href="https://en.wikipedia.org/wiki/Tunneling_protocol">Tunneling_protocol</a> for more general information about tunnels.</p>
<p>The specific settings for tunnels are defined below.</p>
<dl> 
<dt>•</dt> 
<dd><b></b><b>mode</b><b></b> (scalar)</dd>
</dl> <p>Defines the tunnel mode. Valid options are sit, gre, ip6gre, ipip, ipip6, ip6ip6, vti, vti6, wireguard, vxlan, gretap and ip6gretap modes. In addition, the NetworkManager back end supports isatap tunnels.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>local</b><b></b> (scalar)</dd>
</dl> <p>Defines the address of the local endpoint of the tunnel. (For VXLAN) This should match one of the parent's IP addresses or make use of the networkd special values.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>remote</b><b></b> (scalar)</dd>
</dl> <p>Defines the address of the remote endpoint of the tunnel or multicast group IP address for VXLAN.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>ttl</b><b></b> (scalar) – since 0.103</dd>
</dl> <p>Defines the Time To Live (TTL) of the tunnel. Takes a number in the range 1..255.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>key</b><b></b> (scalar or mapping)</dd>
</dl> <p>Define keys to use for the tunnel. The key can be a number or a dotted quad (an IPv4 address). For wireguard it can be a base64-encoded private key or (as of networkd v242+) an absolute path to a file, containing the private key (since 0.100). It is used for identification of IP transforms. This is only required for vti and vti6 when using the networkd back end.</p>
<p>This field may be used as a scalar (meaning that a single key is specified and to be used for input, output and private key), or as a mapping, where you can further specify input/output/private.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>input</b><b></b> (scalar)</dd>
</dl> <p>The input key for the tunnel</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>output</b><b></b> (scalar)</dd>
</dl> <p>The output key for the tunnel</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>private</b><b></b> (scalar) – since 0.100</dd>
</dl> <p>A base64-encoded private key required for WireGuard tunnels. When the systemd-networkd back end (v242+) is used, this can also be an absolute path to a file containing the private key.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>private-key-flags</b><b></b> (sequence of scalars) – since 0.107</dd>
</dl> <p>Private key flags used by NetworkManager. Possible values are: agent-owned, not-saved and not-required.</p>
<p>agent-owned: a user-session secret agent is responsible for providing and storing this secret.</p>
<p>not-saved: this secret should not be saved but should be requested from the user each time it is required.</p>
<p>not-required: this flag hints that the secret is not required and should not be requested from the user.</p> <p>Example:</p>
<dl> 
 
<dd> <pre>network<b>:</b>
  renderer<b>:</b> NetworkManager
  tunnels<b>:</b>
    wg0<b>:</b>
      mode<b>:</b> wireguard
      port<b>:</b> 5182
      key<b>:</b>
        private-key-flags<b>:</b>
          <b>-</b> agent-owned
      peers<b>:</b>
        <b>-</b> keys<b>:</b>
            public<b>:</b> rlbInAj0qV69CysWPQY7KEBnKxpYCpaWqOs/dLevdWc=
          allowed-ips<b>:</b> <b>[</b>0.0.0.0/0<b>,</b> &quot;2001:fe:ad:de:ad:be:ef:1/24&quot;<b>]</b>
          keepalive<b>:</b> 23
          endpoint<b>:</b> 1.2.3.4:5
    </pre> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b></b><b>keys</b><b></b> (scalar or mapping)</dd>
</dl> <p>Alternate name for the key field. See above.</p> <p>Examples:</p>
<dl> 
 
<dd> <pre>network<b>:</b>
  tunnels<b>:</b>
    tun0<b>:</b>
      mode<b>:</b> gre
      local<b>:</b> ...
      remote<b>:</b> ...
      keys<b>:</b>
        input<b>:</b> 1234
        output<b>:</b> 5678
    </pre> </dd> 
 
<dd> <pre>network<b>:</b>
  tunnels<b>:</b>
    tun0<b>:</b>
      mode<b>:</b> vti6
      local<b>:</b> ...
      remote<b>:</b> ...
      key<b>:</b> 59568549
    </pre> </dd> 
 
<dd> <pre>network<b>:</b>
  tunnels<b>:</b>
    wg0<b>:</b>
      mode<b>:</b> wireguard
      addresses<b>:</b> <b>[</b>...<b>]</b>
      peers<b>:</b>
        <b>-</b> keys<b>:</b>
            public<b>:</b> rlbInAj0qV69CysWPQY7KEBnKxpYCpaWqOs/dLevdWc=
            shared<b>:</b> /path/to/shared.key
          ...
      key<b>:</b> mNb7OIIXTdgW4khM7OFlzJ+UPs7lmcWHV7xjPgakMkQ=
    </pre> </dd> 
 
<dd> <pre>network<b>:</b>
  tunnels<b>:</b>
    wg0<b>:</b>
      mode<b>:</b> wireguard
      addresses<b>:</b> <b>[</b>...<b>]</b>
      peers<b>:</b>
        <b>-</b> keys<b>:</b>
            public<b>:</b> rlbInAj0qV69CysWPQY7KEBnKxpYCpaWqOs/dLevdWc=
          ...
      keys<b>:</b>
        private<b>:</b> /path/to/priv.key
    </pre> </dd>
</dl> <p>WireGuard specific keys:</p>
<dl> 
<dt>•</dt> 
<dd><b></b><b>mark</b><b></b> (scalar) – since 0.100</dd>
</dl> <p>Firewall mark for outgoing WireGuard packets from this interface, optional.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>port</b><b></b> (scalar) – since 0.100</dd>
</dl> <p>UDP port to listen at or auto. Optional, defaults to auto.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>peers</b><b></b> (sequence of mappings) – since 0.100</dd>
</dl> <p>A list of peers, each having keys documented below.</p> <p>Example:</p>
<dl> 
 
<dd> <pre>network<b>:</b>
  tunnels<b>:</b>
    wg0<b>:</b>
      mode<b>:</b> wireguard
      key<b>:</b> /path/to/private.key
      mark<b>:</b> 42
      port<b>:</b> 5182
      peers<b>:</b>
        <b>-</b> keys<b>:</b>
            public<b>:</b> rlbInAj0qV69CysWPQY7KEBnKxpYCpaWqOs/dLevdWc=
          allowed-ips<b>:</b> <b>[</b>0.0.0.0/0<b>,</b> &quot;2001:fe:ad:de:ad:be:ef:1/24&quot;<b>]</b>
          keepalive<b>:</b> 23
          endpoint<b>:</b> 1.2.3.4:5
        <b>-</b> keys<b>:</b>
            public<b>:</b> M9nt4YujIOmNrRmpIRTmYSfMdrpvE7u6WkG8FY8WjG4=
            shared<b>:</b> /some/shared.key
          allowed-ips<b>:</b> <b>[</b>10.10.10.20/24<b>]</b>
          keepalive<b>:</b> 22
          endpoint<b>:</b> 5.4.3.2:1
    </pre> </dd>
</dl>
<dl> 
<dt>•</dt> 
<dd><b></b><b>endpoint</b><b></b> (scalar) – since 0.100</dd>
</dl> <p>Remote endpoint IPv4/IPv6 address or a hostname, followed by a colon and a port number.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>allowed-ips</b><b></b> (sequence of scalars) – since 0.100</dd>
</dl> <p>A list of IP (v4 or v6) addresses with CIDR masks from which this peer is allowed to send incoming traffic and to which outgoing traffic for this peer is directed. The catch-all 0.0.0.0/0 may be specified for matching all IPv4 addresses, and ::/0 may be specified for matching all IPv6 addresses.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>keepalive</b><b></b> (scalar) – since 0.100</dd>
</dl> <p>An interval in seconds, between 1 and 65535 inclusive, of how often to send an authenticated empty packet to the peer for the purpose of keeping a stateful firewall or NAT mapping valid persistently. Optional.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>keys</b><b></b> (mapping) – since 0.100</dd>
</dl> <p>Define keys to use for the WireGuard peers.</p>
<p>This field can be used as a mapping, where you can further specify the public and shared keys.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>public</b><b></b> (scalar) – since 0.100</dd>
</dl> <p>A base64-encoded public key, required for WireGuard peers.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>shared</b><b></b> (scalar) – since 0.100</dd>
</dl> <p>A base64-encoded pre-shared key. Optional for WireGuard peers. When the systemd-networkd back end (v242+) is used, this can also be an absolute path to a file containing the pre-shared key.</p> <p>VXLAN specific keys:</p>
<dl> 
<dt>•</dt> 
<dd><b></b><b>id</b><b></b> (scalar) – since 0.105</dd>
</dl> <p>The VXLAN Network Identifier (VNI or VXLAN Segment ID). Takes a number in the range 1..16777215.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>link</b><b></b> (scalar) – since 0.105</dd>
</dl> <p>Netplan ID of the parent device definition to which this VXLAN gets connected.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>type-of-service</b><b></b> (scalar) – since 0.105</dd>
</dl> <p>The Type Of Service byte value for a VXLAN interface.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>mac-learning</b><b></b> (scalar) – since 0.105</dd>
</dl> <p>Takes a boolean. When true, enables dynamic MAC learning to discover remote MAC addresses.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>ageing</b><b></b>, <b></b><b>aging</b><b></b> (scalar) – since 0.105</dd>
</dl> <p>The lifetime of Forwarding Database entry learned by the kernel, in seconds.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>limit</b><b></b> (scalar) – since 0.105</dd>
</dl> <p>Configures maximum number of FDB entries.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>arp-proxy</b><b></b> (scalar) – since 0.105</dd>
</dl> <p>Takes a boolean. When true, bridge-connected VXLAN tunnel endpoint answers ARP requests from the local bridge on behalf of remote Distributed Overlay Virtual Ethernet (DOVE) clients. Defaults to false.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>notifications</b><b></b> (sequence of scalars) – since 0.105</dd>
</dl> <p>Takes the flags l2-miss and l3-miss to enable netlink LLADDR and/or netlink IP address miss notifications.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>short-circuit</b><b></b> (scalar) – since 0.105</dd>
</dl> <p>Takes a boolean. When true, route short circuiting is turned on.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>checksums</b><b></b> (sequence of scalars) – since 0.105</dd>
</dl> <p>Takes the flags udp, zero-udp6-tx, zero-udp6-rx, remote-tx and remote-rx to enable transmitting UDP checksums in VXLAN/IPv4, send/receive zero checksums in VXLAN/IPv6 and enable sending/receiving checksum offloading in VXLAN.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>extensions</b><b></b> (sequence of scalars) – since 0.105</dd>
</dl> <p>Takes the flags group-policy and generic-protocol to enable the &quot;Group Policy&quot; and/or &quot;Generic Protocol&quot; VXLAN extensions.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>port</b><b></b> (scalar) – since 0.105</dd>
</dl> <p>Configures the default destination UDP port. If the destination port is not specified then Linux kernel default will be used. Set to 4789 to get the IANA assigned value.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>port-range</b><b></b> (sequence of scalars) – since 0.105</dd>
</dl> <p>Configures the source port range for the VXLAN. The kernel assigns the source UDP port based on the flow to help the receiver to do load balancing. When this option is not set, the normal range of local UDP ports is used. Uses the form [LOWER, UPPER].</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>flow-label</b><b></b> (scalar) – since 0.105</dd>
</dl> <p>Specifies the flow label to use in outgoing packets. The valid range is 0-1048575.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>do-not-fragment</b><b></b> (scalar) – since 0.105</dd>
</dl> <p>Allows setting the IPv4 Do not Fragment (DF) bit in outgoing packets. Takes a boolean value. When unset, the kernel default will be used.</p> <h3>Properties for device type virtual-ethernets</h3>
<p><b>Status</b>: Optional.</p>
<p><b>Purpose</b>: Use the virtual-ethernets key to create virtual Ethernet interfaces.</p>
<p><b>Structure</b>: The key consists of a mapping of veth interface names. Each veth requires a peer. In order to have a fully working veth pair, both devices must be defined, i.e., only setting the peer key with the peer name is not enough, the peer interface must also be defined and set the first one as its peer. The general configuration structure for virtual Ethernet is shown below.</p>
<dl> 
 
<dd> <pre>network<b>:</b>
  virtual-ethernets<b>:</b>
    veth0<b>:</b>
      peer<b>:</b> veth1
    veth1<b>:</b>
      peer<b>:</b> veth0
    </pre> </dd>
</dl>
<p>When applied, two virtual interfaces called veth0 and veth1 will be created in the system.</p>
<p>Virtual Ethernet devices act as tunnels forwarding traffic from one interface to the other. They can be used to connect two separate virtual networks such as network namespaces and bridges. It's not possible to move virtual-ethernets to different namespaces through Netplan at the present moment.</p>
<p>The specific settings for virtual-ethernets are defined below.</p>
<dl> 
<dt>•</dt> 
<dd><b></b><b>peer</b><b></b> (scalar)</dd>
</dl> <p>Defines the virtual-ethernet peer. The peer interface must also be a virtual-ethernet device.</p> <p>Below is a complete example that uses a pair of virtual Ethernet devices to create a link between two bridges:</p>
<dl> 
 
<dd> <pre>network<b>:</b>
  version<b>:</b> 2
  renderer<b>:</b> networkd
  virtual-ethernets<b>:</b>
    veth0-peer1<b>:</b>
      peer<b>:</b> veth0-peer2
    veth0-peer2<b>:</b>
      peer<b>:</b> veth0-peer1
  bridges<b>:</b>
    br0<b>:</b>
      interfaces<b>:</b>
        <b>-</b> veth0-peer1
    br1<b>:</b>
      interfaces<b>:</b>
        <b>-</b> veth0-peer2
    </pre> </dd>
</dl> <h3>Properties for device type vlans</h3>
<p><b>Status</b>: Optional.</p>
<p><b>Purpose</b>: Use the vlans key to create VLAN interfaces.</p>
<p><b>Structure</b>: The key consists of a mapping of VLAN interface names. The interface used in the link option (enp5s0 in the example below) must also be defined in the Netplan configuration. The general configuration structure for VLANs is shown below.</p>
<dl> 
 
<dd> <pre>network<b>:</b>
  vlans<b>:</b>
    vlan123<b>:</b>
      id<b>:</b> 123
      link<b>:</b> enp5s0
      dhcp4<b>:</b> yes
    </pre> </dd>
</dl>
<p>The specific settings for VLANs are defined below.</p>
<dl> 
<dt>•</dt> 
<dd><b></b><b>id</b><b></b> (scalar)</dd>
</dl> <p>VLAN ID, a number between 0 and 4094.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>link</b><b></b> (scalar)</dd>
</dl> <p>Netplan ID of the underlying device definition on which this VLAN gets created.</p> <p>Example:</p>
<dl> 
 
<dd> <pre>network<b>:</b>
  ethernets<b>:</b>
    eno1<b>:</b> <b>{</b>...<b>}</b>
  vlans<b>:</b>
    en-intra<b>:</b>
      id<b>:</b> 1
      link<b>:</b> eno1
      dhcp4<b>:</b> yes
    en-vpn<b>:</b>
      id<b>:</b> 2
      link<b>:</b> eno1
      addresses<b>:</b> <b>[</b>...<b>]</b>
    </pre> </dd>
</dl> <h3>Properties for device type vrfs</h3>
<p><b>Status</b>: Optional.</p>
<p><b>Purpose</b>: Use the vrfs key to create Virtual Routing and Forwarding (VRF) interfaces.</p>
<p><b>Structure</b>: The key consists of a mapping of VRF interface names. The interface used in the link option (enp5s0 in the example below) must also be defined in the Netplan configuration. The general configuration structure for VRFs is shown below.</p>
<dl> 
 
<dd> <pre>network<b>:</b>
  renderer<b>:</b> networkd
  vrfs<b>:</b>
    vrf1<b>:</b>
      table<b>:</b> 1
      interfaces<b>:</b>
        <b>-</b> enp5s0
      routes<b>:</b>
        <b>-</b> to<b>:</b> default
          via<b>:</b> 10.10.10.4
      routing-policy<b>:</b>
        <b>-</b> from<b>:</b> 10.10.10.42
    </pre> </dd>
</dl>
<dl> 
<dt>•</dt> 
<dd><b></b><b>table</b><b></b> (scalar) – since 0.105</dd>
</dl> <p>The numeric routing table identifier. This setting is compulsory.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>interfaces</b><b></b> (sequence of scalars) – since 0.105</dd>
</dl> <p>All devices matching this ID list will be added to the VRF. This may be an empty list, in which case the VRF will be brought online with no member interfaces.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>routes</b><b></b> (sequence of mappings) – since 0.105</dd>
</dl> <p>Configure static routing for the device; see the Routing section. The table value is implicitly set to the VRF table.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>routing-policy</b><b></b> (sequence of mappings) – since 0.105</dd>
</dl> <p>Configure policy routing for the device; see the Routing section. The table value is implicitly set to the VRF table.</p> <p>Example:</p>
<dl> 
 
<dd> <pre>network<b>:</b>
  vrfs<b>:</b>
    vrf20<b>:</b>
      table<b>:</b> 20
      interfaces<b>:</b> <b>[</b> br0 <b>]</b>
      routes<b>:</b>
        <b>-</b> to<b>:</b> default
          via<b>:</b> 10.10.10.3
      routing-policy<b>:</b>
        <b>-</b> from<b>:</b> 10.10.10.42
    <b>[</b>...<b>]</b>
  bridges<b>:</b>
    br0<b>:</b>
      interfaces<b>:</b> <b>[]</b>
    </pre> </dd>
</dl> <h3>Properties for device type nm-devices</h3>
<p><b>Status</b>: Optional. Its use is not recommended.</p>
<p><b>Purpose</b>: Use the nm-devices key to configure device types that are not supported by Netplan. This is NetworkManager specific configuration.</p>
<p><b>Structure</b>: The key consists of a mapping of NetworkManager connections. The nm-devices device type is for internal use only and should not be used in normal configuration files. It enables a fallback mode for unsupported settings, using the passthrough mapping. The general configuration structure for NM connections is shown below.</p>
<dl> 
 
<dd> <pre>network<b>:</b>
  version<b>:</b> 2
  nm-devices<b>:</b>
    NM-db5f0f67-1f4c-4d59-8ab8-3d278389cf87<b>:</b>
      renderer<b>:</b> NetworkManager
      networkmanager<b>:</b>
        uuid<b>:</b> &quot;db5f0f67-1f4c-4d59-8ab8-3d278389cf87&quot;
        name<b>:</b> &quot;myvpnconnection&quot;
        passthrough<b>:</b>
          connection.type<b>:</b> &quot;vpn&quot;
          vpn.ca<b>:</b> &quot;path to ca.crt&quot;
          vpn.cert<b>:</b> &quot;path to client.crt&quot;
          vpn.cipher<b>:</b> &quot;AES-256-GCM&quot;
          vpn.connection-type<b>:</b> &quot;tls&quot;
          vpn.dev<b>:</b> &quot;tun&quot;
          vpn.key<b>:</b> &quot;path to client.key&quot;
          vpn.remote<b>:</b> &quot;1.2.3.4:1194&quot;
          vpn.service-type<b>:</b> &quot;org.freedesktop.NetworkManager.openvpn&quot;
    </pre> </dd>
</dl> <h3>Back end-specific configuration parameters</h3>
<p>In addition to the other fields available to configure interfaces, some back ends may require to record some of their own parameters in Netplan, especially if the Netplan definitions are generated automatically by the consumer of that back end. Currently, this is only used with NetworkManager.</p>
<dl> 
<dt>•</dt> 
<dd><b></b><b>networkmanager</b><b></b> (mapping) – since 0.99</dd>
</dl> <p>Keeps the NetworkManager-specific configuration parameters used by the daemon to recognise connections.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>name</b><b></b> (scalar) – since 0.99</dd>
</dl> <p>Set the display name for the connection.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>uuid</b><b></b> (scalar) – since 0.99</dd>
</dl> <p>Defines the UUID (unique identifier) for this connection, as generated by NetworkManager itself.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>stable-id</b><b></b> (scalar) – since 0.99</dd>
</dl> <p>Defines the stable ID (a different form of a connection name) used by NetworkManager in case the name of the connection might otherwise change, such as when sharing connections between users.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>device</b><b></b> (scalar) – since 0.99</dd>
</dl> <p>Defines the interface name for which this connection applies.</p> <dl> 
<dt>•</dt> 
<dd><b></b><b>passthrough</b><b></b> (mapping) – since 0.102</dd>
</dl> <p>Can be used as a fallback mechanism to missing key-file settings.</p> <h2>SEE ALSO</h2>
<p><b></b><b>netplan-generate</b><b></b>(8), <b></b><b>netplan-apply</b><b></b>(8), <b></b><b>netplan-try</b><b></b>(8), <b></b><b>netplan-get</b><b></b>(8), <b></b><b>netplan-set</b><b></b>(8), <b></b><b>netplan-info</b><b></b>(8), <b></b><b>netplan-ip</b><b></b>(8), <b></b><b>netplan-rebind</b><b></b>(8), <b></b><b>netplan-status</b><b></b>(8), <b></b><b>netplan-dbus</b><b></b>(8), <b></b><b>systemd-networkd</b><b></b>(8), <b></b><b>NetworkManager</b><b></b>(8)</p> <h2>AUTHORS</h2>
<p>Mathieu Trudel-Lapierre (<a href="mailto:cyphermox@ubuntu.com">cyphermox@ubuntu.com</a>); Martin Pitt (<a href="mailto:martin.pitt@ubuntu.com">martin.pitt@ubuntu.com</a>); Lukas Märdian (<a href="mailto:slyon@ubuntu.com">slyon@ubuntu.com</a>).</p>
