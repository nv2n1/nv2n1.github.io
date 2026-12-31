---
title: "nm-settings-nmcli(5)"
name: "nm-settings-nmcli"
section: "5"
letter: "n"
url: "/docs/linux/man/5-nm-settings-nmcli/"
description: "nm-settings-nmcli – Description of settings and properties of NetworkManager connection profiles for nmcli"
---

<p>nm-settings-nmcli – Description of settings and properties of NetworkManager connection profiles for nmcli</p> <h2>DESCRIPTION</h2>
<p>NetworkManager is based on a concept of connection profiles, sometimes referred to as connections only. These connection profiles contain a network configuration. When NetworkManager activates a connection profile on a network device the configuration will be applied and an active network connection will be established. Users are free to create as many connection profiles as they see fit. Thus they are flexible in having various network configurations for different networking needs.</p>
<p>NetworkManager provides an API for configuring connection profiles, for activating them to configure the network, and inspecting the current network configuration. The command line tool <i>nmcli</i> is a client application to NetworkManager that uses this API. See <b><a href="/docs/linux/man/1-nmcli/">nmcli</a></b>(1) for details.</p>
<p>With commands like nmcli connection add, nmcli connection modify and nmcli connection show, connection profiles can be created, modified and inspected. A profile consists of properties. On D-Bus this follows the format as described by <b><a href="/docs/linux/man/5-nm-settings-dbus/">nm-settings-dbus</a></b>(5), while this manual page describes the settings format how they are expected by <i>nmcli</i>.</p>
<p>The settings and properties shown in tables below list all available connection configuration options. However, note that not all settings are applicable to all connection types. <i>nmcli</i> connection editor has also a built-in <i>describe</i> command that can display description of particular settings and properties of this page.</p>
<p>The <i>setting</i> and <i>property</i> can be abbreviated provided they are unique. The list below also shows aliases that can be used unqualified instead of the full name. For example connection.interface-name and ifname refer to the same property.</p> <h3>connection setting</h3>
<p>General Connection Profile Settings.</p>
<p>Properties:</p>
<p><b>connection.auth-retries</b></p>
<p>The number of retries for the authentication. Zero means to try indefinitely; -1 means to use a global default. If the global default is not set, the authentication retries for 3 times before failing the connection. Connections using a pre-shared key to authenticate will only prompt for a new key during the last authentication attempt.</p><p>Format: integer</p>
<p>Valid values: -1 - 2147483647</p> <p><b>connection.autoconnect</b></p>
<p>Alias: autoconnect</p><p>Whether or not the connection should be automatically connected by NetworkManager when the resources for the connection are available. TRUE to automatically activate the connection, FALSE to require manual intervention to activate the connection.</p>
<p>Autoconnect happens when the circumstances are suitable. That means for example that the device is currently managed and not active. Autoconnect thus never replaces or competes with an already active profile.</p>
<p>Note that autoconnect is not implemented for VPN profiles. See &quot;secondaries&quot; as an alternative to automatically connect VPN profiles.</p>
<p>If multiple profiles are ready to autoconnect on the same device, the one with the better &quot;connection.autoconnect-priority&quot; is chosen. If the priorities are equal, then the most recently connected profile is activated. If the profiles were not connected earlier or their &quot;connection.timestamp&quot; is identical, the choice is undefined.</p>
<p>Depending on &quot;connection.multi-connect&quot;, a profile can (auto)connect only once at a time or multiple times.</p>
<p>Format: boolean</p>
<p>Valid values: true/yes/on, false/no/off</p> <p><b>connection.autoconnect-ports</b></p>
<p>Whether or not ports of this connection should be automatically brought up when NetworkManager activates this connection. This only has a real effect for controller connections. The properties &quot;autoconnect&quot;, &quot;autoconnect-priority&quot; and &quot;autoconnect-retries&quot; are unrelated to this setting. The permitted values are: 0: leave port connections untouched, 1: activate all the port connections with this connection, -1: default. If -1 (default) is set, global connection.autoconnect-ports is read to determine the real value. If it is default as well, this fallbacks to 0.</p><p>Format: choice (NMTernary)</p>
<p>Valid values: default (-1), false (0), true (1)</p> <p><b>connection.autoconnect-priority</b></p>
<p>The autoconnect priority in range -999 to 999. If the connection is set to autoconnect, connections with higher priority will be preferred. The higher number means higher priority. Defaults to 0. Note that this property only matters if there are more than one candidate profile to select for autoconnect. In case of equal priority, the profile used most recently is chosen.</p><p>Format: integer</p>
<p>Valid values: -999 - 999</p> <p><b>connection.autoconnect-retries</b></p>
<p>The number of times a connection should be tried when autoactivating before giving up. Zero means forever, -1 means the global default (4 times if not overridden). Setting this to 1 means to try activation only once before blocking autoconnect. Note that after a timeout, NetworkManager will try to autoconnect again.</p><p>Format: integer</p>
<p>Valid values: -1 - 2147483647</p>
<p>Special values: default (-1), forever (0)</p> <p><b>connection.autoconnect-slaves</b></p>
<p>Whether or not ports of this connection should be automatically brought up when NetworkManager activates this connection. This only has a real effect for controller connections. The properties &quot;autoconnect&quot;, &quot;autoconnect-priority&quot; and &quot;autoconnect-retries&quot; are unrelated to this setting. The permitted values are: 0: leave port connections untouched, 1: activate all the port connections with this connection, -1: default. If -1 (default) is set, global connection.autoconnect-slaves is read to determine the real value. If it is default as well, this fallbacks to 0.</p><p>Deprecated 1.46. Use &quot;autoconnect-ports&quot; instead, this is just an alias.</p>
<p>Format: choice (NMSettingConnectionAutoconnectSlaves)</p>
<p>Valid values: default (-1), no (0), yes (1)</p> <p><b>connection.controller</b></p>
<p>Alias: controller</p><p>Interface name of the controller device or UUID of the controller connection.</p>
<p>Format: string</p> <p><b>connection.dns-over-tls</b></p>
<p>Whether DNSOverTls (dns-over-tls) is enabled for the connection. DNSOverTls is a technology which uses TLS to encrypt dns traffic.</p><p>The permitted values are: &quot;yes&quot; (2) use DNSOverTls and disabled fallback, &quot;opportunistic&quot; (1) use DNSOverTls but allow fallback to unencrypted resolution, &quot;no&quot; (0) don't ever use DNSOverTls. If unspecified &quot;default&quot; depends on the plugin used. Systemd-resolved uses global setting.</p>
<p>This feature requires a plugin which supports DNSOverTls. Otherwise, the setting has no effect. One such plugin is dns-systemd-resolved.</p>
<p>Format: choice (NMSettingConnectionDnsOverTls)</p>
<p>Valid values: default (-1), no (0), opportunistic (1), yes (2)</p> <p><b>connection.dnssec</b></p>
<p>Whether DNSSEC (dnssec) is enabled for the connection.</p><p>The permitted values are: &quot;yes&quot; (2) use DNSSEC and disable fallback, &quot;allow-downgrade&quot; (1) use DNSSEC but allow fallback if the server does not support it, &quot;no&quot; (0) don't ever use DNSSEC. The effect of &quot;default&quot; (-1) depends on the dns plugin used. Systemd-resolved uses its global setting in this case.</p>
<p>This feature requires a plugin which supports DNSSEC. Otherwise, the setting has no effect. One such plugin is systemd-resolved.</p>
<p>Format: choice (NMSettingConnectionDnssec)</p>
<p>Valid values: default (-1), no (0), allow-downgrade (1), yes (2)</p> <p><b>connection.down-on-poweroff</b></p>
<p>Whether the connection will be brought down before the system is powered off. The default value is &quot;default&quot; (-1). When the default value is specified, then the global value from NetworkManager configuration is looked up, if not set, it is considered as &quot;no&quot; (0).</p><p>Format: choice (NMSettingConnectionDownOnPoweroff)</p>
<p>Valid values: default (-1), no (0), yes (1)</p> <p><b>connection.gateway-ping-timeout</b></p>
<p>If greater than zero, delay success of IP addressing until either the timeout is reached, or an IP gateway replies to a ping.</p><p>Format: integer</p>
<p>Valid values: 0 - 600</p> <p><b>connection.id</b></p>
<p>Alias: con-name</p><p>A human readable unique identifier for the connection, like &quot;Work Wi-Fi&quot; or &quot;T-Mobile 3G&quot;.</p>
<p>Format: string</p> <p><b>connection.interface-name</b></p>
<p>Alias: ifname</p><p>The name of the network interface this connection is bound to. If not set, then the connection can be attached to any interface of the appropriate type (subject to restrictions imposed by other settings).</p>
<p>For software devices this specifies the name of the created device.</p>
<p>For connection types where interface names cannot easily be made persistent (e.g. mobile broadband or USB Ethernet), this property should not be used. Setting this property restricts the interfaces a connection can be used with, and if interface names change or are reordered the connection may be applied to the wrong interface.</p>
<p>Format: string</p> <p><b>connection.ip-ping-addresses</b></p>
<p>The property specifies a list of target IP addresses for pinging. When multiple targets are set, NetworkManager will start multiple ping processes in parallel. This property can only be set if connection.ip-ping-timeout is set. The ip-ping-timeout is used to delay the success of IP addressing until either the specified timeout (in seconds) is reached, or an target IP address replies to a ping. Configuring &quot;ip-ping-addresses&quot; may delay reaching the systemd's network-online.target due to waiting for the ping operations to complete or timeout.</p><p>Format: list of IPv4 or IPv6 addresses</p> <p><b>connection.ip-ping-addresses-require-all</b></p>
<p>The property determines whether it is sufficient for any ping check to succeed among &quot;ip-ping-addresses&quot;, or if all ping checks must succeed for &quot;ip-ping-addresses&quot;.</p><p>Format: choice (NMTernary)</p>
<p>Valid values: default (-1), false/no (0), true/yes (1)</p> <p><b>connection.ip-ping-timeout</b></p>
<p>If greater than zero, delay success of IP addressing until either the specified timeout (in seconds) is reached, or a target IP address replies to a ping. The property specifies the timeout for the &quot;ip-ping-addresses&quot;. This property is incompatible with &quot;gateway-ping-timeout&quot;, you cannot set these two properties at the same time.</p><p>Format: integer</p>
<p>Valid values: 0 - 600</p> <p><b>connection.lldp</b></p>
<p>Whether LLDP is enabled for the connection.</p><p>Format: choice (NMSettingConnectionLldp)</p>
<p>Valid values: default (-1), disable (0), enable-rx/enable (1)</p> <p><b>connection.llmnr</b></p>
<p>Whether Link-Local Multicast Name Resolution (LLMNR) is enabled for the connection. LLMNR is a protocol based on the Domain Name System (DNS) packet format that allows both IPv4 and IPv6 hosts to perform name resolution for hosts on the same local link.</p><p>The permitted values are: &quot;yes&quot; (2) register hostname and resolving for the connection, &quot;no&quot; (0) disable LLMNR for the interface, &quot;resolve&quot; (1) do not register hostname but allow resolving of LLMNR host names If unspecified, &quot;default&quot; ultimately depends on the DNS plugin (which for systemd-resolved currently means &quot;yes&quot;).</p>
<p>This feature requires a plugin which supports LLMNR. Otherwise, the setting has no effect. One such plugin is dns-systemd-resolved.</p>
<p>Format: choice (NMSettingConnectionLlmnr)</p>
<p>Valid values: default (-1), no (0), resolve (1), yes (2)</p> <p><b>connection.master</b></p>
<p>Alias: master</p><p>Interface name of the controller device or UUID of the controller connection.</p>
<p>Deprecated 1.46. Use &quot;controller&quot; instead, this is just an alias.</p>
<p>Format: string</p> <p><b>connection.mdns</b></p>
<p>Whether mDNS is enabled for the connection.</p><p>The permitted values are: &quot;yes&quot; (2) register hostname and resolving for the connection, &quot;no&quot; (0) disable mDNS for the interface, &quot;resolve&quot; (1) do not register hostname but allow resolving of mDNS host names and &quot;default&quot; (-1) to allow lookup of a global default in NetworkManager.conf. If unspecified, &quot;default&quot; ultimately depends on the DNS plugin.</p>
<p>This feature requires a plugin which supports mDNS. Otherwise, the setting has no effect. Currently the only supported DNS plugin is systemd-resolved. For systemd-resolved, the default is configurable via MulticastDNS= setting in resolved.conf.</p>
<p>Format: choice (NMSettingConnectionMdns)</p>
<p>Valid values: default (-1), no (0), resolve (1), yes (2)</p> <p><b>connection.metered</b></p>
<p>Whether the connection is metered.</p><p>When updating this property on a currently activated connection, the change takes effect immediately.</p>
<p>Format: ternary</p>
<p>Valid values: true/yes/on, false/no/off, default/unknown</p> <p><b>connection.mptcp-flags</b></p>
<p>Whether to configure MPTCP endpoints and the address flags. If MPTCP is enabled in NetworkManager, it will configure the addresses of the interface as MPTCP endpoints. Note that IPv4 loopback addresses (127.0.0.0/8), IPv4 link local addresses (169.254.0.0/16), the IPv6 loopback address (::1), IPv6 link local addresses (fe80::/10), IPv6 unique local addresses (ULA, fc00::/7) and IPv6 privacy extension addresses (rfc3041, ipv6.ip6-privacy) will be excluded from being configured as endpoints.</p><p>If &quot;disabled&quot; (0x1), MPTCP handling for the interface is disabled and no endpoints are registered.</p>
<p>The &quot;enabled&quot; (0x2) flag means that MPTCP handling is enabled. This flag can also be implied from the presence of other flags.</p>
<p>Even when enabled, MPTCP handling will by default still be disabled unless &quot;/proc/sys/net/mptcp/enabled&quot; sysctl is on. NetworkManager does not change the sysctl and this is up to the administrator or distribution. To configure endpoints even if the sysctl is disabled, &quot;also-without-sysctl&quot; (0x4) flag can be used. In that case, NetworkManager doesn't look at the sysctl and configures endpoints regardless.</p>
<p>Even when enabled, NetworkManager will only configure MPTCP endpoints for a certain address family, if there is a unicast default route (0.0.0.0/0 or ::/0) in the main routing table. The flag &quot;also-without-default-route&quot; (0x8) can override that.</p>
<p>When MPTCP handling is enabled then endpoints are configured with the specified address flags &quot;signal&quot; (0x10), &quot;subflow&quot; (0x20), &quot;backup&quot; (0x40), &quot;fullmesh&quot; (0x80), &quot;laminar&quot; (0x100). See <a href="/docs/linux/man/8-ip-mptcp/">ip-mptcp</a>(8) manual for additional information about the flags.</p>
<p>If the flags are zero (0x0), the global connection default from NetworkManager.conf is honored. If still unspecified, the fallback is &quot;enabled,subflow&quot;. Note that this means that MPTCP is by default done depending on the &quot;/proc/sys/net/mptcp/enabled&quot; sysctl.</p>
<p>NetworkManager does not change the MPTCP limits nor enable MPTCP via &quot;/proc/sys/net/mptcp/enabled&quot;. That is a host configuration which the admin can change via sysctl and ip-mptcp.</p>
<p>Strict reverse path filtering (rp_filter) breaks many MPTCP use cases, so when MPTCP handling for IPv4 addresses on the interface is enabled, NetworkManager would loosen the strict reverse path filtering (1) to the loose setting (2).</p>
<p>Format: flags (NMMptcpFlags)</p>
<p>Valid values: none/default (0x0), disabled (0x1), enabled (0x2), also-without-sysctl (0x4), also-without-default-route (0x8), signal (0x10), subflow (0x20), backup (0x40), fullmesh (0x80), laminar (0x100)</p> <p><b>connection.mud-url</b></p>
<p>If configured, set to a Manufacturer Usage Description (MUD) URL that points to manufacturer-recommended network policies for IoT devices. It is transmitted as a DHCPv4 or DHCPv6 option. The value must be a valid URL starting with &quot;https://&quot;.</p><p>The special value &quot;none&quot; is allowed to indicate that no MUD URL is used.</p>
<p>If the per-profile value is unspecified (the default), a global connection default gets consulted. If still unspecified, the ultimate default is &quot;none&quot;.</p>
<p>Format: string</p> <p><b>connection.multi-connect</b></p>
<p>Specifies whether the profile can be active multiple times at a particular moment. The value is of type NMConnectionMultiConnect.</p><p>Format: choice (NMConnectionMultiConnect)</p>
<p>Valid values: default (0), single (1), manual-multiple (2), multiple (3)</p> <p><b>connection.permissions</b></p>
<p>An array of strings defining what access a given user has to this connection. If this is NULL or empty, all users are allowed to access this connection; otherwise users are allowed if and only if they are in this list. When this is not empty, the connection can be active only when one of the specified users is logged into an active session. Each entry is of the form &quot;[type]:[id]:[reserved]&quot;; for example, &quot;user:dcbw:blah&quot;.</p><p>At this time only the &quot;user&quot; [type] is allowed. Any other values are ignored and reserved for future use. [id] is the username that this permission refers to, which may not contain the &quot;:&quot; character. Any [reserved] information present must be ignored and is reserved for future use. All of [type], [id], and [reserved] must be valid UTF-8.</p>
<p>Format: list of strings</p> <p><b>connection.port-type</b></p>
<p>Alias: port-type</p><p>Setting name of the device type of this port's controller connection (eg, &quot;bond&quot;), or NULL if this connection is not a port.</p>
<p>Format: string</p>
<p>Valid values: bond, bridge, ovs-bridge, ovs-port, team, vrf</p> <p><b>connection.secondaries</b></p>
<p>List of connection UUIDs that should be activated when the base connection itself is activated. Currently, only VPN connections are supported.</p><p>Format: list of strings</p> <p><b>connection.slave-type</b></p>
<p>Alias: slave-type</p><p>Setting name of the device type of this port's controller connection (eg, &quot;bond&quot;), or NULL if this connection is not a port.</p>
<p>Deprecated 1.46. Use &quot;port-type&quot; instead, this is just an alias.</p>
<p>Format: string</p>
<p>Valid values: bond, bridge, ovs-bridge, ovs-port, team, vrf</p> <p><b>connection.stable-id</b></p>
<p>This represents the identity of the connection used for various purposes. It allows configuring multiple profiles to share the identity. Also, the stable-id can contain placeholders that are substituted dynamically and deterministically depending on the context.</p><p>The stable-id is used for generating IPv6 stable private addresses with ipv6.addr-gen-mode=stable-privacy. It is also used to seed the generated cloned MAC address for ethernet.cloned-mac-address=stable and wifi.cloned-mac-address=stable. It is also used to derive the DHCP client identifier with ipv4.dhcp-client-id=stable, the DHCPv6 DUID with ipv6.dhcp-duid=stable-[llt,ll,uuid] and the DHCP IAID with ipv4.iaid=stable and ipv6.iaid=stable.</p>
<p>Note that depending on the context where it is used, other parameters are also seeded into the generation algorithm. For example, a per-host key is commonly also included, so that different systems end up generating different IDs. Or with ipv6.addr-gen-mode=stable-privacy, also the device's name is included, so that different interfaces yield different addresses. The per-host key is the identity of your machine and stored in /var/lib/NetworkManager/secret_key. See <a href="/docs/linux/man/8-networkmanager/">NetworkManager</a>(8) manual about the secret-key and the host identity.</p>
<p>The '$' character is treated special to perform dynamic substitutions at activation time. Currently, supported are &quot;${CONNECTION}&quot;, &quot;${DEVICE}&quot;, &quot;${MAC}&quot;, &quot;${NETWORK_SSID}&quot;, &quot;${BOOT}&quot;, &quot;${RANDOM}&quot;. These effectively create unique IDs per-connection, per-device, per-SSID, per-boot, or every time. The &quot;${CONNECTION}&quot; uses the profile's connection.uuid, the &quot;${DEVICE}&quot; uses the interface name of the device and &quot;${MAC}&quot; the permanent MAC address of the device. &quot;${NETWORK_SSID}&quot; uses the SSID for Wi-Fi networks and falls back to &quot;${CONNECTION}&quot; on other networks. Any unrecognized patterns following '$' are treated verbatim, however are reserved for future use. You are thus advised to avoid '$' or escape it as &quot;$$&quot;. For example, set it to &quot;${CONNECTION}-${BOOT}-${DEVICE}&quot; to create a unique id for this connection that changes with every reboot and differs depending on the interface where the profile activates.</p>
<p>If the value is unset, a global connection default is consulted. If the value is still unset, the default is &quot;default${CONNECTION}&quot; go generate an ID unique per connection profile.</p>
<p>Format: string</p> <p><b>connection.timestamp</b></p>
<p>The time, in seconds since the Unix Epoch, that the connection was last _successfully_ fully activated.</p><p>NetworkManager updates the connection timestamp periodically when the connection is active to ensure that an active connection has the latest timestamp. The property is only meant for reading (changes to this property will not be preserved).</p>
<p>Format: read only</p> <p><b>connection.type</b></p>
<p>Alias: type</p><p>Base type of the connection. For hardware-dependent connections, should contain the setting name of the hardware-type specific setting (ie, &quot;802-3-ethernet&quot; or &quot;802-11-wireless&quot; or &quot;bluetooth&quot;, etc), and for non-hardware dependent connections like VPN or otherwise, should contain the setting name of that setting type (ie, &quot;vpn&quot; or &quot;bridge&quot;, etc).</p>
<p>Format: string</p>
<p>Valid values: 6lowpan, 802-11-olpc-mesh, 802-11-wireless, 802-3-ethernet, adsl, bluetooth, bond, bridge, cdma, dummy, generic, geneve, gsm, hsr, infiniband, ip-tunnel, ipvlan, loopback, macsec, macvlan, ovs-bridge, ovs-interface, ovs-port, pppoe, team, tun, veth, vlan, vpn, vrf, vxlan, wifi-p2p, wimax, wireguard, wpan</p> <p><b>connection.uuid</b></p>
<p>The connection.uuid is the real identifier of a profile. It cannot change and it must be unique. It is therefore often best to refer to a profile by UUID, for example with `nmcli connection up uuid $UUID`.</p><p>The UUID cannot be changed, except in offline mode. In that case, the special values &quot;new&quot;, &quot;generate&quot; and &quot;&quot; are allowed to generate a new random UUID.</p>
<p>Format: a valid RFC4122 universally unique identifier (UUID).</p> <p><b>connection.wait-activation-delay</b></p>
<p>Time in milliseconds to wait for connection to be considered activated. The wait will start after the pre-up dispatcher event.</p><p>The value 0 means no wait time. The default value is -1, which currently has the same meaning as no wait time.</p>
<p>Format: integer</p>
<p>Valid values: -1 - 2147483647</p> <p><b>connection.wait-device-timeout</b></p>
<p>Timeout in milliseconds to wait for device at startup. During boot, devices may take a while to be detected by the driver. This property will cause to delay NetworkManager-wait-online.service and nm-online to give the device a chance to appear. This works by waiting for the given timeout until a compatible device for the profile is available and managed.</p><p>The value 0 means no wait time. The default value is -1, which currently has the same meaning as no wait time.</p>
<p>Format: integer</p>
<p>Valid values: -1 - 2147483647</p> <p><b>connection.zone</b></p>
<p>The trust level of a the connection. Free form case-insensitive string (for example &quot;Home&quot;, &quot;Work&quot;, &quot;Public&quot;). NULL or unspecified zone means the connection will be placed in the default zone as defined by the firewall.</p><p>When updating this property on a currently activated connection, the change takes effect immediately.</p>
<p>Format: string</p> <h3>6lowpan setting</h3>
<p>6LoWPAN Settings.</p>
<p>Properties:</p>
<p><b>6lowpan.parent</b></p>
<p>Alias: dev</p><p>If given, specifies the parent interface name or parent connection UUID from which this 6LowPAN interface should be created.</p>
<p>Format: string</p> <h3>802-1x setting</h3>
<p>IEEE 802.1x Authentication Settings.</p>
<p>Properties:</p>
<p><b>802-1x.altsubject-matches</b></p>
<p>List of strings to be matched against the altSubjectName of the certificate presented by the authentication server. If the list is empty, no verification of the server certificate's altSubjectName is performed.</p><p>Format: list of strings</p> <p><b>802-1x.anonymous-identity</b></p>
<p>Anonymous identity string for EAP authentication methods. Used as the unencrypted identity with EAP types that support different tunneled identity like EAP-TTLS.</p><p>Format: string</p> <p><b>802-1x.auth-timeout</b></p>
<p>A timeout for the authentication. Zero means the global default; if the global default is not set, the authentication timeout is 25 seconds.</p><p>Format: integer</p>
<p>Valid values: 0 - 2147483647</p> <p><b>802-1x.ca-cert</b></p>
<p>Contains the path to the CA certificate if used by the EAP method specified in the 802-1x.eap property.</p><p>This property can be unset even if the EAP method supports CA certificates, but this allows man-in-the-middle attacks and is NOT recommended.</p>
<p>Note that enabling 802-1x.system-ca-certs will override this setting to use the built-in path, if the built-in path is not a directory.</p>
<p>Format: filesystem path</p> <p><b>802-1x.ca-cert-password</b></p>
<p>The password used to access the CA certificate stored in &quot;ca-cert&quot; property. Only makes sense if the certificate is stored on a PKCS#11 token that requires a login.</p><p>Format: string</p> <p><b>802-1x.ca-cert-password-flags</b></p>
<p>Flags indicating how to handle the &quot;ca-cert-password&quot; property.</p><p>Format: flags (NMSettingSecretFlags)</p>
<p>Valid values: none (0x0), agent-owned (0x1), not-saved (0x2), not-required (0x4)</p> <p><b>802-1x.ca-path</b></p>
<p>UTF-8 encoded path to a directory containing PEM or DER formatted certificates to be added to the verification chain in addition to the certificate specified in the &quot;ca-cert&quot; property.</p><p>If NMSetting8021x:system-ca-certs is enabled and the built-in CA path is an existing directory, then this setting is ignored.</p>
<p>Format: string</p> <p><b>802-1x.client-cert</b></p>
<p>Contains the path to the client certificate if used by the EAP method specified in the 802-1x.eap property.</p><p>Format: filesystem path</p> <p><b>802-1x.client-cert-password</b></p>
<p>The password used to access the client certificate stored in &quot;client-cert&quot; property. Only makes sense if the certificate is stored on a PKCS#11 token that requires a login.</p><p>Format: string</p> <p><b>802-1x.client-cert-password-flags</b></p>
<p>Flags indicating how to handle the &quot;client-cert-password&quot; property.</p><p>Format: flags (NMSettingSecretFlags)</p>
<p>Valid values: none (0x0), agent-owned (0x1), not-saved (0x2), not-required (0x4)</p> <p><b>802-1x.domain-match</b></p>
<p>Constraint for server domain name. If set, this list of FQDNs is used as a match requirement for dNSName element(s) of the certificate presented by the authentication server. If a matching dNSName is found, this constraint is met. If no dNSName values are present, this constraint is matched against SubjectName CN using the same comparison. Multiple valid FQDNs can be passed as a &quot;;&quot; delimited list.</p><p>Format: string</p> <p><b>802-1x.domain-suffix-match</b></p>
<p>Constraint for server domain name. If set, this FQDN is used as a suffix match requirement for dNSName element(s) of the certificate presented by the authentication server. If a matching dNSName is found, this constraint is met. If no dNSName values are present, this constraint is matched against SubjectName CN using same suffix match comparison. Since version 1.24, multiple valid FQDNs can be passed as a &quot;;&quot; delimited list.</p><p>Format: string</p> <p><b>802-1x.eap</b></p>
<p>The allowed EAP method to be used when authenticating to the network with 802.1x. Valid methods are: &quot;leap&quot;, &quot;md5&quot;, &quot;tls&quot;, &quot;peap&quot;, &quot;ttls&quot;, &quot;pwd&quot;, and &quot;fast&quot;. Each method requires different configuration using the properties of this setting; refer to wpa_supplicant documentation for the allowed combinations.</p><p>Format: list of strings</p>
<p>Valid values: leap, md5, tls, peap, ttls, sim, fast, pwd</p> <p><b>802-1x.identity</b></p>
<p>Identity string for EAP authentication methods. Often the user's user or login name.</p><p>Format: string</p> <p><b>802-1x.openssl-ciphers</b></p>
<p>Define openssl_ciphers for wpa_supplicant. Openssl sometimes moves ciphers among SECLEVELs, thus compiled-in default value in wpa_supplicant (as modified by some linux distributions) sometimes prevents to connect to old servers that do not support new protocols.</p><p>Format: string</p> <p><b>802-1x.optional</b></p>
<p>Whether the 802.1X authentication is optional. If TRUE, the activation will continue even after a timeout or an authentication failure. Setting the property to TRUE is currently allowed only for Ethernet connections. If set to FALSE, the activation can continue only after a successful authentication.</p><p>Format: boolean</p>
<p>Valid values: true/yes/on, false/no/off</p> <p><b>802-1x.pac-file</b></p>
<p>UTF-8 encoded file path containing PAC for EAP-FAST.</p><p>Format: string</p> <p><b>802-1x.password</b></p>
<p>UTF-8 encoded password used for EAP authentication methods. If both the &quot;password&quot; property and the &quot;password-raw&quot; property are specified, &quot;password&quot; is preferred.</p><p>Format: string</p> <p><b>802-1x.password-flags</b></p>
<p>Flags indicating how to handle the &quot;password&quot; property.</p><p>Format: flags (NMSettingSecretFlags)</p>
<p>Valid values: none (0x0), agent-owned (0x1), not-saved (0x2), not-required (0x4)</p> <p><b>802-1x.password-raw</b></p>
<p>Password used for EAP authentication methods, given as a byte array to allow passwords in other encodings than UTF-8 to be used. If both the &quot;password&quot; property and the &quot;password-raw&quot; property are specified, &quot;password&quot; is preferred.</p><p>Format: bytes</p> <p><b>802-1x.password-raw-flags</b></p>
<p>Flags indicating how to handle the &quot;password-raw&quot; property.</p><p>Format: flags (NMSettingSecretFlags)</p>
<p>Valid values: none (0x0), agent-owned (0x1), not-saved (0x2), not-required (0x4)</p> <p><b>802-1x.phase1-auth-flags</b></p>
<p>Specifies authentication flags to use in &quot;phase 1&quot; outer authentication using NMSetting8021xAuthFlags options. The individual TLS versions can be explicitly disabled. TLS time checks can be also disabled. If a certain TLS disable flag is not set, it is up to the supplicant to allow or forbid it. The TLS options map to tls_disable_tlsv1_x and tls_disable_time_checks settings. See the wpa_supplicant documentation for more details.</p><p>Format: flags (NMSetting8021xAuthFlags)</p>
<p>Valid values: none (0x0), tls-1-0-disable (0x1), tls-1-1-disable (0x2), tls-1-2-disable (0x4), tls-disable-time-checks (0x8), tls-1-3-disable (0x10), tls-1-0-enable (0x20), tls-1-1-enable (0x40), tls-1-2-enable (0x80), tls-1-3-enable (0x100), all (0x1ff)</p> <p><b>802-1x.phase1-fast-provisioning</b></p>
<p>Enables or disables in-line provisioning of EAP-FAST credentials when FAST is specified as the EAP method in the &quot;eap&quot; property. Recognized values are &quot;0&quot; (disabled), &quot;1&quot; (allow unauthenticated provisioning), &quot;2&quot; (allow authenticated provisioning), and &quot;3&quot; (allow both authenticated and unauthenticated provisioning). See the wpa_supplicant documentation for more details.</p><p>Format: string</p>
<p>Valid values: 0, 1, 2, 3</p> <p><b>802-1x.phase1-peaplabel</b></p>
<p>Forces use of the new PEAP label during key derivation. Some RADIUS servers may require forcing the new PEAP label to interoperate with PEAPv1. Set to &quot;1&quot; to force use of the new PEAP label. See the wpa_supplicant documentation for more details.</p><p>Format: string</p>
<p>Valid values: 0, 1</p> <p><b>802-1x.phase1-peapver</b></p>
<p>Forces which PEAP version is used when PEAP is set as the EAP method in the &quot;eap&quot; property. When unset, the version reported by the server will be used. Sometimes when using older RADIUS servers, it is necessary to force the client to use a particular PEAP version. To do so, this property may be set to &quot;0&quot; or &quot;1&quot; to force that specific PEAP version.</p><p>Format: string</p>
<p>Valid values: 0, 1</p> <p><b>802-1x.phase2-altsubject-matches</b></p>
<p>List of strings to be matched against the altSubjectName of the certificate presented by the authentication server during the inner &quot;phase 2&quot; authentication. If the list is empty, no verification of the server certificate's altSubjectName is performed.</p><p>Format: list of strings</p> <p><b>802-1x.phase2-auth</b></p>
<p>Specifies the allowed &quot;phase 2&quot; inner authentication method when an EAP method that uses an inner TLS tunnel is specified in the &quot;eap&quot; property. For TTLS this property selects one of the supported non-EAP inner methods: &quot;pap&quot;, &quot;chap&quot;, &quot;mschap&quot;, &quot;mschapv2&quot; while &quot;phase2-autheap&quot; selects an EAP inner method. For PEAP this selects an inner EAP method, one of: &quot;gtc&quot;, &quot;otp&quot;, &quot;md5&quot; and &quot;tls&quot;. Each &quot;phase 2&quot; inner method requires specific parameters for successful authentication; see the wpa_supplicant documentation for more details. Both &quot;phase2-auth&quot; and &quot;phase2-autheap&quot; cannot be specified.</p><p>Format: string</p>
<p>Valid values: pap, chap, mschap, mschapv2, gtc, otp, md5, tls</p> <p><b>802-1x.phase2-autheap</b></p>
<p>Specifies the allowed &quot;phase 2&quot; inner EAP-based authentication method when TTLS is specified in the &quot;eap&quot; property. Recognized EAP-based &quot;phase 2&quot; methods are &quot;md5&quot;, &quot;mschapv2&quot;, &quot;otp&quot;, &quot;gtc&quot;, and &quot;tls&quot;. Each &quot;phase 2&quot; inner method requires specific parameters for successful authentication; see the wpa_supplicant documentation for more details.</p><p>Format: string</p>
<p>Valid values: md5, mschapv2, otp, gtc, tls</p> <p><b>802-1x.phase2-ca-cert</b></p>
<p>Contains the path to the &quot;phase 2&quot; CA certificate if used by the EAP method specified in the 802-1x.phase2-auth or 802-1x.phase2-autheap properties.</p><p>This property can be unset even if the EAP method supports CA certificates, but this allows man-in-the-middle attacks and is NOT recommended.</p>
<p>Note that enabling 802-1x.system-ca-certs will override this setting to use the built-in path, if the built-in path is not a directory.</p>
<p>Format: filesystem path</p> <p><b>802-1x.phase2-ca-cert-password</b></p>
<p>The password used to access the &quot;phase2&quot; CA certificate stored in &quot;phase2-ca-cert&quot; property. Only makes sense if the certificate is stored on a PKCS#11 token that requires a login.</p><p>Format: string</p> <p><b>802-1x.phase2-ca-cert-password-flags</b></p>
<p>Flags indicating how to handle the &quot;phase2-ca-cert-password&quot; property.</p><p>Format: flags (NMSettingSecretFlags)</p>
<p>Valid values: none (0x0), agent-owned (0x1), not-saved (0x2), not-required (0x4)</p> <p><b>802-1x.phase2-ca-path</b></p>
<p>UTF-8 encoded path to a directory containing PEM or DER formatted certificates to be added to the verification chain in addition to the certificate specified in the &quot;phase2-ca-cert&quot; property.</p><p>If NMSetting8021x:system-ca-certs is enabled and the built-in CA path is an existing directory, then this setting is ignored.</p>
<p>Format: filesystem path</p> <p><b>802-1x.phase2-client-cert</b></p>
<p>Contains the path to the &quot;phase 2&quot; client certificate if used by the EAP method specified in the 802-1x.phase2-auth or 802-1x.phase2-autheap properties.</p><p>Format: filesystem path</p> <p><b>802-1x.phase2-client-cert-password</b></p>
<p>The password used to access the &quot;phase2&quot; client certificate stored in &quot;phase2-client-cert&quot; property. Only makes sense if the certificate is stored on a PKCS#11 token that requires a login.</p><p>Format: string</p> <p><b>802-1x.phase2-client-cert-password-flags</b></p>
<p>Flags indicating how to handle the &quot;phase2-client-cert-password&quot; property.</p><p>Format: flags (NMSettingSecretFlags)</p>
<p>Valid values: none (0x0), agent-owned (0x1), not-saved (0x2), not-required (0x4)</p> <p><b>802-1x.phase2-domain-match</b></p>
<p>Constraint for server domain name. If set, this list of FQDNs is used as a match requirement for dNSName element(s) of the certificate presented by the authentication server during the inner &quot;phase 2&quot; authentication. If a matching dNSName is found, this constraint is met. If no dNSName values are present, this constraint is matched against SubjectName CN using the same comparison. Multiple valid FQDNs can be passed as a &quot;;&quot; delimited list.</p><p>Format: string</p> <p><b>802-1x.phase2-domain-suffix-match</b></p>
<p>Constraint for server domain name. If set, this FQDN is used as a suffix match requirement for dNSName element(s) of the certificate presented by the authentication server during the inner &quot;phase 2&quot; authentication. If a matching dNSName is found, this constraint is met. If no dNSName values are present, this constraint is matched against SubjectName CN using same suffix match comparison. Since version 1.24, multiple valid FQDNs can be passed as a &quot;;&quot; delimited list.</p><p>Format: string</p> <p><b>802-1x.phase2-private-key</b></p>
<p>The path to the &quot;phase 2&quot; inner private key when the 802-1x.phase2-auth or 802-1x.phase2-autheap property is set to &quot;tls&quot;.</p><p>Format: filesystem path</p> <p><b>802-1x.phase2-private-key-password</b></p>
<p>The password used to decrypt the &quot;phase 2&quot; private key specified in the 802-1x.phase2-private-key property. This is normally used by secret agents, not directly by users.</p><p>Format: string</p> <p><b>802-1x.phase2-private-key-password-flags</b></p>
<p>Flags indicating how to handle the &quot;phase2-private-key-password&quot; property.</p><p>Format: flags (NMSettingSecretFlags)</p>
<p>Valid values: none (0x0), agent-owned (0x1), not-saved (0x2), not-required (0x4)</p> <p><b>802-1x.phase2-subject-match</b></p>
<p>Substring to be matched against the subject of the certificate presented by the authentication server during the inner &quot;phase 2&quot; authentication. When unset, no verification of the authentication server certificate's subject is performed. This property provides little security, if any, and should not be used.</p><p>This property is deprecated since version 1.2. Use &quot;phase2-domain-suffix-match&quot; instead.</p>
<p>Format: string</p> <p><b>802-1x.pin</b></p>
<p>PIN used for EAP authentication methods.</p><p>Format: string</p> <p><b>802-1x.pin-flags</b></p>
<p>Flags indicating how to handle the &quot;pin&quot; property.</p><p>Format: flags (NMSettingSecretFlags)</p>
<p>Valid values: none (0x0), agent-owned (0x1), not-saved (0x2), not-required (0x4)</p> <p><b>802-1x.private-key</b></p>
<p>The path to the private key when the 802-1.eap property is set to &quot;tls&quot;.</p><p>Format: filesystem path</p> <p><b>802-1x.private-key-password</b></p>
<p>The password used to decrypt the private key specified in the 802-1x.private-key property. This is normally used by secret agents, not directly by users.</p><p>Format: string</p> <p><b>802-1x.private-key-password-flags</b></p>
<p>Flags indicating how to handle the &quot;private-key-password&quot; property.</p><p>Format: flags (NMSettingSecretFlags)</p>
<p>Valid values: none (0x0), agent-owned (0x1), not-saved (0x2), not-required (0x4)</p> <p><b>802-1x.subject-match</b></p>
<p>Substring to be matched against the subject of the certificate presented by the authentication server. When unset, no verification of the authentication server certificate's subject is performed. This property provides little security, if any, and should not be used.</p><p>This property is deprecated since version 1.2. Use &quot;phase2-domain-suffix-match&quot; instead.</p>
<p>Format: string</p> <p><b>802-1x.system-ca-certs</b></p>
<p>When TRUE, overrides the &quot;ca-path&quot; and &quot;phase2-ca-path&quot; properties using the system CA directory specified at configure time with the --system-ca-path switch. The certificates in this directory are added to the verification chain in addition to any certificates specified by the &quot;ca-cert&quot; and &quot;phase2-ca-cert&quot; properties. If the path provided with --system-ca-path is rather a file name (bundle of trusted CA certificates), it overrides &quot;ca-cert&quot; and &quot;phase2-ca-cert&quot; properties instead (sets ca_cert/ca_cert2 options for wpa_supplicant).</p><p>Format: boolean</p>
<p>Valid values: true/yes/on, false/no/off</p> <h3>adsl setting</h3>
<p>ADSL Settings.</p>
<p>Properties:</p>
<p><b>adsl.encapsulation</b></p>
<p>Alias: encapsulation</p><p>Encapsulation of ADSL connection. Can be &quot;vcmux&quot; or &quot;llc&quot;.</p>
<p>Format: string</p>
<p>Valid values: vcmux, llc</p> <p><b>adsl.password</b></p>
<p>Alias: password</p><p>Password used to authenticate with the ADSL service.</p>
<p>Format: string</p> <p><b>adsl.password-flags</b></p>
<p>Flags indicating how to handle the &quot;password&quot; property.</p><p>Format: flags (NMSettingSecretFlags)</p>
<p>Valid values: none (0x0), agent-owned (0x1), not-saved (0x2), not-required (0x4)</p> <p><b>adsl.protocol</b></p>
<p>Alias: protocol</p><p>ADSL connection protocol. Can be &quot;pppoa&quot;, &quot;pppoe&quot; or &quot;ipoatm&quot;.</p>
<p>Format: string</p>
<p>Valid values: pppoa, pppoe, ipoatm</p> <p><b>adsl.username</b></p>
<p>Alias: username</p><p>Username used to authenticate with the ADSL service.</p>
<p>Format: string</p> <p><b>adsl.vci</b></p>
<p>VCI of ADSL connection</p><p>Format: integer</p>
<p>Valid values: 0 - 65536</p> <p><b>adsl.vpi</b></p>
<p>VPI of ADSL connection</p><p>Format: integer</p>
<p>Valid values: 0 - 65536</p> <h3>bluetooth setting</h3>
<p>Bluetooth Settings.</p>
<p>Properties:</p>
<p><b>bluetooth.bdaddr</b></p>
<p>Alias: addr</p><p>The Bluetooth address of the device.</p>
<p>Format: MAC address</p> <p><b>bluetooth.type</b></p>
<p>Alias: bt-type</p><p>Either &quot;dun&quot; for Dial-Up Networking connections or &quot;panu&quot; for Personal Area Networking connections to devices supporting the NAP profile.</p>
<p>Format: string</p>
<p>Valid values: dun, panu, nap</p> <h3>bond setting</h3>
<p>Bonding Settings.</p>
<p>Properties:</p>
<p><b>bond.options</b></p>
<p>Dictionary of key/value pairs of bonding options. Both keys and values must be strings. Option names must contain only alphanumeric characters (ie, [a-zA-Z0-9]).</p><p>Format: list of key/value options</p> <h3>bridge setting</h3>
<p>Bridging Settings.</p>
<p>Properties:</p>
<p><b>bridge.ageing-time</b></p>
<p>Alias: ageing-time</p><p>The Ethernet MAC address aging time, in seconds.</p>
<p>Format: integer</p>
<p>Valid values: 0 - 1000000</p> <p><b>bridge.forward-delay</b></p>
<p>Alias: forward-delay</p><p>The Spanning Tree Protocol (STP) forwarding delay, in seconds.</p>
<p>Format: integer</p>
<p>Valid values: 0 - 30</p> <p><b>bridge.group-address</b></p>
<p>If specified, The MAC address of the multicast group this bridge uses for STP.</p><p>The address must be a link-local address in standard Ethernet MAC address format, ie an address of the form 01:80:C2:00:00:0X, with X in [0, 4..F]. If not specified the default value is 01:80:C2:00:00:00.</p>
<p>Format: MAC address</p> <p><b>bridge.group-forward-mask</b></p>
<p>Alias: group-forward-mask</p><p>A mask of group addresses to forward. Usually, group addresses in the range from 01:80:C2:00:00:00 to 01:80:C2:00:00:0F are not forwarded according to standards. This property is a mask of 16 bits, each corresponding to a group address in that range that must be forwarded. The mask can't have bits 0, 1 or 2 set because they are used for STP, MAC pause frames and LACP.</p>
<p>Format: integer</p>
<p>Valid values: 0 - 65535</p> <p><b>bridge.hello-time</b></p>
<p>Alias: hello-time</p><p>The Spanning Tree Protocol (STP) hello time, in seconds.</p>
<p>Format: integer</p>
<p>Valid values: 0 - 10</p> <p><b>bridge.mac-address</b></p>
<p>Alias: mac</p><p>If specified, the MAC address of bridge. When creating a new bridge, this MAC address will be set.</p>
<p>If this field is left unspecified, the &quot;ethernet.cloned-mac-address&quot; is referred instead to generate the initial MAC address. Note that setting &quot;ethernet.cloned-mac-address&quot; anyway overwrites the MAC address of the bridge later while activating the bridge.</p>
<p>This property is deprecated since version 1.12. Use the &quot;cloned-mac-address&quot; property instead.</p>
<p>Format: MAC address</p> <p><b>bridge.max-age</b></p>
<p>Alias: max-age</p><p>The Spanning Tree Protocol (STP) maximum message age, in seconds.</p>
<p>Format: integer</p>
<p>Valid values: 0 - 40</p> <p><b>bridge.multicast-hash-max</b></p>
<p>Set maximum size of multicast hash table (value must be a power of 2).</p><p>Format: integer</p>
<p>Valid values: 1 - 4294967295</p> <p><b>bridge.multicast-last-member-count</b></p>
<p>Set the number of queries the bridge will send before stopping forwarding a multicast group after a &quot;leave&quot; message has been received.</p><p>Format: integer</p>
<p>Valid values: 0 - 4294967295</p> <p><b>bridge.multicast-last-member-interval</b></p>
<p>Set interval (in deciseconds) between queries to find remaining members of a group, after a &quot;leave&quot; message is received.</p><p>Format: integer</p>
<p>Valid values: 0 - 18446744073709551615</p> <p><b>bridge.multicast-membership-interval</b></p>
<p>Set delay (in deciseconds) after which the bridge will leave a group, if no membership reports for this group are received.</p><p>Format: integer</p>
<p>Valid values: 0 - 18446744073709551615</p> <p><b>bridge.multicast-querier</b></p>
<p>Enable or disable sending of multicast queries by the bridge. If not specified the option is disabled.</p><p>Format: boolean</p>
<p>Valid values: true/yes/on, false/no/off</p> <p><b>bridge.multicast-querier-interval</b></p>
<p>If no queries are seen after this delay (in deciseconds) has passed, the bridge will start to send its own queries.</p><p>Format: integer</p>
<p>Valid values: 0 - 18446744073709551615</p> <p><b>bridge.multicast-query-interval</b></p>
<p>Interval (in deciseconds) between queries sent by the bridge after the end of the startup phase.</p><p>Format: integer</p>
<p>Valid values: 0 - 18446744073709551615</p> <p><b>bridge.multicast-query-response-interval</b></p>
<p>Set the Max Response Time/Max Response Delay (in deciseconds) for IGMP/MLD queries sent by the bridge.</p><p>Format: integer</p>
<p>Valid values: 0 - 18446744073709551615</p> <p><b>bridge.multicast-query-use-ifaddr</b></p>
<p>If enabled the bridge's own IP address is used as the source address for IGMP queries otherwise the default of 0.0.0.0 is used.</p><p>Format: boolean</p>
<p>Valid values: true/yes/on, false/no/off</p> <p><b>bridge.multicast-router</b></p>
<p>Sets bridge's multicast router. Multicast-snooping must be enabled for this option to work.</p><p>Supported values are: 'auto', 'disabled', 'enabled' to which kernel assigns the numbers 1, 0, and 2, respectively. If not specified the default value is 'auto' (1).</p>
<p>Format: string</p>
<p>Valid values: auto, disabled, enabled</p> <p><b>bridge.multicast-snooping</b></p>
<p>Alias: multicast-snooping</p><p>Controls whether IGMP snooping is enabled for this bridge. Note that if snooping was automatically disabled due to hash collisions, the system may refuse to enable the feature until the collisions are resolved.</p>
<p>Format: boolean</p>
<p>Valid values: true/yes/on, false/no/off</p> <p><b>bridge.multicast-startup-query-count</b></p>
<p>Set the number of IGMP queries to send during startup phase.</p><p>Format: integer</p>
<p>Valid values: 0 - 4294967295</p> <p><b>bridge.multicast-startup-query-interval</b></p>
<p>Sets the time (in deciseconds) between queries sent out at startup to determine membership information.</p><p>Format: integer</p>
<p>Valid values: 0 - 18446744073709551615</p> <p><b>bridge.priority</b></p>
<p>Alias: priority</p><p>Sets the Spanning Tree Protocol (STP) priority for this bridge. Lower values are &quot;better&quot;; the lowest priority bridge will be elected the root bridge.</p>
<p>Format: integer</p>
<p>Valid values: 0 - 65535</p> <p><b>bridge.stp</b></p>
<p>Alias: stp</p><p>Controls whether Spanning Tree Protocol (STP) is enabled for this bridge.</p>
<p>Format: boolean</p>
<p>Valid values: true/yes/on, false/no/off</p> <p><b>bridge.vlan-default-pvid</b></p>
<p>The default PVID for the ports of the bridge, that is the VLAN id assigned to incoming untagged frames.</p><p>Format: integer</p>
<p>Valid values: 0 - 4094</p> <p><b>bridge.vlan-filtering</b></p>
<p>Control whether VLAN filtering is enabled on the bridge.</p><p>Format: boolean</p>
<p>Valid values: true/yes/on, false/no/off</p> <p><b>bridge.vlan-protocol</b></p>
<p>If specified, the protocol used for VLAN filtering.</p><p>Supported values are: '802.1Q', '802.1ad'. If not specified the default value is '802.1Q'.</p>
<p>Format: string</p>
<p>Valid values: 802.1Q, 802.1ad</p> <p><b>bridge.vlan-stats-enabled</b></p>
<p>Controls whether per-VLAN stats accounting is enabled.</p><p>Format: boolean</p>
<p>Valid values: true/yes/on, false/no/off</p> <p><b>bridge.vlans</b></p>
<p>Array of bridge VLAN objects. In addition to the VLANs specified here, the bridge will also have the default-pvid VLAN configured by the bridge.vlan-default-pvid property.</p><p>In nmcli the VLAN list can be specified with the following syntax:</p>
<p>$vid [pvid] [untagged] [, $vid [pvid] [untagged]]...</p>
<p>where $vid is either a single id between 1 and 4094 or a range, represented as a couple of ids separated by a dash.</p>
<p>Format: list of bridge.vlans objects</p> <h3>bridge-port setting</h3>
<p>Bridge Port Settings.</p>
<p>Properties:</p>
<p><b>bridge-port.hairpin-mode</b></p>
<p>Alias: hairpin</p><p>Enables or disables &quot;hairpin mode&quot; for the port, which allows frames to be sent back out through the port the frame was received on.</p>
<p>Format: boolean</p>
<p>Valid values: true/yes/on, false/no/off</p> <p><b>bridge-port.path-cost</b></p>
<p>Alias: path-cost</p><p>The Spanning Tree Protocol (STP) port cost for destinations via this port.</p>
<p>Format: integer</p>
<p>Valid values: 0 - 65535</p> <p><b>bridge-port.priority</b></p>
<p>Alias: priority</p><p>The Spanning Tree Protocol (STP) priority of this bridge port.</p>
<p>Format: integer</p>
<p>Valid values: 0 - 63</p> <p><b>bridge-port.vlans</b></p>
<p>Array of bridge VLAN objects. In addition to the VLANs specified here, the port will also have the default-pvid VLAN configured on the bridge by the bridge.vlan-default-pvid property.</p><p>In nmcli the VLAN list can be specified with the following syntax:</p>
<p>$vid [pvid] [untagged] [, $vid [pvid] [untagged]]...</p>
<p>where $vid is either a single id between 1 and 4094 or a range, represented as a couple of ids separated by a dash.</p>
<p>Format: list of bridge-port.vlans objects</p> <h3>cdma setting</h3>
<p>CDMA-based Mobile Broadband Settings.</p>
<p>Properties:</p>
<p><b>cdma.mtu</b></p>
<p>If non-zero, only transmit packets of the specified size or smaller, breaking larger packets up into multiple frames.</p><p>Format: integer</p>
<p>Special values: auto</p> <p><b>cdma.number</b></p>
<p>The number to dial to establish the connection to the CDMA-based mobile broadband network, if any. If not specified, the default number (#777) is used when required.</p><p>Format: string</p> <p><b>cdma.password</b></p>
<p>Alias: password</p><p>The password used to authenticate with the network, if required. Many providers do not require a password, or accept any password. But if a password is required, it is specified here.</p>
<p>Format: string</p> <p><b>cdma.password-flags</b></p>
<p>Flags indicating how to handle the &quot;password&quot; property.</p><p>Format: flags (NMSettingSecretFlags)</p>
<p>Valid values: none (0x0), agent-owned (0x1), not-saved (0x2), not-required (0x4)</p> <p><b>cdma.username</b></p>
<p>Alias: user</p><p>The username used to authenticate with the network, if required. Many providers do not require a username, or accept any username. But if a username is required, it is specified here.</p>
<p>Format: string</p> <h3>dcb setting</h3>
<p>Data Center Bridging Settings.</p>
<p>Properties:</p>
<p><b>dcb.app-fcoe-flags</b></p>
<p>Specifies the NMSettingDcbFlags for the DCB FCoE application. Flags may be any combination of &quot;enable&quot; (0x1), &quot;advertise&quot; (0x2), and &quot;willing&quot; (0x4).</p><p>Format: flags (NMSettingDcbFlags)</p>
<p>Valid values: none (0x0), enable (0x1), advertise (0x2), willing (0x4)</p> <p><b>dcb.app-fcoe-mode</b></p>
<p>The FCoE controller mode; either &quot;fabric&quot; or &quot;vn2vn&quot;.</p><p>Since 1.34, NULL is the default and means &quot;fabric&quot;. Before 1.34, NULL was rejected as invalid and the default was &quot;fabric&quot;.</p>
<p>Format: string</p>
<p>Valid values: fabric, vn2vn</p> <p><b>dcb.app-fcoe-priority</b></p>
<p>The highest User Priority (0 - 7) which FCoE frames should use, or -1 for default priority. Only used when the &quot;app-fcoe-flags&quot; property includes the &quot;enable&quot; (0x1) flag.</p><p>Format: integer</p>
<p>Valid values: -1 - 7</p>
<p>Special values: unset (-1)</p> <p><b>dcb.app-fip-flags</b></p>
<p>Specifies the NMSettingDcbFlags for the DCB FIP application. Flags may be any combination of &quot;enable&quot; (0x1), &quot;advertise&quot; (0x2), and &quot;willing&quot; (0x4).</p><p>Format: flags (NMSettingDcbFlags)</p>
<p>Valid values: none (0x0), enable (0x1), advertise (0x2), willing (0x4)</p> <p><b>dcb.app-fip-priority</b></p>
<p>The highest User Priority (0 - 7) which FIP frames should use, or -1 for default priority. Only used when the &quot;app-fip-flags&quot; property includes the &quot;enable&quot; (0x1) flag.</p><p>Format: integer</p>
<p>Valid values: -1 - 7</p>
<p>Special values: unset (-1)</p> <p><b>dcb.app-iscsi-flags</b></p>
<p>Specifies the NMSettingDcbFlags for the DCB iSCSI application. Flags may be any combination of &quot;enable&quot; (0x1), &quot;advertise&quot; (0x2), and &quot;willing&quot; (0x4).</p><p>Format: flags (NMSettingDcbFlags)</p>
<p>Valid values: none (0x0), enable (0x1), advertise (0x2), willing (0x4)</p> <p><b>dcb.app-iscsi-priority</b></p>
<p>The highest User Priority (0 - 7) which iSCSI frames should use, or -1 for default priority. Only used when the &quot;app-iscsi-flags&quot; property includes the &quot;enable&quot; (0x1) flag.</p><p>Format: integer</p>
<p>Valid values: -1 - 7</p>
<p>Special values: unset (-1)</p> <p><b>dcb.priority-bandwidth</b></p>
<p>An array of 8 uint values, where the array index corresponds to the User Priority (0 - 7) and the value indicates the percentage of bandwidth of the priority's assigned group that the priority may use. The sum of all percentages for priorities which belong to the same group must total 100 percents.</p><p>Format: list of integers</p>
<p>Valid values: 0 - 100</p> <p><b>dcb.priority-flow-control</b></p>
<p>An array of 8 boolean values, where the array index corresponds to the User Priority (0 - 7) and the value indicates whether or not the corresponding priority should transmit priority pause.</p><p>Format: list of booleans</p>
<p>Valid values: true/yes/on, false/no/off</p> <p><b>dcb.priority-flow-control-flags</b></p>
<p>Specifies the NMSettingDcbFlags for DCB Priority Flow Control (PFC). Flags may be any combination of &quot;enable&quot; (0x1), &quot;advertise&quot; (0x2), and &quot;willing&quot; (0x4).</p><p>Format: flags (NMSettingDcbFlags)</p>
<p>Valid values: none (0x0), enable (0x1), advertise (0x2), willing (0x4)</p> <p><b>dcb.priority-group-bandwidth</b></p>
<p>An array of 8 uint values, where the array index corresponds to the Priority Group ID (0 - 7) and the value indicates the percentage of link bandwidth allocated to that group. Allowed values are 0 - 100, and the sum of all values must total 100 percents.</p><p>Format: list of integers</p>
<p>Valid values: 0 - 100</p> <p><b>dcb.priority-group-flags</b></p>
<p>Specifies the NMSettingDcbFlags for DCB Priority Groups. Flags may be any combination of &quot;enable&quot; (0x1), &quot;advertise&quot; (0x2), and &quot;willing&quot; (0x4).</p><p>Format: flags (NMSettingDcbFlags)</p>
<p>Valid values: none (0x0), enable (0x1), advertise (0x2), willing (0x4)</p> <p><b>dcb.priority-group-id</b></p>
<p>An array of 8 uint values, where the array index corresponds to the User Priority (0 - 7) and the value indicates the Priority Group ID. Allowed Priority Group ID values are 0 - 7 or 15 for the unrestricted group.</p><p>Format: list of integers</p>
<p>Valid values: 0 - 7, 15</p> <p><b>dcb.priority-strict-bandwidth</b></p>
<p>An array of 8 boolean values, where the array index corresponds to the User Priority (0 - 7) and the value indicates whether or not the priority may use all of the bandwidth allocated to its assigned group.</p><p>Format: list of booleans</p>
<p>Valid values: true/yes/on, false/no/off</p> <p><b>dcb.priority-traffic-class</b></p>
<p>An array of 8 uint values, where the array index corresponds to the User Priority (0 - 7) and the value indicates the traffic class (0 - 7) to which the priority is mapped.</p><p>Format: list of integers</p>
<p>Valid values: 0 - 7</p> <h3>ethtool setting</h3>
<p>Ethtool Ethernet Settings.</p>
<p>Properties:</p>
<p><b>ethtool.channels-combined</b></p>
<p>Format: integer</p><p>Valid values: 0 - 4294967295</p> <p><b>ethtool.channels-other</b></p>
<p>Format: integer</p><p>Valid values: 0 - 4294967295</p> <p><b>ethtool.channels-rx</b></p>
<p>Format: integer</p><p>Valid values: 0 - 4294967295</p> <p><b>ethtool.channels-tx</b></p>
<p>Format: integer</p><p>Valid values: 0 - 4294967295</p> <p><b>ethtool.coalesce-adaptive-rx</b></p>
<p>Format: integer</p><p>Valid values: 0 - 4294967295</p> <p><b>ethtool.coalesce-adaptive-tx</b></p>
<p>Format: integer</p><p>Valid values: 0 - 4294967295</p> <p><b>ethtool.coalesce-pkt-rate-high</b></p>
<p>Format: integer</p><p>Valid values: 0 - 4294967295</p> <p><b>ethtool.coalesce-pkt-rate-low</b></p>
<p>Format: integer</p><p>Valid values: 0 - 4294967295</p> <p><b>ethtool.coalesce-rx-frames</b></p>
<p>Format: integer</p><p>Valid values: 0 - 4294967295</p> <p><b>ethtool.coalesce-rx-frames-high</b></p>
<p>Format: integer</p><p>Valid values: 0 - 4294967295</p> <p><b>ethtool.coalesce-rx-frames-irq</b></p>
<p>Format: integer</p><p>Valid values: 0 - 4294967295</p> <p><b>ethtool.coalesce-rx-frames-low</b></p>
<p>Format: integer</p><p>Valid values: 0 - 4294967295</p> <p><b>ethtool.coalesce-rx-usecs</b></p>
<p>Format: integer</p><p>Valid values: 0 - 4294967295</p> <p><b>ethtool.coalesce-rx-usecs-high</b></p>
<p>Format: integer</p><p>Valid values: 0 - 4294967295</p> <p><b>ethtool.coalesce-rx-usecs-irq</b></p>
<p>Format: integer</p><p>Valid values: 0 - 4294967295</p> <p><b>ethtool.coalesce-rx-usecs-low</b></p>
<p>Format: integer</p><p>Valid values: 0 - 4294967295</p> <p><b>ethtool.coalesce-sample-interval</b></p>
<p>Format: integer</p><p>Valid values: 0 - 4294967295</p> <p><b>ethtool.coalesce-stats-block-usecs</b></p>
<p>Format: integer</p><p>Valid values: 0 - 4294967295</p> <p><b>ethtool.coalesce-tx-frames</b></p>
<p>Format: integer</p><p>Valid values: 0 - 4294967295</p> <p><b>ethtool.coalesce-tx-frames-high</b></p>
<p>Format: integer</p><p>Valid values: 0 - 4294967295</p> <p><b>ethtool.coalesce-tx-frames-irq</b></p>
<p>Format: integer</p><p>Valid values: 0 - 4294967295</p> <p><b>ethtool.coalesce-tx-frames-low</b></p>
<p>Format: integer</p><p>Valid values: 0 - 4294967295</p> <p><b>ethtool.coalesce-tx-usecs</b></p>
<p>Format: integer</p><p>Valid values: 0 - 4294967295</p> <p><b>ethtool.coalesce-tx-usecs-high</b></p>
<p>Format: integer</p><p>Valid values: 0 - 4294967295</p> <p><b>ethtool.coalesce-tx-usecs-irq</b></p>
<p>Format: integer</p><p>Valid values: 0 - 4294967295</p> <p><b>ethtool.coalesce-tx-usecs-low</b></p>
<p>Format: integer</p><p>Valid values: 0 - 4294967295</p> <p><b>ethtool.eee-enabled</b></p>
<p>Format: ternary</p><p>Valid values: on, off, ignore</p> <p><b>ethtool.feature-esp-hw-offload</b></p>
<p>Format: ternary</p><p>Valid values: on, off, ignore</p> <p><b>ethtool.feature-esp-tx-csum-hw-offload</b></p>
<p>Format: ternary</p><p>Valid values: on, off, ignore</p> <p><b>ethtool.feature-fcoe-mtu</b></p>
<p>Format: ternary</p><p>Valid values: on, off, ignore</p> <p><b>ethtool.feature-gro</b></p>
<p>Format: ternary</p><p>Valid values: on, off, ignore</p> <p><b>ethtool.feature-gso</b></p>
<p>Format: ternary</p><p>Valid values: on, off, ignore</p> <p><b>ethtool.feature-highdma</b></p>
<p>Format: ternary</p><p>Valid values: on, off, ignore</p> <p><b>ethtool.feature-hw-tc-offload</b></p>
<p>Format: ternary</p><p>Valid values: on, off, ignore</p> <p><b>ethtool.feature-l2-fwd-offload</b></p>
<p>Format: ternary</p><p>Valid values: on, off, ignore</p> <p><b>ethtool.feature-loopback</b></p>
<p>Format: ternary</p><p>Valid values: on, off, ignore</p> <p><b>ethtool.feature-lro</b></p>
<p>Format: ternary</p><p>Valid values: on, off, ignore</p> <p><b>ethtool.feature-macsec-hw-offload</b></p>
<p>Format: ternary</p><p>Valid values: on, off, ignore</p> <p><b>ethtool.feature-ntuple</b></p>
<p>Format: ternary</p><p>Valid values: on, off, ignore</p> <p><b>ethtool.feature-rx</b></p>
<p>Format: ternary</p><p>Valid values: on, off, ignore</p> <p><b>ethtool.feature-rx-all</b></p>
<p>Format: ternary</p><p>Valid values: on, off, ignore</p> <p><b>ethtool.feature-rx-fcs</b></p>
<p>Format: ternary</p><p>Valid values: on, off, ignore</p> <p><b>ethtool.feature-rx-gro-hw</b></p>
<p>Format: ternary</p><p>Valid values: on, off, ignore</p> <p><b>ethtool.feature-rx-gro-list</b></p>
<p>Format: ternary</p><p>Valid values: on, off, ignore</p> <p><b>ethtool.feature-rx-udp-gro-forwarding</b></p>
<p>Format: ternary</p><p>Valid values: on, off, ignore</p> <p><b>ethtool.feature-rx-udp_tunnel-port-offload</b></p>
<p>Format: ternary</p><p>Valid values: on, off, ignore</p> <p><b>ethtool.feature-rx-vlan-filter</b></p>
<p>Format: ternary</p><p>Valid values: on, off, ignore</p> <p><b>ethtool.feature-rx-vlan-stag-filter</b></p>
<p>Format: ternary</p><p>Valid values: on, off, ignore</p> <p><b>ethtool.feature-rx-vlan-stag-hw-parse</b></p>
<p>Format: ternary</p><p>Valid values: on, off, ignore</p> <p><b>ethtool.feature-rxhash</b></p>
<p>Format: ternary</p><p>Valid values: on, off, ignore</p> <p><b>ethtool.feature-rxvlan</b></p>
<p>Format: ternary</p><p>Valid values: on, off, ignore</p> <p><b>ethtool.feature-sg</b></p>
<p>Format: ternary</p><p>Valid values: on, off, ignore</p> <p><b>ethtool.feature-tls-hw-record</b></p>
<p>Format: ternary</p><p>Valid values: on, off, ignore</p> <p><b>ethtool.feature-tls-hw-rx-offload</b></p>
<p>Format: ternary</p><p>Valid values: on, off, ignore</p> <p><b>ethtool.feature-tls-hw-tx-offload</b></p>
<p>Format: ternary</p><p>Valid values: on, off, ignore</p> <p><b>ethtool.feature-tso</b></p>
<p>Format: ternary</p><p>Valid values: on, off, ignore</p> <p><b>ethtool.feature-tx</b></p>
<p>Format: ternary</p><p>Valid values: on, off, ignore</p> <p><b>ethtool.feature-tx-checksum-fcoe-crc</b></p>
<p>Format: ternary</p><p>Valid values: on, off, ignore</p> <p><b>ethtool.feature-tx-checksum-ip-generic</b></p>
<p>Format: ternary</p><p>Valid values: on, off, ignore</p> <p><b>ethtool.feature-tx-checksum-ipv4</b></p>
<p>Format: ternary</p><p>Valid values: on, off, ignore</p> <p><b>ethtool.feature-tx-checksum-ipv6</b></p>
<p>Format: ternary</p><p>Valid values: on, off, ignore</p> <p><b>ethtool.feature-tx-checksum-sctp</b></p>
<p>Format: ternary</p><p>Valid values: on, off, ignore</p> <p><b>ethtool.feature-tx-esp-segmentation</b></p>
<p>Format: ternary</p><p>Valid values: on, off, ignore</p> <p><b>ethtool.feature-tx-fcoe-segmentation</b></p>
<p>Format: ternary</p><p>Valid values: on, off, ignore</p> <p><b>ethtool.feature-tx-gre-csum-segmentation</b></p>
<p>Format: ternary</p><p>Valid values: on, off, ignore</p> <p><b>ethtool.feature-tx-gre-segmentation</b></p>
<p>Format: ternary</p><p>Valid values: on, off, ignore</p> <p><b>ethtool.feature-tx-gso-list</b></p>
<p>Format: ternary</p><p>Valid values: on, off, ignore</p> <p><b>ethtool.feature-tx-gso-partial</b></p>
<p>Format: ternary</p><p>Valid values: on, off, ignore</p> <p><b>ethtool.feature-tx-gso-robust</b></p>
<p>Format: ternary</p><p>Valid values: on, off, ignore</p> <p><b>ethtool.feature-tx-ipxip4-segmentation</b></p>
<p>Format: ternary</p><p>Valid values: on, off, ignore</p> <p><b>ethtool.feature-tx-ipxip6-segmentation</b></p>
<p>Format: ternary</p><p>Valid values: on, off, ignore</p> <p><b>ethtool.feature-tx-nocache-copy</b></p>
<p>Format: ternary</p><p>Valid values: on, off, ignore</p> <p><b>ethtool.feature-tx-scatter-gather</b></p>
<p>Format: ternary</p><p>Valid values: on, off, ignore</p> <p><b>ethtool.feature-tx-scatter-gather-fraglist</b></p>
<p>Format: ternary</p><p>Valid values: on, off, ignore</p> <p><b>ethtool.feature-tx-sctp-segmentation</b></p>
<p>Format: ternary</p><p>Valid values: on, off, ignore</p> <p><b>ethtool.feature-tx-tcp-ecn-segmentation</b></p>
<p>Format: ternary</p><p>Valid values: on, off, ignore</p> <p><b>ethtool.feature-tx-tcp-mangleid-segmentation</b></p>
<p>Format: ternary</p><p>Valid values: on, off, ignore</p> <p><b>ethtool.feature-tx-tcp-segmentation</b></p>
<p>Format: ternary</p><p>Valid values: on, off, ignore</p> <p><b>ethtool.feature-tx-tcp6-segmentation</b></p>
<p>Format: ternary</p><p>Valid values: on, off, ignore</p> <p><b>ethtool.feature-tx-tunnel-remcsum-segmentation</b></p>
<p>Format: ternary</p><p>Valid values: on, off, ignore</p> <p><b>ethtool.feature-tx-udp-segmentation</b></p>
<p>Format: ternary</p><p>Valid values: on, off, ignore</p> <p><b>ethtool.feature-tx-udp_tnl-csum-segmentation</b></p>
<p>Format: ternary</p><p>Valid values: on, off, ignore</p> <p><b>ethtool.feature-tx-udp_tnl-segmentation</b></p>
<p>Format: ternary</p><p>Valid values: on, off, ignore</p> <p><b>ethtool.feature-tx-vlan-stag-hw-insert</b></p>
<p>Format: ternary</p><p>Valid values: on, off, ignore</p> <p><b>ethtool.feature-txvlan</b></p>
<p>Format: ternary</p><p>Valid values: on, off, ignore</p> <p><b>ethtool.fec-mode</b></p>
<p>Format: flags (NMSettingEthtoolFecMode)</p><p>Valid values: auto (0x2), off (0x4), rs (0x8), baser (0x10), llrs (0x20)</p> <p><b>ethtool.pause-autoneg</b></p>
<p>Format: ternary</p><p>Valid values: on, off, ignore</p> <p><b>ethtool.pause-rx</b></p>
<p>Format: ternary</p><p>Valid values: on, off, ignore</p> <p><b>ethtool.pause-tx</b></p>
<p>Format: ternary</p><p>Valid values: on, off, ignore</p> <p><b>ethtool.ring-rx</b></p>
<p>Format: integer</p><p>Valid values: 0 - 4294967295</p> <p><b>ethtool.ring-rx-jumbo</b></p>
<p>Format: integer</p><p>Valid values: 0 - 4294967295</p> <p><b>ethtool.ring-rx-mini</b></p>
<p>Format: integer</p><p>Valid values: 0 - 4294967295</p> <p><b>ethtool.ring-tx</b></p>
<p>Format: integer</p><p>Valid values: 0 - 4294967295</p> <h3>generic setting</h3>
<p>Generic Link Settings.</p>
<p>Properties:</p>
<p><b>generic.device-handler</b></p>
<p>Name of the device handler that will be invoked to add and delete the device for this connection. The name can only contain ASCII alphanumeric characters and '-', '_', '.'. It cannot start with '.'.</p><p>See the <a href="/docs/linux/man/8-networkmanager-dispatcher/">NetworkManager-dispatcher</a>(8) man page for more details about how to write the device handler.</p>
<p>By setting this property the generic connection becomes &quot;virtual&quot;, meaning that it can be activated without an existing device; the device will be created at the time the connection is started by invoking the device-handler.</p>
<p>Format: string</p> <h3>gsm setting</h3>
<p>GSM-based Mobile Broadband Settings.</p>
<p>Properties:</p>
<p><b>gsm.apn</b></p>
<p>Alias: apn</p><p>The GPRS Access Point Name specifying the APN used when establishing a data session with the GSM-based network. The APN often determines how the user will be billed for their network usage and whether the user has access to the Internet or just a provider-specific walled-garden, so it is important to use the correct APN for the user's mobile broadband plan. The APN may only be composed of the characters a-z, 0-9, ., and - per GSM 03.60 Section 14.9.</p>
<p>If the APN is unset (the default) then it may be detected based on &quot;auto-config&quot; setting. The property can be explicitly set to the empty string to prevent that and use no APN.</p>
<p>Format: string</p> <p><b>gsm.auto-config</b></p>
<p>When TRUE, the settings such as APN, username, or password will default to values that match the network the modem will register to in the Mobile Broadband Provider database.</p><p>Format: boolean</p>
<p>Valid values: true/yes/on, false/no/off</p> <p><b>gsm.device-id</b></p>
<p>The device unique identifier (as given by the WWAN management service) which this connection applies to. If given, the connection will only apply to the specified device.</p><p>Format: string</p> <p><b>gsm.device-uid</b></p>
<p>The device UID (as given by the WWAN management service) which this connection applies to. In contrast to &quot;device-id&quot;, which is an inherent property of the connected device, this setting refers to a property set by a UDEV-rule. Refer to the &quot;Common udev tags&quot; -&gt; &quot;ID_MM_PHYSDEV_UID&quot; documentation of ModemManager. If given, the connection will only apply to the specified device.</p><p>Format: string</p> <p><b>gsm.home-only</b></p>
<p>When TRUE, only connections to the home network will be allowed. Connections to roaming networks will not be made.</p><p>Format: boolean</p>
<p>Valid values: true/yes/on, false/no/off</p> <p><b>gsm.initial-eps-bearer-apn</b></p>
<p>For LTE modems, this sets the APN for the initial EPS bearer that is set up when attaching to the network. Setting this parameter implies initial-eps-bearer-configure to be TRUE.</p><p>Format: string</p> <p><b>gsm.initial-eps-bearer-configure</b></p>
<p>For LTE modems, this setting determines whether the initial EPS bearer shall be configured when bringing up the connection. It is inferred TRUE if initial-eps-bearer-apn is set.</p><p>Format: boolean</p>
<p>Valid values: true/yes/on, false/no/off</p> <p><b>gsm.initial-eps-bearer-noauth</b></p>
<p>For LTE modems, this sets NOAUTH authentication method for the initial EPS bearer that is set up when attaching to the network. If TRUE, do not require the other side to authenticate itself to the client. If FALSE, require authentication from the remote side. In almost all cases, this should be TRUE.</p><p>Format: boolean</p>
<p>Valid values: true/yes/on, false/no/off</p> <p><b>gsm.initial-eps-bearer-password</b></p>
<p>For LTE modems, this sets the password for the initial EPS bearer that is set up when attaching to the network. Setting this parameter implies initial-eps-bearer-configure to be TRUE.</p><p>Format: string</p> <p><b>gsm.initial-eps-bearer-password-flags</b></p>
<p>Flags indicating how to handle the &quot;initial-eps-bearer-password&quot; property.</p><p>Format: flags (NMSettingSecretFlags)</p>
<p>Valid values: none (0x0), agent-owned (0x1), not-saved (0x2), not-required (0x4)</p> <p><b>gsm.initial-eps-bearer-refuse-chap</b></p>
<p>For LTE modems, this disables CHAP authentication method for the initial EPS bearer that is set up when attaching to the network.</p><p>Format: boolean</p>
<p>Valid values: true/yes/on, false/no/off</p> <p><b>gsm.initial-eps-bearer-refuse-eap</b></p>
<p>For LTE modems, this disables EAP authentication method for the initial EPS bearer that is set up when attaching to the network.</p><p>Format: boolean</p>
<p>Valid values: true/yes/on, false/no/off</p> <p><b>gsm.initial-eps-bearer-refuse-mschap</b></p>
<p>For LTE modems, this disables MSCHAP authentication method for the initial EPS bearer that is set up when attaching to the network.</p><p>Format: boolean</p>
<p>Valid values: true/yes/on, false/no/off</p> <p><b>gsm.initial-eps-bearer-refuse-mschapv2</b></p>
<p>For LTE modems, this disables MSCHAPV2 authentication method for the initial EPS bearer that is set up when attaching to the network.</p><p>Format: boolean</p>
<p>Valid values: true/yes/on, false/no/off</p> <p><b>gsm.initial-eps-bearer-refuse-pap</b></p>
<p>For LTE modems, this disables PAP authentication method for the initial EPS bearer that is set up when attaching to the network.</p><p>Format: boolean</p>
<p>Valid values: true/yes/on, false/no/off</p> <p><b>gsm.initial-eps-bearer-username</b></p>
<p>For LTE modems, this sets the username for the initial EPS bearer that is set up when attaching to the network. Setting this parameter implies initial-eps-bearer-configure to be TRUE.</p><p>Format: string</p> <p><b>gsm.mtu</b></p>
<p>If non-zero, only transmit packets of the specified size or smaller, breaking larger packets up into multiple frames.</p><p>Format: integer</p>
<p>Special values: auto</p> <p><b>gsm.network-id</b></p>
<p>The Network ID (GSM LAI format, ie MCC-MNC) to force specific network registration. If the Network ID is specified, NetworkManager will attempt to force the device to register only on the specified network. This can be used to ensure that the device does not roam when direct roaming control of the device is not otherwise possible.</p><p>Format: string</p> <p><b>gsm.number</b></p>
<p>Legacy setting that used to help establishing PPP data sessions for GSM-based modems.</p><p>This property is deprecated since version 1.16. User-provided values for this setting are no longer used.</p>
<p>Format: string</p> <p><b>gsm.password</b></p>
<p>Alias: password</p><p>The password used to authenticate with the network, if required. Many providers do not require a password, or accept any password. But if a password is required, it is specified here.</p>
<p>Format: string</p> <p><b>gsm.password-flags</b></p>
<p>Flags indicating how to handle the &quot;password&quot; property.</p><p>Format: flags (NMSettingSecretFlags)</p>
<p>Valid values: none (0x0), agent-owned (0x1), not-saved (0x2), not-required (0x4)</p> <p><b>gsm.pin</b></p>
<p>If the SIM is locked with a PIN it must be unlocked before any other operations are requested. Specify the PIN here to allow operation of the device.</p><p>Format: string</p> <p><b>gsm.pin-flags</b></p>
<p>Flags indicating how to handle the &quot;pin&quot; property.</p><p>Format: flags (NMSettingSecretFlags)</p>
<p>Valid values: none (0x0), agent-owned (0x1), not-saved (0x2), not-required (0x4)</p> <p><b>gsm.sim-id</b></p>
<p>The SIM card unique identifier (as given by the WWAN management service) which this connection applies to. If given, the connection will apply to any device also allowed by &quot;device-id&quot; which contains a SIM card matching the given identifier.</p><p>Format: string</p> <p><b>gsm.sim-operator-id</b></p>
<p>A MCC/MNC string like &quot;310260&quot; or &quot;21601&quot; identifying the specific mobile network operator which this connection applies to. If given, the connection will apply to any device also allowed by &quot;device-id&quot; and &quot;sim-id&quot; which contains a SIM card provisioned by the given operator.</p><p>Format: string</p> <p><b>gsm.username</b></p>
<p>Alias: user</p><p>The username used to authenticate with the network, if required. Many providers do not require a username, or accept any username. But if a username is required, it is specified here.</p>
<p>Format: string</p> <h3>hsr setting</h3>
<p>HSR/PRP Settings.</p>
<p>Properties:</p>
<p><b>hsr.interlink</b></p>
<p>The optional interlink port name of the HSR interface.</p><p>Format: string</p> <p><b>hsr.multicast-spec</b></p>
<p>Alias: multicast-spec</p><p>The last byte of supervision address.</p>
<p>Format: integer</p>
<p>Valid values: 0 - 255</p> <p><b>hsr.port1</b></p>
<p>Alias: port1</p><p>The port1 interface name of the HSR. This property is mandatory.</p>
<p>Format: string</p> <p><b>hsr.port2</b></p>
<p>Alias: port2</p><p>The port2 interface name of the HSR. This property is mandatory.</p>
<p>Format: string</p> <p><b>hsr.protocol-version</b></p>
<p>Configures the protocol version to be used for the HSR/PRP interface. &quot;default&quot; (-1) sets the protocol version to the default version for the protocol. &quot;hsr-2010&quot; (0) sets the protocol version to HSRv0 (IEC 62439-3:2010). &quot;hsr-2012&quot; (1) sets the protocol version to HSRv1 (IEC 62439-3:2012).</p><p>Format: choice (NMSettingHsrProtocolVersion)</p>
<p>Valid values: default (-1), hsr-2010 (0), hsr-2012 (1)</p> <p><b>hsr.prp</b></p>
<p>The protocol used by the interface, whether it is PRP or HSR.</p><p>Format: boolean</p>
<p>Valid values: true/yes/on, false/no/off</p> <h3>infiniband setting</h3>
<p>Infiniband Settings.</p>
<p>Properties:</p>
<p><b>infiniband.mac-address</b></p>
<p>Alias: mac</p><p>If specified, this connection will only apply to the IPoIB device whose permanent MAC address matches. This property does not change the MAC address of the device (i.e. MAC spoofing).</p>
<p>Format: Infiniband MAC address</p> <p><b>infiniband.mtu</b></p>
<p>Alias: mtu</p><p>If non-zero, only transmit packets of the specified size or smaller, breaking larger packets up into multiple frames.</p>
<p>Format: integer</p>
<p>Special values: auto</p> <p><b>infiniband.p-key</b></p>
<p>Alias: p-key</p><p>The InfiniBand p-key to use for this device. A value of -1 means to use the default p-key (aka &quot;the p-key at index 0&quot;). Otherwise, it is a 16-bit unsigned integer, whose high bit 0x8000 is set if it is a &quot;full membership&quot; p-key. The values 0 and 0x8000 are not allowed.</p>
<p>With the p-key set, the interface name is always &quot;$parent.$p_key&quot;. Setting &quot;connection.interface-name&quot; to another name is not supported.</p>
<p>Note that kernel will internally always set the full membership bit, although the interface name does not reflect that. Usually the user would want to configure a full membership p-key with 0x8000 flag set.</p>
<p>Format: integer</p>
<p>Valid values: -1 - 65535</p>
<p>Special values: default (-1)</p> <p><b>infiniband.parent</b></p>
<p>Alias: parent</p><p>The interface name of the parent device of this device. Normally NULL, but if the &quot;p_key&quot; property is set, then you must specify the base device by setting either this property or &quot;mac-address&quot;.</p>
<p>Format: string</p> <p><b>infiniband.transport-mode</b></p>
<p>Alias: transport-mode</p><p>The IP-over-InfiniBand transport mode. Either &quot;datagram&quot; or &quot;connected&quot;.</p>
<p>Format: string</p>
<p>Valid values: datagram, connected</p> <h3>ipv4 setting</h3>
<p>IPv4 Settings.</p>
<p>Properties:</p>
<p><b>ipv4.addresses</b></p>
<p>Alias: ip4</p><p>A list of IPv4 addresses and their prefix length. Multiple addresses can be separated by comma. For example &quot;192.168.1.5/24, 10.1.0.5/24&quot;. The addresses are listed in decreasing priority, meaning the first address will be the primary address.</p>
<p>Format: a comma separated list of addresses</p> <p><b>ipv4.auto-route-ext-gw</b></p>
<p>VPN connections will default to add the route automatically unless this setting is set to FALSE.</p><p>For other connection types, adding such an automatic route is currently not supported and setting this to TRUE has no effect.</p>
<p>Format: ternary</p>
<p>Valid values: true/yes/on, false/no/off, default/unknown</p> <p><b>ipv4.clat</b></p>
<p>Controls the CLAT (Customer-side translator) functionality. CLAT is used to implement the client part of 464XLAT (RFC 6877), an architecture that provides IPv4 connectivity to hosts on IPv6-only networks.</p><p>When CLAT is enabled, NetworkManager discovers the NAT64 prefix from IPv6 Router Advertisements; if a NAT64 prefix is announced, NetworkManager installs a BPF program to perform the stateless translation of packets between IPv4 and IPv6.</p>
<p>Setting &quot;no&quot; (0) completely disables CLAT. &quot;auto&quot; (1) enables CLAT only when the IPv4 method is 'auto' and the device doesn't have a native IPv4 gateway. &quot;force&quot; (2) enables CLAT even if the IPv4 method is not 'auto' and even if the device has a native IPv4 gateway.</p>
<p>When set to &quot;default&quot; (-1), the actual value is looked up in the global configuration; if not specified it defaults to &quot;no&quot; (0). In the future the default fall back value will change to &quot;auto&quot; (1).</p>
<p>Format: choice (NMSettingIp4ConfigClat)</p>
<p>Valid values: default (-1), no (0), auto (1), force (2)</p> <p><b>ipv4.dad-timeout</b></p>
<p>Maximum timeout in milliseconds used to check for the presence of duplicate IP addresses on the network. If an address conflict is detected, the activation will fail. The property is currently implemented only for IPv4.</p><p>A zero value means that no duplicate address detection is performed, -1 means the default value (either the value configured globally in NetworkManager.conf or 200ms). A value greater than zero is a timeout in milliseconds. Note that the time intervals are subject to randomization as per RFC 5227 and so the actual duration can be between half and the full time specified in this property.</p>
<p>Format: integer</p>
<p>Valid values: -1 - 30000</p>
<p>Special values: default (-1), off (0)</p> <p><b>ipv4.dhcp-client-id</b></p>
<p>A string sent to the DHCP server to identify the local machine which the DHCP server may use to customize the DHCP lease and options. When the property is a hex string ('aa:bb:cc') it is interpreted as a binary client ID, in which case the first byte is assumed to be the 'type' field as per RFC 2132 section 9.14 and the remaining bytes may be an hardware address (e.g. '01:xx:xx:xx:xx:xx:xx' where 1 is the Ethernet ARP type and the rest is a MAC address). If the property is not a hex string it is considered as a non-hardware-address client ID and the 'type' field is set to 0.</p><p>The special values &quot;mac&quot; and &quot;perm-mac&quot; are supported, which use the current or permanent MAC address of the device to generate a client identifier with type ethernet (01). Currently, these options only work for ethernet type of links.</p>
<p>The special value &quot;ipv6-duid&quot; uses the DUID from &quot;ipv6.dhcp-duid&quot; property as an RFC4361-compliant client identifier. As IAID it uses &quot;ipv4.dhcp-iaid&quot; and falls back to &quot;ipv6.dhcp-iaid&quot; if unset.</p>
<p>The special value &quot;duid&quot; generates a RFC4361-compliant client identifier based on &quot;ipv4.dhcp-iaid&quot; and uses a DUID generated by hashing /etc/machine-id.</p>
<p>The special value &quot;stable&quot; is supported to generate a type 0 client identifier based on the stable-id (see connection.stable-id) and a per-host key. If you set the stable-id, you may want to include the &quot;${DEVICE}&quot; or &quot;${MAC}&quot; specifier to get a per-device key.</p>
<p>The special value &quot;none&quot; prevents any client identifier from being sent. Note that this is normally not recommended.</p>
<p>If unset, a globally configured default from NetworkManager.conf is used. If still unset, internal dhcp client will default to &quot;mac&quot;.</p>
<p>Format: string</p>
<p>Special values: mac, perm-mac, duid, ipv6-duid, stable, none</p> <p><b>ipv4.dhcp-dscp</b></p>
<p>Specifies the value for the DSCP field (traffic class) of the IP header. When empty, the global default value is used; if no global default is specified, it is assumed to be &quot;CS0&quot;. Allowed values are: &quot;CS0&quot;, &quot;CS4&quot; and &quot;CS6&quot;.</p><p>The property is currently valid only for IPv4, and it is supported only by the &quot;internal&quot; DHCP plugin.</p>
<p>Format: string</p>
<p>Valid values: CS0, CS4, CS6</p> <p><b>ipv4.dhcp-fqdn</b></p>
<p>If the &quot;dhcp-send-hostname&quot; property is TRUE, then the specified FQDN will be sent to the DHCP server when acquiring a lease. This property and &quot;dhcp-hostname&quot; are mutually exclusive and cannot be set at the same time.</p><p>Format: string</p> <p><b>ipv4.dhcp-hostname</b></p>
<p>If the &quot;dhcp-send-hostname&quot; property is TRUE, then the specified name will be sent to the DHCP server when acquiring a lease. This property and &quot;dhcp-fqdn&quot; are mutually exclusive and cannot be set at the same time.</p><p>Format: string</p> <p><b>ipv4.dhcp-hostname-flags</b></p>
<p>Flags for the DHCP hostname and FQDN.</p><p>Currently, this property only includes flags to control the FQDN flags set in the DHCP FQDN option. Supported FQDN flags are &quot;fqdn-serv-update&quot; (0x1), &quot;fqdn-encoded&quot; (0x2) and &quot;fqdn-no-update&quot; (0x4). When no FQDN flag is set and &quot;fqdn-clear-flags&quot; (0x8) is set, the DHCP FQDN option will contain no flag. Otherwise, if no FQDN flag is set and &quot;fqdn-clear-flags&quot; (0x8) is not set, the standard FQDN flags are set in the request: &quot;fqdn-serv-update&quot; (0x1), &quot;fqdn-encoded&quot; (0x2) for IPv4 and &quot;fqdn-serv-update&quot; (0x1) for IPv6.</p>
<p>When this property is set to the default value &quot;none&quot; (0x0), a global default is looked up in NetworkManager configuration. If that value is unset or also &quot;none&quot; (0x0), then the standard FQDN flags described above are sent in the DHCP requests.</p>
<p>Format: flags (NMDhcpHostnameFlags)</p>
<p>Valid values: none (0x0), fqdn-serv-update (0x1), fqdn-encoded (0x2), fqdn-no-update (0x4), fqdn-clear-flags (0x8)</p> <p><b>ipv4.dhcp-iaid</b></p>
<p>A string containing the &quot;Identity Association Identifier&quot; (IAID) used by the DHCP client. The string can be a 32-bit number (either decimal, hexadecimal or as colon separated hexadecimal numbers). Alternatively it can be set to the special values &quot;mac&quot;, &quot;perm-mac&quot;, &quot;ifname&quot; or &quot;stable&quot;. When set to &quot;mac&quot; (or &quot;perm-mac&quot;), the last 4 bytes of the current (or permanent) MAC address are used as IAID. When set to &quot;ifname&quot;, the IAID is computed by hashing the interface name. The special value &quot;stable&quot; can be used to generate an IAID based on the stable-id (see connection.stable-id), a per-host key and the interface name. When the property is unset, the value from global configuration is used; if no global default is set then the IAID is assumed to be &quot;ifname&quot;.</p><p>For DHCPv4, the IAID is only used with &quot;ipv4.dhcp-client-id&quot; values &quot;duid&quot; and &quot;ipv6-duid&quot; to generate the client-id.</p>
<p>For DHCPv6, note that at the moment this property is only supported by the &quot;internal&quot; DHCPv6 plugin.</p>
<p>The actually used DHCPv6 IAID for a currently activated interface is exposed in the lease information of the device.</p>
<p>Format: string</p> <p><b>ipv4.dhcp-ipv6-only-preferred</b></p>
<p>Controls the &quot;IPv6-Only Preferred&quot; DHCPv4 option (option 108 - RFC 8925).</p><p>When set to &quot;yes&quot; (1), the host adds the option to the parameter request list; if the DHCP server sends the option back, the host stops the DHCP client for the time interval specified in the option.</p>
<p>Enable this feature if the host supports an IPv6-only mode, i.e. either all applications are IPv6-only capable or there is a form of CLAT (464XLAT) deployed.</p>
<p>If set to &quot;auto&quot; (2), the option is automatically turned on when the IPv6 method is &quot;auto&quot; and the connection profile has ipv4.clat set to &quot;yes&quot; or &quot;auto&quot;. If these two conditions are met, the host can operate in IPv6-only mode and therefore it is safe to disable DHCPv4 when the network also supports it.</p>
<p>When set to &quot;default&quot; (-1), the actual value is looked up in the global configuration; if not specified, it defaults to &quot;auto&quot; (2).</p>
<p>If the connection has IPv6 method set to &quot;disabled&quot;, this property does not have effect and the &quot;IPv6-Only Preferred&quot; option is always disabled.</p>
<p>Format: choice (NMSettingIP4DhcpIpv6OnlyPreferred)</p>
<p>Valid values: default (-1), no (0), yes (1), auto (2)</p> <p><b>ipv4.dhcp-reject-servers</b></p>
<p>Array of servers from which DHCP offers must be rejected. This property is useful to avoid getting a lease from misconfigured or rogue servers.</p><p>For DHCPv4, each element must be an IPv4 address, optionally followed by a slash and a prefix length (e.g. &quot;192.168.122.0/24&quot;).</p>
<p>This property is currently not implemented for DHCPv6.</p>
<p>Format: list of IPv4 addresses</p> <p><b>ipv4.dhcp-send-hostname-deprecated</b></p>
<p>Since 1.52 this property is deprecated and is only used as fallback value for dhcp-send-hostname if it's set to 'default'. This is only done to avoid breaking existing configurations, the new property should be used from now on.</p><p>This property is deprecated since version 1.52. use the new version of dhcp-send-hostname instead.</p>
<p>Format: boolean</p>
<p>Valid values: true/yes/on, false/no/off</p> <p><b>ipv4.dhcp-send-hostname</b></p>
<p>If TRUE, a hostname is sent to the DHCP server when acquiring a lease. Some DHCP servers use this hostname to update DNS databases, essentially providing a static hostname for the computer. If the dhcp-hostname property is NULL and this property is TRUE, the current persistent hostname of the computer is sent.</p><p>The default value is default (-1). In this case the global value from NetworkManager configuration is looked up. If it's not set, the value from dhcp-send-hostname-deprecated, which defaults to TRUE, is used for backwards compatibility. In the future this will change and, in absence of a global default, it will always fallback to TRUE.</p>
<p>Format: choice (NMTernary)</p>
<p>Valid values: default (-1), false/no (0), true/yes (1)</p> <p><b>ipv4.dhcp-send-release</b></p>
<p>Whether the DHCP client will send RELEASE message when bringing the connection down. The default value is &quot;default&quot; (-1). When the default value is specified, then the global value from NetworkManager configuration is looked up, if not set, it is considered as FALSE.</p><p>Format: ternary</p>
<p>Valid values: true/yes/on, false/no/off, default/unknown</p> <p><b>ipv4.dhcp-timeout</b></p>
<p>A timeout for a DHCP transaction in seconds. If zero (the default), a globally configured default is used. If still unspecified, a device specific timeout is used (usually 45 seconds).</p><p>Set to 2147483647 (MAXINT32) for infinity.</p>
<p>Format: integer</p>
<p>Valid values: 0 - 2147483647</p>
<p>Special values: default (0), infinity (2147483647)</p> <p><b>ipv4.dhcp-vendor-class-identifier</b></p>
<p>The Vendor Class Identifier DHCP option (60). Special characters in the data string may be escaped using C-style escapes, nevertheless this property cannot contain nul bytes. If the per-profile value is unspecified (the default), a global connection default gets consulted. If still unspecified, the DHCP option is not sent to the server.</p><p>Format: string</p> <p><b>ipv4.dns</b></p>
<p>Array of DNS servers.</p><p>Each server can be specified either as a plain IP address (optionally followed by a &quot;#&quot; and the SNI server name for DNS over TLS) or with a URI syntax.</p>
<p>When it is specified as an URI, the following forms are supported: dns+udp://ADDRESS[:PORT], dns+tls://ADDRESS[:PORT][SERVERNAME] .</p>
<p>When using the URI syntax, IPv6 addresses must be enclosed in square brackets ('[', ']').</p>
<p>Format: list of IPv4 addresses</p> <p><b>ipv4.dns-options</b></p>
<p>DNS options for /etc/resolv.conf as described in <a href="/docs/linux/man/5-resolv-conf/">resolv.conf</a>(5) manual.</p><p>The currently supported options are &quot;attempts&quot;, &quot;debug&quot;, &quot;edns0&quot;, &quot;ndots&quot;, &quot;no-aaaa&quot;, &quot;no-check-names&quot;, &quot;no-reload&quot;, &quot;no-tld-query&quot;, &quot;rotate&quot;, &quot;single-request&quot;, &quot;single-request-reopen&quot;, &quot;timeout&quot;, &quot;trust-ad&quot;, &quot;use-vc&quot;. See the <a href="/docs/linux/man/5-resolv-conf/">resolv.conf</a>(5) manual.</p>
<p>Note that there is a distinction between an unset (default) list and an empty list. In nmcli, to unset the list set the value to &quot;&quot;. To set an empty list, set it to &quot; &quot;. Currently, an unset list has the same meaning as an empty list. That might change in the future.</p>
<p>The &quot;trust-ad&quot; setting is only honored if the profile contributes name servers to resolv.conf, and if all contributing profiles have &quot;trust-ad&quot; enabled.</p>
<p>When using a caching DNS plugin (dnsmasq or systemd-resolved in NetworkManager.conf) then &quot;edns0&quot; and &quot;trust-ad&quot; are automatically added.</p>
<p>The valid &quot;ipv4.dns-options&quot; and &quot;ipv6.dns-options&quot; get merged together.</p>
<p>Format: a comma separated list of DNS options</p> <p><b>ipv4.dns-priority</b></p>
<p>DNS servers priority.</p><p>The relative priority for DNS servers specified by this setting. A lower numerical value is better (higher priority).</p>
<p>Negative values have the special effect of excluding other configurations with a greater numerical priority value; so in presence of at least one negative priority, only DNS servers from connections with the lowest priority value will be used. To avoid all DNS leaks, set the priority of the profile that should be used to the most negative value of all active connections profiles.</p>
<p>Zero selects a globally configured default value. If the latter is missing or zero too, it defaults to 50 for VPNs (including WireGuard) and 100 for other connections.</p>
<p>Note that the priority is to order DNS settings for multiple active connections. It does not disambiguate multiple DNS servers within the same connection profile.</p>
<p>When multiple devices have configurations with the same priority, VPNs will be considered first, then devices with the best (lowest metric) default route and then all other devices.</p>
<p>When using dns=default, servers with higher priority will be on top of resolv.conf. To prioritize a given server over another one within the same connection, just specify them in the desired order. Note that commonly the resolver tries name servers in /etc/resolv.conf in the order listed, proceeding with the next server in the list on failure. See for example the &quot;rotate&quot; option of the dns-options setting. If there are any negative DNS priorities, then only name servers from the devices with that lowest priority will be considered.</p>
<p>When using a DNS resolver that supports Conditional Forwarding or Split DNS (with dns=dnsmasq or dns=systemd-resolved settings), each connection is used to query domains in its search list. The search domains determine which name servers to ask, and the DNS priority is used to prioritize name servers based on the domain. Queries for domains not present in any search list are routed through connections having the '~.' special wildcard domain, which is added automatically to connections with the default route (or can be added manually). When multiple connections specify the same domain, the one with the best priority (lowest numerical value) wins. If a sub domain is configured on another interface it will be accepted regardless the priority, unless parent domain on the other interface has a negative priority, which causes the sub domain to be shadowed. With Split DNS one can avoid undesired DNS leaks by properly configuring DNS priorities and the search domains, so that only name servers of the desired interface are configured.</p>
<p>Format: integer</p>
<p>Valid values: -2147483648 - 2147483647</p> <p><b>ipv4.dns-search</b></p>
<p>List of DNS search domains. Domains starting with a tilde ('~') are considered 'routing' domains and are used only to decide the interface over which a query must be forwarded; they are not used to complete unqualified host names.</p><p>When using a DNS plugin that supports Conditional Forwarding or Split DNS, then the search domains specify which name servers to query. This makes the behavior different from running with plain /etc/resolv.conf. For more information see also the dns-priority setting.</p>
<p>When set on a profile that also enabled DHCP, the DNS search list received automatically (option 119 for DHCPv4 and option 24 for DHCPv6) gets merged with the manual list. This can be prevented by setting &quot;ignore-auto-dns&quot;. Note that if no DNS searches are configured, the fallback will be derived from the domain from DHCP (option 15).</p>
<p>Format: list of strings</p> <p><b>ipv4.forwarding</b></p>
<p>Whether to configure sysctl interface-specific forwarding. When enabled, the interface will act as a router to forward the packet from one interface to another. When set to &quot;default&quot; (-1), the value from global configuration is used; if no global default is defined, &quot;auto&quot; (2) will be used. The &quot;forwarding&quot; property is ignored when &quot;method&quot; is set to &quot;shared&quot;, because forwarding is always enabled in this case. The accepted values are: &quot;default&quot; (-1): use global default. &quot;no&quot; (0): disabled. &quot;yes&quot; (1): enabled. &quot;auto&quot; (2): enable if any shared connection is active, use kernel default otherwise.</p><p>Format: choice (NMSettingIPConfigForwarding)</p>
<p>Valid values: default (-1), no (0), yes (1), auto (2)</p> <p><b>ipv4.gateway</b></p>
<p>Alias: gw4</p><p>The gateway associated with this configuration. This is only meaningful if addresses are also set on the device.</p>
<p>Setting the gateway causes NetworkManager to configure a standard default route with the gateway as next hop. This is ignored if &quot;never-default&quot; is set. An alternative is to configure the default route explicitly with a manual route and /0 as prefix length.</p>
<p>Note that the gateway usually conflicts with routing that NetworkManager configures for WireGuard interfaces, so usually it should not be set in that case. See &quot;ip4-auto-default-route&quot;.</p>
<p>Format: IPv4 address</p> <p><b>ipv4.ignore-auto-dns</b></p>
<p>When &quot;method&quot; is set to &quot;auto&quot; and this property to TRUE, automatically configured name servers and search domains are ignored and only name servers and search domains specified in the &quot;dns&quot; and &quot;dns-search&quot; properties, if any, are used.</p><p>Format: boolean</p>
<p>Valid values: true/yes/on, false/no/off</p> <p><b>ipv4.ignore-auto-routes</b></p>
<p>When &quot;method&quot; is set to &quot;auto&quot; and this property to TRUE, automatically configured routes are ignored and only routes specified in the &quot;routes&quot; property, if any, are used.</p><p>Format: boolean</p>
<p>Valid values: true/yes/on, false/no/off</p> <p><b>ipv4.link-local</b></p>
<p>Enable and disable the IPv4 link-local configuration independently of the ipv4.method configuration. This allows a link-local address (169.254.x.y/16) to be obtained in addition to other addresses, such as those manually configured or obtained from a DHCP server.</p><p>When set to &quot;auto&quot;, the value is dependent on &quot;ipv4.method&quot;. When set to &quot;default&quot;, it honors the global connection default, before falling back to &quot;auto&quot;. Note that if &quot;ipv4.method&quot; is &quot;disabled&quot;, then link local addressing is always disabled too. The default is &quot;default&quot;. Since 1.52, when set to &quot;fallback&quot;, a link-local address is obtained if no other IPv4 address is set.</p>
<p>Format: choice (NMSettingIP4LinkLocal)</p>
<p>Valid values: default (0), auto (1), disabled (2), enabled (3), fallback (4)</p> <p><b>ipv4.may-fail</b></p>
<p>If TRUE, allow overall network configuration to proceed even if the configuration specified by this property times out. Note that at least one IP configuration must succeed or overall network configuration will still fail. For example, in IPv6-only networks, setting this property to TRUE on the NMSettingIP4Config allows the overall network configuration to succeed if IPv4 configuration fails but IPv6 configuration completes successfully.</p><p>Format: boolean</p>
<p>Valid values: true/yes/on, false/no/off</p> <p><b>ipv4.method</b></p>
<p>Sets the IPv4 connection method. You can set one of the following values:</p>
<p>•&quot;auto&quot; - Enables automatic IPv4 address assignment from DHCP, PPP, or similar services.</p>

<p>•&quot;manual&quot; - Enables the configuration of static IPv4 addresses on the interface. Note that you must set at least one IP address and subnet mask in the &quot;ipv4.addresses&quot; property.</p>

<p>•&quot;disabled&quot; - Disables the IPv4 protocol in this connection profile.</p>

<p>•&quot;shared&quot; - Provides network access to other computers. If you do not specify an IP address and subnet mask in &quot;ipv4.addresses&quot;, NetworkManager assigns 10.42.x.1/24 to the interface. Additionally, NetworkManager starts a DHCP server and DNS forwarder. Hosts that connect to this interface will then receive an IP address from the configured range, and NetworkManager configures NAT to map client addresses to the one of the current default network connection.</p><p>Currently, NetworkManager uses dnsmasq as the DHCP/DNS server for connection sharing. You can provide additional dnsmasq configuration by adding files to /etc/NetworkManager/dnsmasq-shared.d/. Note however that this is not recommended because NetworkManager may switch to a different implementation in the future.</p> 
<p>•&quot;link-local&quot; - Enables link-local addresses according to RFC 3927. NetworkManager assigns a random link-local address from the 169.254.0.0/16 subnet to the interface.</p>
<p>Format: string</p>
<p>Valid values: auto, link-local, manual, shared, disabled</p> <p><b>ipv4.never-default</b></p>
<p>If TRUE, this connection will never be the default connection for this IP type, meaning it will never be assigned the default route by NetworkManager.</p><p>Format: boolean</p>
<p>Valid values: true/yes/on, false/no/off</p> <p><b>ipv4.replace-local-rule</b></p>
<p>Connections will default to keep the autogenerated priority 0 local rule unless this setting is set to TRUE.</p><p>Format: ternary</p>
<p>Valid values: true/yes/on, false/no/off, default/unknown</p> <p><b>ipv4.required-timeout</b></p>
<p>The minimum time interval in milliseconds for which dynamic IP configuration should be tried before the connection succeeds.</p><p>This property is useful for example if both IPv4 and IPv6 are enabled and are allowed to fail. Normally the connection succeeds as soon as one of the two address families completes; by setting a required timeout for e.g. IPv4, one can ensure that even if IPv6 succeeds earlier than IPv4, NetworkManager waits some time for IPv4 before the connection becomes active.</p>
<p>Note that if &quot;may-fail&quot; is FALSE for the same address family, this property has no effect as NetworkManager needs to wait for the full DHCP timeout.</p>
<p>A zero value means that no required timeout is present, -1 means the default value (either configuration ipvx.required-timeout override or zero).</p>
<p>Format: integer</p>
<p>Valid values: -1 - 2147483647</p>
<p>Special values: default (-1), infinity (2147483647)</p> <p><b>ipv4.route-metric</b></p>
<p>The default metric for routes that don't explicitly specify a metric. The default value -1 means that the metric is chosen automatically based on the device type. The metric applies to dynamic routes, manual (static) routes that don't have an explicit metric setting, address prefix routes, and the default route. Note that for IPv6, the kernel accepts zero (0) but coerces it to 1024 (user default). Hence, setting this property to zero effectively mean setting it to 1024. For IPv4, zero is a regular value for the metric.</p><p>Format: integer</p>
<p>Valid values: -1 - 4294967295</p> <p><b>ipv4.route-table</b></p>
<p>Enable policy routing (source routing) and set the routing table used when adding routes.</p><p>This affects all routes, including device-routes, IPv4LL, DHCP, SLAAC, default-routes and static routes. But note that static routes can individually overwrite the setting by explicitly specifying a non-zero routing table.</p>
<p>If the table setting is left at zero, it is eligible to be overwritten via global configuration. If the property is zero even after applying the global configuration value, policy routing is disabled for the address family of this connection.</p>
<p>Policy routing disabled means that NetworkManager will add all routes to the main table (except static routes that explicitly configure a different table). Additionally, NetworkManager will not delete any extraneous routes from tables except the main table. This is to preserve backward compatibility for users who manage routing tables outside of NetworkManager.</p>
<p>Format: integer</p>
<p>Valid values: 0 - 4294967295</p>
<p>Special values: unspec (0), main (254)</p> <p><b>ipv4.routed-dns</b></p>
<p>Whether to add routes for DNS servers. When enabled, NetworkManager adds a route for each DNS server that is associated with this connection either statically (defined in the connection profile) or dynamically (for example, retrieved via DHCP). The route guarantees that the DNS server is reached via this interface. When set to &quot;default&quot; (-1), the value from global configuration is used; if no global default is defined, this feature is disabled.</p><p>Format: choice (NMSettingIPConfigRoutedDns)</p>
<p>Valid values: default (-1), no (0), yes (1)</p> <p><b>ipv4.routes</b></p>
<p>A list of IPv4 destination addresses, prefix length, optional IPv4 next hop addresses, optional route metric, optional attribute. The valid syntax is: &quot;ip[/prefix] [next-hop] [metric] [attribute=val]...[,ip[/prefix]...]&quot;. For example &quot;192.0.2.0/24 10.1.1.1 77, 198.51.100.0/24&quot;.</p><p>Various attributes are supported:</p>

<p>•&quot;advmss&quot; - an unsigned 32 bit integer.</p>

<p>•&quot;cwnd&quot; - an unsigned 32 bit integer.</p>

<p>•&quot;initcwnd&quot; - an unsigned 32 bit integer.</p>

<p>•&quot;initrwnd&quot; - an unsigned 32 bit integer.</p>

<p>•&quot;lock-advmss&quot; - a boolean value.</p>

<p>•&quot;lock-cwnd&quot; - a boolean value.</p>

<p>•&quot;lock-initcwnd&quot; - a boolean value.</p>

<p>•&quot;lock-initrwnd&quot; - a boolean value.</p>

<p>•&quot;lock-mtu&quot; - a boolean value.</p>

<p>•&quot;lock-window&quot; - a boolean value.</p>

<p>•&quot;mtu&quot; - an unsigned 32 bit integer.</p>

<p>•&quot;onlink&quot; - a boolean value. The onlink flag is ignored for IPv4 routes without a gateway. That also means, with a positive &quot;weight&quot; the route cannot merge with ECMP routes which are onlink and have a gateway.</p>

<p>•&quot;quickack&quot; - a boolean value.</p>

<p>•&quot;rto_min&quot; - an unsigned 32 bit integer. The value is in milliseconds.</p>

<p>•&quot;scope&quot; - an unsigned 8 bit integer. IPv4 only.</p>

<p>•&quot;src&quot; - an IPv4 address.</p>

<p>•&quot;table&quot; - an unsigned 32 bit integer. The default depends on ipv4.route-table.</p>

<p>•&quot;tos&quot; - an unsigned 8 bit integer. IPv4 only.</p>

<p>•&quot;type&quot; - one of unicast, local, blackhole, unreachable, prohibit, throw. The default is unicast.</p>

<p>•&quot;weight&quot; - an unsigned 32 bit integer ranging from 0 to 256. A non-zero weight indicates that the IPv4 route is an ECMP IPv4 route. NetworkManager will automatically merge compatible ECMP routes into multi-hop routes. Setting to zero or omitting the attribute configures single hop routes that won't get merged. If the route finds no merge partner, it is configured as single hop route.</p><p>Note that in NetworkManager, currently all nexthops of a ECMP route must share the same &quot;onlink&quot; flag in order to be mergeable.</p> 
<p>•&quot;window&quot; - an unsigned 32 bit integer.</p>
<p>For details see also `man ip-route`.</p>
<p>Format: a comma separated list of routes</p> <p><b>ipv4.routing-rules</b></p>
<p>A comma separated list of routing rules for policy routing. The format is based on <b>ip rule add</b> syntax and mostly compatible. One difference is that routing rules in NetworkManager always need a fixed priority. Also, the &quot;lookup&quot; and &quot;table&quot; options don't support a table name, only a number.</p><p>Example: priority 5 from 192.167.4.0/24 table 45</p>
<p>Format: a comma separated list of routing rules</p> <p><b>ipv4.shared-dhcp-lease-time</b></p>
<p>This option allows you to specify a custom DHCP lease time for the shared connection method in seconds. The value should be either a number between 120 and 31536000 (one year) If this option is not specified, 3600 (one hour) is used.</p><p>Special values are 0 for default value of 1 hour and 2147483647 (MAXINT32) for infinite lease time.</p>
<p>Format: integer</p>
<p>Valid values: 0 - 2147483647</p>
<p>Special values: default (0), infinity (2147483647)</p> <p><b>ipv4.shared-dhcp-range</b></p>
<p>This option allows you to specify a custom DHCP range for the shared connection method. The value is expected to be in `&lt;START_ADDRESS&gt;,&lt;END_ADDRESS&gt;` format. The range should be part of network set by ipv4.address option and it should not contain network address or broadcast address. If this option is not specified, the DHCP range will be automatically determined based on the interface address. The range will be selected to be adjacent to the interface address, either before or after it, with the larger possible range being preferred. The range will be adjusted to fill the available address space, except for networks with a prefix length greater than 24, which will be treated as if they have a prefix length of 24.</p><p>Format: string</p> <h3>ipv6 setting</h3>
<p>IPv6 Settings.</p>
<p>Properties:</p>
<p><b>ipv6.addr-gen-mode</b></p>
<p>Configure method for creating the IPv6 interface identifier of addresses with RFC4862 IPv6 Stateless Address Autoconfiguration and Link Local addresses.</p><p>The permitted values are: &quot;eui64&quot; (0), &quot;stable-privacy&quot; (1), &quot;default&quot; (3) or &quot;default-or-eui64&quot; (2).</p>
<p>If the property is set to &quot;eui64&quot;, the addresses will be generated using the interface token derived from hardware address. This makes the host part of the address to stay constant, making it possible to track the host's presence when it changes networks. The address changes when the interface hardware is replaced. If a duplicate address is detected, there is also no fallback to generate another address. When configured, the &quot;ipv6.token&quot; is used instead of the MAC address to generate addresses for stateless autoconfiguration.</p>
<p>If the property is set to &quot;stable-privacy&quot;, the interface identifier is generated as specified by RFC7217. This works by hashing a host specific key (see <a href="/docs/linux/man/8-networkmanager/">NetworkManager</a>(8) manual), the interface name, the connection's &quot;connection.stable-id&quot; property and the address prefix. This improves privacy by making it harder to use the address to track the host's presence and the address is stable when the network interface hardware is replaced.</p>
<p>The special values &quot;default&quot; and &quot;default-or-eui64&quot; will fallback to the global connection default as documented in the <a href="/docs/linux/man/5-networkmanager-conf/">NetworkManager.conf</a>(5) manual. If the global default is not specified, the fallback value is &quot;stable-privacy&quot; or &quot;eui64&quot;, respectively.</p>
<p>If not specified, when creating a new profile the default is &quot;default&quot;.</p>
<p>Note that this setting is distinct from the Privacy Extensions as configured by &quot;ip6-privacy&quot; property and it does not affect the temporary addresses configured with this option.</p>
<p>Format: one of &quot;eui64&quot; (0), &quot;stable-privacy&quot; (1), &quot;default&quot; (3) or &quot;default-or-eui64&quot; (2)</p>
<p>Valid values: eui64 (0), stable-privacy (1), default-or-eui64 (2), default (3)</p> <p><b>ipv6.addresses</b></p>
<p>Alias: ip6</p><p>A list of IPv6 addresses and their prefix length. Multiple addresses can be separated by comma. For example &quot;2001:db8:85a3::8a2e:370:7334/64, 2001:db8:85a3::5/64&quot;. The addresses are listed in decreasing priority, meaning the first address will be the primary address. This can make a difference with IPv6 source address selection (RFC 6724, section 5).</p>
<p>Format: a comma separated list of addresses</p> <p><b>ipv6.auto-route-ext-gw</b></p>
<p>VPN connections will default to add the route automatically unless this setting is set to FALSE.</p><p>For other connection types, adding such an automatic route is currently not supported and setting this to TRUE has no effect.</p>
<p>Format: ternary</p>
<p>Valid values: true/yes/on, false/no/off, default/unknown</p> <p><b>ipv6.dhcp-duid</b></p>
<p>A string containing the DHCPv6 Unique Identifier (DUID) used by the dhcp client to identify itself to DHCPv6 servers (RFC 3315). The DUID is carried in the Client Identifier option. If the property is a hex string ('aa:bb:cc') it is interpreted as a binary DUID and filled as an opaque value in the Client Identifier option.</p><p>The special value &quot;lease&quot; will retrieve the DUID previously used from the lease file belonging to the connection. If no DUID is found, a global and permanent DUID-UUID (RFC 6355) will be generated based on the machine-id.</p>
<p>The special values &quot;llt&quot; and &quot;ll&quot; will generate a DUID of type LLT or LL (see RFC 3315) based on the current MAC address of the device. In order to try providing a stable DUID-LLT, the time field will contain a constant timestamp that is used globally (for all profiles) and persisted to disk.</p>
<p>The special values &quot;stable-llt&quot;, &quot;stable-ll&quot; and &quot;stable-uuid&quot; will generate a DUID of the corresponding type, derived from the connection's stable-id and a per-host unique key. You may want to include the &quot;${DEVICE}&quot; or &quot;${MAC}&quot; specifier in the stable-id, in case this profile gets activated on multiple devices. So, the link-layer address of &quot;stable-ll&quot; and &quot;stable-llt&quot; will be a generated address derived from the stable id. The DUID-LLT time value in the &quot;stable-llt&quot; option will be picked among a static timespan of three years (the upper bound of the interval is the same constant timestamp used in &quot;llt&quot;).</p>
<p>When the property is unset, the global value provided for &quot;ipv6.dhcp-duid&quot; is used. If no global value is provided, the default &quot;lease&quot; value is assumed.</p>
<p>Format: string</p> <p><b>ipv6.dhcp-hostname</b></p>
<p>If the &quot;dhcp-send-hostname&quot; property is TRUE, then the specified name will be sent to the DHCP server when acquiring a lease. This property and &quot;dhcp-fqdn&quot; are mutually exclusive and cannot be set at the same time.</p><p>Format: string</p> <p><b>ipv6.dhcp-hostname-flags</b></p>
<p>Flags for the DHCP hostname and FQDN.</p><p>Currently, this property only includes flags to control the FQDN flags set in the DHCP FQDN option. Supported FQDN flags are &quot;fqdn-serv-update&quot; (0x1), &quot;fqdn-encoded&quot; (0x2) and &quot;fqdn-no-update&quot; (0x4). When no FQDN flag is set and &quot;fqdn-clear-flags&quot; (0x8) is set, the DHCP FQDN option will contain no flag. Otherwise, if no FQDN flag is set and &quot;fqdn-clear-flags&quot; (0x8) is not set, the standard FQDN flags are set in the request: &quot;fqdn-serv-update&quot; (0x1), &quot;fqdn-encoded&quot; (0x2) for IPv4 and &quot;fqdn-serv-update&quot; (0x1) for IPv6.</p>
<p>When this property is set to the default value &quot;none&quot; (0x0), a global default is looked up in NetworkManager configuration. If that value is unset or also &quot;none&quot; (0x0), then the standard FQDN flags described above are sent in the DHCP requests.</p>
<p>Format: flags (NMDhcpHostnameFlags)</p>
<p>Valid values: none (0x0), fqdn-serv-update (0x1), fqdn-encoded (0x2), fqdn-no-update (0x4), fqdn-clear-flags (0x8)</p> <p><b>ipv6.dhcp-iaid</b></p>
<p>A string containing the &quot;Identity Association Identifier&quot; (IAID) used by the DHCP client. The string can be a 32-bit number (either decimal, hexadecimal or as colon separated hexadecimal numbers). Alternatively it can be set to the special values &quot;mac&quot;, &quot;perm-mac&quot;, &quot;ifname&quot; or &quot;stable&quot;. When set to &quot;mac&quot; (or &quot;perm-mac&quot;), the last 4 bytes of the current (or permanent) MAC address are used as IAID. When set to &quot;ifname&quot;, the IAID is computed by hashing the interface name. The special value &quot;stable&quot; can be used to generate an IAID based on the stable-id (see connection.stable-id), a per-host key and the interface name. When the property is unset, the value from global configuration is used; if no global default is set then the IAID is assumed to be &quot;ifname&quot;.</p><p>For DHCPv4, the IAID is only used with &quot;ipv4.dhcp-client-id&quot; values &quot;duid&quot; and &quot;ipv6-duid&quot; to generate the client-id.</p>
<p>For DHCPv6, note that at the moment this property is only supported by the &quot;internal&quot; DHCPv6 plugin.</p>
<p>The actually used DHCPv6 IAID for a currently activated interface is exposed in the lease information of the device.</p>
<p>Format: string</p> <p><b>ipv6.dhcp-pd-hint</b></p>
<p>A IPv6 address followed by a slash and a prefix length. If set, the value is sent to the DHCPv6 server as hint indicating the prefix delegation (IA_PD) we want to receive. To only hint a prefix length without prefix, set the address part to the zero address (for example &quot;::/60&quot;).</p><p>Format: string</p> <p><b>ipv6.dhcp-send-hostname-deprecated</b></p>
<p>Since 1.52 this property is deprecated and is only used as fallback value for dhcp-send-hostname if it's set to 'default'. This is only done to avoid breaking existing configurations, the new property should be used from now on.</p><p>This property is deprecated since version 1.52. use the new version of dhcp-send-hostname instead.</p>
<p>Format: boolean</p>
<p>Valid values: true/yes/on, false/no/off</p> <p><b>ipv6.dhcp-send-hostname</b></p>
<p>If TRUE, a hostname is sent to the DHCP server when acquiring a lease. Some DHCP servers use this hostname to update DNS databases, essentially providing a static hostname for the computer. If the dhcp-hostname property is NULL and this property is TRUE, the current persistent hostname of the computer is sent.</p><p>The default value is default (-1). In this case the global value from NetworkManager configuration is looked up. If it's not set, the value from dhcp-send-hostname-deprecated, which defaults to TRUE, is used for backwards compatibility. In the future this will change and, in absence of a global default, it will always fallback to TRUE.</p>
<p>Format: choice (NMTernary)</p>
<p>Valid values: default (-1), false/no (0), true/yes (1)</p> <p><b>ipv6.dhcp-send-release</b></p>
<p>Whether the DHCP client will send RELEASE message when bringing the connection down. The default value is &quot;default&quot; (-1). When the default value is specified, then the global value from NetworkManager configuration is looked up, if not set, it is considered as FALSE.</p><p>Format: ternary</p>
<p>Valid values: true/yes/on, false/no/off, default/unknown</p> <p><b>ipv6.dhcp-timeout</b></p>
<p>A timeout for a DHCP transaction in seconds. If zero (the default), a globally configured default is used. If still unspecified, a device specific timeout is used (usually 45 seconds).</p><p>Set to 2147483647 (MAXINT32) for infinity.</p>
<p>Format: integer</p>
<p>Valid values: 0 - 2147483647</p>
<p>Special values: default (0), infinity (2147483647)</p> <p><b>ipv6.dns</b></p>
<p>Array of DNS servers.</p><p>Each server can be specified either as a plain IP address (optionally followed by a &quot;#&quot; and the SNI server name for DNS over TLS) or with a URI syntax.</p>
<p>When it is specified as an URI, the following forms are supported: dns+udp://ADDRESS[:PORT], dns+tls://ADDRESS[:PORT][SERVERNAME] .</p>
<p>When using the URI syntax, IPv6 addresses must be enclosed in square brackets ('[', ']').</p>
<p>Format: list of IPv6 addresses</p> <p><b>ipv6.dns-options</b></p>
<p>DNS options for /etc/resolv.conf as described in <a href="/docs/linux/man/5-resolv-conf/">resolv.conf</a>(5) manual.</p><p>The currently supported options are &quot;attempts&quot;, &quot;debug&quot;, &quot;edns0&quot;, &quot;ndots&quot;, &quot;no-aaaa&quot;, &quot;no-check-names&quot;, &quot;no-reload&quot;, &quot;no-tld-query&quot;, &quot;rotate&quot;, &quot;single-request&quot;, &quot;single-request-reopen&quot;, &quot;timeout&quot;, &quot;trust-ad&quot;, &quot;use-vc&quot; and &quot;inet6&quot;, &quot;ip6-bytestring&quot;, &quot;ip6-dotint&quot;, &quot;no-ip6-dotint&quot;. See the <a href="/docs/linux/man/5-resolv-conf/">resolv.conf</a>(5) manual.</p>
<p>Note that there is a distinction between an unset (default) list and an empty list. In nmcli, to unset the list set the value to &quot;&quot;. To set an empty list, set it to &quot; &quot;. Currently, an unset list has the same meaning as an empty list. That might change in the future.</p>
<p>The &quot;trust-ad&quot; setting is only honored if the profile contributes name servers to resolv.conf, and if all contributing profiles have &quot;trust-ad&quot; enabled.</p>
<p>When using a caching DNS plugin (dnsmasq or systemd-resolved in NetworkManager.conf) then &quot;edns0&quot; and &quot;trust-ad&quot; are automatically added.</p>
<p>The valid &quot;ipv4.dns-options&quot; and &quot;ipv6.dns-options&quot; get merged together.</p>
<p>Format: a comma separated list of DNS options</p> <p><b>ipv6.dns-priority</b></p>
<p>DNS servers priority.</p><p>The relative priority for DNS servers specified by this setting. A lower numerical value is better (higher priority).</p>
<p>Negative values have the special effect of excluding other configurations with a greater numerical priority value; so in presence of at least one negative priority, only DNS servers from connections with the lowest priority value will be used. To avoid all DNS leaks, set the priority of the profile that should be used to the most negative value of all active connections profiles.</p>
<p>Zero selects a globally configured default value. If the latter is missing or zero too, it defaults to 50 for VPNs (including WireGuard) and 100 for other connections.</p>
<p>Note that the priority is to order DNS settings for multiple active connections. It does not disambiguate multiple DNS servers within the same connection profile.</p>
<p>When multiple devices have configurations with the same priority, VPNs will be considered first, then devices with the best (lowest metric) default route and then all other devices.</p>
<p>When using dns=default, servers with higher priority will be on top of resolv.conf. To prioritize a given server over another one within the same connection, just specify them in the desired order. Note that commonly the resolver tries name servers in /etc/resolv.conf in the order listed, proceeding with the next server in the list on failure. See for example the &quot;rotate&quot; option of the dns-options setting. If there are any negative DNS priorities, then only name servers from the devices with that lowest priority will be considered.</p>
<p>When using a DNS resolver that supports Conditional Forwarding or Split DNS (with dns=dnsmasq or dns=systemd-resolved settings), each connection is used to query domains in its search list. The search domains determine which name servers to ask, and the DNS priority is used to prioritize name servers based on the domain. Queries for domains not present in any search list are routed through connections having the '~.' special wildcard domain, which is added automatically to connections with the default route (or can be added manually). When multiple connections specify the same domain, the one with the best priority (lowest numerical value) wins. If a sub domain is configured on another interface it will be accepted regardless the priority, unless parent domain on the other interface has a negative priority, which causes the sub domain to be shadowed. With Split DNS one can avoid undesired DNS leaks by properly configuring DNS priorities and the search domains, so that only name servers of the desired interface are configured.</p>
<p>Format: integer</p>
<p>Valid values: -2147483648 - 2147483647</p> <p><b>ipv6.dns-search</b></p>
<p>List of DNS search domains. Domains starting with a tilde ('~') are considered 'routing' domains and are used only to decide the interface over which a query must be forwarded; they are not used to complete unqualified host names.</p><p>When using a DNS plugin that supports Conditional Forwarding or Split DNS, then the search domains specify which name servers to query. This makes the behavior different from running with plain /etc/resolv.conf. For more information see also the dns-priority setting.</p>
<p>When set on a profile that also enabled DHCP, the DNS search list received automatically (option 119 for DHCPv4 and option 24 for DHCPv6) gets merged with the manual list. This can be prevented by setting &quot;ignore-auto-dns&quot;. Note that if no DNS searches are configured, the fallback will be derived from the domain from DHCP (option 15).</p>
<p>Format: list of strings</p> <p><b>ipv6.gateway</b></p>
<p>Alias: gw6</p><p>The gateway associated with this configuration. This is only meaningful if addresses are also set on the device.</p>
<p>Setting the gateway causes NetworkManager to configure a standard default route with the gateway as next hop. This is ignored if &quot;never-default&quot; is set. An alternative is to configure the default route explicitly with a manual route and /0 as prefix length.</p>
<p>Note that the gateway usually conflicts with routing that NetworkManager configures for WireGuard interfaces, so usually it should not be set in that case. See &quot;ip4-auto-default-route&quot;.</p>
<p>Format: IPv6 address</p> <p><b>ipv6.ignore-auto-dns</b></p>
<p>When &quot;method&quot; is set to &quot;auto&quot; and this property to TRUE, automatically configured name servers and search domains are ignored and only name servers and search domains specified in the &quot;dns&quot; and &quot;dns-search&quot; properties, if any, are used.</p><p>Format: boolean</p>
<p>Valid values: true/yes/on, false/no/off</p> <p><b>ipv6.ignore-auto-routes</b></p>
<p>When &quot;method&quot; is set to &quot;auto&quot; and this property to TRUE, automatically configured routes are ignored and only routes specified in the &quot;routes&quot; property, if any, are used.</p><p>Format: boolean</p>
<p>Valid values: true/yes/on, false/no/off</p> <p><b>ipv6.ip6-privacy</b></p>
<p>Configure IPv6 Privacy Extensions for SLAAC, described in RFC4941. If enabled, it makes the kernel generate a temporary IPv6 address in addition to the public one generated from MAC address via modified EUI-64. This enhances privacy, but could cause problems in some applications, on the other hand. The permitted values are: -1: unknown, 0: disabled, 1: enabled (prefer public address), 2: enabled (prefer temporary addresses).</p><p>Having a per-connection setting set to &quot;-1&quot; (default) means fallback to global configuration &quot;ipv6.ip6-privacy&quot;. If it's also unspecified or set to &quot;-1&quot;, fallback to read &quot;/proc/sys/net/ipv6/conf/default/use_tempaddr&quot;.</p>
<p>Note that this setting is distinct from the Stable Privacy addresses that can be enabled with the &quot;addr-gen-mode&quot; property's &quot;stable-privacy&quot; setting as another way of avoiding host tracking with IPv6 addresses.</p>
<p>Format: choice (NMSettingIP6ConfigPrivacy)</p>
<p>Valid values: unknown/default (-1), disabled (0), prefer-public-addr (1), prefer-temp-addr (2)</p> <p><b>ipv6.may-fail</b></p>
<p>If TRUE, allow overall network configuration to proceed even if the configuration specified by this property times out. Note that at least one IP configuration must succeed or overall network configuration will still fail. For example, in IPv6-only networks, setting this property to TRUE on the NMSettingIP4Config allows the overall network configuration to succeed if IPv4 configuration fails but IPv6 configuration completes successfully.</p><p>Format: boolean</p>
<p>Valid values: true/yes/on, false/no/off</p> <p><b>ipv6.method</b></p>
<p>Sets the IPv6 connection method. You can set one of the following values:</p>
<p>•&quot;auto&quot; - Enables IPv6 auto-configuration. By default, NetworkManager uses Router Advertisements and, if the router announces the &quot;managed&quot; flag, NetworkManager requests an IPv6 address and prefix from a DHCPv6 server.</p>

<p>•&quot;dhcp&quot; - Requests an IPv6 address and prefix from a DHCPv6 server. Note that DHCPv6 does not have options to provide routes and the default gateway. As a consequence, by using the &quot;dhcp&quot; method, connections are limited to their own subnet.</p>

<p>•&quot;manual&quot; - Enables the configuration of static IPv6 addresses on the interface. Note that you must set at least one IP address and prefix in the &quot;ipv6.addresses&quot; property.</p>

<p>•&quot;disabled&quot; - Disables the IPv6 protocol in this connection profile.</p>

<p>•&quot;ignore&quot; - Configures NetworkManager to make no changes to the IPv6 configuration on the interface. For example, you can then use the &quot;accept_ra&quot; feature of the kernel to accept Router Advertisements.</p>

<p>•&quot;shared&quot; - Provides network access to other computers. NetworkManager requests a prefix from an upstream DHCPv6 server, assigns an address to the interface, and announces the prefix to clients that connect to this interface.</p>

<p>•&quot;link-local&quot; - Assigns a random link-local address from the fe80::/64 subnet to the interface.</p>

<p>If you set &quot;auto&quot;, &quot;dhcp&quot;, &quot;manual&quot;, &quot;ignore&quot;, or &quot;shared&quot;, NetworkManager assigns, in addition to the global address, an IPv6 link-local address to the interface. This is compliant with RFC 4291.</p>
<p>Format: string</p>
<p>Valid values: ignore, auto, dhcp, link-local, manual, shared, disabled</p> <p><b>ipv6.mtu</b></p>
<p>Maximum transmission unit size, in bytes. If zero (the default), the MTU is set automatically from router advertisements or is left equal to the link-layer MTU. If greater than the link-layer MTU, or greater than zero but less than the minimum IPv6 MTU of 1280, this value has no effect.</p><p>Format: integer</p>
<p>Special values: auto</p> <p><b>ipv6.never-default</b></p>
<p>If TRUE, this connection will never be the default connection for this IP type, meaning it will never be assigned the default route by NetworkManager.</p><p>Format: boolean</p>
<p>Valid values: true/yes/on, false/no/off</p> <p><b>ipv6.ra-timeout</b></p>
<p>A timeout for waiting Router Advertisements in seconds. If zero (the default), a globally configured default is used. If still unspecified, the timeout depends on the sysctl settings of the device.</p><p>Set to 2147483647 (MAXINT32) for infinity.</p>
<p>Format: integer</p>
<p>Valid values: 0 - 2147483647</p>
<p>Special values: default (0), infinity (2147483647)</p> <p><b>ipv6.replace-local-rule</b></p>
<p>Connections will default to keep the autogenerated priority 0 local rule unless this setting is set to TRUE.</p><p>Format: ternary</p>
<p>Valid values: true/yes/on, false/no/off, default/unknown</p> <p><b>ipv6.required-timeout</b></p>
<p>The minimum time interval in milliseconds for which dynamic IP configuration should be tried before the connection succeeds.</p><p>This property is useful for example if both IPv4 and IPv6 are enabled and are allowed to fail. Normally the connection succeeds as soon as one of the two address families completes; by setting a required timeout for e.g. IPv4, one can ensure that even if IPv6 succeeds earlier than IPv4, NetworkManager waits some time for IPv4 before the connection becomes active.</p>
<p>Note that if &quot;may-fail&quot; is FALSE for the same address family, this property has no effect as NetworkManager needs to wait for the full DHCP timeout.</p>
<p>A zero value means that no required timeout is present, -1 means the default value (either configuration ipvx.required-timeout override or zero).</p>
<p>Format: integer</p>
<p>Valid values: -1 - 2147483647</p>
<p>Special values: default (-1), infinity (2147483647)</p> <p><b>ipv6.route-metric</b></p>
<p>The default metric for routes that don't explicitly specify a metric. The default value -1 means that the metric is chosen automatically based on the device type. The metric applies to dynamic routes, manual (static) routes that don't have an explicit metric setting, address prefix routes, and the default route. Note that for IPv6, the kernel accepts zero (0) but coerces it to 1024 (user default). Hence, setting this property to zero effectively mean setting it to 1024. For IPv4, zero is a regular value for the metric.</p><p>Format: integer</p>
<p>Valid values: -1 - 4294967295</p> <p><b>ipv6.route-table</b></p>
<p>Enable policy routing (source routing) and set the routing table used when adding routes.</p><p>This affects all routes, including device-routes, IPv4LL, DHCP, SLAAC, default-routes and static routes. But note that static routes can individually overwrite the setting by explicitly specifying a non-zero routing table.</p>
<p>If the table setting is left at zero, it is eligible to be overwritten via global configuration. If the property is zero even after applying the global configuration value, policy routing is disabled for the address family of this connection.</p>
<p>Policy routing disabled means that NetworkManager will add all routes to the main table (except static routes that explicitly configure a different table). Additionally, NetworkManager will not delete any extraneous routes from tables except the main table. This is to preserve backward compatibility for users who manage routing tables outside of NetworkManager.</p>
<p>Format: integer</p>
<p>Valid values: 0 - 4294967295</p>
<p>Special values: unspec (0), main (254)</p> <p><b>ipv6.routed-dns</b></p>
<p>Whether to add routes for DNS servers. When enabled, NetworkManager adds a route for each DNS server that is associated with this connection either statically (defined in the connection profile) or dynamically (for example, retrieved via DHCP). The route guarantees that the DNS server is reached via this interface. When set to &quot;default&quot; (-1), the value from global configuration is used; if no global default is defined, this feature is disabled.</p><p>Format: choice (NMSettingIPConfigRoutedDns)</p>
<p>Valid values: default (-1), no (0), yes (1)</p> <p><b>ipv6.routes</b></p>
<p>A list of IPv6 destination addresses, prefix length, optional IPv6 next hop addresses, optional route metric, optional attribute. The valid syntax is: &quot;ip[/prefix] [next-hop] [metric] [attribute=val]...[,ip[/prefix]...]&quot;.</p><p>Various attributes are supported:</p>

<p>•&quot;advmss&quot; - an unsigned 32 bit integer.</p>

<p>•&quot;cwnd&quot; - an unsigned 32 bit integer.</p>

<p>•&quot;from&quot; - an IPv6 address with optional prefix. IPv6 only.</p>

<p>•&quot;initcwnd&quot; - an unsigned 32 bit integer.</p>

<p>•&quot;initrwnd&quot; - an unsigned 32 bit integer.</p>

<p>•&quot;lock-advmss&quot; - a boolean value.</p>

<p>•&quot;lock-cwnd&quot; - a boolean value.</p>

<p>•&quot;lock-initcwnd&quot; - a boolean value.</p>

<p>•&quot;lock-initrwnd&quot; - a boolean value.</p>

<p>•&quot;lock-mtu&quot; - a boolean value.</p>

<p>•&quot;lock-window&quot; - a boolean value.</p>

<p>•&quot;mtu&quot; - an unsigned 32 bit integer.</p>

<p>•&quot;onlink&quot; - a boolean value.</p>

<p>•&quot;quickack&quot; - a boolean value.</p>

<p>•&quot;rto_min&quot; - an unsigned 32 bit integer. The value is in milliseconds.</p>

<p>•&quot;src&quot; - an IPv6 address.</p>

<p>•&quot;table&quot; - an unsigned 32 bit integer. The default depends on ipv6.route-table.</p>

<p>•&quot;type&quot; - one of unicast, local, blackhole, unreachable, prohibit, throw. The default is unicast.</p>

<p>•&quot;window&quot; - an unsigned 32 bit integer.</p>
<p>For details see also `man ip-route`.</p>
<p>Format: a comma separated list of routes</p> <p><b>ipv6.routing-rules</b></p>
<p>A comma separated list of routing rules for policy routing. The format is based on <b>ip rule add</b> syntax and mostly compatible. One difference is that routing rules in NetworkManager always need a fixed priority.</p><p>Example: priority 5 from 1:2:3::5/128 table 45</p>
<p>Format: a comma separated list of routing rules</p> <p><b>ipv6.temp-preferred-lifetime</b></p>
<p>The preferred lifetime of autogenerated temporary addresses, in seconds.</p><p>Having a per-connection setting set to &quot;0&quot; (default) means fallback to global configuration &quot;ipv6.temp-preferred-lifetime&quot; setting&quot;. If it's also unspecified or set to &quot;0&quot;, fallback to read &quot;/proc/sys/net/ipv6/conf/default/temp_prefered_lft&quot;.</p>
<p>Format: integer</p>
<p>Valid values: 0 - 2147483647</p>
<p>Special values: default (0)</p> <p><b>ipv6.temp-valid-lifetime</b></p>
<p>The valid lifetime of autogenerated temporary addresses, in seconds.</p><p>Having a per-connection setting set to &quot;0&quot; (default) means fallback to global configuration &quot;ipv6.temp-valid-lifetime&quot; setting&quot;. If it's also unspecified or set to &quot;0&quot;, fallback to read &quot;/proc/sys/net/ipv6/conf/default/temp_valid_lft&quot;.</p>
<p>Format: integer</p>
<p>Valid values: 0 - 2147483647</p>
<p>Special values: default (0)</p> <p><b>ipv6.token</b></p>
<p>Configure the token for draft-chown-6man-tokenised-ipv6-identifiers-02 IPv6 tokenized interface identifiers. Useful with eui64 addr-gen-mode.</p><p>When set, the token is used as IPv6 interface identifier instead of the hardware address. This only applies to addresses from stateless autoconfiguration, not to IPv6 link local addresses.</p>
<p>Format: string</p> <h3>ip-tunnel setting</h3>
<p>IP Tunneling Settings.</p>
<p>Properties:</p>
<p><b>ip-tunnel.encapsulation-limit</b></p>
<p>How many additional levels of encapsulation are permitted to be prepended to packets. This property applies only to IPv6 tunnels. To disable this option, add 0x1 (ip6-ign-encap-limit) to ip-tunnel flags.</p><p>Format: integer</p>
<p>Valid values: 0 - 255</p> <p><b>ip-tunnel.flags</b></p>
<p>Tunnel flags. Currently, the following values are supported: 0x1 (ip6-ign-encap-limit), 0x2 (ip6-use-orig-tclass), 0x4 (ip6-use-orig-flowlabel), 0x8 (ip6-mip6-dev), 0x10 (ip6-rcv-dscp-copy) and 0x20 (ip6-use-orig-fwmark). They are valid only for IPv6 tunnels.</p><p>Format: flags (NMIPTunnelFlags)</p>
<p>Valid values: none (0x0), ip6-ign-encap-limit (0x1), ip6-use-orig-tclass (0x2), ip6-use-orig-flowlabel (0x4), ip6-mip6-dev (0x8), ip6-rcv-dscp-copy (0x10), ip6-use-orig-fwmark (0x20)</p> <p><b>ip-tunnel.flow-label</b></p>
<p>The flow label to assign to tunnel packets. This property applies only to IPv6 tunnels.</p><p>Format: integer</p>
<p>Valid values: 0 - 1048575</p> <p><b>ip-tunnel.fwmark</b></p>
<p>The fwmark value to assign to tunnel packets. This property can be set to a non zero value only on VTI and VTI6 tunnels.</p><p>Format: integer</p>
<p>Valid values: 0 - 4294967295</p> <p><b>ip-tunnel.input-key</b></p>
<p>The key used for tunnel input packets; the property is valid only for certain tunnel modes (GRE, IP6GRE). If empty, no key is used.</p><p>Format: string</p> <p><b>ip-tunnel.local</b></p>
<p>Alias: local</p><p>The local endpoint of the tunnel; the value can be empty, otherwise it must contain an IPv4 or IPv6 address.</p>
<p>Format: string</p> <p><b>ip-tunnel.mode</b></p>
<p>Alias: mode</p><p>The tunneling mode. Valid values: ipip (1), gre (2), sit (3), isatap (4), vti (5), ip6ip6 (6), ipip6 (7), ip6gre (8), vti6 (9), gretap (10) and ip6gretap (11)</p>
<p>Format: choice (NMIPTunnelMode)</p>
<p>Valid values: ipip (1), gre (2), sit (3), isatap (4), vti (5), ip6ip6 (6), ipip6 (7), ip6gre (8), vti6 (9), gretap (10), ip6gretap (11)</p> <p><b>ip-tunnel.mtu</b></p>
<p>If non-zero, only transmit packets of the specified size or smaller, breaking larger packets up into multiple fragments.</p><p>Format: integer</p>
<p>Special values: auto</p> <p><b>ip-tunnel.output-key</b></p>
<p>The key used for tunnel output packets; the property is valid only for certain tunnel modes (GRE, IP6GRE). If empty, no key is used.</p><p>Format: string</p> <p><b>ip-tunnel.parent</b></p>
<p>Alias: dev</p><p>If given, specifies the parent interface name or parent connection UUID the new device will be bound to so that tunneled packets will only be routed via that interface.</p>
<p>Format: string</p> <p><b>ip-tunnel.path-mtu-discovery</b></p>
<p>Whether to enable Path MTU Discovery on this tunnel.</p><p>Format: boolean</p>
<p>Valid values: true/yes/on, false/no/off</p> <p><b>ip-tunnel.remote</b></p>
<p>Alias: remote</p><p>The remote endpoint of the tunnel; the value must contain an IPv4 or IPv6 address.</p>
<p>Format: string</p> <p><b>ip-tunnel.tos</b></p>
<p>The type of service (IPv4) or traffic class (IPv6) field to be set on tunneled packets.</p><p>Format: integer</p>
<p>Valid values: 0 - 255</p> <p><b>ip-tunnel.ttl</b></p>
<p>The TTL to assign to tunneled packets. 0 is a special value meaning that packets inherit the TTL value.</p><p>Format: integer</p>
<p>Valid values: 0 - 255</p> <h3>ipvlan setting</h3>
<p>IPVLAN Settings.</p>
<p>Properties:</p>
<p><b>ipvlan.mode</b></p>
<p>Alias: mode</p><p>The IPVLAN mode. Valid values: l2 (1), l3 (2), l3s (3)</p>
<p>Format: choice (NMSettingIpvlanMode)</p>
<p>Valid values: l2 (1), l3 (2), l3s (3)</p> <p><b>ipvlan.parent</b></p>
<p>Alias: dev</p><p>If given, specifies the parent interface name or parent connection UUID from which this IPVLAN interface should be created. If this property is not specified, the connection must contain an &quot;802-3-ethernet&quot; setting with a &quot;mac-address&quot; property.</p>
<p>Format: string</p> <p><b>ipvlan.private</b></p>
<p>Whether the interface should be put in private mode.</p><p>Format: boolean</p>
<p>Valid values: true/yes/on, false/no/off</p> <p><b>ipvlan.vepa</b></p>
<p>Whether the interface should be put in VEPA mode.</p><p>Format: boolean</p>
<p>Valid values: true/yes/on, false/no/off</p> <h3>macsec setting</h3>
<p>MACSec Settings.</p>
<p>Properties:</p>
<p><b>macsec.encrypt</b></p>
<p>Alias: encrypt</p><p>Whether the transmitted traffic must be encrypted.</p>
<p>Format: boolean</p>
<p>Valid values: true/yes/on, false/no/off</p> <p><b>macsec.mka-cak</b></p>
<p>Alias: cak</p><p>The pre-shared CAK (Connectivity Association Key) for MACsec Key Agreement. Must be a string of 32 hexadecimal characters.</p>
<p>Format: string</p> <p><b>macsec.mka-cak-flags</b></p>
<p>Flags indicating how to handle the &quot;mka-cak&quot; property.</p><p>Format: flags (NMSettingSecretFlags)</p>
<p>Valid values: none (0x0), agent-owned (0x1), not-saved (0x2), not-required (0x4)</p> <p><b>macsec.mka-ckn</b></p>
<p>Alias: ckn</p><p>The pre-shared CKN (Connectivity-association Key Name) for MACsec Key Agreement. Must be a string of hexadecimal characters with a even length between 2 and 64.</p>
<p>Format: string</p> <p><b>macsec.mode</b></p>
<p>Alias: mode</p><p>Specifies how the CAK (Connectivity Association Key) for MKA (MACsec Key Agreement) is obtained.</p>
<p>Format: choice (NMSettingMacsecMode)</p>
<p>Valid values: psk (0), eap (1)</p> <p><b>macsec.offload</b></p>
<p>Specifies the MACsec offload mode.</p><p>&quot;off&quot; (0) disables MACsec offload.</p>
<p>&quot;phy&quot; (1) and &quot;mac&quot; (2) request offload respectively to the PHY or to the MAC; if the selected mode is not available, the connection will fail.</p>
<p>&quot;default&quot; (-1) uses the global default value specified in NetworkManager configuration; if no global default is defined, the built-in default is &quot;off&quot; (0).</p>
<p>Format: choice (NMSettingMacsecOffload)</p>
<p>Valid values: default (-1), off (0), phy (1), mac (2)</p> <p><b>macsec.parent</b></p>
<p>Alias: dev</p><p>If given, specifies the parent interface name or parent connection UUID from which this MACSEC interface should be created. If this property is not specified, the connection must contain an &quot;802-3-ethernet&quot; setting with a &quot;mac-address&quot; property.</p>
<p>Format: string</p> <p><b>macsec.port</b></p>
<p>Alias: port</p><p>The port component of the SCI (Secure Channel Identifier), between 1 and 65534.</p>
<p>Format: integer</p>
<p>Valid values: 1 - 65534</p> <p><b>macsec.send-sci</b></p>
<p>Specifies whether the SCI (Secure Channel Identifier) is included in every packet.</p><p>Format: boolean</p>
<p>Valid values: true/yes/on, false/no/off</p> <p><b>macsec.validation</b></p>
<p>Specifies the validation mode for incoming frames.</p><p>Format: choice (NMSettingMacsecValidation)</p>
<p>Valid values: disable (0), check (1), strict (2)</p> <h3>macvlan setting</h3>
<p>MAC VLAN Settings.</p>
<p>Properties:</p>
<p><b>macvlan.mode</b></p>
<p>Alias: mode</p><p>The macvlan mode, which specifies the communication mechanism between multiple macvlans on the same lower device.</p>
<p>Format: choice (NMSettingMacvlanMode)</p>
<p>Valid values: vepa (1), bridge (2), private (3), passthru (4), source (5)</p> <p><b>macvlan.parent</b></p>
<p>Alias: dev</p><p>If given, specifies the parent interface name or parent connection UUID from which this MAC-VLAN interface should be created. If this property is not specified, the connection must contain an &quot;802-3-ethernet&quot; setting with a &quot;mac-address&quot; property.</p>
<p>Format: string</p> <p><b>macvlan.promiscuous</b></p>
<p>Whether the parent interface should be put in promiscuous mode (true by default).</p><p>Format: boolean</p>
<p>Valid values: true/yes/on, false/no/off</p> <p><b>macvlan.tap</b></p>
<p>Alias: tap</p><p>Whether the interface should be a MACVTAP.</p>
<p>Format: boolean</p>
<p>Valid values: true/yes/on, false/no/off</p> <h3>match setting</h3>
<p>Match settings.</p>
<p>Properties:</p>
<p><b>match.driver</b></p>
<p>A list of driver names to match. Each element is a shell wildcard pattern.</p><p>See NMSettingMatch:interface-name for how special characters '|', '&amp;', '!' and '\\' are used for optional and mandatory matches and inverting the pattern.</p>
<p>Format: list of strings</p> <p><b>match.interface-name</b></p>
<p>A list of interface names to match. Each element is a shell wildcard pattern.</p><p>An element can be prefixed with a pipe symbol (|) or an ampersand (&amp;). The former means that the element is optional and the latter means that it is mandatory. If there are any optional elements, than the match evaluates to true if at least one of the optional element matches (logical OR). If there are any mandatory elements, then they all must match (logical AND). By default, an element is optional. This means that an element &quot;foo&quot; behaves the same as &quot;|foo&quot;. An element can also be inverted with exclamation mark (!) between the pipe symbol (or the ampersand) and before the pattern. Note that &quot;!foo&quot; is a shortcut for the mandatory match &quot;&amp;!foo&quot;. Finally, a backslash can be used at the beginning of the element (after the optional special characters) to escape the start of the pattern. For example, &quot;&amp;\\!a&quot; is an mandatory match for literally &quot;!a&quot;.</p>
<p>Format: list of strings</p> <p><b>match.kernel-command-line</b></p>
<p>A list of kernel command line arguments to match. This may be used to check whether a specific kernel command line option is set (or unset, if prefixed with the exclamation mark). The argument must either be a single word, or an assignment (i.e. two words, joined by &quot;=&quot;). In the former case the kernel command line is searched for the word appearing as is, or as left hand side of an assignment. In the latter case, the exact assignment is looked for with right and left hand side matching. Wildcard patterns are not supported.</p><p>See NMSettingMatch:interface-name for how special characters '|', '&amp;', '!' and '\\' are used for optional and mandatory matches and inverting the match.</p>
<p>Format: list of strings</p> <p><b>match.path</b></p>
<p>A list of paths to match against the ID_PATH udev property of devices. ID_PATH represents the topological persistent path of a device. It typically contains a subsystem string (pci, usb, platform, etc.) and a subsystem-specific identifier.</p><p>For PCI devices the path has the form &quot;pci-$domain:$bus:$device.$function&quot;, where each variable is an hexadecimal value; for example &quot;pci-0000:0a:00.0&quot;.</p>
<p>The path of a device can be obtained with &quot;udevadm info /sys/class/net/$dev | grep ID_PATH=&quot; or by looking at the &quot;path&quot; property exported by NetworkManager (&quot;nmcli -f general.path device show $dev&quot;).</p>
<p>Each element of the list is a shell wildcard pattern.</p>
<p>See NMSettingMatch:interface-name for how special characters '|', '&amp;', '!' and '\\' are used for optional and mandatory matches and inverting the pattern.</p>
<p>Format: list of strings</p> <h3>802-11-olpc-mesh setting</h3>
<p>Alias: olpc-mesh</p>
<p>OLPC Wireless Mesh Settings.</p>
<p>Properties:</p>
<p><b>802-11-olpc-mesh.channel</b></p>
<p>Alias: channel</p><p>Channel on which the mesh network to join is located.</p>
<p>Format: integer</p>
<p>Valid values: 0 - 4294967295</p> <p><b>802-11-olpc-mesh.dhcp-anycast-address</b></p>
<p>Alias: dhcp-anycast</p><p>Anycast DHCP MAC address used when requesting an IP address via DHCP. The specific anycast address used determines which DHCP server class answers the request.</p>
<p>This is currently only implemented by dhclient DHCP plugin.</p>
<p>Format: MAC address</p> <p><b>802-11-olpc-mesh.ssid</b></p>
<p>Alias: ssid</p><p>SSID of the mesh network to join.</p>
<p>Format: string</p> <h3>ovs-bridge setting</h3>
<p>OvsBridge Link Settings.</p>
<p>Properties:</p>
<p><b>ovs-bridge.datapath-type</b></p>
<p>The data path type. One of &quot;system&quot;, &quot;netdev&quot; or empty.</p><p>Format: string</p>
<p>Valid values: system, netdev</p> <p><b>ovs-bridge.fail-mode</b></p>
<p>The bridge failure mode. One of &quot;secure&quot;, &quot;standalone&quot; or empty.</p><p>Format: string</p>
<p>Valid values: secure, standalone</p> <p><b>ovs-bridge.mcast-snooping-enable</b></p>
<p>Enable or disable multicast snooping.</p><p>Format: boolean</p>
<p>Valid values: true/yes/on, false/no/off</p> <p><b>ovs-bridge.rstp-enable</b></p>
<p>Enable or disable RSTP.</p><p>Format: boolean</p>
<p>Valid values: true/yes/on, false/no/off</p> <p><b>ovs-bridge.stp-enable</b></p>
<p>Enable or disable STP.</p><p>Format: boolean</p>
<p>Valid values: true/yes/on, false/no/off</p> <h3>ovs-dpdk setting</h3>
<p>OvsDpdk Link Settings.</p>
<p>Properties:</p>
<p><b>ovs-dpdk.devargs</b></p>
<p>Open vSwitch DPDK device arguments.</p><p>Format: string</p> <p><b>ovs-dpdk.lsc-interrupt</b></p>
<p>Configures the Link State Change (LSC) detection mode for the OVS DPDK interface. When set to &quot;ignore&quot; (-1), NetworkManager doesn't change the default value configured by Open vSwitch. &quot;enabled&quot; (1) enables interrupts. &quot;disabled&quot; (0) disables interrupts, thus setting the interface in poll mode.</p><p>Format: choice (NMSettingOvsDpdkLscInterrupt)</p>
<p>Valid values: ignore (-1), disabled (0), enabled (1)</p> <p><b>ovs-dpdk.n-rxq</b></p>
<p>Open vSwitch DPDK number of rx queues. Defaults to zero which means to leave the parameter in OVS unspecified and effectively configures one queue.</p><p>Format: integer</p>
<p>Valid values: 0 - 4294967295</p> <p><b>ovs-dpdk.n-rxq-desc</b></p>
<p>The rx queue size (number of rx descriptors) for DPDK ports. Must be zero or a power of 2 between 1 and 4096, and supported by the hardware. Defaults to zero which means to leave the parameter in OVS unspecified and effectively configures 2048 descriptors.</p><p>Format: integer</p>
<p>Valid values: 0 - 4096</p> <p><b>ovs-dpdk.n-txq-desc</b></p>
<p>The tx queue size (number of tx descriptors) for DPDK ports. Must be zero or a power of 2 between 1 and 4096, and supported by the hardware. Defaults to zero which means to leave the parameter in OVS unspecified and effectively configures 2048 descriptors.</p><p>Format: integer</p>
<p>Valid values: 0 - 4096</p> <h3>ovs-interface setting</h3>
<p>Open vSwitch Interface Settings.</p>
<p>Properties:</p>
<p><b>ovs-interface.ofport-request</b></p>
<p>Open vSwitch openflow port number. Defaults to zero which means that port number will not be specified and it will be chosen randomly by ovs. OpenFlow ports are the network interfaces for passing packets between OpenFlow processing and the rest of the network. OpenFlow switches connect logically to each other via their OpenFlow ports.</p><p>Format: integer</p>
<p>Valid values: 0 - 65279</p> <p><b>ovs-interface.type</b></p>
<p>The interface type. Either &quot;internal&quot;, &quot;system&quot;, &quot;patch&quot;, &quot;dpdk&quot;, or empty.</p><p>Format: string</p>
<p>Valid values: internal, system, patch, dpdk</p> <h3>ovs-patch setting</h3>
<p>OvsPatch Link Settings.</p>
<p>Properties:</p>
<p><b>ovs-patch.peer</b></p>
<p>Specifies the name of the interface for the other side of the patch. The patch on the other side must also set this interface as peer.</p><p>Format: string</p> <h3>ovs-port setting</h3>
<p>OvsPort Link Settings.</p>
<p>Properties:</p>
<p><b>ovs-port.bond-downdelay</b></p>
<p>The time port must be inactive in order to be considered down.</p><p>Format: integer</p>
<p>Valid values: 0 - 4294967295</p> <p><b>ovs-port.bond-mode</b></p>
<p>Bonding mode. One of &quot;active-backup&quot;, &quot;balance-slb&quot;, or &quot;balance-tcp&quot;.</p><p>Format: string</p>
<p>Valid values: active-backup, balance-slb, balance-tcp</p> <p><b>ovs-port.bond-updelay</b></p>
<p>The time port must be active before it starts forwarding traffic.</p><p>Format: integer</p>
<p>Valid values: 0 - 4294967295</p> <p><b>ovs-port.lacp</b></p>
<p>LACP mode. One of &quot;active&quot;, &quot;off&quot;, or &quot;passive&quot;.</p><p>Format: string</p>
<p>Valid values: active, off, passive</p> <p><b>ovs-port.tag</b></p>
<p>The VLAN tag in the range 0-4095.</p><p>Format: integer</p>
<p>Valid values: 0 - 4095</p> <p><b>ovs-port.trunks</b></p>
<p>A list of VLAN ranges that this port trunks.</p><p>The property is valid only for ports with mode &quot;trunk&quot;, &quot;native-tagged&quot;, or &quot;native-untagged port&quot;. If it is empty, the port trunks all VLANs.</p>
<p>Format: list of ovs-port.trunks objects</p> <p><b>ovs-port.vlan-mode</b></p>
<p>The VLAN mode. One of &quot;access&quot;, &quot;native-tagged&quot;, &quot;native-untagged&quot;, &quot;trunk&quot;, &quot;dot1q-tunnel&quot; or unset.</p><p>Format: string</p>
<p>Valid values: access, native-tagged, native-untagged, trunk, dot1q-tunnel</p> <h3>ppp setting</h3>
<p>Point-to-Point Protocol Settings.</p>
<p>Properties:</p>
<p><b>ppp.baud</b></p>
<p>If non-zero, instruct pppd to set the serial port to the specified baudrate. This value should normally be left as 0 to automatically choose the speed.</p><p>Format: integer</p>
<p>Valid values: 0 - 4294967295</p> <p><b>ppp.crtscts</b></p>
<p>If TRUE, specify that pppd should set the serial port to use hardware flow control with RTS and CTS signals. This value should normally be set to FALSE.</p><p>Format: boolean</p>
<p>Valid values: true/yes/on, false/no/off</p> <p><b>ppp.lcp-echo-failure</b></p>
<p>If non-zero, instruct pppd to presume the connection to the peer has failed if the specified number of LCP echo-requests go unanswered by the peer. The &quot;lcp-echo-interval&quot; property must also be set to a non-zero value if this property is used.</p><p>Format: integer</p>
<p>Valid values: 0 - 4294967295</p> <p><b>ppp.lcp-echo-interval</b></p>
<p>If non-zero, instruct pppd to send an LCP echo-request frame to the peer every n seconds (where n is the specified value). Note that some PPP peers will respond to echo requests and some will not, and it is not possible to autodetect this.</p><p>Format: integer</p>
<p>Valid values: 0 - 4294967295</p> <p><b>ppp.mppe-stateful</b></p>
<p>If TRUE, stateful MPPE is used. See pppd documentation for more information on stateful MPPE.</p><p>Format: boolean</p>
<p>Valid values: true/yes/on, false/no/off</p> <p><b>ppp.mru</b></p>
<p>If non-zero, instruct pppd to request that the peer send packets no larger than the specified size. If non-zero, the MRU should be between 128 and 16384.</p><p>Format: integer</p>
<p>Valid values: 0 - 16384</p> <p><b>ppp.mtu</b></p>
<p>If non-zero, instruct pppd to send packets no larger than the specified size.</p><p>Format: integer</p>
<p>Special values: auto</p> <p><b>ppp.no-vj-comp</b></p>
<p>If TRUE, Van Jacobsen TCP header compression will not be requested.</p><p>Format: boolean</p>
<p>Valid values: true/yes/on, false/no/off</p> <p><b>ppp.noauth</b></p>
<p>If TRUE, do not require the other side (usually the PPP server) to authenticate itself to the client. If FALSE, require authentication from the remote side. In almost all cases, this should be TRUE.</p><p>Format: boolean</p>
<p>Valid values: true/yes/on, false/no/off</p> <p><b>ppp.nobsdcomp</b></p>
<p>If TRUE, BSD compression will not be requested.</p><p>Format: boolean</p>
<p>Valid values: true/yes/on, false/no/off</p> <p><b>ppp.nodeflate</b></p>
<p>If TRUE, &quot;deflate&quot; compression will not be requested.</p><p>Format: boolean</p>
<p>Valid values: true/yes/on, false/no/off</p> <p><b>ppp.refuse-chap</b></p>
<p>If TRUE, the CHAP authentication method will not be used.</p><p>Format: boolean</p>
<p>Valid values: true/yes/on, false/no/off</p> <p><b>ppp.refuse-eap</b></p>
<p>If TRUE, the EAP authentication method will not be used.</p><p>Format: boolean</p>
<p>Valid values: true/yes/on, false/no/off</p> <p><b>ppp.refuse-mschap</b></p>
<p>If TRUE, the MSCHAP authentication method will not be used.</p><p>Format: boolean</p>
<p>Valid values: true/yes/on, false/no/off</p> <p><b>ppp.refuse-mschapv2</b></p>
<p>If TRUE, the MSCHAPv2 authentication method will not be used.</p><p>Format: boolean</p>
<p>Valid values: true/yes/on, false/no/off</p> <p><b>ppp.refuse-pap</b></p>
<p>If TRUE, the PAP authentication method will not be used.</p><p>Format: boolean</p>
<p>Valid values: true/yes/on, false/no/off</p> <p><b>ppp.require-mppe</b></p>
<p>If TRUE, MPPE (Microsoft Point-to-Point Encryption) will be required for the PPP session. If either 64-bit or 128-bit MPPE is not available the session will fail. Note that MPPE is not used on mobile broadband connections.</p><p>Format: boolean</p>
<p>Valid values: true/yes/on, false/no/off</p> <p><b>ppp.require-mppe-128</b></p>
<p>If TRUE, 128-bit MPPE (Microsoft Point-to-Point Encryption) will be required for the PPP session, and the &quot;require-mppe&quot; property must also be set to TRUE. If 128-bit MPPE is not available the session will fail.</p><p>Format: boolean</p>
<p>Valid values: true/yes/on, false/no/off</p> <h3>pppoe setting</h3>
<p>PPP-over-Ethernet Settings.</p>
<p>Properties:</p>
<p><b>pppoe.parent</b></p>
<p>Alias: parent</p><p>If given, specifies the parent interface name on which this PPPoE connection should be created. If this property is not specified, the connection is activated on the interface specified in &quot;interface-name&quot; of NMSettingConnection.</p>
<p>Format: string</p> <p><b>pppoe.password</b></p>
<p>Alias: password</p><p>Password used to authenticate with the PPPoE service.</p>
<p>Format: string</p> <p><b>pppoe.password-flags</b></p>
<p>Flags indicating how to handle the &quot;password&quot; property.</p><p>Format: flags (NMSettingSecretFlags)</p>
<p>Valid values: none (0x0), agent-owned (0x1), not-saved (0x2), not-required (0x4)</p> <p><b>pppoe.service</b></p>
<p>Alias: service</p><p>If specified, instruct PPPoE to only initiate sessions with access concentrators that provide the specified service. For most providers, this should be left blank. It is only required if there are multiple access concentrators or a specific service is known to be required.</p>
<p>Format: string</p> <p><b>pppoe.username</b></p>
<p>Alias: username</p><p>Username used to authenticate with the PPPoE service.</p>
<p>Format: string</p> <h3>proxy setting</h3>
<p>WWW Proxy Settings.</p>
<p>Properties:</p>
<p><b>proxy.browser-only</b></p>
<p>Alias: browser-only</p><p>Whether the proxy configuration is for browser only.</p>
<p>Format: boolean</p>
<p>Valid values: true/yes/on, false/no/off</p> <p><b>proxy.method</b></p>
<p>Alias: method</p><p>Method for proxy configuration, Default is &quot;none&quot; (0)</p>
<p>Format: choice (NMSettingProxyMethod)</p>
<p>Valid values: none (0), auto (1)</p> <p><b>proxy.pac-script</b></p>
<p>Alias: pac-script</p><p>The PAC script. In the profile this must be an UTF-8 encoded javascript code that defines a FindProxyForURL() function. When setting the property in nmcli, a filename is accepted too. In that case, nmcli will read the content of the file and set the script. The prefixes &quot;file://&quot; and &quot;js://&quot; are supported to explicitly differentiate between the two.</p>
<p>Format: string</p> <p><b>proxy.pac-url</b></p>
<p>Alias: pac-url</p><p>PAC URL for obtaining PAC file.</p>
<p>Format: string</p> <h3>serial setting</h3>
<p>Serial Link Settings.</p>
<p>Properties:</p>
<p><b>serial.baud</b></p>
<p>Speed to use for communication over the serial port. Note that this value usually has no effect for mobile broadband modems as they generally ignore speed settings and use the highest available speed.</p><p>Format: integer</p>
<p>Valid values: 0 - 4294967295</p> <p><b>serial.bits</b></p>
<p>Byte-width of the serial communication. The 8 in &quot;8n1&quot; for example.</p><p>Format: integer</p>
<p>Valid values: 5 - 8</p> <p><b>serial.parity</b></p>
<p>Parity setting of the serial port.</p><p>Format: choice (NMSettingSerialParity)</p>
<p>Valid values: none/N/n (0), even/E/e (1), odd/O/o (2)</p> <p><b>serial.send-delay</b></p>
<p>Time to delay between each byte sent to the modem, in microseconds.</p><p>Format: integer</p>
<p>Valid values: 0 - 18446744073709551615</p> <p><b>serial.stopbits</b></p>
<p>Number of stop bits for communication on the serial port. Either 1 or 2. The 1 in &quot;8n1&quot; for example.</p><p>Format: integer</p>
<p>Valid values: 1 - 2</p> <h3>sriov setting</h3>
<p>SR-IOV settings.</p>
<p>Properties:</p>
<p><b>sriov.autoprobe-drivers</b></p>
<p>Whether to autoprobe virtual functions by a compatible driver.</p><p>If set to &quot;true&quot; (1), the kernel will try to bind VFs to a compatible driver and if this succeeds a new network interface will be instantiated for each VF.</p>
<p>If set to &quot;false&quot; (0), VFs will not be claimed and no network interfaces will be created for them.</p>
<p>When set to &quot;default&quot; (-1), the global default is used; in case the global default is unspecified it is assumed to be &quot;true&quot; (1).</p>
<p>Format: ternary</p>
<p>Valid values: true/yes/on, false/no/off, default/unknown</p> <p><b>sriov.eswitch-encap-mode</b></p>
<p>Select the eswitch encapsulation support.</p><p>Currently it's only supported for PCI PF devices, and only if the eswitch device is managed from the same PCI address than the PF.</p>
<p>If set to &quot;preserve&quot; (-1) (default) the eswitch encap-mode won't be modified by NetworkManager.</p>
<p>Format: choice (NMSriovEswitchEncapMode)</p>
<p>Valid values: preserve (-1), none (0), basic (1)</p> <p><b>sriov.eswitch-inline-mode</b></p>
<p>Select the eswitch inline-mode of the device. Some HWs need the VF driver to put part of the packet headers on the TX descriptor so the e-switch can do proper matching and steering.</p><p>Currently it's only supported for PCI PF devices, and only if the eswitch device is managed from the same PCI address than the PF.</p>
<p>If set to &quot;preserve&quot; (-1) (default) the eswitch inline-mode won't be modified by NetworkManager.</p>
<p>Format: choice (NMSriovEswitchInlineMode)</p>
<p>Valid values: preserve (-1), none (0), link (1), network (2), transport (3)</p> <p><b>sriov.eswitch-mode</b></p>
<p>Select the eswitch mode of the device. Currently it's only supported for PCI PF devices, and only if the eswitch device is managed from the same PCI address than the PF.</p><p>If set to &quot;preserve&quot; (-1) (default) the eswitch mode won't be modified by NetworkManager.</p>
<p>Format: choice (NMSriovEswitchMode)</p>
<p>Valid values: preserve (-1), legacy (0), switchdev (1)</p> <p><b>sriov.preserve-on-down</b></p>
<p>This controls whether NetworkManager preserves the SR-IOV parameters set on the device when the connection is deactivated, or whether it resets them to their default value. The SR-IOV parameters are those specified in this setting (the &quot;sriov&quot; setting), like the number of VFs to create, the eswitch configuration, etc.</p><p>If set to &quot;no&quot; (0), NetworkManager resets the SR-IOV parameters when the connection is deactivated. When set to &quot;yes&quot; (1), NetworkManager preserves those parameters on the device. If the value is &quot;default&quot; (-1), NetworkManager looks up a global default value in the configuration; in case no such value is defined, it uses &quot;no&quot; (0) as fallback.</p>
<p>Format: choice (NMSriovPreserveOnDown)</p>
<p>Valid values: default (-1), no (0), yes (1)</p> <p><b>sriov.total-vfs</b></p>
<p>The total number of virtual functions to create.</p><p>Note that when the sriov setting is present NetworkManager enforces the number of virtual functions on the interface (also when it is zero) during activation and resets it upon deactivation. To prevent any changes to SR-IOV parameters don't add a sriov setting to the connection.</p>
<p>Format: integer</p>
<p>Valid values: 0 - 4294967295</p> <p><b>sriov.vfs</b></p>
<p>Array of virtual function descriptors.</p><p>Each VF descriptor is a dictionary mapping attribute names to GVariant values. The 'index' entry is mandatory for each VF.</p>
<p>When represented as string a VF is in the form:</p>
<p>&quot;INDEX [ATTR=VALUE[ ATTR=VALUE]...]&quot;.</p>
<p>for example:</p>
<p>&quot;2 mac=00:11:22:33:44:55 spoof-check=true&quot;.</p>
<p>Multiple VFs can be specified using a comma as separator. Currently, the following attributes are supported: mac, spoof-check, trust, min-tx-rate, max-tx-rate, vlans.</p>
<p>The &quot;vlans&quot; attribute is represented as a semicolon-separated list of VLAN descriptors, where each descriptor has the form</p>
<p>&quot;ID[.PRIORITY[.PROTO]]&quot;.</p>
<p>PROTO can be either 'q' for 802.1Q (the default) or 'ad' for 802.1ad.</p>
<p>Format: list of sriov.vfs objects</p> <h3>tc setting</h3>
<p>Linux Traffic Control Settings.</p>
<p>Properties:</p>
<p><b>tc.qdiscs</b></p>
<p>Array of TC queueing disciplines. qdisc is a basic block in the Linux traffic control subsystem</p><p>Each qdisc can be specified by the following attributes:</p>
<p><i>handle HANDLE</i></p>
<p>specifies the qdisc handle. A qdisc, which potentially can have children, gets assigned a major number, called a 'handle', leaving the minor number namespace available for classes. The handle is expressed as '10:'. It is customary to explicitly assign a handle to qdiscs expected to have children.</p>
<p><i>parent HANDLE</i></p>
<p>specifies the handle of the parent qdisc the current qdisc must be attached to.</p>
<p><i>root</i></p>
<p>specifies that the qdisc is attached to the root of device.</p>
<p><i>KIND</i></p>
<p>this is the qdisc kind. NetworkManager currently supports the following kinds: fq_codel, sfq, tbf. Each qdisc kind has a different set of parameters, described below. There are also some kinds like pfifo, pfifo_fast, prio supported by NetworkManager but their parameters are not supported by NetworkManager.</p>
<p>Parameters for 'fq_codel':</p>
<p><i>limit U32</i></p>
<p>the hard limit on the real queue size. When this limit is reached, incoming packets are dropped. Default is 10240 packets.</p>
<p><i>memory_limit U32</i></p>
<p>sets a limit on the total number of bytes that can be queued in this FQ-CoDel instance. The lower of the packet limit of the limit parameter and the memory limit will be enforced. Default is 32 MB.</p>
<p><i>flows U32</i></p>
<p>the number of flows into which the incoming packets are classified. Due to the stochastic nature of hashing, multiple flows may end up being hashed into the same slot. Newer flows have priority over older ones. This parameter can be set only at load time since memory has to be allocated for the hash table. Default value is 1024.</p>
<p><i>target U32</i></p>
<p>the acceptable minimum standing/persistent queue delay. This minimum delay is identified by tracking the local minimum queue delay that packets experience. The unit of measurement is microsecond(us). Default value is 5ms.</p>
<p><i>interval U32</i></p>
<p>used to ensure that the measured minimum delay does not become too stale. The minimum delay must be experienced in the last epoch of length .B interval. It should be set on the order of the worst-case RTT through the bottleneck to give endpoints sufficient time to react. Default value is 100ms.</p>
<p><i>quantum U32</i></p>
<p>the number of bytes used as 'deficit' in the fair queuing algorithm. Default is set to 1514 bytes which corresponds to the Ethernet MTU plus the hardware header length of 14 bytes.</p>
<p><i>ecn BOOL</i></p>
<p>can be used to mark packets instead of dropping them. ecn is turned on by default.</p>
<p><i>ce_threshold U32</i></p>
<p>sets a threshold above which all packets are marked with ECN Congestion Experienced. This is useful for DCTCP-style congestion control algorithms that require marking at very shallow queueing thresholds.</p>
<p>Parameters for 'sfq':</p>
<p><i>divisor U32</i></p>
<p>can be used to set a different hash table size, available from kernel 2.6.39 onwards. The specified divisor must be a power of two and cannot be larger than 65536. Default value: 1024.</p>
<p><i>limit U32</i></p>
<p>Upper limit of the SFQ. Can be used to reduce the default length of 127 packets.</p>
<p><i>depth U32</i></p>
<p>Limit of packets per flow. Default to 127 and can be lowered.</p>
<p><i>perturb_period U32</i></p>
<p>Interval in seconds for queue algorithm perturbation. Defaults to 0, which means that no perturbation occurs. Do not set too low for each perturbation may cause some packet reordering or losses. Advised value: 60 This value has no effect when external flow classification is used. Its better to increase divisor value to lower risk of hash collisions.</p>
<p><i>quantum U32</i></p>
<p>Amount of bytes a flow is allowed to dequeue during a round of the round robin process. Defaults to the MTU of the interface which is also the advised value and the minimum value.</p>
<p><i>flows U32</i></p>
<p>Default value is 127.</p>
<p>Parameters for 'tbf':</p>
<p><i>rate U64</i></p>
<p>Bandwidth or rate. These parameters accept a floating point number, possibly followed by either a unit (both SI and IEC units supported), or a float followed by a percent character to specify the rate as a percentage of the device's speed.</p>
<p><i>burst U32</i></p>
<p>Also known as buffer or maxburst. Size of the bucket, in bytes. This is the maximum amount of bytes that tokens can be available for instantaneously. In general, larger shaping rates require a larger buffer. For 10mbit/s on Intel, you need at least 10kbyte buffer if you want to reach your configured rate!</p><p>If your buffer is too small, packets may be dropped because more tokens arrive per timer tick than fit in your bucket. The minimum buffer size can be calculated by dividing the rate by HZ.</p>
<p>Token usage calculations are performed using a table which by default has a resolution of 8 packets. This resolution can be changed by specifying the cell size with the burst. For example, to specify a 6000 byte buffer with a 16 byte cell size, set a burst of 6000/16. You will probably never have to set this. Must be an integral power of 2.</p> <p><i>limit U32</i></p>
<p>Limit is the number of bytes that can be queued waiting for tokens to become available.</p>
<p><i>latency U32</i></p>
<p>specifies the maximum amount of time a packet can sit in the TBF. The latency calculation takes into account the size of the bucket, the rate and possibly the peakrate (if set). The latency and limit are mutually exclusive.</p>
<p>Format: GPtrArray(NMTCQdisc)</p> <p><b>tc.tfilters</b></p>
<p>Array of TC traffic filters. Traffic control can manage the packet content during classification by using filters.</p><p>Each tfilters can be specified by the following attributes:</p>
<p><i>handle HANDLE</i></p>
<p>specifies the tfilters handle. A filter is used by a classful qdisc to determine in which class a packet will be enqueued. It is important to notice that filters reside within qdiscs. Therefore, see qdiscs handle for detailed information.</p>
<p><i>parent HANDLE</i></p>
<p>specifies the handle of the parent qdisc the current qdisc must be attached to.</p>
<p><i>root</i></p>
<p>specifies that the qdisc is attached to the root of device.</p>
<p><i>KIND</i></p>
<p>this is the tfilters kind. NetworkManager currently supports following kinds: mirred, simple. Each filter kind has a different set of actions, described below. There are also some other kinds like matchall, basic, u32 supported by NetworkManager.</p>
<p>Actions for 'mirred':</p>
<p><i>egress bool</i></p>
<p>Define whether the packet should exit from the interface.</p>
<p><i>ingress bool</i></p>
<p>Define whether the packet should come into the interface.</p>
<p><i>mirror bool</i></p>
<p>Define whether the packet should be copied to the destination space.</p>
<p><i>redirect bool</i></p>
<p>Define whether the packet should be moved to the destination space.</p>
<p>Action for 'simple':</p>
<p><i>sdata char[32]</i></p>
<p>The actual string to print.</p>
<p>Format: GPtrArray(NMTCTfilter)</p> <h3>team setting</h3>
<p>Teaming Settings.</p>
<p>Properties:</p>
<p><b>team.config</b></p>
<p>Alias: config</p><p>The JSON configuration for the team network interface. The property should contain raw JSON configuration data suitable for teamd, because the value is passed directly to teamd. If not specified, the default configuration is used. See man teamd.conf for the format details.</p>
<p>Format: string</p> <p><b>team.link-watchers</b></p>
<p>Link watchers configuration for the connection: each link watcher is defined by a dictionary, whose keys depend upon the selected link watcher. Available link watchers are 'ethtool', 'nsna_ping' and 'arp_ping' and it is specified in the dictionary with the key 'name'. Available keys are: ethtool: 'delay-up', 'delay-down', 'init-wait'; nsna_ping: 'init-wait', 'interval', 'missed-max', 'target-host'; arp_ping: all the ones in nsna_ping and 'source-host', 'validate-active', 'validate-inactive', 'send-always'. See teamd.conf man for more details.</p><p>Format: list of team.link-watchers objects</p> <p><b>team.mcast-rejoin-count</b></p>
<p>Corresponds to the teamd mcast_rejoin.count.</p><p>Format: integer</p>
<p>Valid values: -2147483648 - 2147483647</p>
<p>Special values: unset (-1), disabled (0)</p> <p><b>team.mcast-rejoin-interval</b></p>
<p>Corresponds to the teamd mcast_rejoin.interval.</p><p>Format: integer</p>
<p>Valid values: -2147483648 - 2147483647</p>
<p>Special values: unset (-1), default (0)</p> <p><b>team.notify-peers-count</b></p>
<p>Corresponds to the teamd notify_peers.count.</p><p>Format: integer</p>
<p>Valid values: -2147483648 - 2147483647</p>
<p>Special values: unset (-1), disabled (0)</p> <p><b>team.notify-peers-interval</b></p>
<p>Corresponds to the teamd notify_peers.interval.</p><p>Format: integer</p>
<p>Valid values: -2147483648 - 2147483647</p>
<p>Special values: unset (-1), default (0)</p> <p><b>team.runner</b></p>
<p>Corresponds to the teamd runner.name. Permitted values are: &quot;roundrobin&quot;, &quot;broadcast&quot;, &quot;activebackup&quot;, &quot;loadbalance&quot;, &quot;lacp&quot;, &quot;random&quot;.</p><p>Format: string</p>
<p>Valid values: broadcast, roundrobin, random, activebackup, loadbalance, lacp</p> <p><b>team.runner-active</b></p>
<p>Corresponds to the teamd runner.active.</p><p>Format: boolean</p>
<p>Valid values: true/yes/on, false/no/off</p> <p><b>team.runner-agg-select-policy</b></p>
<p>Corresponds to the teamd runner.agg_select_policy.</p><p>Format: string</p>
<p>Valid values: lacp_prio, lacp_prio_stable, bandwidth, count, port_config</p> <p><b>team.runner-fast-rate</b></p>
<p>Corresponds to the teamd runner.fast_rate.</p><p>Format: boolean</p>
<p>Valid values: true/yes/on, false/no/off</p> <p><b>team.runner-hwaddr-policy</b></p>
<p>Corresponds to the teamd runner.hwaddr_policy.</p><p>Format: string</p>
<p>Valid values: same_all, by_active, only_active</p> <p><b>team.runner-min-ports</b></p>
<p>Corresponds to the teamd runner.min_ports.</p><p>Format: integer</p>
<p>Valid values: -2147483648 - 2147483647</p>
<p>Special values: unset (-1), default (1)</p> <p><b>team.runner-sys-prio</b></p>
<p>Corresponds to the teamd runner.sys_prio.</p><p>Format: integer</p>
<p>Valid values: -2147483648 - 2147483647</p>
<p>Special values: unset (-1), default (65535)</p> <p><b>team.runner-tx-balancer</b></p>
<p>Corresponds to the teamd runner.tx_balancer.name.</p><p>Format: string</p>
<p>Valid values: basic</p> <p><b>team.runner-tx-balancer-interval</b></p>
<p>Corresponds to the teamd runner.tx_balancer.interval.</p><p>Format: integer</p>
<p>Valid values: -2147483648 - 2147483647</p>
<p>Special values: unset (-1), default (50)</p> <p><b>team.runner-tx-hash</b></p>
<p>Corresponds to the teamd runner.tx_hash.</p><p>Format: list of strings</p>
<p>Valid values: eth, vlan, ipv4, ipv6, ip, l3, tcp, udp, sctp, l4</p> <h3>team-port setting</h3>
<p>Team Port Settings.</p>
<p>Properties:</p>
<p><b>team-port.config</b></p>
<p>Alias: config</p><p>The JSON configuration for the team port. The property should contain raw JSON configuration data suitable for teamd, because the value is passed directly to teamd. If not specified, the default configuration is used. See man teamd.conf for the format details.</p>
<p>Format: string</p> <p><b>team-port.lacp-key</b></p>
<p>Corresponds to the teamd ports.PORTIFNAME.lacp_key.</p><p>Format: integer</p>
<p>Valid values: -2147483648 - 2147483647</p>
<p>Special values: unset (-1), default (0)</p> <p><b>team-port.lacp-prio</b></p>
<p>Corresponds to the teamd ports.PORTIFNAME.lacp_prio.</p><p>Format: integer</p>
<p>Valid values: -2147483648 - 2147483647</p>
<p>Special values: unset (-1), default (255)</p> <p><b>team-port.link-watchers</b></p>
<p>Link watchers configuration for the connection: each link watcher is defined by a dictionary, whose keys depend upon the selected link watcher. Available link watchers are 'ethtool', 'nsna_ping' and 'arp_ping' and it is specified in the dictionary with the key 'name'. Available keys are: ethtool: 'delay-up', 'delay-down', 'init-wait'; nsna_ping: 'init-wait', 'interval', 'missed-max', 'target-host'; arp_ping: all the ones in nsna_ping and 'source-host', 'validate-active', 'validate-inactive', 'send-always'. See teamd.conf man for more details.</p><p>Format: list of team-port.link-watchers objects</p> <p><b>team-port.prio</b></p>
<p>Corresponds to the teamd ports.PORTIFNAME.prio.</p><p>Format: integer</p>
<p>Valid values: -2147483648 - 2147483647</p>
<p>Special values: unset (0), default (0)</p> <p><b>team-port.queue-id</b></p>
<p>Corresponds to the teamd ports.PORTIFNAME.queue_id. When set to -1 means the parameter is skipped from the json config.</p><p>Format: integer</p>
<p>Valid values: -2147483648 - 2147483647</p>
<p>Special values: unset (-1), default (0)</p> <p><b>team-port.sticky</b></p>
<p>Corresponds to the teamd ports.PORTIFNAME.sticky.</p><p>Format: boolean</p>
<p>Valid values: true/yes/on, false/no/off</p> <h3>tun setting</h3>
<p>Tunnel Settings.</p>
<p>Properties:</p>
<p><b>tun.group</b></p>
<p>Alias: group</p><p>The group ID which will own the device. If set to NULL everyone will be able to use the device.</p>
<p>Format: string</p> <p><b>tun.mode</b></p>
<p>Alias: mode</p><p>The operating mode of the virtual device. Allowed values are &quot;tun&quot; (1) to create a layer 3 device and &quot;tap&quot; (2) to create an Ethernet-like layer 2 one.</p>
<p>Format: choice (NMSettingTunMode)</p>
<p>Valid values: tun (1), tap (2)</p> <p><b>tun.multi-queue</b></p>
<p>Alias: multi-queue</p><p>If the property is set to TRUE, the interface will support multiple file descriptors (queues) to parallelize packet sending or receiving. Otherwise, the interface will only support a single queue.</p>
<p>Format: boolean</p>
<p>Valid values: true/yes/on, false/no/off</p> <p><b>tun.owner</b></p>
<p>Alias: owner</p><p>The user ID which will own the device. If set to NULL everyone will be able to use the device.</p>
<p>Format: string</p> <p><b>tun.pi</b></p>
<p>Alias: pi</p><p>If TRUE the interface will prepend a 4 byte header describing the physical interface to the packets.</p>
<p>Format: boolean</p>
<p>Valid values: true/yes/on, false/no/off</p> <p><b>tun.vnet-hdr</b></p>
<p>Alias: vnet-hdr</p><p>If TRUE the IFF_VNET_HDR the tunnel packets will include a virtio network header.</p>
<p>Format: boolean</p>
<p>Valid values: true/yes/on, false/no/off</p> <h3>vlan setting</h3>
<p>VLAN Settings.</p>
<p>Properties:</p>
<p><b>vlan.egress-priority-map</b></p>
<p>Alias: egress</p><p>For outgoing packets, a list of mappings from Linux SKB priorities to 802.1p priorities. The mapping is given in the format &quot;from:to&quot; where both &quot;from&quot; and &quot;to&quot; are unsigned integers, ie &quot;7:3&quot;.</p>
<p>Format: list of vlan.egress-priority-map objects</p> <p><b>vlan.flags</b></p>
<p>Alias: flags</p><p>One or more flags which control the behavior and features of the VLAN interface. Flags include &quot;reorder-headers&quot; (0x1) (reordering of output packet headers), &quot;gvrp&quot; (0x2) (use of the GVRP protocol), and &quot;loose-binding&quot; (0x4) (loose binding of the interface to its controller device's operating state). &quot;mvrp&quot; (0x8) (use of the MVRP protocol).</p>
<p>The default value of this property is NM_VLAN_FLAG_REORDER_HEADERS, but it used to be 0. To preserve backward compatibility, the default-value in the D-Bus API continues to be 0 and a missing property on D-Bus is still considered as 0.</p>
<p>Format: flags (NMVlanFlags)</p>
<p>Valid values: reorder-headers (0x1), gvrp (0x2), loose-binding (0x4), mvrp (0x8)</p> <p><b>vlan.id</b></p>
<p>Alias: id</p><p>The VLAN identifier that the interface created by this connection should be assigned. The valid range is from 0 to 4094, without the reserved id 4095.</p>
<p>Format: integer</p>
<p>Valid values: 0 - 4095</p> <p><b>vlan.ingress-priority-map</b></p>
<p>Alias: ingress</p><p>For incoming packets, a list of mappings from 802.1p priorities to Linux SKB priorities. The mapping is given in the format &quot;from:to&quot; where both &quot;from&quot; and &quot;to&quot; are unsigned integers, ie &quot;7:3&quot;.</p>
<p>Format: list of vlan.ingress-priority-map objects</p> <p><b>vlan.parent</b></p>
<p>Alias: dev</p><p>If given, specifies the parent interface name or parent connection UUID from which this VLAN interface should be created. If this property is not specified, the connection must contain an &quot;802-3-ethernet&quot; setting with a &quot;mac-address&quot; property.</p>
<p>Format: string</p> <p><b>vlan.protocol</b></p>
<p>Specifies the VLAN protocol to use for encapsulation.</p><p>Supported values are: '802.1Q', '802.1ad'. If not specified the default value is '802.1Q'.</p>
<p>Format: string</p>
<p>Valid values: 802.1Q, 802.1ad</p> <h3>vpn setting</h3>
<p>VPN Settings.</p>
<p>Properties:</p>
<p><b>vpn.data</b></p>
<p>Dictionary of key/value pairs of VPN plugin specific data. Both keys and values must be strings.</p><p>Format: list of key/value options</p> <p><b>vpn.persistent</b></p>
<p>If the VPN service supports persistence, and this property is TRUE, the VPN will attempt to stay connected across link changes and outages, until explicitly disconnected.</p><p>Format: boolean</p>
<p>Valid values: true/yes/on, false/no/off</p> <p><b>vpn.secrets</b></p>
<p>Dictionary of key/value pairs of VPN plugin specific secrets like passwords or private keys. Both keys and values must be strings.</p><p>Format: list of key/value options</p> <p><b>vpn.service-type</b></p>
<p>Alias: vpn-type</p><p>D-Bus service name of the VPN plugin that this setting uses to connect to its network. i.e. org.freedesktop.NetworkManager.vpnc for the vpnc plugin.</p>
<p>Format: string</p> <p><b>vpn.timeout</b></p>
<p>Timeout for the VPN service to establish the connection. Some services may take quite a long time to connect. Value of 0 means a default timeout, which is 60 seconds (unless overridden by vpn.timeout in configuration file). Values greater than zero mean timeout in seconds.</p><p>Format: integer</p>
<p>Valid values: 0 - 4294967295</p> <p><b>vpn.user-name</b></p>
<p>Alias: user</p><p>If the VPN connection requires a user name for authentication, that name should be provided here. If the connection is available to more than one user, and the VPN requires each user to supply a different name, then leave this property empty. If this property is empty, NetworkManager will automatically supply the username of the user which requested the VPN connection.</p>
<p>Format: string</p> <h3>vrf setting</h3>
<p>VRF settings.</p>
<p>Properties:</p>
<p><b>vrf.table</b></p>
<p>Alias: table</p><p>The routing table for this VRF.</p>
<p>Format: integer</p>
<p>Valid values: 0 - 4294967295</p> <h3>vxlan setting</h3>
<p>VXLAN Settings.</p>
<p>Properties:</p>
<p><b>vxlan.ageing</b></p>
<p>Specifies the lifetime in seconds of FDB entries learnt by the kernel.</p><p>Format: integer</p>
<p>Valid values: 0 - 4294967295</p> <p><b>vxlan.destination-port</b></p>
<p>Alias: destination-port</p><p>Specifies the UDP destination port to communicate to the remote VXLAN tunnel endpoint.</p>
<p>Format: integer</p>
<p>Valid values: 0 - 65535</p> <p><b>vxlan.id</b></p>
<p>Alias: id</p><p>Specifies the VXLAN Network Identifier (or VXLAN Segment Identifier) to use.</p>
<p>Format: integer</p>
<p>Valid values: 0 - 16777215</p> <p><b>vxlan.l2-miss</b></p>
<p>Specifies whether netlink LL ADDR miss notifications are generated.</p><p>Format: boolean</p>
<p>Valid values: true/yes/on, false/no/off</p> <p><b>vxlan.l3-miss</b></p>
<p>Specifies whether netlink IP ADDR miss notifications are generated.</p><p>Format: boolean</p>
<p>Valid values: true/yes/on, false/no/off</p> <p><b>vxlan.learning</b></p>
<p>Specifies whether unknown source link layer addresses and IP addresses are entered into the VXLAN device forwarding database.</p><p>Format: boolean</p>
<p>Valid values: true/yes/on, false/no/off</p> <p><b>vxlan.limit</b></p>
<p>Specifies the maximum number of FDB entries. A value of zero means that the kernel will store unlimited entries.</p><p>Format: integer</p>
<p>Valid values: 0 - 4294967295</p> <p><b>vxlan.local</b></p>
<p>Alias: local</p><p>If given, specifies the source IP address to use in outgoing packets.</p>
<p>Format: string</p> <p><b>vxlan.parent</b></p>
<p>Alias: dev</p><p>If given, specifies the parent interface name or parent connection UUID.</p>
<p>Format: string</p> <p><b>vxlan.proxy</b></p>
<p>Specifies whether ARP proxy is turned on.</p><p>Format: boolean</p>
<p>Valid values: true/yes/on, false/no/off</p> <p><b>vxlan.remote</b></p>
<p>Alias: remote</p><p>Specifies the unicast destination IP address to use in outgoing packets when the destination link layer address is not known in the VXLAN device forwarding database, or the multicast IP address to join.</p>
<p>Format: string</p> <p><b>vxlan.rsc</b></p>
<p>Specifies whether route short circuit is turned on.</p><p>Format: boolean</p>
<p>Valid values: true/yes/on, false/no/off</p> <p><b>vxlan.source-port-max</b></p>
<p>Alias: source-port-max</p><p>Specifies the maximum UDP source port to communicate to the remote VXLAN tunnel endpoint.</p>
<p>Format: integer</p>
<p>Valid values: 0 - 65535</p> <p><b>vxlan.source-port-min</b></p>
<p>Alias: source-port-min</p><p>Specifies the minimum UDP source port to communicate to the remote VXLAN tunnel endpoint.</p>
<p>Format: integer</p>
<p>Valid values: 0 - 65535</p> <p><b>vxlan.tos</b></p>
<p>Specifies the TOS value to use in outgoing packets.</p><p>Format: integer</p>
<p>Valid values: 0 - 255</p> <p><b>vxlan.ttl</b></p>
<p>Specifies the time-to-live value to use in outgoing packets.</p><p>Format: integer</p>
<p>Valid values: 0 - 255</p> <h3>wifi-p2p setting</h3>
<p>Wi-Fi P2P Settings.</p>
<p>Properties:</p>
<p><b>wifi-p2p.peer</b></p>
<p>Alias: peer</p><p>The P2P device that should be connected to. Currently, this is the only way to create or join a group.</p>
<p>Format: MAC address</p> <p><b>wifi-p2p.wfd-ies</b></p>
<p>The Wi-Fi Display (WFD) Information Elements (IEs) to set.</p><p>Wi-Fi Display requires a protocol specific information element to be set in certain Wi-Fi frames. These can be specified here for the purpose of establishing a connection. This setting is only useful when implementing a Wi-Fi Display client.</p>
<p>Format: bytes</p> <p><b>wifi-p2p.wps-method</b></p>
<p>Flags indicating which mode of WPS is to be used.</p><p>There's little point in changing the default setting as NetworkManager will automatically determine the best method to use.</p>
<p>Format: flags (NMSettingWirelessSecurityWpsMethod)</p>
<p>Valid values: default (0x0), disabled (0x1), auto (0x2), pbc (0x4), pin (0x8)</p> <h3>wimax setting</h3>
<p>WiMax Settings.</p>
<p>Properties:</p>
<p><b>wimax.mac-address</b></p>
<p>Alias: mac</p><p>If specified, this connection will only apply to the WiMAX device whose MAC address matches. This property does not change the MAC address of the device (known as MAC spoofing).</p>
<p>This property is deprecated since version 1.2. WiMAX is no longer supported.</p>
<p>Format: string</p> <p><b>wimax.network-name</b></p>
<p>Alias: nsp</p><p>Network Service Provider (NSP) name of the WiMAX network this connection should use.</p>
<p>This property is deprecated since version 1.2. WiMAX is no longer supported.</p>
<p>Format: MAC address</p> <h3>802-3-ethernet setting</h3>
<p>Alias: ethernet</p>
<p>Wired Ethernet Settings.</p>
<p>Properties:</p>
<p><b>802-3-ethernet.accept-all-mac-addresses</b></p>
<p>When TRUE, setup the interface to accept packets for all MAC addresses. This is enabling the kernel interface flag IFF_PROMISC. When FALSE, the interface will only accept the packets with the interface destination mac address or broadcast.</p><p>Format: ternary</p>
<p>Valid values: true/yes/on, false/no/off, default/unknown</p> <p><b>802-3-ethernet.auto-negotiate</b></p>
<p>When TRUE, enforce auto-negotiation of speed and duplex mode. If &quot;speed&quot; and &quot;duplex&quot; properties are both specified, only that single mode will be advertised and accepted during the link auto-negotiation process: this works only for BASE-T 802.3 specifications and is useful for enforcing gigabits modes, as in these cases link negotiation is mandatory. When FALSE, &quot;speed&quot; and &quot;duplex&quot; properties should be both set or link configuration will be skipped.</p><p>Format: boolean</p>
<p>Valid values: true/yes/on, false/no/off</p> <p><b>802-3-ethernet.cloned-mac-address</b></p>
<p>Alias: cloned-mac</p><p>If specified, request that the device use this MAC address instead. This is known as MAC cloning or spoofing.</p>
<p>Beside explicitly specifying a MAC address, the special values &quot;preserve&quot;, &quot;permanent&quot;, &quot;random&quot; and &quot;stable&quot; are supported. &quot;preserve&quot; means not to touch the MAC address on activation. &quot;permanent&quot; means to use the permanent hardware address if the device has one (otherwise this is treated as &quot;preserve&quot;). &quot;random&quot; creates a random MAC address on each connect. &quot;stable&quot; creates a hashed MAC address based on connection.stable-id and a machine dependent key.</p>
<p>If unspecified, the value can be overwritten via global defaults, see manual of NetworkManager.conf. If still unspecified, it defaults to &quot;preserve&quot; (older versions of NetworkManager may use a different default value).</p>
<p>On D-Bus, this field is expressed as &quot;assigned-mac-address&quot; or the deprecated &quot;cloned-mac-address&quot;.</p>
<p>Format: MAC address</p>
<p>Special values: preserve, permanent, random, stable</p> <p><b>802-3-ethernet.duplex</b></p>
<p>When a value is set, either &quot;half&quot; or &quot;full&quot;, configures the device to use the specified duplex mode. If &quot;auto-negotiate&quot; is &quot;yes&quot; the specified duplex mode will be the only one advertised during link negotiation: this works only for BASE-T 802.3 specifications and is useful for enforcing gigabits modes, as in these cases link negotiation is mandatory. If the value is unset (the default), the link configuration will be either skipped (if &quot;auto-negotiate&quot; is &quot;no&quot;, the default) or will be auto-negotiated (if &quot;auto-negotiate&quot; is &quot;yes&quot;) and the local device will advertise all the supported duplex modes. Must be set together with the &quot;speed&quot; property if specified. Before specifying a duplex mode be sure your device supports it.</p><p>Format: string</p>
<p>Valid values: half, full</p> <p><b>802-3-ethernet.generate-mac-address-mask</b></p>
<p>With &quot;cloned-mac-address&quot; setting &quot;random&quot; or &quot;stable&quot;, by default all bits of the MAC address are scrambled and a locally-administered, unicast MAC address is created. This property allows one to specify that certain bits are fixed. Note that the least significant bit of the first MAC address will always be unset to create a unicast MAC address.</p><p>If the property is NULL, it is eligible to be overwritten by a default connection setting. If the value is still NULL or an empty string, the default is to create a locally-administered, unicast MAC address.</p>
<p>If the value contains one MAC address, this address is used as mask. The set bits of the mask are to be filled with the current MAC address of the device, while the unset bits are subject to randomization. Setting &quot;FE:FF:FF:00:00:00&quot; means to preserve the OUI of the current MAC address and only randomize the lower 3 bytes using the &quot;random&quot; or &quot;stable&quot; algorithm.</p>
<p>If the value contains one additional MAC address after the mask, this address is used instead of the current MAC address to fill the bits that shall not be randomized. For example, a value of &quot;FE:FF:FF:00:00:00 68:F7:28:00:00:00&quot; will set the OUI of the MAC address to 68:F7:28, while the lower bits are randomized. A value of &quot;02:00:00:00:00:00 00:00:00:00:00:00&quot; will create a fully scrambled globally-administered, burned-in MAC address.</p>
<p>If the value contains more than one additional MAC addresses, one of them is chosen randomly. For example, &quot;02:00:00:00:00:00 00:00:00:00:00:00 02:00:00:00:00:00&quot; will create a fully scrambled MAC address, randomly locally or globally administered.</p>
<p>Format: string</p> <p><b>802-3-ethernet.mac-address</b></p>
<p>Alias: mac</p><p>If specified, this connection will only apply to the Ethernet device whose permanent MAC address matches. This property does not change the MAC address of the device (i.e. MAC spoofing).</p>
<p>Format: MAC address</p> <p><b>802-3-ethernet.mac-address-blacklist</b></p>
<p>If specified, this connection will never apply to the Ethernet device whose permanent MAC address matches an address in the list. Each MAC address is in the standard hex-digits-and-colons notation (00:11:22:33:44:55).</p><p>Format: list of MAC addresses</p> <p><b>802-3-ethernet.mac-address-denylist</b></p>
<p>If specified, this connection will never apply to the Ethernet device whose permanent MAC address matches an address in the list. Each MAC address is in the standard hex-digits-and-colons notation (00:11:22:33:44:55).</p><p>Format: list of MAC addresses</p> <p><b>802-3-ethernet.mtu</b></p>
<p>Alias: mtu</p><p>If non-zero, only transmit packets of the specified size or smaller, breaking larger packets up into multiple Ethernet frames.</p>
<p>Format: integer</p>
<p>Special values: auto</p> <p><b>802-3-ethernet.port</b></p>
<p>Specific port type to use if the device supports multiple attachment methods. One of &quot;tp&quot; (Twisted Pair), &quot;aui&quot; (Attachment Unit Interface), &quot;bnc&quot; (Thin Ethernet) or &quot;mii&quot; (Media Independent Interface). If the device supports only one port type, this setting is ignored.</p><p>Format: read only</p> <p><b>802-3-ethernet.s390-nettype</b></p>
<p>s390 network device type; one of &quot;qeth&quot;, &quot;lcs&quot;, or &quot;ctc&quot;, representing the different types of virtual network devices available on s390 systems.</p><p>Format: string</p>
<p>Valid values: qeth, lcs, ctc</p> <p><b>802-3-ethernet.s390-options</b></p>
<p>Dictionary of key/value pairs of s390-specific device options. Both keys and values must be strings. Allowed keys include &quot;portno&quot;, &quot;layer2&quot;, &quot;portname&quot;, &quot;protocol&quot;, among others. Key names must contain only alphanumeric characters (ie, [a-zA-Z0-9]).</p><p>Currently, NetworkManager itself does nothing with this information. However, s390utils ships a udev rule which parses this information and applies it to the interface.</p>
<p>Format: list of key/value options</p> <p><b>802-3-ethernet.s390-subchannels</b></p>
<p>Identifies specific subchannels that this network device uses for communication with z/VM or s390 host. Like the &quot;mac-address&quot; property for non-z/VM devices, this property can be used to ensure this connection only applies to the network device that uses these subchannels. The list should contain exactly 3 strings, and each string may only be composed of hexadecimal characters and the period (.) character.</p><p>Format: list of 802-3-ethernet.s390-subchannels objects</p> <p><b>802-3-ethernet.speed</b></p>
<p>When a value greater than 0 is set, configures the device to use the specified speed. If &quot;auto-negotiate&quot; is &quot;yes&quot; the specified speed will be the only one advertised during link negotiation: this works only for BASE-T 802.3 specifications and is useful for enforcing gigabit speeds, as in this case link negotiation is mandatory. If the value is unset (0, the default), the link configuration will be either skipped (if &quot;auto-negotiate&quot; is &quot;no&quot;, the default) or will be auto-negotiated (if &quot;auto-negotiate&quot; is &quot;yes&quot;) and the local device will advertise all the supported speeds. In Mbit/s, ie 100 == 100Mbit/s. Must be set together with the &quot;duplex&quot; property when non-zero. Before specifying a speed value be sure your device supports it.</p><p>Format: integer</p>
<p>Valid values: 0 - 4294967295</p> <p><b>802-3-ethernet.wake-on-lan</b></p>
<p>The NMSettingWiredWakeOnLan options to enable. Not all devices support all options. May be any combination of &quot;phy&quot; (0x2), &quot;unicast&quot; (0x4), &quot;multicast&quot; (0x8), &quot;broadcast&quot; (0x10), &quot;arp&quot; (0x20), &quot;magic&quot; (0x40) or the special values &quot;default&quot; (0x1) (to use global settings) and &quot;ignore&quot; (0x8000) (to disable management of Wake-on-LAN in NetworkManager).</p><p>Format: flags (NMSettingWiredWakeOnLan)</p>
<p>Valid values: phy (0x2), unicast (0x4), multicast (0x8), broadcast (0x10), arp (0x20), magic (0x40), default (0x1), ignore (0x8000)</p> <p><b>802-3-ethernet.wake-on-lan-password</b></p>
<p>If specified, the password used with magic-packet-based Wake-on-LAN, represented as an Ethernet MAC address. If NULL, no password will be required.</p><p>Format: MAC address</p> <h3>wireguard setting</h3>
<p>WireGuard Settings.</p>
<p>Properties:</p>
<p><b>wireguard.fwmark</b></p>
<p>The use of fwmark is optional and is by default off. Setting it to 0 disables it. Otherwise, it is a 32-bit fwmark for outgoing packets.</p><p>Note that &quot;ip4-auto-default-route&quot; or &quot;ip6-auto-default-route&quot; enabled, implies to automatically choose a fwmark.</p>
<p>Format: integer</p>
<p>Valid values: 0 - 4294967295</p> <p><b>wireguard.ip4-auto-default-route</b></p>
<p>Whether to enable special handling of the IPv4 default route. If enabled, the IPv4 default route from wireguard.peer-routes will be placed to a dedicated routing-table and two policy routing rules will be added. The fwmark number is also used as routing-table for the default-route, and if fwmark is zero, an unused fwmark/table is chosen automatically. This corresponds to what wg-quick does with Table=auto and what WireGuard calls &quot;Improved Rule-based Routing&quot;.</p><p>Note that for this automatism to work, you usually don't want to set ipv4.gateway, because that will result in a conflicting default route.</p>
<p>Leaving this at the default will enable this option automatically if ipv4.never-default is not set and there are any peers that use a default-route as allowed-ips. Since this automatism only makes sense if you also have a peer with an /0 allowed-ips, it is usually not necessary to enable this explicitly. However, you can disable it if you want to configure your own routing and rules.</p>
<p>Format: ternary</p>
<p>Valid values: true/yes/on, false/no/off, default/unknown</p> <p><b>wireguard.ip6-auto-default-route</b></p>
<p>Like ip4-auto-default-route, but for the IPv6 default route.</p><p>Format: ternary</p>
<p>Valid values: true/yes/on, false/no/off, default/unknown</p> <p><b>wireguard.listen-port</b></p>
<p>The listen-port. If listen-port is not specified, the port will be chosen randomly when the interface comes up.</p><p>Format: integer</p>
<p>Valid values: 0 - 65535</p> <p><b>wireguard.mtu</b></p>
<p>If non-zero, only transmit packets of the specified size or smaller, breaking larger packets up into multiple fragments.</p><p>If zero a default MTU is used. Note that contrary to wg-quick's MTU setting, this does not take into account the current routes at the time of activation.</p>
<p>Format: integer</p>
<p>Special values: auto</p> <p><b>wireguard.peer-routes</b></p>
<p>Whether to automatically add routes for the AllowedIPs ranges of the peers. If TRUE (the default), NetworkManager will automatically add routes in the routing tables according to ipv4.route-table and ipv6.route-table. Usually you want this automatism enabled. If FALSE, no such routes are added automatically. In this case, the user may want to configure static routes in ipv4.routes and ipv6.routes, respectively.</p><p>Note that if the peer's AllowedIPs is &quot;0.0.0.0/0&quot; or &quot;::/0&quot; and the profile's ipv4.never-default or ipv6.never-default setting is enabled, the peer route for this peer won't be added automatically.</p>
<p>Format: boolean</p>
<p>Valid values: true/yes/on, false/no/off</p> <p><b>wireguard.peers</b></p>
<p>A comma-separated list of WireGuard peers. Each peer has the following syntax:</p><p><i>public-key</i> [<i>attribute</i>=<i>value</i> [<i>attribute</i>=<i>value</i>]...]</p>
<p>The public key is required and must be encoded as base64; it can be calculated by running <b>wg pubkey</b> on the private key, and it is usually transmitted out of band to the author of the configuration file.</p>
<p>The supported attributes are:</p>
<p><i>endpoint</i></p>
<p>An endpoint IP or hostname, followed by a colon, and then a port number.</p>

<p><i>allowed-ips</i></p>
<p>A semicolon-separated list of IP (v4 or v6) addresses with CIDR masks from which incoming traffic for this peer is allowed and to which outgoing traffic for this peer is directed</p>
<p><i>persistent-keepalive</i></p>
<p>An interval in seconds, between 1 and 65535, of how often to send an authenticated empty packet to the peer for the purpose of keeping a stateful firewall or NAT mapping valid persistently.</p>
<p><i>preshared-key</i></p>
<p>A base64 preshared key generated by &quot;wg genpsk&quot;. Optional, and may be omitted.</p>
<p><i>preshared-key-flags</i></p>
<p>The secret flags for the preshared-key.</p>
<p>Format: a comma-separated list of WireGuard peers</p> <p><b>wireguard.private-key</b></p>
<p>The 256 bit private-key in base64 encoding.</p><p>Format: string</p> <p><b>wireguard.private-key-flags</b></p>
<p>Flags indicating how to handle the &quot;private-key&quot; property.</p><p>Format: flags (NMSettingSecretFlags)</p>
<p>Valid values: none (0x0), agent-owned (0x1), not-saved (0x2), not-required (0x4)</p> <h3>802-11-wireless setting</h3>
<p>Alias: wifi</p>
<p>Wi-Fi Settings.</p>
<p>Properties:</p>
<p><b>802-11-wireless.ap-isolation</b></p>
<p>Configures AP isolation, which prevents communication between wireless devices connected to this AP. This property can be set to a value different from &quot;default&quot; (-1) only when the interface is configured in AP mode.</p><p>If set to &quot;true&quot; (1), devices are not able to communicate with each other. This increases security because it protects devices against attacks from other clients in the network. At the same time, it prevents devices to access resources on the same wireless networks as file shares, printers, etc.</p>
<p>If set to &quot;false&quot; (0), devices can talk to each other.</p>
<p>When set to &quot;default&quot; (-1), the global default is used; in case the global default is unspecified it is assumed to be &quot;false&quot; (0).</p>
<p>Format: ternary</p>
<p>Valid values: true/yes/on, false/no/off, default/unknown</p> <p><b>802-11-wireless.band</b></p>
<p>802.11 frequency band of the network. One of &quot;a&quot; for 5GHz, &quot;bg&quot; for 2.4GHz or &quot;6GHz&quot;. This will lock associations to the Wi-Fi network to the specific band, i.e. if &quot;a&quot; is specified, the device will not associate with the same network in the 2.4GHz (bg) or 6GHz bands even if the network's settings are compatible. This setting depends on specific driver capability and may not work with all drivers.</p><p>Format: string</p>
<p>Valid values: a, bg, 6GHz</p> <p><b>802-11-wireless.bssid</b></p>
<p>If specified, directs the device to only associate with the given access point. This capability is highly driver dependent and not supported by all devices. Note: this property does not control the BSSID used when creating an Ad-Hoc network and is unlikely to in the future.</p><p>Locking a client profile to a certain BSSID will prevent roaming and also disable background scanning. That can be useful, if there is only one access point for the SSID.</p>
<p>Format: MAC address</p> <p><b>802-11-wireless.channel</b></p>
<p>Wireless channel to use for the Wi-Fi connection. The device will only join (or create for Ad-Hoc networks) a Wi-Fi network on the specified channel. Because channel numbers overlap between bands, this property also requires the &quot;band&quot; property to be set.</p><p>Format: integer</p>
<p>Valid values: 0 - 4294967295</p> <p><b>802-11-wireless.channel-width</b></p>
<p>Specifies width of the wireless channel in Access Point (AP) mode.</p><p>When set to &quot;auto&quot; (0) (the default), the channel width is automatically determined. At the moment, this means that the safest (smallest) width is chosen.</p>
<p>If the value is not &quot;auto&quot; (0), then the 'channel' property must also be set. When using the 2.4GHz band, the width can be at most 40MHz.</p>
<p>This property can be set to a value different from &quot;auto&quot; (0) only when the interface is configured in AP mode.</p>
<p>Format: choice (NMSettingWirelessChannelWidth)</p>
<p>Valid values: auto (0), 20mhz (20), 40mhz (40), 80mhz (80)</p> <p><b>802-11-wireless.cloned-mac-address</b></p>
<p>Alias: cloned-mac</p><p>If specified, request that the device use this MAC address instead. This is known as MAC cloning or spoofing.</p>
<p>Beside explicitly specifying a MAC address, the special values &quot;preserve&quot;, &quot;permanent&quot;, &quot;random&quot;, &quot;stable&quot; and &quot;stable-ssid&quot; are supported. &quot;preserve&quot; means not to touch the MAC address on activation. &quot;permanent&quot; means to use the permanent hardware address of the device. &quot;random&quot; creates a random MAC address on each connect. &quot;stable&quot; creates a hashed MAC address based on connection.stable-id and a machine dependent key. &quot;stable-ssid&quot; creates a hashed MAC address based on the SSID, the same as setting the stable-id to &quot;${NETWORK_SSID}&quot;.</p>
<p>If unspecified, the value can be overwritten via global defaults, see manual of NetworkManager.conf. If still unspecified, it defaults to &quot;preserve&quot; (older versions of NetworkManager may use a different default value).</p>
<p>On D-Bus, this field is expressed as &quot;assigned-mac-address&quot; or the deprecated &quot;cloned-mac-address&quot;.</p>
<p>Format: MAC address</p>
<p>Special values: preserve, permanent, random, stable, stable-ssid</p> <p><b>802-11-wireless.generate-mac-address-mask</b></p>
<p>With &quot;cloned-mac-address&quot; setting &quot;random&quot; or &quot;stable&quot;, by default all bits of the MAC address are scrambled and a locally-administered, unicast MAC address is created. This property allows one to specify that certain bits are fixed. Note that the least significant bit of the first MAC address will always be unset to create a unicast MAC address.</p><p>If the property is NULL, it is eligible to be overwritten by a default connection setting. If the value is still NULL or an empty string, the default is to create a locally-administered, unicast MAC address.</p>
<p>If the value contains one MAC address, this address is used as mask. The set bits of the mask are to be filled with the current MAC address of the device, while the unset bits are subject to randomization. Setting &quot;FE:FF:FF:00:00:00&quot; means to preserve the OUI of the current MAC address and only randomize the lower 3 bytes using the &quot;random&quot; or &quot;stable&quot; algorithm.</p>
<p>If the value contains one additional MAC address after the mask, this address is used instead of the current MAC address to fill the bits that shall not be randomized. For example, a value of &quot;FE:FF:FF:00:00:00 68:F7:28:00:00:00&quot; will set the OUI of the MAC address to 68:F7:28, while the lower bits are randomized. A value of &quot;02:00:00:00:00:00 00:00:00:00:00:00&quot; will create a fully scrambled globally-administered, burned-in MAC address.</p>
<p>If the value contains more than one additional MAC addresses, one of them is chosen randomly. For example, &quot;02:00:00:00:00:00 00:00:00:00:00:00 02:00:00:00:00:00&quot; will create a fully scrambled MAC address, randomly locally or globally administered.</p>
<p>Format: string</p> <p><b>802-11-wireless.hidden</b></p>
<p>If TRUE, indicates that the network is a non-broadcasting network that hides its SSID. This works both in infrastructure and AP mode.</p><p>In infrastructure mode, various workarounds are used for a more reliable discovery of hidden networks, such as probe-scanning the SSID. However, these workarounds expose inherent insecurities with hidden SSID networks, and thus hidden SSID networks should be used with caution.</p>
<p>In AP mode, the created network does not broadcast its SSID.</p>
<p>Note that marking the network as hidden may be a privacy issue for you (in infrastructure mode) or client stations (in AP mode), as the explicit probe-scans are distinctly recognizable on the air.</p>
<p>Format: boolean</p>
<p>Valid values: true/yes/on, false/no/off</p> <p><b>802-11-wireless.mac-address</b></p>
<p>Alias: mac</p><p>If specified, this connection will only apply to the Wi-Fi device whose permanent MAC address matches. This property does not change the MAC address of the device (i.e. MAC spoofing).</p>
<p>Format: MAC address</p> <p><b>802-11-wireless.mac-address-blacklist</b></p>
<p>A list of permanent MAC addresses of Wi-Fi devices to which this connection should never apply. Each MAC address should be given in the standard hex-digits-and-colons notation (eg &quot;00:11:22:33:44:55&quot;).</p><p>Format: list of MAC addresses</p> <p><b>802-11-wireless.mac-address-denylist</b></p>
<p>A list of permanent MAC addresses of Wi-Fi devices to which this connection should never apply. Each MAC address should be given in the standard hex-digits-and-colons notation (eg &quot;00:11:22:33:44:55&quot;).</p><p>Format: list of MAC addresses</p> <p><b>802-11-wireless.mac-address-randomization</b></p>
<p>One of &quot;default&quot; (0) (never randomize unless the user has set a global default to randomize and the supplicant supports randomization), &quot;never&quot; (1) (never randomize the MAC address), or &quot;always&quot; (2) (always randomize the MAC address).</p><p>This property is deprecated since version 1.4. Use the &quot;cloned-mac-address&quot; property instead.</p>
<p>Format: choice (NMSettingMacRandomization)</p>
<p>Valid values: default (0), never (1), always (2)</p> <p><b>802-11-wireless.mode</b></p>
<p>Alias: mode</p><p>Wi-Fi network mode; one of &quot;infrastructure&quot;, &quot;mesh&quot;, &quot;adhoc&quot; or &quot;ap&quot;. If blank, infrastructure is assumed.</p>
<p>Format: string</p>
<p>Valid values: infrastructure, adhoc, ap, mesh</p> <p><b>802-11-wireless.mtu</b></p>
<p>Alias: mtu</p><p>If non-zero, only transmit packets of the specified size or smaller, breaking larger packets up into multiple Ethernet frames.</p>
<p>Format: integer</p>
<p>Special values: auto</p> <p><b>802-11-wireless.powersave</b></p>
<p>One of &quot;disable&quot; (2) (disable Wi-Fi power saving), &quot;enable&quot; (3) (enable Wi-Fi power saving), &quot;ignore&quot; (1) (don't touch currently configure setting) or &quot;default&quot; (0) (use the globally configured value). All other values are reserved.</p><p>Format: choice (NMSettingWirelessPowersave)</p>
<p>Valid values: default (0), ignore (1), disable (2), enable (3)</p> <p><b>802-11-wireless.seen-bssids</b></p>
<p>A list of BSSIDs (each BSSID formatted as a MAC address like &quot;00:11:22:33:44:55&quot;) that have been detected as part of the Wi-Fi network. NetworkManager internally tracks previously seen BSSIDs. The property is only meant for reading and reflects the BSSID list of NetworkManager. The changes you make to this property will not be preserved.</p><p>This is not a regular property that the user would configure. Instead, NetworkManager automatically sets the seen BSSIDs and tracks them internally in &quot;/var/lib/NetworkManager/seen-bssids&quot; file.</p>
<p>Format: read only</p> <p><b>802-11-wireless.ssid</b></p>
<p>Alias: ssid</p><p>SSID of the Wi-Fi network. Must be specified.</p>
<p>Format: string</p> <p><b>802-11-wireless.wake-on-wlan</b></p>
<p>The NMSettingWirelessWakeOnWLan options to enable. Not all devices support all options. May be any combination of &quot;any&quot; (0x2), &quot;disconnect&quot; (0x4), &quot;magic&quot; (0x8), &quot;gtk-rekey-failure&quot; (0x10), &quot;eap-identity-request&quot; (0x20), &quot;4way-handshake&quot; (0x40), &quot;rfkill-release&quot; (0x80), &quot;tcp&quot; (0x100) or the special values &quot;default&quot; (0x1) (to use global settings) and &quot;ignore&quot; (0x8000) (to disable management of Wake-on-LAN in NetworkManager).</p><p>Format: flags (NMSettingWirelessWakeOnWLan)</p>
<p>Valid values: any (0x2), disconnect (0x4), magic (0x8), gtk-rekey-failure (0x10), eap-identity-request (0x20), 4way-handshake (0x40), rfkill-release (0x80), tcp (0x100), all (0x1fe), default (0x1), ignore (0x8000)</p> <h3>802-11-wireless-security setting</h3>
<p>Alias: wifi-sec</p>
<p>Wi-Fi Security Settings.</p>
<p>Properties:</p>
<p><b>802-11-wireless-security.auth-alg</b></p>
<p>When WEP is used (ie, key-mgmt = &quot;none&quot; or &quot;ieee8021x&quot;) indicate the 802.11 authentication algorithm required by the AP here. One of &quot;open&quot; for Open System, &quot;shared&quot; for Shared Key, or &quot;leap&quot; for Cisco LEAP. When using Cisco LEAP (ie, key-mgmt = &quot;ieee8021x&quot; and auth-alg = &quot;leap&quot;) the &quot;leap-username&quot; and &quot;leap-password&quot; properties must be specified.</p><p>Format: string</p>
<p>Valid values: open, shared, leap</p> <p><b>802-11-wireless-security.fils</b></p>
<p>Indicates whether Fast Initial Link Setup (802.11ai) must be enabled for the connection. One of &quot;default&quot; (0) (use global default value), &quot;disable&quot; (1) (disable FILS), &quot;optional&quot; (2) (enable FILS if the supplicant and the access point support it) or &quot;required&quot; (3) (enable FILS and fail if not supported). When set to &quot;default&quot; (0) and no global default is set, FILS will be optionally enabled.</p><p>Format: choice (NMSettingWirelessSecurityFils)</p>
<p>Valid values: default (0), disable (1), optional (2), required (3)</p> <p><b>802-11-wireless-security.group</b></p>
<p>A list of group/broadcast encryption algorithms which prevents connections to Wi-Fi networks that do not utilize one of the algorithms in the list. For maximum compatibility leave this property empty. Each list element may be one of &quot;wep40&quot;, &quot;wep104&quot;, &quot;tkip&quot;, or &quot;ccmp&quot;.</p><p>Format: list of strings</p>
<p>Valid values: wep40, wep104, tkip, ccmp</p> <p><b>802-11-wireless-security.key-mgmt</b></p>
<p>Key management used for the connection. One of &quot;none&quot; (WEP or no password protection), &quot;ieee8021x&quot; (Dynamic WEP), &quot;owe&quot; (Opportunistic Wireless Encryption), &quot;wpa-psk&quot; (WPA2 + WPA3 personal), &quot;sae&quot; (WPA3 personal only), &quot;wpa-eap&quot; (WPA2 + WPA3 enterprise) or &quot;wpa-eap-suite-b-192&quot; (WPA3 enterprise only).</p><p>This property must be set for any Wi-Fi connection that uses security.</p>
<p>Format: string</p>
<p>Valid values: none, ieee8021x, wpa-psk, wpa-eap, wpa-eap-suite-b-192, sae, owe</p> <p><b>802-11-wireless-security.leap-password</b></p>
<p>The login password for legacy LEAP connections (ie, key-mgmt = &quot;ieee8021x&quot; and auth-alg = &quot;leap&quot;).</p><p>Format: string</p> <p><b>802-11-wireless-security.leap-password-flags</b></p>
<p>Flags indicating how to handle the &quot;leap-password&quot; property.</p><p>Format: flags (NMSettingSecretFlags)</p>
<p>Valid values: none (0x0), agent-owned (0x1), not-saved (0x2), not-required (0x4)</p> <p><b>802-11-wireless-security.leap-username</b></p>
<p>The login username for legacy LEAP connections (ie, key-mgmt = &quot;ieee8021x&quot; and auth-alg = &quot;leap&quot;).</p><p>Format: string</p> <p><b>802-11-wireless-security.pairwise</b></p>
<p>A list of pairwise encryption algorithms which prevents connections to Wi-Fi networks that do not utilize one of the algorithms in the list. For maximum compatibility leave this property empty. Each list element may be one of &quot;tkip&quot; or &quot;ccmp&quot;.</p><p>Format: list of strings</p>
<p>Valid values: tkip, ccmp</p> <p><b>802-11-wireless-security.pmf</b></p>
<p>Indicates whether Protected Management Frames (802.11w) must be enabled for the connection. One of &quot;default&quot; (0) (use global default value), &quot;disable&quot; (1) (disable PMF), &quot;optional&quot; (2) (enable PMF if the supplicant and the access point support it) or &quot;required&quot; (3) (enable PMF and fail if not supported). When set to &quot;default&quot; (0) and no global default is set, PMF will be optionally enabled.</p><p>Format: choice (NMSettingWirelessSecurityPmf)</p>
<p>Valid values: default (0), disable (1), optional (2), required (3)</p> <p><b>802-11-wireless-security.proto</b></p>
<p>List of strings specifying the allowed WPA protocol versions to use. Each element may be one &quot;wpa&quot; (allow WPA) or &quot;rsn&quot; (allow WPA2/RSN). If not specified, both WPA and RSN connections are allowed.</p><p>Format: list of strings</p>
<p>Valid values: wpa, rsn</p> <p><b>802-11-wireless-security.psk</b></p>
<p>Pre-Shared-Key for WPA networks. For WPA-PSK, it's either an ASCII passphrase of 8 to 63 characters that is (as specified in the 802.11i standard) hashed to derive the actual key, or the key in form of 64 hexadecimal character. The WPA3-Personal networks use a passphrase of any length for SAE authentication.</p><p>Format: string</p> <p><b>802-11-wireless-security.psk-flags</b></p>
<p>Flags indicating how to handle the &quot;psk&quot; property.</p><p>Format: flags (NMSettingSecretFlags)</p>
<p>Valid values: none (0x0), agent-owned (0x1), not-saved (0x2), not-required (0x4)</p> <p><b>802-11-wireless-security.wep-key-flags</b></p>
<p>Flags indicating how to handle the &quot;wep-key0&quot;, &quot;wep-key1&quot;, &quot;wep-key2&quot;, and &quot;wep-key3&quot; properties.</p><p>Format: flags (NMSettingSecretFlags)</p>
<p>Valid values: none (0x0), agent-owned (0x1), not-saved (0x2), not-required (0x4)</p> <p><b>802-11-wireless-security.wep-key-type</b></p>
<p>Controls the interpretation of WEP keys. Allowed values are &quot;key&quot; (1), in which case the key is either a 10- or 26-character hexadecimal string, or a 5- or 13-character ASCII password; or &quot;passphrase&quot; (2), in which case the passphrase is provided as a string and will be hashed using the de-facto MD5 method to derive the actual WEP key.</p><p>Format: choice (NMWepKeyType)</p>
<p>Valid values: unknown (0), key (1), passphrase (2)</p> <p><b>802-11-wireless-security.wep-key0</b></p>
<p>Index 0 WEP key. This is the WEP key used in most networks. See the &quot;wep-key-type&quot; property for a description of how this key is interpreted.</p><p>Format: string</p> <p><b>802-11-wireless-security.wep-key1</b></p>
<p>Index 1 WEP key. This WEP index is not used by most networks. See the &quot;wep-key-type&quot; property for a description of how this key is interpreted.</p><p>Format: string</p> <p><b>802-11-wireless-security.wep-key2</b></p>
<p>Index 2 WEP key. This WEP index is not used by most networks. See the &quot;wep-key-type&quot; property for a description of how this key is interpreted.</p><p>Format: string</p> <p><b>802-11-wireless-security.wep-key3</b></p>
<p>Index 3 WEP key. This WEP index is not used by most networks. See the &quot;wep-key-type&quot; property for a description of how this key is interpreted.</p><p>Format: string</p> <p><b>802-11-wireless-security.wep-tx-keyidx</b></p>
<p>When static WEP is used (ie, key-mgmt = &quot;none&quot;) and a non-default WEP key index is used by the AP, put that WEP key index here. Valid values are 0 (default key) through 3. Note that some consumer access points (like the Linksys WRT54G) number the keys 1 - 4.</p><p>Format: integer</p>
<p>Valid values: 0 - 3</p> <p><b>802-11-wireless-security.wps-method</b></p>
<p>Flags indicating which mode of WPS is to be used if any.</p><p>There's little point in changing the default setting as NetworkManager will automatically determine whether it's feasible to start WPS enrollment from the Access Point capabilities.</p>
<p>WPS can be disabled by setting this property to a value of 1.</p>
<p>Format: flags (NMSettingWirelessSecurityWpsMethod)</p>
<p>Valid values: default (0x0), disabled (0x1), auto (0x2), pbc (0x4), pin (0x8)</p> <h3>wpan setting</h3>
<p>IEEE 802.15.4 (WPAN) MAC Settings.</p>
<p>Properties:</p>
<p><b>wpan.channel</b></p>
<p>Alias: channel</p><p>IEEE 802.15.4 channel. A positive integer or -1, meaning &quot;do not set, use whatever the device is already set to&quot;.</p>
<p>Format: integer</p>
<p>Valid values: -32768 - 32767</p>
<p>Special values: default (-1)</p> <p><b>wpan.mac-address</b></p>
<p>Alias: mac</p><p>If specified, this connection will only apply to the IEEE 802.15.4 (WPAN) MAC layer device whose permanent MAC address matches.</p>
<p>Format: WPAN MAC address</p> <p><b>wpan.page</b></p>
<p>Alias: page</p><p>IEEE 802.15.4 channel page. A positive integer or -1, meaning &quot;do not set, use whatever the device is already set to&quot;.</p>
<p>Format: integer</p>
<p>Valid values: -32768 - 32767</p>
<p>Special values: default (-1)</p> <p><b>wpan.pan-id</b></p>
<p>Alias: pan-id</p><p>IEEE 802.15.4 Personal Area Network (PAN) identifier.</p>
<p>Format: integer</p>
<p>Valid values: 0 - 65535</p>
<p>Special values: unset (0xffff)</p> <p><b>wpan.short-address</b></p>
<p>Alias: short-addr</p><p>Short IEEE 802.15.4 address to be used within a restricted environment.</p>
<p>Format: integer</p>
<p>Valid values: 0 - 65535</p>
<p>Special values: unset (0xffff)</p> <h3>bond-port setting</h3>
<p>Bond Port Settings.</p>
<p>Properties:</p>
<p><b>bond-port.prio</b></p>
<p>Alias: prio</p><p>The port priority for bond active port re-selection during failover. A higher number means a higher priority in selection. The primary port has the highest priority. This option is only compatible with active-backup, balance-tlb and balance-alb modes.</p>
<p>Format: integer</p>
<p>Valid values: -2147483648 - 2147483647</p> <p><b>bond-port.queue-id</b></p>
<p>Alias: queue-id</p><p>The queue ID of this bond port. The maximum value of queue ID is the number of TX queues currently active in device.</p>
<p>Format: integer</p>
<p>Valid values: 0 - 65535</p> <h3>geneve setting</h3>
<p>GENEVE Settings.</p>
<p>Properties:</p>
<p><b>geneve.destination-port</b></p>
<p>Alias: destination-port</p><p>Specifies the UDP destination port to communicate to the remote GENEVE tunnel endpoint.</p>
<p>Format: integer</p>
<p>Valid values: 0 - 65535</p> <p><b>geneve.df</b></p>
<p>Specifies how the Don't Fragment (DF) flag should be handled in the outer IP header of GENEVE tunnel packets.</p><p>&quot;unset&quot; (0) (0): Don't set the DF flag, packets may be fragmented. &quot;set&quot; (1) (1): Always set the DF flag, packets will not be fragmented. &quot;inherit&quot; (2) (2): Inherit the DF flag from the inner IP header.</p>
<p>Format: choice (NMSettingGeneveDf)</p>
<p>Valid values: unset (0), set (1), inherit (2)</p> <p><b>geneve.id</b></p>
<p>Alias: id</p><p>Specifies the GENEVE Network Identifier (or GENEVE Segment Identifier) to use.</p>
<p>Format: integer</p>
<p>Valid values: 0 - 16777215</p> <p><b>geneve.remote</b></p>
<p>Alias: remote</p><p>Specifies the unicast destination IP address to use in outgoing packets when communicating with the remote GENEVE tunnel endpoint.</p>
<p>Format: string</p> <p><b>geneve.tos</b></p>
<p>Specifies the TOS value to use in outgoing packets. The special value &quot;inherit&quot; (1) means inherit from outer packet.</p><p>Format: integer</p>
<p>Valid values: 0 - 255</p>
<p>Special values: inherit (1)</p> <p><b>geneve.ttl</b></p>
<p>Specifies the time-to-live value to use in outgoing packets. The special value &quot;inherit&quot; (-1) means inherit from outer packet, 0 means auto, 1-255 are fixed values.</p><p>Format: integer</p>
<p>Valid values: -1 - 255</p>
<p>Special values: inherit (-1)</p> <h3>hostname setting</h3>
<p>Hostname settings.</p>
<p>Properties:</p>
<p><b>hostname.from-dhcp</b></p>
<p>Whether the system hostname can be determined from DHCP on this connection.</p><p>When set to &quot;default&quot; (-1), the value from global configuration is used. If the property doesn't have a value in the global configuration, NetworkManager assumes the value to be &quot;true&quot; (1).</p>
<p>Format: ternary</p>
<p>Valid values: true/yes/on, false/no/off, default/unknown</p> <p><b>hostname.from-dns-lookup</b></p>
<p>Whether the system hostname can be determined from reverse DNS lookup of addresses on this device.</p><p>When set to &quot;default&quot; (-1), the value from global configuration is used. If the property doesn't have a value in the global configuration, NetworkManager assumes the value to be &quot;true&quot; (1).</p>
<p>Format: ternary</p>
<p>Valid values: true/yes/on, false/no/off, default/unknown</p> <p><b>hostname.only-from-default</b></p>
<p>If set to &quot;true&quot; (1), NetworkManager attempts to get the hostname via DHCPv4/DHCPv6 or reverse DNS lookup on this device only when the device has the default route for the given address family (IPv4/IPv6).</p><p>If set to &quot;false&quot; (0), the hostname can be set from this device even if it doesn't have the default route.</p>
<p>When set to &quot;default&quot; (-1), the value from global configuration is used. If the property doesn't have a value in the global configuration, NetworkManager assumes the value to be &quot;false&quot; (0).</p>
<p>Format: ternary</p>
<p>Valid values: true/yes/on, false/no/off, default/unknown</p> <p><b>hostname.priority</b></p>
<p>The relative priority of this connection to determine the system hostname. A lower numerical value is better (higher priority). A connection with higher priority is considered before connections with lower priority.</p><p>If the value is zero, it can be overridden by a global value from NetworkManager configuration. If the property doesn't have a value in the global configuration, the value is assumed to be 100.</p>
<p>Negative values have the special effect of excluding other connections with a greater numerical priority value; so in presence of at least one negative priority, only connections with the lowest priority value will be used to determine the hostname.</p>
<p>Format: integer</p>
<p>Valid values: -2147483648 - 2147483647</p> <h3>link setting</h3>
<p>Link settings.</p>
<p>Properties:</p>
<p><b>link.gro-max-size</b></p>
<p>The maximum size of a packet built by the Generic Receive Offload stack for this device. The value must be between 0 and 4294967295. When set to -1, the existing value is preserved.</p><p>Format: integer</p>
<p>Valid values: -1 - 4294967295</p>
<p>Special values: default (-1)</p> <p><b>link.gso-max-segments</b></p>
<p>The maximum segments of a Generic Segment Offload packet the device should accept. The value must be between 0 and 4294967295. When set to -1, the existing value is preserved.</p><p>Format: integer</p>
<p>Valid values: -1 - 4294967295</p>
<p>Special values: default (-1)</p> <p><b>link.gso-max-size</b></p>
<p>The maximum size of a Generic Segment Offload packet the device should accept. The value must be between 0 and 4294967295. When set to -1, the existing value is preserved.</p><p>Format: integer</p>
<p>Valid values: -1 - 4294967295</p>
<p>Special values: default (-1)</p> <p><b>link.tx-queue-length</b></p>
<p>The size of the transmit queue for the device, in number of packets. The value must be between 0 and 4294967295. When set to -1, the existing value is preserved.</p><p>Format: integer</p>
<p>Valid values: -1 - 4294967295</p>
<p>Special values: default (-1)</p> <h3>loopback setting</h3>
<p>Loopback Link Settings.</p>
<p>Properties:</p>
<p><b>loopback.mtu</b></p>
<p>Alias: mtu</p><p>If non-zero, only transmit packets of the specified size or smaller, breaking larger packets up into multiple Ethernet frames.</p>
<p>Format: integer</p>
<p>Special values: auto</p> <h3>prefix-delegation setting</h3>
<p>IPv6 prefix delegation settings.</p>
<p>Properties:</p>
<p><b>prefix-delegation.subnet-id</b></p>
<p>The subnet ID to use on the interface from the prefix delegation received via an upstream interface. Set to a value between 0 and 0xffffffff (2^32 - 1) to indicate a specific subnet ID; or set to -1 to automatically choose an available subnet ID.</p><p>Format: integer</p>
<p>Valid values: -1 - 4294967295</p> <h3>veth setting</h3>
<p>Veth Settings.</p>
<p>Properties:</p>
<p><b>veth.peer</b></p>
<p>Alias: peer</p><p>This property specifies the peer interface name of the veth. This property is mandatory.</p>
<p>Format: string</p> <h3>Secret flag types:</h3>
<p>Each password or secret property in a setting has an associated <i>flags</i> property that describes how to handle that secret. The <i>flags</i> property is a bitfield that contains zero or more of the following values logically OR-ed together.</p>

<p>•0x0 (none) - the system is responsible for providing and storing this secret. This may be required so that secrets are already available before the user logs in. It also commonly means that the secret will be stored in plain text on disk, accessible to root only. For example via the keyfile settings plugin as described in the &quot;PLUGINS&quot; section in <b><a href="/docs/linux/man/5-networkmanager-conf/">NetworkManager.conf</a></b>(5).</p>

<p>•0x1 (agent-owned) - a user-session secret agent is responsible for providing and storing this secret; when it is required, agents will be asked to provide it.</p>

<p>•0x2 (not-saved) - this secret should not be saved but should be requested from the user each time it is required. This flag should be used for One-Time-Pad secrets, PIN codes from hardware tokens, or if the user simply does not want to save the secret.</p>

<p>•0x4 (not-required) - in some situations it cannot be automatically determined that a secret is required or not. This flag hints that the secret is not required and should not be requested from the user.</p> <h2>FILES</h2>
<p>/etc/NetworkManager/system-connections or distro plugin-specific location</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-nmcli/">nmcli</a></b>(1), <b><a href="/docs/linux/man/7-nmcli-examples/">nmcli-examples</a></b>(7), <b><a href="/docs/linux/man/8-networkmanager/">NetworkManager</a></b>(8), <b><a href="/docs/linux/man/5-nm-settings-dbus/">nm-settings-dbus</a></b>(5), <b><a href="/docs/linux/man/5-nm-settings-keyfile/">nm-settings-keyfile</a></b>(5), <b><a href="/docs/linux/man/5-networkmanager-conf/">NetworkManager.conf</a></b>(5)</p>
