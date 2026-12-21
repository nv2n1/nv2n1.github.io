---

title: "networkctl(1)"
name: "networkctl"
section: "1"
letter: "n"
url: "/docs/linux/man/1-networkctl/"
description: "networkctl – Query or modify the status of network links"
---

<p>networkctl – Query or modify the status of network links</p> <h2>SYNOPSIS</h2>
<pre><code>networkctl [OPTIONS...] COMMAND [LINK...]</code></pre><h2>DESCRIPTION</h2>
<p><b>networkctl</b> may be used to query or modify the state of the network links as seen by <b>systemd-networkd</b>. Please refer to <b>systemd-networkd.service</b>(8) for an introduction to the basic concepts, functionality, and configuration syntax.</p> <h2>COMMANDS</h2>
<p>The following commands are understood:</p>
<p><b>list</b> [<i>PATTERN...</i>]</p>
<p>Show a list of existing links and their status. If one or more <i>PATTERN</i>s are specified, only links matching one of them are shown. If no further arguments are specified shows all links, otherwise just the specified links. Produces output similar to:</p> <pre>IDX LINK         TYPE     OPERATIONAL SETUP
  1 lo           loopback carrier     unmanaged
  2 eth0         ether    routable    configured
  3 virbr0       ether    no-carrier  unmanaged
  4 virbr0-nic   ether    off         unmanaged
4 links listed.</pre> <p>The operational status is one of the following:</p>
<p>missing</p>
<p>The device is missing.</p><p>Added in version 245.</p> <p>off</p>
<p>The device is powered down.</p><p>Added in version 240.</p> <p>no-carrier</p>
<p>The device is powered up, but does not yet have a carrier.</p><p>Added in version 240.</p> <p>dormant</p>
<p>The device has a carrier, but is not yet ready for normal traffic.</p><p>Added in version 240.</p> <p>degraded-carrier</p>
<p>One of the bonding or bridge slave network interfaces is in off, no-carrier, or dormant state, and the master interface has no address.</p><p>Added in version 242.</p> <p>carrier</p>
<p>The link has carrier, or for bond or bridge master, all bonding or bridge slave network interfaces are enslaved to the master.</p><p>Added in version 240.</p> <p>degraded</p>
<p>The link has carrier and addresses valid on the local link configured. For bond or bridge master this means that not all slave network interfaces have carrier but at least one does.</p><p>Added in version 240.</p> <p>enslaved</p>
<p>The link has carrier and is enslaved to bond or bridge master network interface.</p><p>Added in version 242.</p> <p>routable</p>
<p>The link has carrier and routable address configured. For bond or bridge master it is not necessary for all slave network interfaces to have carrier, but at least one must.</p><p>Added in version 240.</p> <p>The setup status is one of the following:</p>
<p>pending</p>
<p><b><a href="/docs/linux/man/8-systemd-udevd/">systemd-udevd</a></b>(8) is still processing the link, we do not yet know if we will manage it.</p><p>Added in version 240.</p> <p>initialized</p>
<p><b><a href="/docs/linux/man/8-systemd-udevd/">systemd-udevd</a></b>(8) has processed the link, but we do not yet know if we will manage it.</p><p>Added in version 251.</p> <p>configuring</p>
<p>Configuration for the link is being retrieved or the link is being configured.</p><p>Added in version 240.</p> <p>configured</p>
<p>Link has been configured successfully.</p><p>Added in version 240.</p> <p>unmanaged</p>
<p><b>systemd-networkd</b> is not handling the link.</p><p>Added in version 240.</p> <p>failed</p>
<p><b>systemd-networkd</b> failed to configure the link.</p><p>Added in version 240.</p> <p>linger</p>
<p>The link is gone, but has not yet been dropped by <b>systemd-networkd</b>.</p><p>Added in version 240.</p> <p>Added in version 219.</p> <p><b>status</b> [<i>PATTERN...</i>]</p>
<p>Show information about the specified links: type, state, kernel module driver, hardware and IP address, configured DNS servers, etc. If one or more <i>PATTERN</i>s are specified, only links matching one of them are shown.</p><p>When no links are specified, an overall network status is shown. Also see the option <b>--all</b>.</p>
<p>Produces output similar to:</p>
 <pre>●        State: routable
  Online state: online
       Address: 10.193.76.5 on eth0
                192.168.122.1 on virbr0
                169.254.190.105 on eth0
                fe80::5054:aa:bbbb:cccc on eth0
       Gateway: 10.193.11.1 (CISCO SYSTEMS, INC.) on eth0
           DNS: 8.8.8.8
                8.8.4.4</pre> <p>In the overall network status, the online state depends on the individual online state of all required links. Managed links are required for online by default. In this case, the online state is one of the following:</p>
