---
title: "SNMP::Info::Layer3::Aironet(3)"
name: "snmp-info-layer3-aironet"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer3-aironet/"
description: "SNMP::Info::Layer3::Aironet – Perl5 Interface to Cisco Aironet Wireless Devices running Aironet software, not IOS"
---

<p>SNMP::Info::Layer3::Aironet – Perl5 Interface to Cisco Aironet Wireless Devices running Aironet software, not IOS</p> <h2>AUTHOR</h2>
<p>Max Baker</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $aironet = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'myswitch',
                          Community   =&gt; 'public',
                          Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
 my $class      = $aironet-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>SNMP::Info subclass to provide access to SNMP data for an Aironet device running Aironet software, not cisco IOS.</p>
<p>Note there are two classes for Aironet devices :</p>
<dl> 
<dt>SNMP::Info::Layer3::Aironet</dt> 
<dd>This class is for devices running Aironet software (older)</dd> 
<dt>SNMP::Info::Layer2::Aironet</dt> 
<dd>This class is for devices running Cisco IOS software (newer)</dd>
</dl>
<p>For speed or debugging purposes you can call the subclass directly, but not after determining a more specific class using the method above.</p>

<pre> my $aironet = new SNMP::Info::Layer3::Aironet(...);
</pre> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::Layer3</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt><i>AWCVX-MIB</i></dt> 
 
<dt><i>IEEE802dot11-MIB</i></dt> 

</dl> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP</p>
<dl> 
<dt>$aironet-&gt;<b>awc_duplex()</b></dt> 
<dd>Gives the admin duplex setting for the Ethernet Port. <p>&quot;awcEtherDuplex.0&quot;</p> </dd> 
<dt>$aironet-&gt;<b>mac()</b></dt> 
<dd>Gives the MAC Address of the wireless side <p>&quot;dot11StationID.2&quot;</p> </dd> 
<dt>$aironet-&gt;<b>os()</b></dt> 
<dd>'aironet'</dd> 
<dt>$aironet-&gt;os_ver</dt> 
<dd>Tries to cull the version from the description field.</dd> 
<dt>$aironet-&gt;<b>vendor()</b></dt> 
<dd>Returns 'cisco'.</dd>
</dl> <h3>Globals imported from SNMP::Info::Layer3</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::Layer3 for details.</p> <h2>TABLE METHODS</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p> <h3>Overrides</h3>
<dl> 
<dt>$aironet-&gt;<b>bp_index()</b></dt> 
<dd>Takes the <b>bp_index()</b> value from SNMP::Info::Bridge and overrides the wireless port to be assigned to the transparent bridge port (port 0)</dd> 
<dt>$aironet-&gt;<b>fw_mac()</b></dt> 
<dd>Adds static table entries from <b>bs_mac()</b> to port 0 so that wireless MAC addresses will be reported. Forwarding table entries for port 0 are removed.</dd> 
<dt>$aironet-&gt;<b>fw_port()</b></dt> 
<dd>Adds the static table port mappings to the forwarding table port mappings by adding <b>bs_port()</b> to <b>fw_port()</b></dd> 
<dt>$aironet-&gt;<b>i_duplex()</b></dt> 
<dd>Adds the value of <b>awc_duplex()</b> to each Ethernet port seen.</dd> 
<dt>$aironet-&gt;<b>i_mac()</b></dt> 
<dd>Overrides the values for i_mac with the value from <b>awc_mac()</b> if they are set.</dd> 
<dt>$aironet-&gt;<b>i_ignore()</b></dt> 
<dd>Ignores ports that are of type ``rptr'' and ``lo''.</dd>
</dl> <h3>Aironet specific items</h3>
<dl> 
<dt>$aironet-&gt;<b>awc_default_mac()</b></dt> 
<dd>Gives the default MAC address of each interface. <p>&quot;awcIfDefaultPhysAddress&quot;</p> </dd> 
<dt>$aironet-&gt;<b>awc_mac()</b></dt> 
<dd>Gives the actual MAC address of each interface. <p>&quot;awcIfPhysAddress&quot;</p> </dd> 
<dt>$aironet-&gt;<b>awc_ip()</b></dt> 
<dd>Gives the IP Address assigned to each interface. <p>&quot;awcIfIpAddress&quot;</p> </dd> 
<dt>$aironet-&gt;<b>awc_netmask()</b></dt> 
<dd>Gives the NetMask for each interface. <p>&quot;awcIfIpNetMask&quot;</p> </dd> 
<dt>$aironet-&gt;<b>awc_msdu()</b></dt> 
<dd>&quot;awcIfMSDUMaxLength&quot;</dd>
</dl> <h3>Table Methods imported from SNMP::Info::Layer3</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::Layer3 for details.</p>
