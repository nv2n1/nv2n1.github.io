---
title: "SNMP::Info::IEEE802_Bridge(3)"
name: "snmp-info-ieee802_bridge"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-ieee802_bridge/"
description: "SNMP::Info::IEEE802_Bridge – SNMP Interface to SNMP data available through the IEEE8021-Q-BRIDGE-MIB"
---

<p>SNMP::Info::IEEE802_Bridge – SNMP Interface to SNMP data available through the IEEE8021-Q-BRIDGE-MIB</p> <h2>AUTHOR</h2>
<p>Jeroen van Ingen</p> <h2>SYNOPSIS</h2>
<pre><code>FIXME update with better example
my $bridge = new SNMP::Info (
AutoSpecify =&gt; 1,
Debug =&gt; 1,
DestHost =&gt; 'switch',
Community =&gt; 'public',
Version =&gt; 2
);
 my $class = $bridge-&gt;class();
 print " Using device sub class : $class\n";
 # Grab Forwarding Tables
 my $interfaces = $bridge-&gt;interfaces();
 my $fw_mac     = $bridge-&gt;fw_mac();
 my $fw_port    = $bridge-&gt;fw_port();
 my $bp_index   = $bridge-&gt;bp_index();
 foreach my $fw_index (keys %$fw_mac){
    my $mac   = $fw_mac-&gt;{$fw_index};
    my $bp_id = $fw_port-&gt;{$fw_index};
    my $iid   = $bp_index-&gt;{$bp_id};
    my $port  = $interfaces-&gt;{$iid};
    print "Port:$port forwarding to $mac\n";
 }</code></pre><h2>DESCRIPTION</h2>
<p><i>IEEE8021-Q-BRIDGE-MIB</i> is used by some newer switches / Layer 2 devices. It is derived from the IETF Q-BRIDGE-MIB (RFC 4363), extending it with the concept of multiple VLAN-aware bridges (PBB).</p>
<p>Create or use a subclass of SNMP::Info that inherits this class. Do not use directly.</p>
<p>For debugging you can call <b>new()</b> directly as you would in SNMP::Info</p>

<pre> my $bridge = new SNMP::Info::IEEE802_Bridge(...);
</pre> <h3>Inherited Classes</h3>
<p>None.</p> <h3>Required MIBs</h3>
<dl> 
<dt><i>IEEE8021-Q-BRIDGE-MIB</i></dt> 

</dl> <h2>GLOBALS</h2>
<p>These are methods that return scalar values from SNMP</p> <h2>TABLE METHODS</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p> <h3>Per-port VLAN configuration in the device (&quot;ieee8021QBridgePortVlanTable&quot;)</h3>
<dl> 
<dt>$bridge-&gt;<b>iqb_i_vlan()</b></dt> 
<dd>(&quot;ieee8021QBridgePvid&quot;)</dd> 
<dt>$bridge-&gt;<b>iqb_i_vlan_type()</b></dt> 
<dd>(&quot;ieee8021QBridgePortAcceptableFrameTypes&quot;)</dd> 
<dt>$bridge-&gt;<b>iqb_i_vlan_in_flt()</b></dt> 
<dd>(&quot;ieee8021QBridgePortIngressFiltering&quot;)</dd>
</dl> <h3>VLAN Current Table (&quot;ieee8021QBridgeVlanCurrentTable&quot;)</h3>
<dl> 
<dt>$bridge-&gt;<b>iqb_cv_egress()</b></dt> 
<dd>(&quot;ieee8021QBridgeVlanCurrentEgressPorts&quot;)</dd> 
<dt>$bridge-&gt;<b>iqb_cv_untagged()</b></dt> 
<dd>(&quot;ieee8021QBridgeVlanCurrentUntaggedPorts&quot;)</dd> 
<dt>$bridge-&gt;<b>iqb_cv_stat()</b></dt> 
<dd>(&quot;ieee8021QBridgeVlanStatus&quot;)</dd>
</dl> <h3>VLAN Static Table (&quot;ieee8021QBridgeVlanStaticTable&quot;)</h3>
<dl> 
<dt>$bridge-&gt;<b>iqb_v_name()</b></dt> 
<dd>(&quot;ieee8021QBridgeVlanStaticName&quot;)</dd> 
<dt>$bridge-&gt;<b>iqb_v_egress()</b></dt> 
<dd>(&quot;ieee8021QBridgeVlanStaticEgressPorts&quot;)</dd> 
<dt>$bridge-&gt;<b>iqb_v_fbdn_egress()</b></dt> 
<dd>(&quot;ieee8021QBridgeVlanForbiddenEgressPorts&quot;)</dd> 
<dt>$bridge-&gt;<b>iqb_v_untagged()</b></dt> 
<dd>(&quot;ieee8021QBridgeVlanStaticUntaggedPorts&quot;)</dd> 
<dt>$bridge-&gt;<b>iqb_v_stat()</b></dt> 
<dd>&quot;active&quot; ! <p>(&quot;ieee8021QBridgeVlanStaticRowStatus&quot;)</p> </dd>
</dl>
