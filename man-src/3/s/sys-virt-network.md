---
title: "Sys::Virt::Network(3)"
name: "sys-virt-network"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sys-virt-network/"
description: "Sys::Virt::Network – Represent & manage a libvirt virtual network"
---

<p>Sys::Virt::Network – Represent &amp; manage a libvirt virtual network</p> <h2>DESCRIPTION</h2>
<p>The &quot;Sys::Virt::Network&quot; module represents a virtual network managed by the virtual machine monitor.</p> <h2>METHODS</h2>
<dl> 
<dt>my $uuid = $net-&gt;<b>get_uuid()</b></dt> 
<dd>Returns a 16 byte long string containing the raw globally unique identifier (UUID) for the network.</dd> 
<dt>my $uuid = $net-&gt;<b>get_uuid_string()</b></dt> 
<dd>Returns a printable string representation of the raw UUID, in the format 'XXXXXXXX-XXXX-XXXX-XXXX-XXXXXXXXXXXX'.</dd> 
<dt>my $name = $net-&gt;<b>get_name()</b></dt> 
<dd>Returns a string with a locally unique name of the network</dd> 
<dt>$net-&gt;<b>is_active()</b></dt> 
<dd>Returns a true value if the network is currently running</dd> 
<dt>$net-&gt;<b>is_persistent()</b></dt> 
<dd>Returns a true value if the network has a persistent configuration file defined</dd> 
<dt>my $xml = $net-&gt;<b>get_xml_description()</b></dt> 
<dd>Returns an XML document containing a complete description of the network's configuration</dd> 
<dt>$net-&gt;<b>create()</b></dt> 
<dd>Start a network whose configuration was previously defined using the &quot;define_network&quot; method in Sys::Virt.</dd> 
<dt>$net-&gt;<b>undefine()</b></dt> 
<dd>Remove the configuration associated with a network previously defined with the &quot;define_network&quot; method in Sys::Virt. If the network is running, you probably want to use the &quot;shutdown&quot; or &quot;destroy&quot; methods instead.</dd> 
<dt>$net-&gt;<b>destroy()</b></dt> 
<dd>Immediately terminate the machine, and remove it from the virtual machine monitor. The $net handle is invalid after this call completes and should not be used again.</dd> 
<dt>$net-&gt;update($command, $section, $parentIndex, $xml, $flags=0)</dt> 
<dd>Update the network configuration with $xml. The $section parameter, which must be one of the XML SECTION CONSTANTS listed later, indicates what schema is used in $xml. The $command parameter determines what action is taken. Finally, the $flags parameter can be use to control which config is affected.</dd> 
<dt>$net-&gt;<b>get_bridge_name()</b></dt> 
<dd>Return the name of the bridge device associated with the virtual network</dd> 
<dt>$flag = $net-&gt;<b>get_autostart()</b>;</dt> 
<dd>Return a true value if the virtual network is configured to automatically start upon boot. Return false, otherwise</dd> 
<dt>$net-&gt;set_autostart($flag)</dt> 
<dd>Set the state of the autostart flag, which determines whether the virtual network will automatically start upon boot of the host OS.</dd> 
<dt>@leases = $net-&gt;get_dhcp_leases($mac=undef, $flags=0)</dt> 
<dd>Get a list of all active DHCP leases. If $mac is undefined than leases for all VMs are returned, otherwise only leases for the matching MAC address are returned. The $flags parameter is currently unused and defaults to zero. <p>The elements in the returned array are hash references with the following fields</p> </dd>
</dl> <dl> 
<dt>&quot;iface&quot;</dt> 
<dd>Network interface name</dd> 
<dt>&quot;expirytime&quot;</dt> 
<dd>Seconds since the epoch until the lease expires</dd> 
<dt>&quot;type&quot;</dt> 
<dd>One of the Sys::Virt IP address type constants</dd> 
<dt>&quot;mac&quot;</dt> 
<dd>The MAC address of the lease</dd> 
<dt>&quot;iaid&quot;</dt> 
<dd>The IAID of the client</dd> 
<dt>&quot;ipaddr&quot;</dt> 
<dd>The IP address of the lease</dd> 
<dt>&quot;prefix&quot;</dt> 
<dd>The IP address prefix</dd> 
<dt>&quot;hostname&quot;</dt> 
<dd>The optional hostname associated with the lease</dd> 
<dt>&quot;clientid&quot;</dt> 
<dd>The client ID or DUID</dd>
</dl> 
<dl> 
<dt>@port = $net-&gt;list_all_ports($flags=0)</dt> 
<dd>List all ports associated with the network. The return array elements are instances of the &quot;Sys::Virt::NetworkPort&quot; class.</dd> 
<dt>$port = $net-&gt;create_port($xml, $flags=0)</dt> 
<dd>Create a new network port from the given $xml description. The $flags parameter can optionally taken one or more of the network port creation constants. The returned $port object is an instance of the &quot;Sys::Virt::NetworkPort&quot; class.</dd> 
<dt>$port = $net-&gt;get_port_by_uuid($uuid);</dt> 
<dd>Lookup a network port from a raw or printable UUID. The returned $port object is an instance of the &quot;Sys::Virt::NetworkPort&quot; class.</dd> 
<dt>my $str = $net-&gt;get_metadata($type, $uri, $flags =0)</dt> 
<dd>Returns the metadata element of type $type associated with the network. If $type is &quot;Sys::Virt::Network::METADATA_ELEMENT&quot; then the $uri parameter specifies the XML namespace to retrieve, otherwise $uri should be &quot;undef&quot;. The optional $flags parameter takes one of the XML UPDATE FLAGS values, and defaults to zero.</dd> 
<dt>$net-&gt;set_metadata($type, $val, $key, $uri, $flags=0)</dt> 
<dd>Sets the metadata element of type $type to hold the value $val. If $type is &quot;Sys::Virt::Network::METADATA_ELEMENT&quot; then the $key and $uri elements specify an XML namespace to use, otherwise they should both be &quot;undef&quot;. The optional $flags parameter takes one of the XML UPDATE FLAGS values, and defaults to zero.</dd>
</dl> <h2>CONSTANTS</h2>
<p>This section documents constants that are used with various APIs described above</p> <h3>NETWORK CREATION CONSTANTS</h3>
<p>When creating networks zero or more of the following constants may be used</p>
<dl> 
<dt>Sys::Virt::Network::CREATE_VALIDATE</dt> 
<dd>Validate the XML document against the XML schema</dd>
</dl> <h3>LIST FILTERING</h3>
<p>The following constants are used to filter object lists</p>
<dl> 
<dt>Sys::Virt::Network::LIST_ACTIVE</dt> 
<dd>Include networks which are active</dd> 
<dt>Sys::Virt::Network::LIST_INACTIVE</dt> 
<dd>Include networks which are not active</dd> 
<dt>Sys::Virt::Network::LIST_AUTOSTART</dt> 
<dd>Include networks which are set to autostart</dd> 
<dt>Sys::Virt::Network::LIST_NO_AUTOSTART</dt> 
<dd>Include networks which are not set to autostart</dd> 
<dt>Sys::Virt::Network::LIST_PERSISTENT</dt> 
<dd>Include networks which are persistent</dd> 
<dt>Sys::Virt::Network::LIST_TRANSIENT</dt> 
<dd>Include networks which are transient</dd>
</dl> <h3>NETWORK DEFINE</h3>
<p>The following constants can be used to control the behaviour of network define operations</p>
<dl> 
<dt>Sys::Virt::Network::DEFINE_VALIDATE</dt> 
<dd>Validate the XML document against the XML schema</dd>
</dl> <h3>XML CONSTANTS</h3>
<p>The following constants are used when querying XML</p>
<dl> 
<dt>Sys::Virt::Network::XML_INACTIVE</dt> 
<dd>Request the inactive XML, instead of the current possibly live config.</dd>
</dl> <h2>XML SECTION CONSTANTS</h2>
<p>The following constants are used to refer to sections of the XML document</p>
<dl> 
<dt>Sys::Virt::Network::SECTION_BRIDGE</dt> 
<dd>The bridge device element</dd> 
<dt>Sys::Virt::Network::SECTION_DNS_HOST</dt> 
<dd>The DNS host record section</dd> 
<dt>Sys::Virt::Network::SECTION_DNS_SRV</dt> 
<dd>The DNS SRV record section</dd> 
<dt>Sys::Virt::Network::SECTION_DNS_TXT</dt> 
<dd>The DNS TXT record section</dd> 
<dt>Sys::Virt::Network::SECTION_DOMAIN</dt> 
<dd>The domain name section</dd> 
<dt>Sys::Virt::Network::SECTION_FORWARD</dt> 
<dd>The forward device section</dd> 
<dt>Sys::Virt::Network::SECTION_FORWARD_INTERFACE</dt> 
<dd>The forward interface section</dd> 
<dt>Sys::Virt::Network::SECTION_FORWARD_PF</dt> 
<dd>The forward physical function section</dd> 
<dt>Sys::Virt::Network::SECTION_IP</dt> 
<dd>The IP address section</dd> 
<dt>Sys::Virt::Network::SECTION_IP_DHCP_HOST</dt> 
<dd>The IP address DHCP host section</dd> 
<dt>Sys::Virt::Network::SECTION_IP_DHCP_RANGE</dt> 
<dd>The IP address DHCP range section</dd> 
<dt>Sys::Virt::Network::SECTION_PORTGROUP</dt> 
<dd>The port group section</dd> 
<dt>Sys::Virt::Network::SECTION_NONE</dt> 
<dd>The top level domain element</dd>
</dl> <h3>XML UPDATE FLAGS</h3>
<dl> 
<dt>Sys::Virt::Network::UPDATE_AFFECT_CURRENT</dt> 
<dd>Affect whatever the current object state is</dd> 
<dt>Sys::Virt::Network::UPDATE_AFFECT_CONFIG</dt> 
<dd>Always update the config file</dd> 
<dt>Sys::Virt::Network::UPDATE_AFFECT_LIVE</dt> 
<dd>Always update the live config</dd>
</dl> <h3>XML UPDATE COMMANDS</h3>
<dl> 
<dt>Sys::Virt::Network::UPDATE_COMMAND_NONE</dt> 
<dd>No update</dd> 
<dt>Sys::Virt::Network::UPDATE_COMMAND_DELETE</dt> 
<dd>Remove the matching entry</dd> 
<dt>Sys::Virt::Network::UPDATE_COMMAND_MODIFY</dt> 
<dd>Modify the matching entry</dd> 
<dt>Sys::Virt::Network::UPDATE_COMMAND_ADD_FIRST</dt> 
<dd>Insert the matching entry at the start</dd> 
<dt>Sys::Virt::Network::UPDATE_COMMAND_ADD_LAST</dt> 
<dd>Insert the matching entry at the end</dd>
</dl> <h3>EVENT ID CONSTANTS</h3>
<dl> 
<dt>Sys::Virt::Network::EVENT_ID_LIFECYCLE</dt> 
<dd>Network lifecycle events</dd> 
<dt>Sys::Virt::Network::EVENT_ID_METADATA_CHANGE</dt> 
<dd>The network metadata has changed</dd>
</dl> <h3>LIFECYCLE CHANGE EVENTS</h3>
<p>The following constants allow network lifecycle change events to be interpreted. The events contain both a state change, and a reason though the reason is currently unused.</p>
<dl> 
<dt>Sys::Virt::Network::EVENT_DEFINED</dt> 
<dd>Indicates that a persistent configuration has been defined for the network.</dd> 
<dt>Sys::Virt::Network::EVENT_STARTED</dt> 
<dd>The network has started running</dd> 
<dt>Sys::Virt::Network::EVENT_STOPPED</dt> 
<dd>The network has stopped running</dd> 
<dt>Sys::Virt::Network::EVENT_UNDEFINED</dt> 
<dd>The persistent configuration has gone away</dd>
</dl> <h3>METADATA TYPE CONSTANTS</h3>
<p>The following constants control the type of metadata being accessed</p>
<dl> 
<dt>Sys::Virt::Network::METADATA_TITLE</dt> 
<dd>The short human friendly title of the network</dd> 
<dt>Sys::Virt::Network::METADATA_DESCRIPTION</dt> 
<dd>The long free text description of the network</dd> 
<dt>Sys::Virt::Network::METADATA_ELEMENT</dt> 
<dd>The structured metadata elements for the network</dd>
</dl> <h2>AUTHORS</h2>
<p>Daniel P. Berrange &lt;berrange@redhat.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2006 Red Hat Copyright (C) 2006-2007 Daniel P. Berrange</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either the GNU General Public License as published by the Free Software Foundation (either version 2 of the License, or at your option any later version), or, the Artistic License, as specified in the Perl README file.</p> <h2>SEE ALSO</h2>
<p>Sys::Virt, Sys::Virt::Error, &quot;http://libvirt.org&quot;</p>
