---
title: "SNMP::Info::Layer2::NAP222x(3)"
name: "snmp-info-layer2-nap222x"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer2-nap222x/"
description: "SNMP::Info::Layer2::NAP222x – SNMP Interface to Nortel 2220 Series Access Points"
---

<p>SNMP::Info::Layer2::NAP222x – SNMP Interface to Nortel 2220 Series Access Points</p> <h2>AUTHOR</h2>
<p>Eric Miller</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $nap222x = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'myswitch',
                          Community   =&gt; 'public',
                          Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
 my $class = $nap222x-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>Provides abstraction to the configuration information obtainable from a Nortel 2220 series wireless Access Points through SNMP.</p> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::SONMP</dt> 
 
<dt>SNMP::Info::IEEE802dot11</dt> 
 
<dt>SNMP::Info::Layer2</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt><i>NORTEL-WLAN-AP-MIB</i></dt> 

</dl> <h3>Inherited MIBs</h3>
<p>See &quot;Required MIBs&quot; in SNMP::Info::SONMP for its MIB requirements.</p>
<p>See &quot;Required MIBs&quot; in SNMP::Info::IEEE802dot11 for its MIB requirements.</p>
<p>See &quot;Required MIBs&quot; in SNMP::Info::Layer2 for its MIB requirements.</p> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP</p>
<dl> 
<dt>$nap222x-&gt;<b>model()</b></dt> 
<dd>Returns the model extracted from &quot;sysDescr&quot;.</dd> 
<dt>$nap222x-&gt;<b>os()</b></dt> 
<dd>Returns 'nortel'</dd> 
<dt>$nap222x-&gt;<b>os_bin()</b></dt> 
<dd>Returns the firmware version extracted from &quot;ntWlanSwBootRomVer&quot;.</dd> 
<dt>$nap222x-&gt;<b>mac()</b></dt> 
<dd>Returns the MAC address of the first Ethernet Interface.</dd> 
<dt>$nap222x-&gt;<b>serial()</b></dt> 
<dd>Returns the MAC address of the first Ethernet Interface.</dd> 
<dt>$nap222x-&gt;<b>nt_hw_ver()</b></dt> 
<dd>Returns the hardware version. <p>(&quot;ntWlanSwHardwareVer&quot;)</p> </dd> 
<dt>$nap222x-&gt;<b>nt_cc()</b></dt> 
<dd>Returns the country code of the AP. <p>(&quot;ntWlanSwHardwareVer&quot;)</p> </dd> 
<dt>$nap222x-&gt;<b>tftp_action()</b></dt> 
<dd>(&quot;ntWlanTransferStart&quot;)</dd> 
<dt>$nap222x-&gt;<b>tftp_host()</b></dt> 
<dd>(&quot;ntWlanFileServer&quot;)</dd> 
<dt>$nap222x-&gt;<b>tftp_file()</b></dt> 
<dd>(&quot;ntWlanDestFile&quot;)</dd> 
<dt>$nap222x-&gt;<b>tftp_type()</b></dt> 
<dd>(&quot;ntWlanFileType&quot;)</dd> 
<dt>$nap222x-&gt;<b>tftp_result()</b></dt> 
<dd>(&quot;ntWlanFileTransferStatus&quot;)</dd> 
<dt>$nap222x-&gt;<b>tftp_xtype()</b></dt> 
<dd>(&quot;ntWlanTransferType&quot;)</dd> 
<dt>$nap222x-&gt;<b>tftp_src_file()</b></dt> 
<dd>(&quot;ntWlanSrcFile&quot;)</dd> 
<dt>$nap222x-&gt;<b>ftp_user()</b></dt> 
<dd>(&quot;ntWlanUserName&quot;)</dd> 
<dt>$nap222x-&gt;<b>ftp_pass()</b></dt> 
<dd>(&quot;ntWlanPassword&quot;)</dd>
</dl> <h3>Globals imported from SNMP::Info::SONMP</h3>
<p>See &quot;GLOBALS&quot; in SNMP::Info::SONMP for details.</p> <h3>Global Methods imported from SNMP::Info::IEEE802dot11</h3>
<p>See &quot;GLOBALS&quot; in SNMP::Info::IEEE802dot11 for details.</p> <h3>Global Methods imported from SNMP::Info::Layer2</h3>
<p>See &quot;GLOBALS&quot; in SNMP::Info::Layer2 for details.</p> <h2>TABLE METHODS</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p> <h3>Overrides</h3>
<dl> 
<dt>$nap222x-&gt;<b>interfaces()</b></dt> 
<dd>Returns reference to map of IIDs to physical ports.</dd> 
<dt>$nap222x-&gt;<b>i_duplex()</b></dt> 
<dd>Returns reference to hash. Maps port operational duplexes to IIDs. <p>(&quot;ntWlanPortSpeedDpxStatus&quot;)</p> </dd> 
<dt>$nap222x-&gt;<b>i_duplex_admin()</b></dt> 
<dd>Returns reference to hash. Maps port admin duplexes to IIDs. <p>(&quot;ntWlanPortCapabilities&quot;)</p> </dd> 
<dt>$nap222x-&gt;<b>i_name()</b></dt> 
<dd>Returns a human name based upon port description.</dd> 
<dt>$nap222x-&gt;<b>bp_index()</b></dt> 
<dd>Returns a mapping between &quot;ifIndex&quot; and the Bridge Table. This does not exist in the MIB and bridge port index is not the same as &quot;ifIndex&quot; so it is created.</dd> 
<dt>$nap222x-&gt;<b>i_ssidlist()</b></dt> 
<dd>Returns reference to hash. SSID's recognized by the radio interface.</dd> 
<dt>$nap222x-&gt;<b>i_ssidbcast()</b></dt> 
<dd>Returns reference to hash. Indicates whether the SSID is broadcast.</dd> 
<dt>$nap222x-&gt;<b>i_80211channel()</b></dt> 
<dd>Returns reference to hash. Current operating frequency channel of the radio interface.</dd> 
<dt>$nap222x-&gt;<b>i_vlan()</b></dt> 
<dd>The default Vlan ID of the radio interfaces. <p>(&quot;ntWlanApVlanDefaultVid&quot;)</p> </dd>
</dl> <h3>Table Methods imported from SNMP::Info::SONMP</h3>
<p>See &quot;TABLE METHODS&quot; in SNMP::Info::SONMP for details.</p> <h3>Table Methods imported from SNMP::Info::IEEE802dot11</h3>
<p>See &quot;TABLE METHODS&quot; in SNMP::Info::IEEE802dot11 for details.</p> <h3>Table Methods imported from SNMP::Info::Layer2</h3>
<p>See &quot;TABLE METHODS&quot; in SNMP::Info::Layer2 for details.</p>
