---
title: "networkmanager-dispatcher(8)"
name: "networkmanager-dispatcher"
section: "8"
letter: "n"
url: "/docs/linux/man/8-networkmanager-dispatcher/"
description: "NetworkManager-dispatcher – Dispatch user scripts for NetworkManager"
---

<p>NetworkManager-dispatcher – Dispatch user scripts for NetworkManager</p> <h2>SYNOPSIS</h2>
<pre><code>NetworkManager [OPTIONS...]</code></pre><h2>DESCRIPTION</h2>
<p>NetworkManager-dispatcher service is a D-Bus activated service that runs user provided scripts upon certain changes in NetworkManager.</p>
<p>NetworkManager-dispatcher will execute scripts in the /{etc,usr/lib}/NetworkManager/dispatcher.d directory or subdirectories in alphabetical order in response to network events. Files in /etc take precedence over identically-named files in /usr/lib. Each script should be a regular executable file owned by root. Furthermore, it must not be writable by group or other, and not setuid.</p>
<p>Each script receives two arguments, the first being the interface name of the device an operation just happened on, and second the action. For device actions, the interface is the name of the kernel interface suitable for IP configuration. Thus it is either VPN_IP_IFACE, DEVICE_IP_IFACE, or DEVICE_IFACE, as applicable. For the <i>hostname</i> action the device name is always &quot;none&quot;. For <i>connectivity-change</i> and <i>dns-change</i> it is empty.</p>
<p>The actions are:</p>
<p><i>pre-up</i></p>
<p>The interface is connected to the network but is not yet fully activated. Scripts acting on this event must be placed or symlinked into the /etc/NetworkManager/dispatcher.d/pre-up.d directory, and NetworkManager will wait for script execution to complete before indicating to applications that the interface is fully activated.</p>
<p><i>up</i></p>
<p>The interface has been activated.</p>
<p><i>pre-down</i></p>
<p>The interface will be deactivated but has not yet been disconnected from the network. Scripts acting on this event must be placed or symlinked into the /etc/NetworkManager/dispatcher.d/pre-down.d directory, and NetworkManager will wait for script execution to complete before disconnecting the interface from its network. Note that this event is not emitted for forced disconnections, like when carrier is lost or a wireless signal fades. It is only emitted when there is an opportunity to cleanly handle a network disconnection event.</p>
<p><i>down</i></p>
<p>The interface has been deactivated.</p>
<p><i>vpn-pre-up</i></p>
<p>The VPN is connected to the network but is not yet fully activated. Scripts acting on this event must be placed or symlinked into the /etc/NetworkManager/dispatcher.d/pre-up.d directory, and NetworkManager will wait for script execution to complete before indicating to applications that the VPN is fully activated.</p>
<p><i>vpn-up</i></p>
<p>A VPN connection has been activated.</p>
<p><i>vpn-pre-down</i></p>
<p>The VPN will be deactivated but has not yet been disconnected from the network. Scripts acting on this event must be placed or symlinked into the /etc/NetworkManager/dispatcher.d/pre-down.d directory, and NetworkManager will wait for script execution to complete before disconnecting the VPN from its network. Note that this event is not emitted for forced disconnections, like when the VPN terminates unexpectedly or general connectivity is lost. It is only emitted when there is an opportunity to cleanly handle a VPN disconnection event.</p>
<p><i>vpn-down</i></p>
<p>A VPN connection has been deactivated.</p>
<p><i>hostname</i></p>
<p>The system hostname has been updated. Use <a href="/docs/linux/man/2-gethostname/">gethostname</a>(2) to retrieve it. The interface name (first argument) is empty and no environment variable is set for this action.</p>
<p><i>dhcp4-change</i></p>
<p>The DHCPv4 lease has changed (renewed, rebound, etc).</p>
<p><i>dhcp6-change</i></p>
<p>The DHCPv6 lease has changed (renewed, rebound, etc).</p>
<p><i>connectivity-change</i></p>
<p>The network connectivity state has changed (no connectivity, went online, etc).</p>
<p><i>reapply</i></p>
<p>The connection was reapplied on the device.</p>
<p><i>dns-change</i></p>
<p>The DNS configuration has changed. This action is raised even if NetworkManager is configured to not manage resolv.conf (for example, via dns=none). In such case, the dispatch script can discover the DNS configuration provided by currently active connections by looking at file /run/NetworkManager/resolv.conf</p>
<p><i>device-add</i></p>
<p>This action is called when a connection of type generic has the generic.device-handler property set. The property indicates the name of a dispatcher script to be executed in directory /{etc,usr/lib}/NetworkManager/dispatcher.d/device. Note that differently from other actions, only one script is executed.</p><p>The script needs to perform any action needed to create the device for the generic connection. On successful termination, the script returns zero. Otherwise, it returns a non-zero value to indicate an error. The script can return values to NetworkManager by writing to standard output; each line should contain a key name followed by the equal sign '=' and a key value. The keys understood at the moment are:</p>
<p><i>IFINDEX</i></p>
<p>Indicates the interface index of the interface created by the script. This key is required when the script succeeds; if it is not set, the activation will fail. The key is ignored in case of script failure.</p>
<p><i>ERROR</i></p>
<p>Specifies an error message indicating the cause of the script failure. It is ignored when the script succeeds.</p>
<p>Since the dispatcher service captures stdout for parsing those keys, anything written to stdout will not appear in the dispatcher service journal log. Use stderr if you want to print messages to the journal (for example, for debugging). Only the first 8KiB of stdout are considered and among those, only the first 64 lines; the rest is ignored.</p> <p><i>device-delete</i></p>
<p>This action is the counterpart of device-add and is called to delete the device for a generic connection. All the aspects described for device-add also apply to this action, with the only exception that key <i>IFINDEX</i> is ignored. It is not necessary to delete the kernel link in the handler because NetworkManager already does that; therefore the action is useful for any additional cleanup needed.</p>
<p>The environment contains more information about the interface and the connection. The following variables are available for the use in the dispatcher scripts:</p>
<p><i>NM_DISPATCHER_ACTION</i></p>
<p>The dispatcher action like &quot;up&quot; or &quot;dhcp4-change&quot;, identical to the first command line argument. Since NetworkManager 1.12.0.</p>
<p><i>CONNECTION_UUID</i></p>
<p>The UUID of the connection profile.</p>
<p><i>CONNECTION_ID</i></p>
<p>The name (ID) of the connection profile.</p>
<p><i>CONNECTION_DBUS_PATH</i></p>
<p>The NetworkManager D-Bus path of the connection.</p>
<p><i>CONNECTION_FILENAME</i></p>
<p>The backing file name of the connection profile (if any).</p>
<p><i>CONNECTION_EXTERNAL</i></p>
<p>If &quot;1&quot;, this indicates that the connection describes a network configuration created outside of NetworkManager.</p>
<p><i>DEVICE_IFACE</i></p>
<p>The interface name of the control interface of the device. Depending on the device type, this differs from <i>DEVICE_IP_IFACE</i>. For example for ADSL devices, this could be 'atm0' or for WWAN devices it might be 'ttyUSB0'.</p>
<p><i>DEVICE_IP_IFACE</i></p>
<p>The IP interface name of the device. This is the network interface on which IP addresses and routes will be configured.</p>
<p><i>IP4_ADDRESS_N</i></p>
<p>The IPv4 address in the format &quot;address/prefix gateway&quot;, where N is a number from 0 to (# IPv4 addresses - 1). gateway item in this variable is deprecated, use IP4_GATEWAY instead.</p>
<p><i>IP4_NUM_ADDRESSES</i></p>
<p>The variable contains the number of IPv4 addresses the script may expect.</p>
<p><i>IP4_GATEWAY</i></p>
<p>The gateway IPv4 address in traditional numbers-and-dots notation.</p>
<p><i>IP4_ROUTE_N</i></p>
<p>The IPv4 route in the format &quot;address/prefix next-hop metric&quot;, where N is a number from 0 to (# IPv4 routes - 1).</p>
<p><i>IP4_NUM_ROUTES</i></p>
<p>The variable contains the number of IPv4 routes the script may expect.</p>
<p><i>IP4_NAMESERVERS</i></p>
<p>The variable contains a space-separated list of the DNS servers.</p>
<p><i>IP4_DOMAINS</i></p>
<p>The variable contains a space-separated list of the search domains.</p>
<p><i>DHCP4_&lt;dhcp-option-name&gt;</i></p>
<p>If the connection used DHCP for address configuration, the received DHCP configuration is passed in the environment using standard DHCP option names, prefixed with &quot;DHCP4_&quot;, like &quot;DHCP4_HOST_NAME=foobar&quot;.</p>
<p><i>IP6_&lt;name&gt; and DHCP6_&lt;name&gt;</i></p>
<p>The same variables as for IPv4 are available for IPv6, but the prefixes are IP6_ and DHCP6_ instead.</p>
<p><i>CONNECTIVITY_STATE</i></p>
<p>The network connectivity state, which can take the values defined by the NMConnectivityState type, from the org.freedesktop.NetworkManager D-Bus API: UNKNOWN, NONE, PORTAL, LIMITED or FULL. Note: this variable will only be set for connectivity-change actions.</p>
<p>In case of VPN, VPN_IP_IFACE is set, and IP4_*, IP6_* variables with VPN prefix are exported too, like VPN_IP4_ADDRESS_0, VPN_IP4_NUM_ADDRESSES.</p>
<p>The content of the user setting for the connection being activated is also passed via environment variables. Each key is stored in a variable with name CONNECTION_USER_ concatenated with the encoding of the key name. The encoding works as follows:</p>

<p>•lowercase letters become uppercase</p>

<p>•uppercase letters are prefixed with an underscore</p>

<p>•numbers do not change</p>

<p>•a dot is replaced with a double underscore</p>

<p>•any other character is encoded with an underscore followed by its 3-digit octal representation</p>
<p>For example, key test.foo-Bar2 is stored in a variable named CONNECTION_USER_TEST__FOO_055_BAR2.</p>
<p>Dispatcher scripts are run one at a time, but asynchronously from the main NetworkManager process, and will be killed if they run for too long. If your script might take arbitrarily long to complete, you should spawn a child process and have the parent return immediately. Scripts that are symbolic links pointing inside the /etc/NetworkManager/dispatcher.d/no-wait.d/ directory are run immediately, without waiting for the termination of previous scripts, and in parallel. Also beware that once a script is queued, it will always be run, even if a later event renders it obsolete. (Eg, if an interface goes up, and then back down again quickly, it is possible that one or more &quot;up&quot; scripts will be run after the interface has gone down.)</p> <h2>BUGS</h2>
<p>Please report any bugs you find in NetworkManager at the <b>NetworkManager issue tracker</b>[1].</p> <h2>SEE ALSO</h2>
<p><b>NetworkManager home page</b>[2], <b><a href="/docs/linux/man/8-networkmanager/">NetworkManager</a></b>(8),</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>NetworkManager issue tracker</dd>
</dl>
<p>https://gitlab.freedesktop.org/NetworkManager/NetworkManager/-/issues</p>
<dl> 
<dt> 2.</dt> 
<dd>NetworkManager home page</dd>
</dl>
<p>https://networkmanager.dev</p>
