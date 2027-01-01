---
title: "dhcpcd.conf(5)"
name: "dhcpcd-conf"
section: "5"
letter: "d"
url: "/docs/linux/man/5-dhcpcd-conf/"
description: "dhcpcd.conf – dhcpcd configuration file"
---

<p><code>dhcpcd.conf</code> – dhcpcd configuration file</p> <h2>DESCRIPTION</h2>
<p>Although <code>dhcpcd</code> can do everything from the command line, there are cases where it's just easier to do it once in a configuration file. Most of the options found in dhcpcd(8) can be used here. The first word on the line is the option and the rest of the line is the value. Leading and trailing whitespace for the option and value are trimmed. You can escape characters in the value using the \ character. Comments can be prefixed with the # character. String values should be quoted with the &quot; character.</p>
<p>Here's a list of available options:</p>
<dl> 
<dt><code>allowinterfaces</code> <var>pattern</var></dt> 
<dd>When discovering interfaces, the interface name must match <var>pattern</var> which is a space or comma separated list of patterns passed to <a href="/docs/linux/man/3-fnmatch/">fnmatch</a>(3). If the same interface is matched in <code>denyinterfaces</code> then it is still denied.</dd> 
<dt><code>denyinterfaces</code> <var>pattern</var></dt> 
<dd>When discovering interfaces, the interface name must not match <var>pattern</var> which is a space or comma separated list of patterns passed to <a href="/docs/linux/man/3-fnmatch/">fnmatch</a>(3).</dd> 
<dt><code>anonymous</code></dt> 
<dd>Enables Anonymity Profiles for DHCP, RFC 7844. Any DUID is ignored and ClientID is set to LL only. Then <code>dhcpcd.conf</code> will only <code>allow</code> essential options. Non essential options can be allowed by use of <code>allow</code> or <code>request</code>. The <code>anonymous</code> option <b>should</b> be the last option in the configuration unless you really want to send something which could identify you. <code>dhcpcd</code> will not try and reboot an old lease, it will go straight into DISCOVER/SOLICIT.</dd> 
<dt><code>randomise_hwaddr</code></dt> 
<dd>Forces a hardware address randomisation when the interface is brought up or when the carrier is lost. This is generally used in tandem with the anonymous option.</dd> 
<dt><code>arping</code> <var>address</var> [address]</dt> 
<dd><code>dhcpcd</code> will arping each address in order before attempting DHCP. If an address is found, we will select the replying hardware address as the profile, otherwise the IP address. Example:  <p>interface bge0</p> <p>arping 192.168.0.1</p>  <p># My specific 192.168.0.1 network</p> <p>profile dd:ee:aa:dd:bb:ee</p> <p>static ip_address=192.168.0.10/24</p>  <p># A generic 192.168.0.1 network</p> <p>profile 192.168.0.1</p> <p>static ip_address=192.168.0.98/24</p> </dd> 
<dt><code>authprotocol</code> <var>protocol</var> [<var>algorithm</var> [<var>rdm</var>]]</dt> 
<dd>Authenticate DHCP messages. See the Supported Authentication Protocols section. If <var>protocol</var> is <var>token</var> then <var>algorithm is</var> snd_secretid/rcv_secretid so you can send and receive different tokens.</dd> 
<dt><code>authtoken</code> <var>secretid</var> <var>realm</var> <var>expire</var> <var>key</var></dt> 
<dd>Define a shared key for use in authentication. <var>realm</var> can be &quot;&quot; to for use with the <var>delayed</var> protocol. <var>expire</var> is the date the token expires and should be formatted &quot;yyy-mm-dd HH:MM&quot;. You can use the keyword <var>forever</var> or <var>0</var> which means the token never expires. For the token protocol, <var>secretid</var> needs to be 0 and <var>realm</var> needs to be &quot;&quot;. If <code>dhcpcd</code> has the error <p>dhcp_auth_encode: Invalid argument</p> then it means that <code>dhcpcd</code> could not find the correct authentication token in your configuration.</dd> 
<dt><code>background</code></dt> 
<dd>Fork to the background immediately. This is useful for startup scripts which don't disable link messages for carrier status.</dd> 
<dt><code>blacklist</code> <var>address</var>[/cidr]</dt> 
<dd>Ignores all packets from <var>address</var>[/cidr].</dd> 
<dt><code>whitelist</code> <var>address</var>[/cidr]</dt> 
<dd>Only accept packets from <var>address</var>[/cidr]. <code>blacklist</code> is ignored if <code>whitelist</code> is set.</dd> 
<dt><code>bootp</code></dt> 
<dd>Be a BOOTP client. Basically, this just doesn't send a DHCP Message Type option and will only interact with a BOOTP server. All other DHCP options still work.</dd> 
<dt><code>broadcast</code></dt> 
<dd>Instructs the DHCP server to broadcast replies back to the client. Normally this is only set for non-Ethernet interfaces, such as FireWire and InfiniBand. In most cases, <code>dhcpcd</code> will set this automatically.</dd> 
<dt><code>controlgroup</code> <var>group</var></dt> 
<dd>Members of this user group can control dhcpcd, including but not limited to stopping and starting interfaces.</dd> 
<dt><code>readgroup</code> <var>group</var></dt> 
<dd>Members of this user group can read dhcpcd interface configuration.</dd> 
<dt><code>debug</code></dt> 
<dd>Echo debug messages to the stderr and syslog.</dd> 
<dt><code>dev</code> <var>value</var></dt> 
<dd>Load the <var>value</var> /dev management module. <code>dhcpcd</code> will load the first one found to work, if any.</dd> 
<dt><code>env</code> <var>value</var></dt> 
<dd>Push <var>value</var> to the environment for use in dhcpcd-run-hooks(8). For example, you can force the hostname hook to always set the hostname with <code>env</code> <var>force_hostname=YES</var>. Or set which driver <a href="/docs/linux/man/8-wpa_supplicant/">wpa_supplicant</a>(8) should use with <code>env</code> <var>wpa_supplicant_driver=nl80211</var> <p>If the hostname is set, it will be will set to the FQDN if possible as per RFC 4702, section 3.1. If the FQDN option is missing, <code>dhcpcd</code> will still try and set a FQDN from the hostname and domain options for consistency. To override this, set <code>env</code> <var>hostname_fqdn=[YES|NO|SERVER]</var>. A value of <var>SERVER</var> means just what the server says, don't manipulate it. This could lead to an inconsistent hostname on a DHCPv4 and DHCPv6 network where the DHCPv4 hostname is short and the DHCPv6 has an FQDN. DHCPv6 has no hostname option.</p> </dd> 
<dt><code>clientid</code> <var>string</var></dt> 
<dd>Send the <var>clientid</var>. If the string is of the format 01:02:03 then it is encoded as hex. For interfaces whose hardware address is longer than 8 bytes, or if the <var>clientid</var> is an empty string then <code>dhcpcd</code> sends a default <var>clientid</var> of the hardware family and the hardware address.</dd> 
<dt><code>duid</code> [ll | lt | uuid | value]</dt> 
<dd>Use a DHCP Unique Identifier. If persistent storage is available then a DUID-LLT (link local address + time) is generated, otherwise DUID-LL is generated (link local address). The DUID type can be hinted as an optional parameter if the file /var/lib/dhcpcd/duid does not exist. If not <var>ll</var>, <var>lt</var> or <var>uuid</var> then <var>value</var> will be converted from 00:11:22:33 format. This, plus the IAID will be used as the <code>clientid</code>. The DUID generated will be held in /var/lib/dhcpcd/duid and should not be copied to other hosts. This file also takes precedence over the above rules except for setting a value.</dd> 
<dt><code>iaid</code> <var>iaid</var></dt> 
<dd>Set the Interface Association Identifier to <var>iaid</var>. This option must be used in an <code>interface</code> block. This defaults to the VLANID (prefixed with 0xff) for the interface if set, otherwise the last 4 bytes of the hardware address assigned to the interface. Each instance of this should be unique within the scope of the client and <code>dhcpcd</code> warns if a conflict is detected. If there is a conflict, it is only a problem if the conflicted IAIDs are used on the same network.</dd> 
<dt><code>dhcp</code></dt> 
<dd>Enable DHCP on the interface, on by default.</dd> 
<dt><code>dhcp6</code></dt> 
<dd>Enable DHCPv6 on the interface, on by default.</dd> 
<dt><code>ipv4</code></dt> 
<dd>Enable IPv4 on the interface, on by default.</dd> 
<dt><code>ipv6</code></dt> 
<dd>Enable IPv6 on the interface, on by default.</dd> 
<dt><code>request</code> [<var>address</var>]</dt> 
<dd>Request the <var>address</var> in the DHCP DISCOVER message. There is no guarantee this is the address the DHCP server will actually give. If no <var>address</var> is given then the first address currently assigned to the <var>interface</var> is used.</dd> 
<dt><code>inform</code> [<var>address</var>[<var>/cidr</var>[<var>/broadcast_address</var>]]]</dt> 
<dd>Behaves like <code>request</code> as above, but sends a DHCP INFORM instead of DISCOVER/REQUEST. This does not get a lease as such, just notifies the DHCP server of the <var>address</var> in use. You should also include the optional <var>cidr</var> network number in case the address is not already configured on the interface. <code>dhcpcd</code> remains running and pretends it has an infinite lease. <code>dhcpcd</code> will not de-configure the interface when it exits. If <code>dhcpcd</code> fails to contact a DHCP server then it returns a failure instead of falling back on IPv4LL.</dd> 
<dt><code>inform6</code></dt> 
<dd>Performs a DHCPv6 Information Request. No address is requested or specified, but all other DHCPv6 options are allowed. This is normally performed automatically when an IPv6 Router Advertisement indicates that the client should perform this operation. This option is only needed when <code>dhcpcd</code> is not processing IPv6 RA messages and the need for a DHCPv6 Information Request exists.</dd> 
<dt><code>persistent</code></dt> 
<dd><code>dhcpcd</code> normally de-configures the interface and configuration when it exits. Sometimes, this isn't desirable if, for example, you have root mounted over NFS or SSH clients connect to this host and they need to be notified of the host shutting down. You can use this option to stop this from happening.</dd> 
<dt><code>fallback</code> <var>profile</var></dt> 
<dd>Fall back to using this profile if DHCP fails. This allows you to configure a static profile instead of using ZeroConf.</dd> 
<dt><code>initial_interval</code> <var>seconds</var></dt> 
<dd>Set the initial DHCPv4 retransmission interval to <var>seconds</var>. The minimum value is 1 and the maximum is 4. The default is 4 seconds as per RFC 2131. This option only affects DHCPv4; DHCPv6 retransmission is governed by RFC 8415. See also <code>backoff_cutoff</code> and <code>backoff_jitter</code>.</dd> 
<dt><code>backoff_cutoff</code> <var>seconds</var></dt> 
<dd>Cap the DHCPv4 exponential backoff interval at <var>seconds</var>. The minimum value is 1 and the maximum is 64. The default is 64 seconds as per RFC 2131. If <var>seconds</var> is less than <code>initial_interval</code> it will be raised to match it, since the cutoff is a cap on the exponential growth and must not shrink the initial interval. Setting both <code>initial_interval</code> and <code>backoff_cutoff</code> to 1 effectively disables exponential growth, so retransmissions use only the initial interval plus jitter. This option only affects DHCPv4; DHCPv6 retransmission is governed by RFC 8415. See also <code>initial_interval</code> and <code>backoff_jitter</code>.</dd> 
<dt><code>backoff_jitter</code> <var>milliseconds</var></dt> 
<dd>Set the random jitter applied to each DHCPv4 retransmission interval. The jitter is applied as ± <var>milliseconds</var>. The default is 1000 (±1 second) as per RFC 2131, which is also the maximum. A value of 0 disables jitter, producing deterministic retransmission timing. This option only affects DHCPv4; DHCPv6 retransmission is governed by RFC 8415. See also <code>backoff_cutoff</code> and <code>initial_interval</code>.</dd> 
<dt><code>fallback_time</code> <var>seconds</var></dt> 
<dd>Start fallback after <var>seconds</var>. The default is 5 seconds.</dd> 
<dt><code>hostname</code> <var>name</var></dt> 
<dd>Sends the hostname <var>name</var> to the DHCP server so it can be registered in DNS. If <var>name</var> is an empty string then the current system hostname is sent. If <var>name</var> is a FQDN (i.e., contains a .) then it will be encoded as such.</dd> 
<dt><code>hostname_short</code></dt> 
<dd>Sends the short hostname to the DHCP server instead of the FQDN. This is useful because DHCP servers will not register the FQDN in their DNS if the domain part does not match theirs. <p>Also, see the <code>env</code> option above to control how the hostname is set on the host.</p> </dd> 
<dt><code>ia_na</code> [<var>iaid</var> [/ address]]</dt> 
<dd>Request a DHCPv6 Normal Address for <var>iaid</var>. <var>iaid</var> defaults to the <code>iaid</code> option as described above. You can request more than one ia_na by specifying a unique <var>iaid</var> for each one.</dd> 
<dt><code>ia_ta</code> [<var>iaid</var>]</dt> 
<dd>Request a DHCPv6 Temporary Address for <var>iaid</var>. You can request more than one ia_ta by specifying a unique <var>iaid</var> for each one.</dd> 
<dt><code>ia_pd</code> [<var>iaid</var> [/ <var>prefix /</var> <var>prefix_len</var>] [<var>interface</var> [/ <var>sla_id</var> [/ <var>prefix_len</var> [/ <var>suffix</var>]]]]]</dt> 
<dd>Request a DHCPv6 Delegated Prefix for <var>iaid</var>. This option must be used in an <code>interface</code> block. Unless a <var>sla_id</var> of 0 is assigned with the same resultant prefix length as the delegation, a reject route is installed for the Delegated Prefix to stop unallocated addresses being resolved upstream. If no <var>interface</var> is given then we will assign a prefix to every other interface with a <var>sla_id</var> equivalent to the interface index assigned by the OS. Otherwise addresses are only assigned for each <var>interface</var> and <var>sla_id</var>. To avoid delegating to any interface, use - as the invalid interface name. Each assigned address will have a <var>suffix</var>, defaulting to 1. If the <var>suffix</var> is 0 then a SLAAC address is assigned. You cannot assign a prefix to the requesting interface unless the DHCPv6 server supports the <code>RFC 6603</code> Prefix Exclude Option. <code>dhcpcd</code> has to be running for all the interfaces it is delegating to. A default <var>prefix_len</var> of 64 is assumed, unless the maximum <var>sla_id</var> does not fit. In this case <var>prefix_len</var> is increased to the highest multiple of 8 that can accommodate the <var>sla_id</var>. <var>sla_id</var> is an integer which must be unique inside the <var>iaid</var> and is added to the prefix which must fit inside <var>prefix_len</var> less the length of the delegated prefix. You can specify multiple <var>interface /</var> <var>sla_id /</var> <var>prefix_len</var> per <code>ia_pd</code>, space separated. IPv6RS should be disabled globally when requesting a Prefix Delegation. <p>In the following example eth0 is the externally facing interface to be configured for both IPv4 and IPv6. The DHCPv4 server will provide us with an IPv4 address and a default route. The DHCPv6 server is going to provide us with an IPv6 address, a default route and a /64 subnet to be delegated to the internal interface. The eth1 interface will be automatically configured for IPv6 using the first address (::1) from the delegated prefix. A second prefix is requested and assigned to two other interfaces. rtadvd(8) can be used with an empty configuration file on eth1, eth2 and eth3, to provide automatic IPv6 address configuration for the internal network.</p> <pre>noipv6rs                 # disable routing solicitation
denyinterfaces eth2      # Don't touch eth2 at all
interface eth0
  ipv6rs                 # enable routing solicitation for eth0
  ia_na 1                # request an IPv6 address
  ia_pd 2 eth1/0         # request a PD and assign it to eth1
  ia_pd 3 eth2/1 eth3/2  # req a PD and assign it to eth2 and eth3
  ia_pd 4 -              # request a PD but don't assign it</pre> </dd> 
