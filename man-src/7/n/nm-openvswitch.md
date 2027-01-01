---
title: "nm-openvswitch(7)"
name: "nm-openvswitch"
section: "7"
letter: "n"
url: "/docs/linux/man/7-nm-openvswitch/"
description: "nm-openvswitch – overview of NetworkManager Open vSwitch support"
---

<p>nm-openvswitch – overview of NetworkManager Open vSwitch support</p> <h2>OVERVIEW</h2>
<p>NetworkManager includes basic Open vSwitch support, good enough to be capable of setting up simple Open vSwitch configurations. It is not extensive and does not expose all functionality of Open vSwitch provides. For large or complicated deployments users are advised to use native tools shipped with Open vSwitch. This document seeks to provide overview of functionality currently provided by NetworkManager, its capabilities and limitations.</p>
<p>First and foremost: NetworkManager applies the configuration by modifying the OVSDB directly. Its configuration model follows the OVSDB database model closely and it does not provide the level of abstraction <b>ovs-vsctl</b> provides.</p>
<p>In practical terms it means the following:</p>

<p>•NetworkManager only ever talks to a single OVSDB instance via an UNIX domain socket.</p>

<p>•The configuration is made up of Bridges, Ports and Interfaces. Interfaces are always attached to Ports, and Ports are always attached to Bridges.</p>

<p>•NetworkManager only creates Bridges, Ports and Interfaces you ask it to. Unlike <b>ovs-vsctl</b>, it doesn't create the local interface nor its port automatically.</p>

<p>•You can't attach Interface directly to a Bridge. You always need a Port, even if it has just one interface.</p>

<p>•There are no VLANs. The VLAN tagging is enabled by setting a ovs-port.tag property on a Port.</p>

<p>•There are no bonds either. The bonding is enabled by enslaving multiple Interfaces to a Port and configured by setting properties on a port.</p>
 <h3>Bridges</h3>
<p>Bridges are represented by connections of ovs-bridge type. Due to the limitations of OVSDB, &quot;empty&quot; Bridges (with no Ports) can't exist. NetworkManager inserts the records for Bridges into OVSDB when a Port is attached.</p>
<p>Known limitation: when the last NetworkManager's owned port is removed, the bridge is removed too, even if there are other externally attached ports.</p> <h3>Ports</h3>
<p>Ports are represented by connections of ovs-port type. Due to the limitations of OVSDB, &quot;empty&quot; Ports (with no Interfaces) can't exist. Ports can also be configured to do VLAN tagging or Bonding. NetworkManager inserts the records for Ports into OVSDB when an Interface is attached. Ports must be attached to a Bridge.</p>
<p>Known limitation: when the last NetworkManager's owned interface is removed, the port is removed too, even if there are other externally attached interfaces.</p> <h3>Interfaces</h3>
<p>Interfaces are represented by a connections attached to a Port. The system interfaces (that have a corresponding Linux link) have a respective connection.type of the link (e.g. &quot;wired&quot;, &quot;bond&quot;, &quot;dummy&quot;, etc.). Other interfaces (&quot;internal&quot; or &quot;patch&quot; interfaces) are of ovs-interface type. The OVSDB entries are inserted upon attachment to a Port.</p> <h2>EXAMPLES</h2>
<p><b>Example 1. Creating a Bridge with a single internal Interface</b></p>
 <pre>$ <b>nmcli conn add type ovs-bridge conn.interface bridge0</b>
Connection 'ovs-bridge-bridge0' (d10fc64d-1d48-4394-a1b8-e1aea72f27d5) successfully added.
$ <b>nmcli conn add type ovs-port conn.interface port0 controller bridge0</b>
Connection 'ovs-port-port0' (5ae22bae-bba4-4815-9ade-7e635633e1f0) successfully added.
$ <b>nmcli conn add type ovs-interface port-type ovs-port conn.interface iface0 \</b>
<b>  controller port0 ipv4.method manual ipv4.address 192.0.2.1/24</b>
Connection 'ovs-interface-iface0' (3640d2a1-a2fd-4718-92f1-cffadb5b6cdc) successfully added.</pre> <p>As said above, you need to create a Port even for a single interface. Also, before you add the Interface, the Bridge and Port devices appear active, but are not configured in OVSDB yet. You can inspect the results with <b>ovs-vsctl show</b>.</p>
<p><b>Example 2. Adding a Linux interface to a Bridge</b></p>
 <pre>$ <b>nmcli conn add type ovs-port conn.interface port1 controller bridge0</b>
Connection 'ovs-port-port1' (67d041eb-8e7b-4458-afee-a1d07c9c4552) successfully added.
$ <b>nmcli conn add type ethernet conn.interface eth0 controller port1</b>
Connection 'ovs-slave-eth0' (d459c45c-cf78-4c1c-b4b7-505e71379624) successfully added.</pre> <p>Again, you need a port.</p>
<p><b>Example 3. Creating a VLAN</b></p>
 <pre>$ <b>nmcli conn add type ovs-port conn.interface port2 controller bridge0 ovs-port.tag 120</b>
Connection 'ovs-port-port2' (3994c093-4ef7-4549-a4fd-627b831c3cb8) successfully added.
$ <b>nmcli conn add type ethernet conn.interface eth1 controller port2</b>
Connection 'ovs-slave-eth1' (099be06e-71ad-484d-8d5a-fcadc5f207f5) successfully added.</pre> <p>It's just a port with a tag.</p>
<p><b>Example 4. Creating a Bond</b></p>
 <pre>$ <b>nmcli conn add type ovs-port conn.interface bond0 controller bridge0</b>
Connection 'ovs-port-bond0' (d154ebf9-e999-4e1b-a084-a3de53d25d8a) successfully added.
$ <b>nmcli conn add type ethernet conn.interface eth2 controller bond0</b>
Connection 'ovs-slave-eth2' (475ac1bf-30b2-4534-a877-27f33f58b082) successfully added.
$ <b>nmcli conn add type ethernet conn.interface eth3 controller bond0</b>
Connection 'ovs-slave-eth3' (8dedeecb-ed12-482b-b77a-24a4fb835136) successfully added.</pre> <p>It's just a Port with multiple interfaces. See nm-settings-nmcli manual for Bonding options you can use with &quot;nmcli c add&quot; or &quot;nmcli c modify&quot;. You could even set a VLAN tag on the same Port to do VLAN tagging and bonding at the same time.</p> <h2>BUGS</h2>
<p>•Not all Open vSwitch capabilities are supported.</p>

<p>•Open vSwitch devices don't expose many useful properties on D-Bus.</p>
<p>Probably many more.</p> <h2>SEE ALSO</h2>
<p><b>RFC 7047: The Open vSwitch Database Management Protocol</b>[1], <b><a href="/docs/linux/man/8-ovs-vsctl/">ovs-vsctl</a></b>(8), <b><a href="/docs/linux/man/5-ovs-vswitchd-conf-db/">ovs-vswitchd.conf.db</a></b>(5), <b><a href="/docs/linux/man/5-nm-settings-nmcli/">nm-settings-nmcli</a></b>(5), <b><a href="/docs/linux/man/1-nmcli/">nmcli</a></b>(1)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>RFC 7047: The Open vSwitch Database Management Protocol</dd>
</dl>
<p>https://www.rfc-editor.org/rfc/rfc7047.txt</p>