<p>unknown</p>
<p>All links have unknown online status (i.e. there are no required links).</p><p>Added in version 249.</p> <p>offline</p>
<p>All required links are offline.</p><p>Added in version 249.</p> <p>partial</p>
<p>Some, but not all, required links are online.</p><p>Added in version 249.</p> <p>online</p>
<p>All required links are online.</p><p>Added in version 249.</p> <p>Added in version 219.</p> <p><b>dhcp-lease</b> <i>INTERFACE</i> [<i>CODE</i><i>[</i><i>:FORMAT</i>]] ...</p>
<p>Show the DHCP message of the acquired lease (i.e. the received DHCPACK message). Takes an interface name and optional DHCP option codes. If no option code is specified, both the DHCP message header and all options are shown. If one or more option codes are specified, only the specified options are shown.</p><p>When called with the <b>--json=</b> option, the entire DHCP message is shown in JSON format. In that case, any specified option codes are ignored.</p>
<p>By default, each option is displayed in a human-readable format, depending on the option. For example, DNS server addresses are shown as a list of IP addresses (e.g. &quot;192.0.2.1&quot;), and the lease time is shown as a human-readable duration (e.g. &quot;8h&quot;).</p>
<p>Each option code may optionally be followed by a formatter, separated by a colon (e.g. &quot;42:address&quot;). This can be useful if the default formatting is not appropriate.</p>
<p>The following formatters are supported:</p>
<p><b>auto</b></p>
<p>Use the default formatting.</p>
<p><b>hex</b></p>
<p>Show the raw bytes in hexadecimal, separated by colons.</p>
<p><b>flag</b></p>
<p>Treat the option as having zero-length data and display &quot;yes&quot;.</p>
<p><b>bool</b></p>
<p>Treat the option as a 1-byte boolean and display &quot;yes&quot; or &quot;no&quot;.</p>
<p><b>uint8</b></p>
<p>Treat the option as a 1-byte unsigned integer.</p>
<p><b>uint16</b></p>
<p>Treat the option as a 2-byte unsigned integer.</p>
<p><b>time</b></p>
<p>Treat the option as a 4-byte time value in seconds and display it as a human-readable duration.</p>
<p><b>string</b></p>
<p>Treat the option as a string.</p>
<p><b>address</b></p>
<p>Treat the option as one or more IPv4 addresses and display them in human-readable form.</p>
<p>Produces output similar to:</p>
 <pre>$ networkctl dhcp-lease eth0
Header:
              KEY VALUE
   Hardware Type: ETHER
Hardware Address: 41:42:43:31:32:33
  Client Address: 192.0.2.123
  Server Address: 192.0.2.1
Options:
CODE NAME               DATA
   1 subnet mask        255.255.255.0
   3 router             192.0.2.1
   6 domain name server 192.0.2.1
  12 hostname           test-node
  15 domain name        lan
  28 broadcast address  192.0.2.255
  42 NTP server         192.0.2.11
                        192.0.2.12
  51 lease time         1d
  53 message type       5
  54 server identifier  192.0.2.1
  58 renewal time       11h 5min 38s
  59 rebinding time     20h 5min 38s
 119 domain search      hoge.example.com
                        foo.example.com</pre> <p>Added in version 261.</p> <p><b>lldp</b> [<i>PATTERN...</i>]</p>
<p>Show discovered LLDP (Link Layer Discovery Protocol) neighbors. If one or more <i>PATTERN</i>s are specified only neighbors on those interfaces are shown. Otherwise, shows discovered neighbors on all interfaces. Note that for this feature to work, <i>LLDP=</i> must be turned on for the specific interface, see <b>systemd.network</b>(5) for details.</p><p>Produces output similar to:</p>
 <pre>LINK    SYSTEM-NAME SYSTEM-DESCRIPTION CHASSIS-ID        PORT-ID PORT-DESCRIPTION CAPS
