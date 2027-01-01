---

title: "firewalld(1)"
name: "firewalld"
section: "1"
letter: "f"
url: "/docs/linux/man/1-firewalld/"
description: "firewalld – Dynamic Firewall Manager"
---

<p>firewalld – Dynamic Firewall Manager</p> <h2>SYNOPSIS</h2>
<pre><code>firewalld [OPTIONS...]</code></pre><h2>DESCRIPTION</h2>
<p>firewalld provides a dynamically managed firewall with support for network/firewall zones to define the trust level of network connections or interfaces. It has support for IPv4, IPv6 firewall settings and for ethernet bridges and has a separation of runtime and permanent configuration options. It also supports an interface for services or applications to add firewall rules directly.</p> <h2>OPTIONS</h2>
<p>These are the command line options of firewalld:</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Prints a short help text and exits.</p>
<p><b>--default-config</b></p>
<p>Path to firewalld default configuration. This usually defaults to <i>/usr/lib/firewalld</i>.</p>
<p><b>--debug</b>[=<i>level</i>]</p>
<p>Set the debug level for firewalld to <i>level</i>. The range of the debug level is 1 (lowest level) to 10 (highest level). The debug output will be written to the firewalld log file specified by --log-file.</p>
<p><b>--debug-gc</b></p>
<p>Print garbage collector leak information. The collector runs every 10 seconds and if there are leaks, it prints information about the leaks.</p>
<p><b>--log-target</b></p>
<p>Define the output target to which log messages are written. In mixed mode, Firewalld writes info-level log messages to syslog. Debug messages are written to a file (see the --log-file parameter). Info messages also go to stdout and stderr. The syslog, file or console modes write all messages to the one configured target only.</p>
<p><b>--log-file</b></p>
<p>Define the file where debug messages are written to. The default file is <i>/var/log/firewalld</i>.</p>
<p><b>--nofork</b></p>
<p>Turn off daemon forking. Force firewalld to run as a foreground process instead of as a daemon in the background.</p>
<p><b>--nopid</b></p>
<p>Disable writing pid file. By default the program will write a pid file. If the program is invoked with this option it will not check for an existing server process.</p>
<p><b>--system-config</b></p>
<p>Path to firewalld system (user) configuration. This usually defaults to <i>/etc/firewalld</i>.</p> <h2>CONCEPTS</h2>
<p>firewalld has a D-Bus interface for firewall configuration of services and applications. It also has a command line client for the user. Services or applications already using D-Bus can request changes to the firewall with the D-Bus interface directly. For more information on the firewalld D-Bus interface, please have a look at <b><a href="/docs/linux/man/5-firewalld-dbus/">firewalld.dbus</a></b>(5).</p>
<p>firewalld provides support for zones, predefined services and ICMP types and has a separation of runtime and permanent configuration options. Permanent configuration is loaded from XML files in <i>/usr/lib/firewalld</i> (<b>--default-config</b>) or <i>/etc/firewalld</i> (<b>--system-config</b>) (see the section called “DIRECTORIES”).</p>
<p>If NetworkManager is not in use and firewalld gets started after the network is already up, the connections and manually created interfaces are not bound to the zone specified in the ifcfg file. The interfaces will automatically be handled by the default zone. firewalld will also not get notified about network device renames. All this also applies to interfaces that are not controlled by NetworkManager if <i>NM_CONTROLLED=no</i> is set.</p>
<p>You can add these interfaces to a zone with <b>firewall-cmd [--permanent] --zone=</b><b></b><i>zone</i><b> --add-interface=</b><b></b><i>interface</i>. If there is a /etc/sysconfig/network-scripts/ifcfg-<i>interface</i> file, firewalld tries to change the ZONE=<i>zone</i> setting in this file.</p>
<p>If firewalld gets reloaded, it will restore the interface bindings that were in place before reloading to keep interface bindings stable in the case of NetworkManager uncontrolled interfaces. This mechanism is not possible in the case of a firewalld service restart.</p>
<p>It is essential to keep the ZONE= setting in the ifcfg file consistent to the binding in firewalld in the case of NetworkManager uncontrolled interfaces.</p> <h3>Zones</h3>
<p>A network or firewall zone defines the trust level of the interface used for a connection. There are several pre-defined zones provided by firewalld. Zone configuration options and generic information about zones are described in <b><a href="/docs/linux/man/5-firewalld-zone/">firewalld.zone</a></b>(5)</p> <h3>Services</h3>
<p>A service can be a list of local ports, protocols and destinations and additionally also a list of firewall helper modules automatically loaded if a service is enabled. Service configuration options and generic information about services are described in <b><a href="/docs/linux/man/5-firewalld-service/">firewalld.service</a></b>(5). The use of predefined services makes it easier for the user to enable and disable access to a service.</p> <h3>ICMP types</h3>
<p>The Internet Control Message Protocol (ICMP) is used to exchange information and also error messages in the Internet Protocol (IP). ICMP types can be used in firewalld to limit the exchange of these messages. For more information, please have a look at <b><a href="/docs/linux/man/5-firewalld-icmptype/">firewalld.icmptype</a></b>(5).</p> <h3>Runtime configuration</h3>
<p>Runtime configuration is the actual active configuration and is not permanent. After reload/restart of the service or a system reboot, runtime settings will be gone if they haven't been also in permanent configuration.</p> <h3>Permanent configuration</h3>
<p>The permanent configuration is stored in config files and will be loaded and become new runtime configuration with every machine boot or service reload/restart.</p> <h3>Direct interface</h3>
<p><b>DEPRECATED</b> <br/>
</p> <p>The direct interface has been deprecated. It will be removed in a future release. It is superseded by policies, see <b>firewalld.policies</b>(5).</p> <p>The direct interface is mainly used by services or applications to add specific firewall rules. It requires basic knowledge of ip(6)tables concepts (tables, chains, commands, parameters, targets).</p> <h2>DIRECTORIES</h2>
<p>firewalld supports two configuration directories:</p> <h3>Default/Fallback configuration in <i>/usr/lib/firewalld</i> (--default-config)</h3>
<p>This directory contains the default and fallback configuration provided by firewalld for icmptypes, services and zones. The files provided with the firewalld package should not get changed and the changes are gone with an update of the firewalld package. Additional <b>icmptypes</b>, <b>services</b> and <b>zones</b> can be provided with packages or by creating files.</p> <h3>System configuration settings in <i>/etc/firewalld</i> (--system-config)</h3>
<p>The system or user configuration stored here is either created by the system administrator or by customization with the configuration interface of firewalld or by hand. The files will overload the default configuration files.</p>
<p>To manually change settings of pre-defined icmptypes, zones or services, copy the file from the default configuration directory to the corresponding directory in the system configuration directory and change it accordingly.</p>
<p>For more information on icmptypes, please have a look at the <b><a href="/docs/linux/man/5-firewalld-icmptype/">firewalld.icmptype</a></b>(5) man page, for services at <b><a href="/docs/linux/man/5-firewalld-service/">firewalld.service</a></b>(5) and for zones at <b><a href="/docs/linux/man/5-firewalld-zone/">firewalld.zone</a></b>(5).</p> <h2>SIGNALS</h2>
<p>Currently only SIGHUP is supported.</p> <h3>SIGHUP</h3>
<p>Reloads the complete firewall configuration. You can also use <b>firewall-cmd --reload</b>. All runtime configuration settings will be restored. Permanent configuration will change according to options defined in the configuration files.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-firewall-applet/">firewall-applet</a></b>(1), <b><a href="/docs/linux/man/1-firewalld/">firewalld</a></b>(1), <b><a href="/docs/linux/man/1-firewall-cmd/">firewall-cmd</a></b>(1), <b><a href="/docs/linux/man/1-firewall-config/">firewall-config</a></b>(1), <b><a href="/docs/linux/man/5-firewalld-conf/">firewalld.conf</a></b>(5), <b><a href="/docs/linux/man/5-firewalld-direct/">firewalld.direct</a></b>(5), <b><a href="/docs/linux/man/5-firewalld-dbus/">firewalld.dbus</a></b>(5), <b><a href="/docs/linux/man/5-firewalld-icmptype/">firewalld.icmptype</a></b>(5), <b><a href="/docs/linux/man/1-firewall-offline-cmd/">firewall-offline-cmd</a></b>(1), <b><a href="/docs/linux/man/5-firewalld-richlanguage/">firewalld.richlanguage</a></b>(5), <b><a href="/docs/linux/man/5-firewalld-service/">firewalld.service</a></b>(5), <b><a href="/docs/linux/man/5-firewalld-zone/">firewalld.zone</a></b>(5), <b><a href="/docs/linux/man/5-firewalld-zones/">firewalld.zones</a></b>(5), <b>firewalld.policy</b>(5), <b>firewalld.policies</b>(5), <b><a href="/docs/linux/man/5-firewalld-ipset/">firewalld.ipset</a></b>(5), <b><a href="/docs/linux/man/5-firewalld-helper/">firewalld.helper</a></b>(5)</p> <h2>NOTES</h2>
<p>firewalld home page:</p>
<p><b>http://firewalld.org</b></p> <h2>AUTHORS</h2>
<p><b>Thomas Woerner</b> &lt;twoerner@redhat.com&gt;</p>
<p>Developer</p>
<p><b>Jiri Popelka</b> &lt;jpopelka@redhat.com&gt;</p>
<p>Developer</p>
<p><b>Eric Garver</b> &lt;eric@garver.life&gt;</p>
<p>Developer</p>
