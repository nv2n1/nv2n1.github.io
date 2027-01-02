---
title: "ovn-br-controller(8)"
name: "ovn-br-controller"
section: "8"
letter: "o"
url: "/docs/linux/man/8-ovn-br-controller/"
description: "ovn-br-controller – Open Virtual Network local OVS bridge controller"
---

<p>ovn-br-controller – Open Virtual Network local OVS bridge controller</p> <h2>SYNOPSIS</h2>
<pre><code>ovn-br-controller [options] [ovs-database]</code></pre><h2>DESCRIPTION</h2>
<p><b>ovn-br-controller</b> is OVN logical flow based local controller daemon to control and program the Open vSwitch bridges. It connects up to the OVN bridge database (see <b>ovn-br</b>(5)) over the OVSDB protocol, and down to the Open vSwitch database (see <b><a href="/docs/linux/man/5-ovs-vswitchd-conf-db/">ovs-vswitchd.conf.db</a></b>(5)) over the OVSDB protocol and to <b><a href="/docs/linux/man/8-ovs-vswitchd/">ovs-vswitchd</a></b>(8) via OpenFlow. <b>ovn-br-controller</b> processes and converts the OVN Logical flows configured in the OVN bridge database for the Open vSwitch bridges to OpenFlow rules and programs these flow rules to the Open vSwitch bridges.</p> <h2>CONFIGURATION</h2>
<p><b>ovn-br-controller</b> retrieves most of its configuration information from the local Open vSwitch’s ovsdb-server instance. The default location is <b>db.sock</b> in the local Open vSwitch’s &quot;run&quot; directory. It may be overridden by specifying the <i>ovs-database</i> argument as an OVSDB active or passive connection method, as described in <b><a href="/docs/linux/man/7-ovsdb/">ovsdb</a></b>(7).</p>
<p><b>ovn-br-controller</b> assumes it gets configuration information from the following keys in the <b>Open_vSwitch</b> table of the local OVS instance:</p> <dl> 
<dt><b>external_ids:ovn-br-remote</b></dt> 
<dd>The OVN bridge database that this system should connect to for its configuration, in one of the same forms documented above for the <i>ovs-database</i>.</dd>
</dl> <p><b>ovn-br-controller</b> reads the following values from the <b>Open_vSwitch</b> database of the local OVS instance:</p> <dl> 
<dt><b>external_ids:ovnbr-managed</b> from <b>Interface</b> table</dt> 
<dd>If the value is <b>true</b>, then this interface is managed by <b>ovn-br-controller</b> if this interface is connected to the OVS bridge managed by <b>ovn-br-controller</b>.</dd>
<dd>Default value is true if this option is not defined.</dd> 
 
<dd>CMS should set the value of this option to <b>false</b> if it doesn’t want <b>ovn-br-controller</b> to manage it.</dd></dl>
