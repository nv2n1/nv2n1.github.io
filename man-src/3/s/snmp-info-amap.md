---
title: "SNMP::Info::AMAP(3)"
name: "snmp-info-amap"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-amap/"
description: "SNMP::Info::AMAP – SNMP Interface to Alcatel Mapping Adjacency Protocol (AMAP)"
---

<p>SNMP::Info::AMAP – SNMP Interface to Alcatel Mapping Adjacency Protocol (AMAP)</p> <h2>AUTHOR</h2>
<p>Eric Miller</p> <h2>SYNOPSIS</h2>
<pre><code> my $amap = new SNMP::Info (
                             AutoSpecify =&gt; 1,
                             Debug       =&gt; 1,
                             DestHost    =&gt; 'router',
                             Community   =&gt; 'public',
                             Version     =&gt; 2
                           );
 my $class = $amap-&gt;class();
 print " Using device sub class : $class\n";
 $hasamap   = $amap-&gt;hasAMAP() ? 'yes' : 'no';
 # Print out a map of device ports with AMAP neighbors:
 my $interfaces    = $amap-&gt;interfaces();
 my $amap_if       = $amap-&gt;amap_if();
 my $amap_ip       = $amap-&gt;amap_ip();
 my $amap_port     = $amap-&gt;amap_port();
 foreach my $amap_key (keys %$amap_ip){
    my $iid           = $amap_if-&gt;{$amap_key};
    my $port          = $interfaces-&gt;{$iid};
    my $neighbor      = $amap_ip-&gt;{$amap_key};
    my $neighbor_port = $amap_port-&gt;{$amap_key};
    print "Port : $port connected to $neighbor / $neighbor_port\n";
 }</code></pre><h2>DESCRIPTION</h2>
<p>SNMP::Info::AMAP is a subclass of SNMP::Info that provides an object oriented interface to Alcatel Mapping Adjacency Protocol (AMAP) information through SNMP.</p>
<p>AMAP is a Layer 2 protocol that allows a network device to advertise its identity and capabilities on the local network providing topology information.</p>
<p>Create or use a device subclass that inherits this class. Do not use directly.</p> <h3>Inherited Classes</h3>
<p>None.</p> <h3>Required MIBs</h3>
<dl> 
<dt><i>ALCATEL-IND1-INTERSWITCH-PROTOCOL-MIB</i></dt> 

</dl> <h2>GLOBALS</h2>
<p>These are methods that return scalar values from SNMP</p>
<dl> 
<dt>$amap-&gt;<b>hasAMAP()</b></dt> 
<dd>Is AMAP is active in this device?</dd>
</dl> <h2>TABLE METHODS</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p>
<dl> 
<dt>$amap-&gt;<b>amap_id()</b></dt> 
<dd>Returns the string value used to identify the remote system.</dd> 
<dt>$amap-&gt;<b>amap_if()</b></dt> 
<dd>Returns the mapping to the SNMP Interface Table.</dd> 
<dt>$amap-&gt;<b>amap_ip()</b></dt> 
<dd>Returns remote IPv4 addresses. Note: AMAP returns all IP addresses associated with the remote device. It would be preferable to include only one address since they should all originate from the same device, but <b>amap_ip()</b> can not determine if all addresses are reachable from the network management application therefore all addresses are returned and the calling application must determine which address to use and if they are in fact from the same device.</dd> 
<dt>$amap-&gt;<b>amap_port()</b></dt> 
<dd>Returns remote port ID</dd> 
<dt>$amap-&gt;<b>amap_platform()</b></dt> 
<dd>Returns remote platform ID</dd>
</dl>
