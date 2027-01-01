---
title: "SNMP::Info::EDP(3)"
name: "snmp-info-edp"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-edp/"
description: "SNMP::Info::EDP – SNMP Interface to the Extreme Discovery Protocol (EDP)"
---

<p>SNMP::Info::EDP – SNMP Interface to the Extreme Discovery Protocol (EDP)</p> <h2>AUTHOR</h2>
<p>Eric Miller</p> <h2>SYNOPSIS</h2>
<pre><code> my $edp = new SNMP::Info (
                             AutoSpecify =&gt; 1,
                             Debug       =&gt; 1,
                             DestHost    =&gt; 'router',
                             Community   =&gt; 'public',
                             Version     =&gt; 2
                           );
 my $class = $edp-&gt;class();
 print " Using device sub class : $class\n";
 $hasedp   = $edp-&gt;hasEDP() ? 'yes' : 'no';
 # Print out a map of device ports with EDP neighbors:
 my $interfaces   = $edp-&gt;interfaces();
 my $edp_if       = $edp-&gt;edp_if();
 my $edp_ip       = $edp-&gt;edp_ip();
 my $edp_port     = $edp-&gt;edp_port();
 foreach my $edp_key (keys %$edp_ip){
    my $iid           = $edp_if-&gt;{$edp_key};
    my $port          = $interfaces-&gt;{$iid};
    my $neighbor      = $edp_ip-&gt;{$edp_key};
    my $neighbor_port = $edp_port-&gt;{$edp_key};
    print "Port : $port connected to $neighbor / $neighbor_port\n";
 }</code></pre><h2>DESCRIPTION</h2>
<p>SNMP::Info::EDP is a subclass of SNMP::Info that provides an object oriented interface to EDP information through SNMP.</p>
<p>EDP is a Layer 2 protocol that allows a network device to advertise its identity and capabilities on the local network providing topology information.</p>
<p>Create or use a device subclass that inherits this class. Do not use directly.</p> <h3>Inherited Classes</h3>
<p>None.</p> <h3>Required MIBs</h3>
<dl> 
<dt><i>EXTREME-EDP-MIB</i></dt> 

</dl> <h2>GLOBALS</h2>
<p>These are methods that return scalar values from SNMP</p>
<dl> 
<dt>$edp-&gt;<b>hasEDP()</b></dt> 
<dd>Is EDP active on this device?</dd>
</dl> <h2>TABLE METHODS</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p>
<dl> 
<dt>$edp-&gt;<b>edp_id()</b></dt> 
<dd>Returns the string value used to identify the chassis component associated with the remote system. <p>(&quot;extremeEdpNeighborName&quot;)</p> </dd> 
<dt>$edp-&gt;<b>edp_if()</b></dt> 
<dd>Returns the mapping to the SNMP Interface Table.</dd> 
<dt>$edp-&gt;<b>edp_ip()</b></dt> 
<dd>Returns remote IPv4 address.</dd> 
<dt>$edp-&gt;<b>edp_port()</b></dt> 
<dd>Returns remote port ID</dd> 
<dt>$edp-&gt;<b>edp_ver()</b></dt> 
<dd>Returns the operating system version of the remote system. <p>Nulls are removed before the value is returned.</p> <p>(&quot;extremeEdpNeighborSoftwareVersion&quot;)</p> </dd>
</dl>