<dt><code>ipv4only</code></dt> 
<dd>Only configure IPv4.</dd> 
<dt><code>ipv6only</code></dt> 
<dd>Only configure IPv6.</dd> 
<dt><code>fqdn</code> [disable | none | ptr | both]</dt> 
<dd><var>none</var> will not ask the DHCP server to update DNS. <var>ptr</var> just asks the DHCP server to update the PTR record of the host in DNS, whereas <var>both</var> also updates the A record. <var>disable</var> will disable the FQDN option. The default is <var>both</var>. <code>dhcpcd</code> itself never does any DNS updates. <code>dhcpcd</code> encodes the FQDN hostname as specified in <code>RFC 1035</code>.</dd> 
<dt><code>interface</code> <var>interface</var></dt> 
<dd>Subsequent options are only parsed for this <var>interface</var>. Pattern matching is allowed by <a href="/docs/linux/man/3-fnmatch/">fnmatch</a>(3).</dd> 
<dt><code>ipv4ll_time</code> <var>seconds</var></dt> 
<dd>Wait for <var>seconds</var> before starting IPv4LL. The default is 5 seconds.</dd> 
<dt><code>ipv6ra_autoconf</code></dt> 
<dd>Generate SLAAC addresses for each Prefix advertised by an IPv6 Router Advertisement message with the Auto flag set. On by default.</dd> 
<dt><code>ipv6ra_noautoconf</code></dt> 
<dd>Disables the above option.</dd> 
<dt><code>ipv6ra_fork</code></dt> 
<dd>By default, when <code>dhcpcd</code> receives an IPv6 Router Advertisement, <code>dhcpcd</code> will only fork to the background if the RA contains at least one unexpired RDNSS option and a valid prefix or no DHCPv6 instruction. Set this option so to make <code>dhcpcd</code> always fork on a RA.</dd> 
<dt><code>ipv6rs</code></dt> 
<dd>Enables IPv6 Router Advertisement solicitation. This is on by default, but is documented here in the case where it is disabled globally but needs to be enabled for one interface.</dd> 
<dt><code>lastlease</code></dt> 
<dd>If <code>dhcpcd</code> cannot obtain a lease, then try to use the last lease acquired for the interface.</dd> 
<dt><code>lastleaseextend</code></dt> 
<dd>Same as the above, but the lease will be retained even if it expires. <code>dhcpcd</code> will give it up if any other host tries to claim it for their own via ARP. This violates RFC 2131, section 3.7, which states the lease should be dropped once it has expired.</dd> 
<dt><code>leasetime</code> <var>seconds</var></dt> 
<dd>Request DHCP a lease time of <var>seconds</var>. <var>-1</var> represents an infinite lease time. By default <code>dhcpcd</code> does not request any lease time and leaves it in the hands of the DHCP server. It is not possible to request a DHCPv6 lease time as this is not RFC compliant. See RFC 8415 21.4, 21.6, 21.21 and 21.22.</dd> 
<dt><code>link_rcvbuf</code> <var>size</var></dt> 
<dd>Override the size of the link receive buffer from the kernel default. While <code>dhcpcd</code> will recover from link buffer overflows, this may not be desirable on heavily loaded systems.</dd> 
<dt><code>logfile</code> <var>logfile</var></dt> 
<dd>Writes to the specified <var>logfile</var>. <code>dhcpcd</code> still writes to <a href="/docs/linux/man/3-syslog/">syslog</a>(3). The <var>logfile</var> is reopened when <code>dhcpcd</code> receives the <code>SIGUSR2</code> signal.</dd> 
<dt><code>metric</code> <var>metric</var></dt> 
<dd>Metrics are used to prefer an interface over another one, lowest wins. <code>dhcpcd</code> will supply a default metric of 1000 + <a href="/docs/linux/man/3-if_nametoindex/">if_nametoindex</a>(3). This will be offset by 2000 for wireless interfaces, with additional offsets of 1000000 for IPv4LL and 2000000 for roaming interfaces.</dd> 
<dt><code>mudurl</code> <var>url</var></dt> 
<dd>Specifies the URL for a Manufacturer Usage Description (MUD). The description is used by upstream network devices to instantiate any desired access lists. See draft-ietf-opsawg-mud for more information.</dd> 
<dt><code>noalias</code></dt> 
<dd>Any pre-existing IPv4 addresses will be removed from the interface when adding a new IPv4 address.</dd> 
<dt><code>noarp</code></dt> 
<dd>Don't send any ARP requests. This also disables IPv4LL.</dd> 
<dt><code>arp_persistdefence</code></dt> 
<dd>Keep the IP address even if defence fails upon IP Address conflict.</dd> 
<dt><code>noauthrequired</code></dt> 
<dd>Don't require authentication even though we requested it. Also allows FORCERENEW and RECONFIGURE messages without authentication.</dd> 
<dt><code>nodelay</code></dt> 
<dd>Don't delay for an initial randomised time when starting protocols.</dd> 
<dt><code>nodev</code></dt> 
<dd>Don't load /dev management modules.</dd> 
<dt><code>nodhcp</code></dt> 
<dd>Don't start DHCP or listen to DHCP messages. This is only useful when allowing IPv4LL.</dd> 
<dt><code>nodhcp6</code></dt> 
<dd>Don't start DHCPv6 or listen to DHCPv6 messages. Normally DHCPv6 is started by an IPv6 Router Advertisement instruction or configuration.</dd> 
<dt><code>nogateway</code></dt> 
<dd>Don't install any default routes.</dd> 
<dt><code>gateway</code></dt> 
<dd>Install a default route if available (default).</dd> 
<dt><code>nohook</code> <var>script</var></dt> 
<dd>Don't run this hook script. Matches full name, or prefixed with 2 numbers optionally ending with .sh. <p>So to stop <code>dhcpcd</code> from touching your DNS settings or starting wpa_supplicant you would do:-</p> <p>nohook resolv.conf, wpa_supplicant</p> </dd> 
<dt><code>noipv4</code></dt> 
<dd>Don't attempt to configure an IPv4 address.</dd> 
<dt><code>noipv4ll</code></dt> 
<dd>Don't attempt to obtain an IPv4LL address if we failed to get one via DHCP. See <cite>RFC 3927.</cite></dd> 
<dt><code>noipv6</code></dt> 
<dd>Don't solicit or accept IPv6 Router Advertisements and DHCPv6.</dd> 
<dt><code>noipv6rs</code></dt> 
<dd>Don't solicit or accept IPv6 Router Advertisements.</dd> 
<dt><code>nolink</code></dt> 
<dd>Don't receive link messages about carrier status. You should only set this for buggy interface drivers.</dd> 
<dt><code>nosyslog</code></dt> 
<dd>Disable writing to <a href="/docs/linux/man/3-syslog/">syslog</a>(3).</dd> 
<dt><code>noup</code></dt> 
<dd>Don't bring the interface up when in manager mode.</dd> 
<dt><code>option</code> <var>option</var></dt> 
<dd>Requests the <var>option</var> from the server. It can be a variable to be used in dhcpcd-run-hooks(8) or the numerical value. You can specify more <var>option</var>s separated by commas, spaces or more <code>option</code> lines. Prepend dhcp6_ to <var>option</var> to request a DHCPv6 option. If no DHCPv6 options are configured, then DHCPv4 options are mapped to equivalent DHCPv6 options. <p>Prepend nd_ to <var>option</var> to handle ND options.</p> <p>To see a list of options you can use, call <code>dhcpcd</code> with the <code>-V</code>, <code>--variables</code> argument.</p> </dd> 
<dt><code>allow</code> <var>option</var></dt> 
<dd>Opposite of <code>nooption</code>. If there are no <code>allow</code> options then we negate <code>nooption</code> when working out what options we can send and receive. <code>option</code> is always allowed.</dd> 
<dt><code>nooption</code> <var>option</var></dt> 
<dd>Remove the option from the message before it's processed.</dd> 
<dt><code>require</code> <var>option</var></dt> 
<dd>Requires the <var>option</var> to be present in all messages, otherwise the message is ignored. To enforce that <code>dhcpcd</code> only responds to DHCP servers and not BOOTP servers, you can <code>require</code> <var>dhcp_message_type</var>. This isn't an exact science though because a BOOTP server can send DHCP-like options.</dd> 
<dt><code>reject</code> <var>option</var></dt> 
<dd>Reject a message that contains the <var>option</var>. This is useful when you cannot use <code>require</code> to select / de-select BOOTP messages.</dd> 
<dt><code>destination</code> <var>option</var></dt> 
<dd>If <code>dhcpcd.conf</code> detects an address added to a point to point interface (PPP, TUN, etc) then it will set the listed DHCP options to the destination address of the interface.</dd> 
<dt><code>profile</code> <var>name</var></dt> 
<dd>Subsequent options are only parsed for this profile <var>name</var>.</dd> 
<dt><code>quiet</code></dt> 
<dd>Suppress any dhcpcd output to the console, except for errors.</dd> 
<dt><code>reboot</code> <var>seconds</var></dt> 
<dd>Allow <var>reboot</var> seconds before moving to the DISCOVER phase if we have an old lease to use. Allow <var>reboot</var> seconds before starting fallback states from the DISCOVER phase. IPv4LL is started when the first <var>reboot</var> timeout is reached. The default is 5 seconds. A setting of 0 seconds causes <code>dhcpcd.conf</code> to skip the reboot phase and go straight into DISCOVER. This is desirable for mobile users because if you change from network A to network B and they use the same subnet and the address from network A isn't in use on network B, then the DHCP server will remain silent even if authoritative which means <code>dhcpcd</code> will timeout before moving back to the DISCOVER phase. This has no effect on DHCPv6 other than skipping the reboot phase.</dd> 
<dt><code>release</code></dt> 
<dd><code>dhcpcd</code> will release the lease prior to stopping the interface.</dd> 
<dt><code>script</code> <var>script</var></dt> 
<dd>Use <var>script</var> instead of the default /usr/libexec/dhcpcd-run-hooks.</dd> 
<dt><code>request_time</code> <var>seconds</var></dt> 
<dd>Request the lease for <var>seconds</var> before going back to DISCOVER. The default is 180 seconds.</dd> 
<dt><code>ssid</code> <var>ssid</var></dt> 
<dd>Subsequent options are only parsed for this wireless <var>ssid</var>.</dd> 
<dt><code>slaac</code> <code>hwaddr</code> | <code>private</code> | <code>token</code> <var>token</var> [<code>temp</code> | <code>temporary</code>]</dt> 
<dd>Selects the interface identifier used for SLAAC generated IPv6 addresses. If <code>private</code> is used, a RFC 7217 address is generated. If <code>token</code> <var>token</var> is used then the token is combined with the prefix to make the final address. The <code>temporary</code> directive will create a temporary address for the prefix as well.</dd> 
<dt><code>static</code> <var>value</var></dt> 
<dd>Configures a static <var>value</var>. If you set <code>ip_address</code> then <code>dhcpcd</code> will not attempt to obtain a lease and will just use the value for the address with an infinite lease time. If you set an empty value this removes all prior static allocations to the same value. This is useful when using profiles and in the case of <code>ip_address</code> it will remove the static allocation. Note that setting 0.0.0.0 keeps the static allocation but waits for a 3rdparty to configure the address. If you set <code>ip6_address</code>, <code>dhcpcd</code> will continue auto-configuration as normal. <p>Here is an example which configures two static address, overriding the default IPv4 broadcast address, an IPv4 router, DNS and disables IPv6 auto-configuration. You could also use the <code>inform6</code> command here if you wished to obtain more information via DHCPv6. For IPv4, you should use the <code>inform</code> <var>ipaddress</var> option instead of setting a static address.</p> <p>interface eth0</p> <p>noipv6rs</p> <p>static ip_address=192.168.0.10/24</p> <p>static broadcast_address=192.168.0.63</p> <p>static ip6_address=fd51:42f8:caae:d92e::ff/64</p> <p>static routers=192.168.0.1</p> <p>static domain_name_servers=192.168.0.1 fd51:42f8:caae:d92e::1</p> <p>Here is an example for PPP which gives the destination a default route. It uses the special <var>destination</var> keyword to insert the destination address into the value.</p> <p>interface ppp0</p> <p>static ip_address=0.0.0.0</p> <p>destination routers</p> </dd> 
<dt><code>timeout</code> <var>seconds</var></dt> 
<dd>Time out after <var>seconds</var>, instead of the default 30. A setting of 0 <var>seconds</var> causes <code>dhcpcd</code> to wait forever to get a lease. If <code>dhcpcd</code> is working on a single interface then <code>dhcpcd</code> will exit when a timeout occurs, otherwise <code>dhcpcd</code> will fork into the background. If using IPv4LL then <code>dhcpcd</code> start the IPv4LL process after the timeout and then wait a little longer before really timing out.</dd> 
<dt><code>userclass</code> <var>string</var></dt> 
<dd>Tag the DHCPv4 message with the userclass. You can specify more than one.</dd> 
<dt><code>msuserclass</code> <var>string</var></dt> 
<dd>Tag the DHCPv4 mesasge with the Microsoft userclass. Unlike the <code>userclass</code> option, this one can only be added once. It should only be used for Microsoft DHCP servers and the <code>vendorclassid</code> should be set to &quot;MSFT 98&quot; or &quot;MSFT 5.0&quot;. This option is not RFC compliant.</dd> 
<dt><code>vendor</code> <var>code</var>,<var>value</var></dt> 
<dd>Add an encapsulated vendor-specific information option (DHCP Option 43). <var>code</var> should be between 1 and 254 inclusive. To add a raw vendor string, omit <var>code</var> but keep the comma. Examples. <p>Set the vendor option 01 with an IP address.</p> <p>vendor 01,192.168.0.2</p> Set the vendor option 02 with a hex code. <p>vendor 02,01:02:03:04:05</p> Set the vendor option 03 with an IP address as a string. <p>vendor 03,\&quot;192.168.0.2\&quot;</p> Set un-encapsulated vendor option to hello world. <p>vendor ,&quot;hello world&quot;</p> </dd> 
<dt><code>vsio</code> <var>en</var> <var>code,</var><var>value</var></dt> 
<dd>Add an encapsulated vendor-specific information option (DHCP Option 125) with IANA assigned Enterprise Number <var>en</var> proceeding with the <var>code</var> which should be between 1 and 255 inclusive, and the <var>value</var> after the comma. Examples: <p>Set the vsio for enterprise number 155 option 01 with an IPv4 address.</p> <p>vsio 155 01,192.168.1.1</p> Set the vsio for enterprise number 155 option 02 with a string. <p>vsio 155 02,&quot;hello world&quot;</p> Set the vsio for enterprise number 255 option 01 with a hex code. <p>vsio 255 01,01:02:03:04:05</p> </dd> 
<dt><code>vsio6</code> <var>en</var> <var>code,</var><var>value</var></dt> 
<dd>Add an encapsulated vendor-specific information option (DHCPv6 Option 17) with IANA assigned Enterprise Number <var>en</var> proceeding with the <var>code</var> which should be between 1 and 65535 inclusive, and the <var>value</var> after the comma. Examples: <p>Set the vsio for enterprise number 155 option 01 with an IPv6 address.</p> <p>vsio6 155 01,2001:0db8:85a3:0000:0000:8a2e:0370:7334</p> Set the vsio for enterprise number 155 option 02 with a string. <p>vsio6 155 02,&quot;hello world&quot;</p> Set the vsio for enterprise number 255 option 01 with a hex code. <p>vsio6 255 01,01:02:03:04:05</p> </dd> 
<dt><code>vendorclassid</code> <var>string</var></dt> 
<dd>Set the DHCP Vendor Class. DHCPv6 has its own option as shown below. The default is dhcpcd-&lt;version&gt;:&lt;os&gt;:&lt;machine&gt;:&lt;platform&gt;. For example <p>dhcpcd-5.5.6:NetBSD-6.99.5:i386:i386</p> If not set then none is sent. Some badly configured DHCP servers reject unknown vendorclassids. To work around it, try and impersonate Windows by using the MSFT vendorclassid.</dd> 
<dt><code>vendclass</code> <var>en</var> <var>data</var></dt> 
<dd>Add the DHCPv6 Vendor Indetifying Vendor Class with the IANA assigned Enterprise Number <var>en</var> with the <var>data</var>. This option can be set more than once to add more data, but the behaviour, as per RFC 3925 is undefined if the Enterprise Number differs.</dd> 
<dt><code>waitip</code> [4 | 6]</dt> 
<dd>Wait for an address to be assigned before forking to the background. 4 means wait for an IPv4 address to be assigned. 6 means wait for an IPv6 address to be assigned. If no argument is given, <code>dhcpcd.conf</code> will wait for any address protocol to be assigned. It is possible to wait for more than one address protocol and <code>dhcpcd.conf</code> will only fork to the background when all waiting conditions are satisfied.</dd> 
<dt><code>xidhwaddr</code></dt> 
<dd>Use the last four bytes of the hardware address as the DHCP xid instead of a randomly generated number.</dd>
</dl> <h3>Defining new options</h3>
<p>DHCP, ND and DHCPv6 allow for the use of custom options, and RFC 3925 vendor options for DHCP can also be supplied. Each option needs to be started with the <code>define</code>, <code>definend</code>, <code>define6</code> or <code>vendopt</code> directive. This can optionally be followed by both <code>embed</code> or <code>encap</code> options. Both can be specified more than once and <code>embed</code> must come before <code>encap</code>.</p>
<dl> 
<dt><code>define</code> <var>code</var> <var>type</var> <var>variable</var></dt> 
<dd>Defines the DHCP option <var>code</var> of <var>type</var> with a name of <var>variable</var> exported to dhcpcd-run-hooks(8).</dd> 
<dt><code>definend</code> <var>code</var> <var>type</var> <var>variable</var></dt> 
<dd>Defines the ND option <var>code</var> of <var>type</var> with a name of <var>variable</var> exported to dhcpcd-run-hooks(8), with a prefix of <var>nd_</var>.</dd> 
<dt><code>define6</code> <var>code</var> <var>type</var> <var>variable</var></dt> 
<dd>Defines the DHCPv6 option <var>code</var> of <var>type</var> with a name of <var>variable</var> exported to dhcpcd-run-hooks(8), with a prefix of <var>dhcp6_</var>.</dd> 
<dt><code>vendopt</code> <var>code</var> <var>type</var> <var>variable</var></dt> 
<dd>Defines the Vendor-Identifying Vendor Options. The <var>code</var> is the IANA Enterprise Number which will uniquely describe the encapsulated options. <var>type</var> is normally <var>encap</var>. <var>variable</var> names the Vendor option to be exported.</dd> 
<dt><code>embed</code> <var>type</var> <var>variable</var></dt> 
<dd>Defines an embedded variable within the defined option. The length is determined by the <var>type</var>. If the <var>variable</var> is not the same as defined in the parent option, it is prefixed with the parent <var>variable</var> first with an underscore. If the <var>variable</var> has the name of <var>reserved</var> then it is not processed.</dd> 
<dt><code>encap</code> <var>code</var> <var>type</var> <var>variable</var></dt> 
<dd>Defines an encapsulated variable within the defined option. The length is determined by the <var>type</var>. If the <var>variable</var> is not the same as defined in the parent option, it is prefixed with the parent <var>variable</var> first with an underscore.</dd>
</dl> <h3>Type prefix</h3>
<p>These keywords come before the type itself, to describe it more fully. You can use more than one, but they must appear in the order listed below.</p>
<dl> 
<dt><code>request</code></dt> 
<dd>Requests the option by default without having to be specified in user configuration.</dd> 
<dt><code>norequest</code></dt> 
<dd>This option cannot be requested, regardless of user configuration.</dd> 
<dt><code>optional</code></dt> 
<dd>This option is optional. Only makes sense for embedded options like the client FQDN option, where the FQDN string itself is optional.</dd> 
<dt><code>index</code></dt> 
<dd>The option can appear more than once and will be indexed.</dd> 
<dt><code>array</code></dt> 
<dd>The option data is split into a space separated array, each element being the same type.</dd> 
<dt><code>truncated</code></dt> 
<dd>The option might truncated from its normal length. The end of the normal size is zero padded on expansion. Currently this is only supported for ip6address where it's a prefix.</dd>
</dl> <h3>Types to define</h3>
<p>The type directly affects the length of data consumed inside the option. Any remaining data is normally discarded. Lengths can be specified for string and binhex types, but this is generally with other data embedded afterwards in the same option.</p>
<dl> 
<dt><code>ipaddress</code></dt> 
<dd>An IPv4 address, 4 bytes.</dd> 
<dt><code>ip6address</code></dt> 
<dd>An IPv6 address, 16 bytes.</dd> 
<dt><code>string</code> [: <code>length</code>]</dt> 
<dd>A NVT ASCII string of printable characters.</dd> 
<dt><code>byte</code></dt> 
<dd>A byte.</dd> 
<dt><code>bitflags</code>: <code>flags</code></dt> 
<dd>A byte represented as a string of flags, most significant bit first. For example, using ABCDEFGH then A would equal 10000000, B 01000000, C 00100000, etc. If the bit is not set, the flag is not printed. A flag of 0 is not printed even if the bit position is set. This is to allow reservation of the first bits while assigning the last bits. A flag of 1 prints the bit set or unset.</dd> 
<dt><code>int16</code></dt> 
<dd>A signed 16bit integer, 2 bytes.</dd> 
<dt><code>uint16</code></dt> 
<dd>An unsigned 16bit integer, 2 bytes.</dd> 
<dt><code>int32</code></dt> 
<dd>A signed 32bit integer, 4 bytes.</dd> 
<dt><code>uint32</code></dt> 
<dd>An unsigned 32bit integer, 4 bytes.</dd> 
<dt><code>flag</code></dt> 
<dd>A fixed value (1) to indicate that the option is present, 0 bytes.</dd> 
<dt><code>domain</code></dt> 
<dd>An RFC 3397 encoded string.</dd> 
<dt><code>dname</code></dt> 
<dd>An RFC 1035 validated string.</dd> 
<dt><code>uri</code></dt> 
<dd>If an array then the first two bytes are the URI length inside the option data. Otherwise, the whole option data is the URI. As a space is not allowed in the URI encoding, the URIs are space separated.</dd> 
<dt><code>binhex</code> [: <code>length</code>]</dt> 
<dd>Binary data expressed as hexadecimal.</dd> 
<dt><code>embed</code></dt> 
<dd>Contains embedded options (implies encap as well).</dd> 
<dt><code>encap</code></dt> 
<dd>Contains encapsulated options (implies embed as well).</dd> 
<dt><code>option</code></dt> 
<dd>References an option from the global definition.</dd>
</dl> <h3>Example definition</h3>
<p># DHCP option 81, Fully Qualified Domain Name, RFC 4702</p>
<p>define 81 embed fqdn</p>
<p>embed byte flags</p>
<p>embed byte rcode1</p>
<p>embed byte rcode2</p>
<p>embed domain fqdn</p>

