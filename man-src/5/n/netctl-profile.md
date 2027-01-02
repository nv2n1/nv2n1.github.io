---
title: "netctl.profile(5)"
name: "netctl-profile"
section: "5"
letter: "n"
url: "/docs/linux/man/5-netctl-profile/"
description: "netctl.profile – Profile options"
---

<p>netctl.profile – Profile options</p> <h2>SYNOPSIS</h2>
<pre><code>netctl.profile</code></pre><h2>DESCRIPTION</h2>
<p>Profiles for netctl live under <i>/etc/netctl/</i> and are plain text files. The files consist of variable definitions following the bash shell syntax and are not expected to execute any code. It is good to omit as much quoting as possible. For a few WPA-related variables, special quoting rules (see below) apply.</p>
<p>The name of the profile is the name of the file. Profile names must not contain newlines and should not end in <i>.action</i>, <i>.conf</i>, or <i>.service</i>. Whenever a profile is read, all executable scripts in <i>/etc/netctl/hooks/</i> and any executable script in <i>/etc/netctl/interfaces/</i> with the name of the interface for the profile are sourced. The name of the current profile is available via the <i>Profile</i> variable in the environment of the sourced scripts. On starting or stopping a profile, the respective command is available via the <i>Command</i> variable. Declarations in an interface script override declarations in a profile, which override declarations in hooks. For each connection type, there are example profile files in <i>/etc/netctl/examples/</i>.</p> <h2>AVAILABLE CONNECTION TYPES</h2>
<p>ethernet</p>
<p>For wired connections.</p>
<p>wireless</p>
<p>For wireless connections. This connection type requires <b>wpa_supplicant</b> to be available.</p>
<p>bond</p>
<p>For bonded interfaces.</p>
<p>bridge</p>
<p>For bridge interfaces.</p>
<p>dummy</p>
<p>For dummy interfaces.</p>
<p>ppp</p>
<p>For PPP connections (currently only PPPoE).</p>
<p>pppoe</p>
<p>For PPPoE connections.</p>
<p>mobile_ppp</p>
<p>For mobile broadband PPP connections that use a USB modem.</p>
<p>openvswitch</p>
<p>For Open vSwitch bridge interfaces.</p>
<p>tunnel</p>
<p>For tunnel interfaces.</p>
<p>tuntap</p>
<p>For TUN/TAP interfaces.</p>
<p>vlan</p>
<p>For VLANs on ethernet-like connections.</p>
<p>macvlan</p>
<p>For MACVLANs on ethernet-like connections.</p>
<p>wireguard</p>
<p>For WireGuard interfaces.</p> <h2>GENERAL OPTIONS</h2>
<p><i>Description=</i></p>
<p>A description of the profile.</p>
<p><i>Connection=</i> [mandatory for all profiles]</p>
<p>The connection type used by the profile.</p>
<p><i>Interface=</i> [mandatory for all profiles]</p>
<p>The name of the associated network interface. The interface name should not be quoted.</p>
<p><i>BindsToInterfaces=()</i></p>
<p>An array of physical network interfaces that this profile needs before it can be started. For ‘enabled’ profiles, <b>systemd</b> will wait for the presence of the specified interfaces before starting a profile. If this variable is not specified, it defaults to the value of <i>Interface=</i>.</p>
<p><i>MACAddress=</i></p>
<p>Optional MAC address for newly created interfaces. When set to the name of an existing interface, the address of that interface is used. The connection types that create an interface and are able to set a MAC address are bond, bridge, dummy, vlan, and macvlan.</p>
<p><i>After=()</i></p>
<p>An array of profile names that should be started before this profile is started. This is only an ordering dependency and is not intended to be a list of profiles that this profile requires. The meaning is the same as <i>After=</i> in <b><a href="/docs/linux/man/5-systemd-unit/">systemd.unit</a></b>(5).</p>
<p><i>WaitOnline=</i></p>
<p>Set to ‘yes’ to consider the profile activated only when it is online. Defaults to ‘no’.</p>
<p><i>ExecUpPost=</i></p>
<p>A command that is executed after a connection is established. If the specified command returns anything other than 0 (success), <b>netctl</b> will abort and stop the profile. If the command should be allowed to fail, add ‘|| true’ to the end of it.</p>
<p><i>ExecDownPre=</i></p>
<p>A command that is executed before a connection is brought down. Similar precautions should be taken as with <i>ExecUpPost=</i>.</p>
<p><i>TimeoutUp</i></p>
<p>Maximum time, in seconds, to wait for an interface to get up. Defaults to ‘5’.</p>
<p><i>ForceConnect=</i></p>
<p>Set to ‘yes’ to force connecting even if the interface is up. Do not use this unless you know what you are doing.</p>
<p><i>ExcludeAuto=</i></p>
<p>Whether or not to exclude this profile from automatic profile selection. Defaults to ‘no’ for wireless and DHCP enabled connections and to ‘yes’ otherwise.</p>
<p><i>NETCTL_DEBUG=</i></p>
<p>Set to ‘yes’ to generate debugging output.</p> <h2>IP OPTIONS</h2>
<p>These options apply to all connections that set up an IP-enabled network. In particular, these connection types are ethernet, wireless, bond, bridge, tunnel, tuntap, and vlan.</p>
<p><i>IP=</i> [mandatory for IPv4]</p>
<p>One of ‘static’, ‘dhcp’, or ‘no’, depending on the desired way of obtaining an address.</p>
<p><i>IP6=</i> [mandatory for IPv6]</p>
<p>One of ‘static’, ‘stateless’, ‘dhcp-noaddr’, ‘dhcp’, ‘no’ or left out (empty) altogether. The difference between not specifying and setting to ‘no’ is in the handling of <i>router advertisement</i> packages, which is blocked by ‘no’.</p>
<p><i>Address=()</i> [requires <i>IP=static</i>]</p>
<p>An array of IP addresses suffixed with ‘/&lt;netmask&gt;’. Leaving out brackets for arrays consisting of a single element is accepted in the Bash syntax.</p>
<p><i>Gateway=</i> [requires <i>IP=static</i>]</p>
<p>An IP routing gateway address.</p>
<p><i>Routes=()</i></p>
<p>An array of custom routes of the form</p><p>‘<b>&lt;address range&gt;</b> via <b>&lt;gateway&gt;</b>’.</p> <p><i>Address6=()</i> [requires <i>IP6=static</i> or <i>IP6=stateless</i>]</p>
<p>An array of IPv6 addresses. Prefix length may be specified via ‘1234:bcd::11/64’ syntax. It is possible to specify modifiers, in particular, ‘1234:bcd::11/64 nodad’ disables Duplicate Address Detection for the address.</p>
<p><i>Gateway6=</i> [requires <i>IP6=static</i> or <i>IP6=stateless</i>]</p>
<p>An IPv6 routing gateway address.</p>
<p><i>Routes6=()</i></p>
<p>An array of custom routes of the form</p><p>‘<b>&lt;address range&gt;</b> via <b>&lt;gateway&gt;</b>’.</p> <p><i>DHCPClient=</i> [requires <i>IP=dhcp</i>]</p>
<p>The name of the DHCP client to use. By default, <b>netctl</b> comes with support for ‘dhcpcd’ and ‘dhclient’. Clients may accept additional options through client-specific variables. Command line options for <b><a href="/docs/linux/man/8-dhcpcd/">dhcpcd</a></b>(8) are read from <i>DhcpcdOptions=</i> (defaults to ‘-L’). Command line options for <b><a href="/docs/linux/man/8-dhclient/">dhclient</a></b>(8) are read from <i>DhclientOptions=</i>. Defaults to ‘dhcpcd’.</p>
<p><i>DHCP6Client=</i> [requires <i>IP6=dhcp</i> or <i>IP6=dhcp-noaddr</i>]</p>
<p>The name of the DHCPv6 client to use. By default, ‘dhcpcd’ and ‘dhclient’ are supported. Command line options for the IPv6 instance of <b><a href="/docs/linux/man/8-dhcpcd/">dhcpcd</a></b>(8) are read from <i>DhcpcdOptions6=</i>. Command line options for the IPv6 instance of <b><a href="/docs/linux/man/8-dhclient/">dhclient</a></b>(8) are read from <i>DhclientOptions6=</i>. Defaults to ‘dhclient’.</p>
<p><i>DHCPReleaseOnStop=</i></p>
<p>Set to ‘yes’ to release the DHCP lease when the profile is stopped.</p>
<p><i>IPCustom=()</i></p>
<p>An array of argument lines to pass to ip. This can be used to achieve complicated configurations within the framework of <b>netctl</b>.</p>
<p><i>Hostname=</i></p>
<p>A transient hostname for the system.</p>
<p><i>DNS=()</i></p>
<p>An array of DNS nameservers. Simply specify the IP addresses of each of the DNS nameservers.</p>
<p><i>DNSDomain=</i></p>
<p>A ‘domain’ line for <i>/etc/resolv.conf</i>, passed to <b>resolvconf</b>(5).</p>
<p><i>DNSSearch=</i></p>
<p>A ‘search’ line for <i>/etc/resolv.conf</i>, passed to <b>resolvconf</b>(5).</p>
<p><i>DNSOptions=()</i></p>
<p>An array of ‘options’ lines for <i>/etc/resolv.conf</i>, passed to <b>resolvconf</b>(5).</p>
<p><i>TimeoutDHCP=</i></p>
<p>Maximum time, in seconds, to wait for DHCP to be successful. Defaults to ‘30’.</p>
<p><i>TimeoutDAD=</i></p>
<p>Maximum time, in seconds, to wait for IPv6’s Duplicate Address Detection to succeed. Defaults to ‘3’.</p>
<p><i>SkipDAD=</i></p>
<p>Whether or not to bypass Duplicate Address Detection altogether. Defaults to ‘no’.</p> <h2>OPTIONS FOR ‘ETHERNET’ CONNECTIONS</h2>
<p>Next to the <b>ip options</b>, the following are understood for connections of the ‘ethernet’ type:</p>
<p><i>Auth8021X=</i></p>
<p>Set to ‘yes’ to use 802.1x authentication.</p>
<p><i>WPAConfigFile=</i></p>
<p>Path to a <b>wpa_supplicant</b> configuration file. Defaults to <i>/etc/wpa_supplicant.conf</i>.</p>
<p><i>WPADriver=</i></p>
<p>The <b>wpa_supplicant</b> driver to use for 802.1x authentication. Defaults to ‘wired’.</p>
<p><i>TimeoutCarrier=</i></p>
<p>Maximum time, in seconds, to wait for a carrier. Defaults to ‘5’.</p>
<p><i>TimeoutWPA=</i></p>
<p>Maximum time, in seconds, to wait for 802.1x authentication to succeed. Defaults to ‘15’.</p>
<p><i>SkipNoCarrier=</i></p>
<p>Whether or not the absence of a carrier (plugged-in cable) is acceptable. Defaults to ‘no’.</p>
<p><i>Priority=</i></p>
<p>Priority level of the profile. In case of automatic profile selection, profiles are tried in decreasing order of priority. Defaults to ‘1’ in DHCP enabled profiles and to ‘0’ otherwise.</p> <h2>OPTIONS FOR ‘WIRELESS’ CONNECTIONS</h2>
<p>Next to the <b>ip options</b>, the following are understood for connections of the ‘wireless’ type:</p>
<p><i>Security=</i></p>
<p>One of ‘none’, ‘wep’, ‘wpa’, ‘wpa-configsection’, or ‘wpa-config’. Defaults to ‘none’.</p>
<p><i>ESSID=</i> [mandatory]</p>
<p>The name of the network to connect to. Special quoting rules (see below) apply.</p>
<p><i>AP=</i></p>
<p>The BSSID (MAC address) of the access point to connect to.</p>
<p><i>Key=</i></p>
<p>The secret key to a WEP, or WPA encrypted network. Special quoting rules (see below) apply.</p>
<p><i>Hidden=</i></p>
<p>Whether or not the specified network is a hidden network. Defaults to ‘no’.</p>
<p><i>AdHoc=</i></p>
<p>Whether or not to use ad-hoc mode. Defaults to ‘no’.</p>
<p><i>ScanFrequencies=</i></p>
<p>A space-separated list of frequencies in MHz to scan when searching for the network. Defaults to all available frequencies.</p>
<p><i>Frequency=</i></p>
<p>A frequency in MHz to use in ad-hoc mode when a new IBSS is created (i.e. the network is not already present).</p>
<p><i>Priority=</i></p>
<p>Priority group for the network. In case of automatic profile selection, the matched network with the highest priority will be selected. Defaults to ‘0’.</p>
<p><i>WPAConfigSection=()</i> [mandatory for <i>Security=wpa-configsection</i>]</p>
<p>Array of lines that form a network block for <b>wpa_supplicant</b>. All of the above options will be ignored.</p>
<p><i>WPAConfigFile=</i></p>
<p>Path to a <b>wpa_supplicant</b> configuration file. Used only for <i>Security=wpa-config</i>. All options except <i>WPADriver=</i>, <i>TimeoutWPA=</i>, and <i>RFKill=</i> will be ignored. The profile is excluded from automatic profile selection. Defaults to <i>/etc/wpa_supplicant.conf</i>.</p>
<p><i>Country=</i></p>
<p>The country for which frequency regulations will be enforced.</p>
<p><i>WPAGroup=</i></p>
<p>Group that has the authority to configure <b>wpa_supplicant</b> via its control interface. Defaults to ‘systemd-network’.</p>
<p><i>WPADriver=</i></p>
<p>The <b>wpa_supplicant</b> driver to use. Defaults to ‘nl80211,wext’.</p>
<p><i>TimeoutWPA=</i></p>
<p>Maximum time, in seconds, to wait for steps in the association and authentication to succeed. Defaults to ‘15’.</p>
<p><i>RFKill=</i></p>
<p>The name of an <b>rfkill</b> device. When specified, the device is used to block/unblock the interface when appropriate. Names can be found in <i>/sys/class/rfkill/rfkillX/name</i>. It is also possible to set this variable to ‘auto’. In that case an <b>rfkill</b> device that is associated with the network interface is used.</p> <h2>OPTIONS FOR ‘BOND’ CONNECTIONS</h2>
<p>The interfaces of <i>BindsToInterfaces=</i> are bound together in the interface named by <i>Interface=</i>. Next to the <b>ip options</b>, the following is understood for connections of the ‘bond’ type:</p>
<p><i>Mode=</i></p>
<p>The bonding policy. See the kernel documentation on bonding for details.</p>
<p><i>LinkOptions=</i></p>
<p>Additional options to be passed to <b>ip link</b>. Run <b>ip link add type bond help</b> to see the available options.</p> <h2>OPTIONS FOR ‘BRIDGE’ CONNECTIONS</h2>
<p>The interfaces of <i>BindsToInterfaces=</i> take part in the bridge named by <i>Interface=</i>. Next to the <b>ip options</b>, the following is understood for connections of the ‘bridge’ type:</p>
<p><i>SkipForwardingDelay=</i></p>
<p>Skip (R)STP and immediately activate all bridge members. This can be useful when DHCP is used on the bridge.</p>
<p><i>LinkOptions=</i></p>
<p>Additional options to be passed to <b>ip link</b>. Run <b>ip link add type bridge help</b> to see the available options.</p> <h2>OPTIONS FOR ‘DUMMY’ CONNECTIONS</h2>
<p>The name of the dummy interface is specified in <i>Interface=</i>. Only the <b>ip options</b> are understood for connections of the ‘dummy’ type.</p> <h2>OPTIONS FOR ‘PPP’ CONNECTIONS</h2>
<p>This connection type is identical to the ‘pppoe’ type below, with the ethernet interface specified in <i>BindsToInterfaces=</i>. The value of <i>Interface=</i> must be of the form ‘ppp&lt;n&gt;’, where n is passed on to <i>PPPUnit=</i>.</p> <h2>OPTIONS FOR ‘PPPOE’ CONNECTIONS</h2>
<p>The interface to dial peer-to-peer over ethernet is specified in <i>Interface=</i>. The following options are understood for connections of the ‘pppoe’ type:</p>
<p><i>User=</i> and <i>Password=</i></p>
<p>The username and password to connect with.</p>
<p><i>ConnectionMode=</i></p>
<p>One of ‘persist’ or ‘demand’, depending on how a connection should be established. Defaults to ‘persist’.</p>
<p><i>IdleTimeout=</i> [requires <i>ConnectionMode=demand</i>]</p>
<p>The idle time (in seconds) after which the PPP daemon should disconnect.</p>
<p><i>MaxFail=</i></p>
<p>The number of consecutive failed connection attempts to tolerate. A value of 0 means no limit. Defaults to ‘5’.</p>
<p><i>DefaultRoute=</i></p>
<p>Whether or not to use the default route provided by the peer. Defaults to ‘yes’.</p>
<p><i>UsePeerDNS=</i></p>
<p>Whether or not to use the DNS servers provided by the peer. Defaults to ‘yes’.</p>
<p><i>PPPUnit=</i></p>
<p>The PPP unit number in the interface name (‘ppp0’, ‘ppp1’, etc.).</p>
<p><i>LCPEchoInterval=</i> and <i>LCPEchoFailure=</i></p>
<p>These options override default LCP parameters from ‘/etc/ppp/options’.</p>
<p><i>OptionsFile=</i></p>
<p>A file to read additional <b><a href="/docs/linux/man/8-pppd/">pppd</a></b>(8) options from.</p>
<p>The following advanced options are also understood:</p>
<p><i>PPPoEService=</i></p>
<p>The PPPoE service name.</p>
<p><i>PPPoEAC=</i></p>
<p>The PPPoE access concentrator name.</p>
<p><i>PPPoESession=</i></p>
<p>An existing session to attach to. This option is of the form ‘sessid:macaddr’.</p>
<p><i>PPPoEMAC=</i></p>
<p>A MAC address to restrict the connection to.</p>
<p><i>PPPoEIP6=</i></p>
<p>Whether or not to enable IPv6CP and IPv6 protocols. When set to ‘no’, IPv6CP negotiation and IPv6 communication is explicitly disabled.</p> <h2>OPTIONS FOR ‘MOBILE_PPP’ CONNECTIONS</h2>
<p>The name of the USB serial device is specified in <i>Interface=</i>. The following options are understood for connections of the ‘mobile_ppp’ type:</p>
<p><i>User=</i> and <i>Password=</i></p>
<p>The username and password to connect with. These are unset by default, as they are often not required.</p>
<p><i>AccessPointName=</i></p>
<p>The access point name (APN) to present to the carrier. This is specific to your ISP.</p>
<p><i>Pin=</i></p>
<p>If your modem requires a PIN to unlock, set it here.</p>
<p><i>PhoneNumber</i></p>
<p>The number to dial. Defaults to ‘*99#’.</p>
<p><i>Mode=</i></p>
<p>The connection mode. Can be one of ‘3Gpref’, ‘3Gonly’, ‘GPRSpref’, ‘GPRSonly’, ‘None’, or a custom AT^SYSCFG=... line specified as ‘SYSCFG=...’. This generates AT commands specific to certain Huawei modems; all other devices should leave this option unset or set to ‘None’.</p>
<p><i>Init=</i></p>
<p>An initialization string sent to the modem before dialing. This string is sent after sending “ATZ”. Defaults to ‘ATQ0 V1 E1 S0=0 &amp;C1 &amp;D2 +FCLASS=0’.</p>
<p><i>ChatScript=</i></p>
<p>Path to a chat file. If specified, no chat script will be generated and all of the above options except <i>User=</i> and <i>Password=</i> will be ignored.</p>
<p><i>MaxFail=</i></p>
<p>The number of consecutive failed connection attempts to tolerate. A value of 0 means no limit. Defaults to ‘5’.</p>
<p><i>DefaultRoute=</i></p>
<p>Whether or not to use the default route provided by the peer. Defaults to ‘yes’.</p>
<p><i>UsePeerDNS=</i></p>
<p>Whether or not to use the DNS servers provided by the peer. Defaults to ‘yes’.</p>
<p><i>PPPUnit=</i></p>
<p>The PPP unit number in the interface name (‘ppp0’, ‘ppp1’, etc.).</p>
<p><i>OptionsFile=</i></p>
<p>A file to read additional <b><a href="/docs/linux/man/8-pppd/">pppd</a></b>(8) options from.</p>
<p><i>RFKill=</i></p>
<p>The name of an <b>rfkill</b> device. When specified, the device is used to block/unblock the interface when appropriate. Names can be found in <i>/sys/class/rfkill/rfkillX/name</i>.</p> <h2>OPTIONS FOR ‘OPENVSWITCH’ CONNECTIONS</h2>
<p>The interfaces of <i>BindsToInterfaces=</i> take part in the bridge named by <i>Interface=</i>. Only the <b>ip options</b> are understood for connections of the ‘openvswitch’ type.</p> <h2>OPTIONS FOR ‘TUNNEL’ CONNECTIONS</h2>
<p>The name of the tunnel interface is specified in <i>Interface=</i>. Next to the <b>ip options</b>, the following are understood for connections of the ‘tunnel’ type:</p>
<p><i>Mode=</i></p>
<p>The tunnel type (e.g. ‘sit’). See <b><a href="/docs/linux/man/8-ip-tunnel/">ip-tunnel</a></b>(8) for available modes.</p>
<p><i>Local=</i></p>
<p>The address of the local end of the tunnel.</p>
<p><i>Remote=</i></p>
<p>The address of the remote end of the tunnel.</p>
<p><i>Key=</i> [requires <i>Mode=gre</i>]</p>
<p>A key identifying an individual traffic flow within a tunnel.</p> <h2>OPTIONS FOR ‘TUNTAP’ CONNECTIONS</h2>
<p>The name of the tuntap interface is specified in <i>Interface=</i>. Next to the <b>ip options</b>, the following are understood for connections of the ‘tuntap’ type:</p>
<p><i>Mode=</i></p>
<p>Either ‘tun’, or ‘tap’.</p>
<p><i>User=</i></p>
<p>The owning user of the tun/tap interface.</p>
<p><i>Group=</i></p>
<p>The owning group of the tun/tap interface.</p> <h2>OPTIONS FOR ‘VLAN’ CONNECTIONS</h2>
<p>The name of the vlan interface is specified in <i>Interface=</i>. The underlying physical interface is specified in <i>BindsToInterfaces=</i>. Hence, for vlan profiles, <i>BindsToInterfaces=</i> contains the name of a single network interface.</p>
<p>All options for connections of the ‘ethernet’ type are understood for connections of the ‘vlan’ type. Additionally, connections of the ‘vlan’ type must set a vlan identifier using <i>VLANID=</i>. See <b><a href="/docs/linux/man/8-ip/">ip</a></b>(8) for details.</p> <h2>OPTIONS FOR ‘MACVLAN’ CONNECTIONS</h2>
<p>The name of the macvlan interface is specified in <i>Interface=</i>. The underlying physical interface is specified in <i>BindsToInterfaces=</i>. Hence, for macvlan profiles, <i>BindsToInterfaces=</i> contains the name of a single network interface.</p>
<p>All options for connections of the ‘ethernet’ type are understood for connections of the ‘macvlan’ type. Next to the <b>ip options</b>, the following are understood for connections of the ‘macvlan’ type:</p>
<p><i>Mode=</i></p>
<p>Either ‘bridge’, ‘vepa’, ‘private’, or ‘passthru’. See <b><a href="/docs/linux/man/8-ip/">ip</a></b>(8) for details.</p> <h2>OPTIONS FOR ‘WIREGUARD’ CONNECTIONS</h2>
<p>The name of the WireGuard interface is specified in <i>Interface=</i>. Next to the <b>ip options</b>, the following are understood for connections of the ‘wireguard’ type:</p>
<p><i>WGConfigFile=</i></p>
<p>Path to a <b>WireGuard</b> configuration file. Defaults to <i>/etc/wireguard/$Interface.conf</i>.</p> <h2>SPECIAL QUOTING RULES</h2>
<p>Configuration files for <b>wpa_supplicant</b> use non-standard quoting. Therefore, non-standard quoting rules exist for some variables for connections of the ‘wireless’ type. In particular, these variables are <i>ESSID=</i>, and <i>Key=</i>.</p>
<p>A variable is considered <b>quoted</b> by <b>wpa_supplicant</b> if it is enclosed in double quotes (&quot;). A variable is considered <b>non-quoted</b> by <b>wpa_supplicant</b> if it does not start with a double quote. Hexadecimal values are specified <b>non-quoted</b> in configuration files of <b>wpa_supplicant</b>. In <b>netctl</b>, variables are written to <b>wpa_supplicant</b> configuration files <b>quoted</b> by default. When special quoting rules apply, it is possible to specify an unquoted (hexadecimal) value using a special syntax.</p>
<p>The special quoting rules of <b>netctl</b> are as follows. A string that starts with a literal double quote is considered <b>non-quoted</b>. Any other string is considered <b>quoted</b>. It is possible to specify quoted strings that start with a double quote by quoting manually. An extreme example is the specification of a <b>quoted</b> double quote: <i>X='&quot;&quot;&quot;&quot;'</i>. On the other end of the spectrum there is the <b>non-quoted</b> backslash: <i>X=\&quot;\\</i>.</p>
<p>Further examples of <b>quoted</b> strings (all equivalent):</p>
 <pre>X=string
X=&quot;string&quot;
X='&quot;&quot;string&quot;'</pre> <p>Further examples of <b>non-quoted</b> strings (all equivalent):</p>
 <pre>X=\&quot;string
X=&quot;\&quot;string&quot;
X='&quot;string'</pre> <p>A mnemonic is to think of the prefix ‘\&quot;’ as saying ‘non’-‘quote’.</p> <h2>SEE ALSO</h2>
<p><b>netctl</b>(1), <b>resolvconf.conf</b>(5)</p>