enp0s25 GS1900      -                  00:e0:4c:00:00:00 2       Port #2           ..b........
Capability Flags:
o - Other; p - Repeater;  b - Bridge; w - WLAN Access Point; r - Router;
t - Telephone; d - DOCSIS cable device; a - Station; c - Customer VLAN;
s - Service VLAN, m - Two-port MAC Relay (TPMR)
1 neighbor(s) listed.</pre> <p>Added in version 219.</p> <p><b>label</b></p>
<p>Show numerical address labels that can be used for address selection. This is the same information that <b><a href="/docs/linux/man/8-ip-addrlabel/">ip-addrlabel</a></b>(8) shows. See <b>RFC 3484</b>[1] for a discussion of address labels.</p><p>Produces output similar to:</p>
 <pre>Prefix/Prefixlen                          Label
        ::/0                                  1
    fc00::/7                                  5
    fec0::/10                                11
    2002::/16                                 2
    3ffe::/16                                12
 2001:10::/28                                 7
    2001::/32                                 6
::ffff:0.0.0.0/96                             4
        ::/96                                 3
       ::1/128                                0</pre> <p>Added in version 234.</p> <p><b>delete</b> <i>DEVICE...</i></p>
<p>Deletes virtual netdevs. Takes interface name or index number.</p><p>Added in version 243.</p> <p><b>up</b> <i>DEVICE...</i></p>
<p>Bring devices up. Takes interface name or index number.</p><p>Added in version 246.</p> <p><b>down</b> <i>DEVICE...</i></p>
<p>Bring devices down. Takes interface name or index number.</p><p>Added in version 246.</p> <p><b>renew</b> <i>DEVICE...</i></p>
<p>Renew dynamic configurations e.g. addresses received from DHCP server. Takes interface name or index number.</p><p>Added in version 244.</p> <p><b>forcerenew</b> <i>DEVICE...</i></p>
<p>Send a FORCERENEW message to all connected clients, triggering DHCP reconfiguration. Takes interface name or index number.</p><p>Added in version 246.</p> <p><b>reconfigure</b> <i>DEVICE...</i></p>
<p>Reconfigure network interfaces. Takes interface name or index number. Note that this does not reload .netdev or .network corresponding to the specified interface. So, if you edit config files, it is necessary to call <b>networkctl reload</b> first to apply new settings.</p><p>Added in version 244.</p> <p><b>reload</b></p>
<p>Reload .netdev and .network files.</p><p>If a new or modified .netdev file is found, then the corresponding netdev is created or updated, respectively. Note, if the corresponding interface already exists, then some of new settings may not be applied. E.g., VLAN ID cannot be changed after the interface was created, so changing [VLAN] <i>Id=</i> will not take effect if the matching VLAN interface already exists. To apply such settings, the interfaces need to be removed manually before reload. Also note that even if a .netdev file is removed, <b><a href="/docs/linux/man/8-systemd-networkd/">systemd-networkd</a></b>(8) does not remove the existing netdev corresponding to the file.</p>
<p>If a new, modified, or removed .network file is found, then all interfaces that matched the file are reconfigured.</p>
<p>Added in version 244.</p> <p><b>edit</b> <i>FILE</i>|<i>@DEVICE</i>...</p>
<p>Edit network configuration files, which include .network, .netdev, and .link files. If no network config file matching the given name is found, a new one will be created under /etc/ or /run/, depending on whether <b>--runtime</b> is specified. Specially, if the name is prefixed by &quot;@&quot;, it will be treated as a network interface, and editing will be performed on the network config files associated with it. Additionally, the interface name can be suffixed with &quot;:network&quot; (default), &quot;:link&quot;, or &quot;:netdev&quot;, in order to choose the type of network config to operate on.</p><p>If <b>--drop-in=</b> is specified, edit the drop-in file instead of the main configuration file. Unless <b>--no-reload</b> is specified, <b><a href="/docs/linux/man/8-systemd-networkd/">systemd-networkd</a></b>(8) will be reloaded after the edit of the .network or .netdev files finishes. The same applies for .link files and <b><a href="/docs/linux/man/8-systemd-udevd/">systemd-udevd</a></b>(8). Note that the changed link settings are not automatically applied after reloading. To achieve that, trigger uevents for the corresponding interface. Refer to <b>systemd.link</b>(5) for more information.</p>
<p>If <b>--stdin</b> is specified, the new content will be read from standard input. In this mode, the old content of the file is discarded.</p>
<p>Added in version 254.</p> <p><b>cat</b> [<i>FILE</i>|<i>@DEVICE</i>...]</p>
<p>Show network configuration files. This command honors the &quot;@&quot; prefix in a similar way as <b>edit</b>, with support for an additional suffix &quot;:all&quot; for showing all types of configuration files associated with the interface at once. When no argument is specified, <b>networkd.conf</b>(5) and its drop-in files will be shown.</p><p>Added in version 254.</p> <p><b>mask</b> <i>FILE</i>...</p>
<p>Mask network configuration files, which include .network, .netdev, and .link files. A symlink of the given name will be created under /etc/ or /run/, depending on whether <b>--runtime</b> is specified, that points to /dev/null. If a non-empty config file with the specified name exists under the target directory or a directory with higher priority (e.g. <b>--runtime</b> is used while an existing config resides in /etc/), the operation is aborted.</p><p>This command honors <b>--no-reload</b> in the same way as <b>edit</b>.</p>
<p>Added in version 256.</p> <p><b>unmask</b> <i>FILE</i>...</p>
<p>Unmask network configuration files, i.e. reverting the effect of <b>mask</b>. Note that this command operates regardless of the scope of the directory, i.e. <b>--runtime</b> is of no effect.</p><p>This command honors <b>--no-reload</b> in the same way as <b>edit</b> and <b>mask</b>.</p>
<p>Added in version 256.</p> <p><b>persistent-storage</b> <i>BOOL</i></p>
<p>Notify <b>systemd-networkd.service</b>(8) that the persistent storage for the service is ready. This is called by systemd-networkd-persistent-storage.service. Usually, this command should not be called manually by users or administrators.</p><p>Added in version 256.</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>-a</b> <b>--all</b></p>
<p>Show all links with <b>status</b>.</p><p>Added in version 219.</p> <p><b>-s</b> <b>--stats</b></p>
<p>Show link statistics with <b>status</b>.</p><p>Added in version 243.</p> <p><b>-l</b>, <b>--full</b></p>
<p>Do not ellipsize the output.</p><p>Added in version 245.</p> <p><b>-n</b>, <b>--lines=</b></p>
<p>When used with <b>status</b>, controls the number of journal lines to show, counting from the most recent ones. Takes a positive integer argument. Defaults to 10.</p><p>Added in version 245.</p> <p><b>--drop-in=</b><b></b><i>NAME</i></p>
<p>When used with <b>edit</b>, edit the drop-in file <i>NAME</i> instead of the main configuration file.</p><p>Added in version 254.</p> <p><b>--no-reload</b></p>
<p>When used with <b>edit</b>, <b>mask</b>, or <b>unmask</b>, <b>systemd-networkd.service</b>(8) or <b>systemd-udevd.service</b>(8) will not be reloaded after the operation finishes.</p><p>Added in version 254.</p> <p><b>--runtime</b></p>
<p>When used with <b>edit</b> or <b>mask</b>, operate on the file under /run/ instead of /etc/.</p><p>Added in version 256.</p> <p><b>--stdin</b></p>
<p>When used with <b>edit</b>, the contents of the file will be read from standard input and the editor will not be launched. In this mode, the old contents of the file are automatically replaced. This is useful to &quot;edit&quot; configuration from scripts, especially so that drop-in directories are created and populated in one go.</p><p>Multiple drop-ins may be &quot;edited&quot; in this mode with <b>--drop-in=</b>, and the same contents will be written to all of them. Otherwise, exactly one main configuration file is expected.</p>
<p>Added in version 257.</p> <p><b>--no-ask-password</b></p>
<p>Do not query the user for authentication for privileged operations.</p>
<p><b>--json=</b><b></b><i>MODE</i></p>
<p>Shows output formatted as JSON. Expects one of &quot;short&quot; (for the shortest possible output without any redundant whitespace or line breaks), &quot;pretty&quot; (for a pretty version of the same, with indentation and line breaks) or &quot;off&quot; (to turn off JSON output, the default).</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Print a short help text and exit.</p>
<p><b>--version</b></p>
<p>Print a short version string and exit.</p>
<p><b>--no-legend</b></p>
<p>Do not print the legend, i.e. column headers and the footer with hints.</p>
<p><b>--no-pager</b></p>
<p>Do not pipe output into a pager.</p> <h2>EXIT STATUS</h2>
<p>On success, 0 is returned, a non-zero failure code otherwise.</p> <h2>SEE ALSO</h2>
<p><b>systemd-networkd.service</b>(8), <b>systemd.network</b>(5), <b>systemd.netdev</b>(5), <b><a href="/docs/linux/man/8-ip/">ip</a></b>(8)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>RFC 3484</dd>
</dl>
<p>https://tools.ietf.org/html/rfc3484</p>