<p># DHCP option 125, Vendor Specific Information Option, RFC 3925</p>
<p>define 125 encap vsio</p>
<p>embed uint32 enterprise_number</p>
<p># Options defined for the enterprise number</p>
<p>encap 1 ipaddress ipaddress</p> <h3>Supported Authentication Protocols</h3>
<dl> 
<dt><code>token</code></dt> 
<dd>Sends a plain text token the server expects and matches a token sent by the server. The tokens do not have to be the same. If unspecified, the token with a <var>secretid</var> of 0 will be used in sending messages and validating received messages.</dd> 
<dt><code>delayedrealm</code></dt> 
<dd>Delayed Authentication. <code>dhcpcd</code> will send an authentication option with no key or MAC. The server will see this option, and select a key for <code>dhcpcd.conf</code>, writing the <var>realm</var> and <var>secretid</var> in it. <code>dhcpcd</code> will then look for an unexpired token with a matching <var>realm</var> and <var>secretid</var>. This token is used to authenticate all other messages.</dd> 
<dt><code>delayed</code></dt> 
<dd>Same as above, but without a realm.</dd>
</dl> <h3>Supported Authentication Algorithms</h3>
<p>If none specified, <code>hmac-md5</code> is the default.</p>
<dl> 
<dt><code>hmac-md5</code></dt> <dd style="width: auto;"> </dd>
</dl> <h3>Supported Replay Detection Mechanisms</h3>
<p>If none specified, <code>monotonic</code> is the default. If this is changed from what was previously used, or the means of calculating or storing it is broken, then the DHCP server will probably have to have its notion of the client's Replay Detection Value reset.</p>
<dl> 
<dt><code>monocounter</code></dt> 
<dd>Read the number in the file /var/lib/dhcpcd/dhcpcd-rdm.monotonic and add one to it.</dd> 
<dt><code>monotime</code></dt> 
<dd>Create an NTP timestamp from the system time.</dd> 
<dt><code>monotonic</code></dt> 
<dd>Same as <code>monotime</code>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-fnmatch/">fnmatch</a>(3), <a href="/docs/linux/man/3-if_nametoindex/">if_nametoindex</a>(3), dhcpcd(8), dhcpcd-run-hooks(8)</p> <h2>AUTHORS</h2>
<p>Roy Marples &lt;<a href="mailto:roy@marples.name">roy@marples.name</a>&gt;</p> <h2>BUGS</h2>
<p>Please report them to <a href="https://roy.marples.name/projects/dhcpcd">https://roy.marples.name/projects/dhcpcd</a></p>
