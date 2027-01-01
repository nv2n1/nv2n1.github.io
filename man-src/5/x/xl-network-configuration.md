---
title: "xl-network-configuration(5)"
name: "xl-network-configuration"
section: "5"
letter: "x"
url: "/docs/linux/man/5-xl-network-configuration/"
description: "xl-network-configuration – XL Network Configuration Syntax"
---

<p>xl-network-configuration – XL Network Configuration Syntax</p> <h2>SYNTAX</h2>
<p>This document specifies the xl config file format vif configuration option. It has the following form:</p>

<pre>        vif = [ '&lt;vifspec&gt;', '&lt;vifspec&gt;', ... ]
</pre>
<p>where each vifspec is in this form:</p>

<pre>        [&lt;key&gt;=&lt;value&gt;|&lt;flag&gt;,]
</pre>
<p>For example:</p>

<pre>        'mac=00:16:3E:74:3d:76,model=rtl8139,bridge=xenbr0'
        'mac=00:16:3E:74:34:32'
        '' # The empty string
</pre>
<p>These might be specified in the domain config file like this:</p>

<pre>        vif = [ 'mac=00:16:3E:74:34:32', 'mac=00:16:3e:5f:48:e4,bridge=xenbr1' ]
</pre>
<p>More formally, the string is a series of comma-separated keyword/value pairs. All keywords are optional.</p>
<p>Each device has a &quot;DEVID&quot; which is its index within the vif list, starting from 0.</p> <h2>Keywords</h2> <h3>mac</h3>
<p>If specified then this option specifies the MAC address inside the guest of this VIF device. The value is a 48-bit number represented as six groups of two hexadecimal digits, separated by colons (:).</p>
<p>The default if this keyword is not specified is to be automatically generate a MAC address inside the space assigned to Xen's Organizationally Unique Identifier &lt;https://en.wikipedia.org/wiki/Organizationally_Unique_Identifier&gt; (00:16:3e).</p>
<p>If you are choosing a MAC address then it is strongly recommend to follow one of the following strategies:</p>
<ul> <li>Generate a random sequence of 6 byte, set the locally administered bit (bit 2 of the first byte) and clear the multicast bit (bit 1 of the first byte). In other words the first byte should have the bit pattern xxxxxx10 (where x is a randomly generated bit) and the remaining 5 bytes are randomly generated See [https://en.wikipedia.org/wiki/MAC_address] for more details the structure of a MAC address.</li> <li>Allocate an address from within the space defined by your organization's OUI (if you have one) following your organization's procedures for doing so.</li> <li>Allocate an address from within the space defined by Xen's OUI (00:16:3e). Taking care not to clash with other users of the physical network segment where this VIF will reside.</li>
</ul>
<p>If you have an OUI for your own use then that is the preferred strategy. Otherwise in general you should prefer to generate a random MAC and set the locally administered bit since this allows for more bits of randomness than using the Xen OUI.</p> <h3>bridge</h3>
<p>Specifies the name of the network bridge which this VIF should be added to. The default is &quot;xenbr0&quot;. The bridge must be configured using your distribution's network configuration tools. See the wiki &lt;https://wiki.xenproject.org/wiki/Network_Configuration_Examples_(Xen_4.1%2B)&gt; for guidance and examples.</p> <h3>gatewaydev</h3>
<p>Specifies the name of the network interface which has an IP and which is in the network the VIF should communicate with. This is used in the host by the vif-route hotplug script. See wiki &lt;https://wiki.xenproject.org/wiki/Vif-route&gt; for guidance and examples.</p>
<p>NOTE: netdev is a deprecated alias of this option.</p> <h3>type</h3>
<p>This keyword is valid for HVM guests only.</p>
<p>Specifies the type of device to valid values are:</p>
<ul> <li>&quot;ioemu&quot; (default) -- this device will be provided as an emulate device to the guest and also as a paravirtualised device which the guest may choose to use instead if it has suitable drivers available.</li> <li>&quot;vif&quot; -- this device will be provided as a paravirtualised device only.</li>
</ul> <h3>model</h3>
<p>This keyword is valid for HVM guest devices with &quot;type=ioemu&quot; only.</p>
<p>Specifies the type device to emulated for this guest. Valid values are:</p>
<ul> <li>&quot;rtl8139&quot; (default) -- Realtek RTL8139</li> <li>&quot;e1000&quot; -- Intel E1000</li> <li>in principle any device supported by your device model</li>
</ul> <h3>vifname</h3>
<p>Specifies the backend device name for the virtual device.</p>
<p>If the domain is an HVM domain then the associated emulated (tap) device will have a &quot;-emu&quot; suffice added.</p>
<p>The default name for the virtual device is &quot;vifDOMID.DEVID&quot; where &quot;DOMID&quot; is the guest domain ID and &quot;DEVID&quot; is the device number. Likewise the default tap name is &quot;vifDOMID.DEVID-emu&quot;.</p> <h3>script</h3>
<p>Specifies the hotplug script to run to configure this device (e.g. to add it to the relevant bridge). Defaults to &quot;/etc/xen/scripts/vif-bridge&quot; but can be set to any script. Some example scripts are installed in &quot;/etc/xen/scripts&quot;.</p>
<p>Note on NetBSD HVM guests will ignore the script option for tap (emulated) interfaces and always use &quot;XEN_SCRIPT_DIR/qemu-ifup&quot; to configure the interface in bridged mode.</p> <h3>ip</h3>
<p>Specifies the IP address for the device, the default is not to specify an IP address.</p>
<p>What, if any, effect this has depends on the hotplug script which is configured. A typically behaviour (exhibited by the example hotplug scripts) if set might be to configure firewall rules to allow only the specified IP address to be used by the guest (blocking all others).</p> <h3>backend</h3>
<p>Specifies the backend domain which this device should attach to. This defaults to domain 0. Specifying another domain requires setting up a driver domain which is outside the scope of this document.</p> <h3>rate</h3>
<p>Specifies the rate at which the outgoing traffic will be limited to. The default if this keyword is not specified is unlimited.</p>
<p>The rate may be specified as &quot;/s&quot; or optionally &quot;/s@&quot;.</p>
<dl> 
<dt>•</dt> 
<dd>&quot;RATE&quot; is in bytes and can accept suffixes:</dd>
</dl> <ul> <li>GB, MB, KB, B for bytes.</li> <li>Gb, Mb, Kb, b for bits.</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>&quot;INTERVAL&quot; is in microseconds and can accept suffixes: ms, us, s. It determines the frequency at which the vif transmission credit is replenished. The default is 50ms.</dd>
</dl>
<p>Vif rate limiting is credit-based. It means that for &quot;1MB/s@20ms&quot;, the available credit will be equivalent of the traffic you would have done at &quot;1MB/s&quot; during 20ms. This will results in a credit of 20,000 bytes replenished every 20,000 us.</p>
<p>For example:</p>

<pre>        'rate=10Mb/s' -- meaning up to 10 megabits every second
        'rate=250KB/s' -- meaning up to 250 kilobytes every second
        'rate=1MB/s@20ms' -- meaning 20,000 bytes in every 20 millisecond period
</pre>
<p>NOTE: The actual underlying limits of rate limiting are dependent on the underlying netback implementation.</p> <h3>devid</h3>
<p>Specifies the devid manually instead of letting xl choose the lowest index available.</p>
<p>NOTE: This should not be set unless you have a reason to.</p> <h3>mtu</h3>
<p>Specifies the MTU (i.e. the maximum size of an IP payload, exclusing headers). The default value is 1500 but, if the VIF is attached to a bridge, it will be set to match unless overridden by this parameter.</p> <h3>vlan</h3>
<p>Specifies the VLAN configuration. The format of this parameter is one or more VLAN IDs or ranges separated by forward slashes. Each term can be:</p>
<ul> <li><b>vlan</b> - a single VLAN ID in the range 1 to 4094. This can optionally followed by a <b>p</b> to indicate the PVID or by a <b>u</b> to indicate an untagged VLAN. &quot;p&quot; implies <b>u</b>.</li> <li><b>vlan1</b>-<b>vlan2</b> - a range of VLAN IDs from <b>vlan1</b> to <b>vlan2</b>, both between 1 and 4094 and <b>vlan1</b> being less than or equal to <b>vlan2</b>. This can be optionally followed by a <b>u</b> to indicate that the range of VLANs are untagged.</li> <li><b>vlan</b>+<b>offset</b>x<b>count</b> - describing a range of VLAN IDs starting at <b>vlan</b> with <b>count</b> additional entries, each incremented by <b>offset</b>. This can be optionally followed by a <b>u</b> to indicate that the range of VLANs are untagged.</li>
</ul>
<p>Note, one VLAN ID must be marked as the PVID. In the case of a vlan specification consisting of a single VLAN ID (e.g. &quot;vlan=10&quot;), the <b>p</b> suffix may be omitted. Specifying more than one untagged VLAN ID is an advanced configuration - use with caution.</p>
<p>For example:</p>

<pre>        'vlan=10' -- meaning a single VLAN that is the PVID.
        'vlan=10p/20' -- VLAN 10 is the PVID and VLAN 20 is tagged.
        'vlan=10p/100+10x4' -- VLANs 10, 100, 110, 120, 130, 140, 150.
</pre> <h3>trusted / untrusted</h3>
<p>An advisory setting for the frontend driver on whether the backend should be trusted. The frontend should deploy whatever protections it has available to prevent an untrusted backend from accessing guest data not related to the I/O processing or causing malfunction to the frontend or the whole domain.</p>
<p>Note frontends can ignore such recommendation.</p>
