---
title: "SNMP::Info::IEEE802dot11(3)"
name: "snmp-info-ieee802dot11"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-ieee802dot11/"
description: "SNMP::Info::IEEE802dot11 – SNMP Interface to data from IEEE802dot11-MIB"
---

<p>SNMP::Info::IEEE802dot11 – SNMP Interface to data from IEEE802dot11-MIB</p> <h2>AUTHOR</h2>
<p>Eric Miller</p> <h2>SYNOPSIS</h2>
<pre><code>    my $dot11 = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'myswitch',
                          Community   =&gt; 'public',
                          Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
    my $class = $dot11-&gt;class();
    print " Using device sub class : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>SNMP::Info::IEEE802dot11 is a subclass of SNMP::Info that provides an interface to <i>IEEE802dot11-MIB</i>. This MIB is used in standards based 802.11 wireless devices.</p>
<p>Use or create a subclass of SNMP::Info that inherits this one. Do not use directly.</p> <h3>Inherited Classes</h3>
<p>None.</p> <h3>Required MIBs</h3>
<dl> 
<dt><i>IEEE802dot11-MIB</i></dt> 

</dl> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP</p>
<dl> 
<dt>$dot11-&gt;<b>vendor()</b></dt> 
<dd>Tries to discover the vendor from <b>dot11_man_name()</b> - returns lower case of the first word in the first instance found.</dd> 
<dt>$dot11-&gt;<b>model()</b></dt> 
<dd>Tries to discover the model from <b>dot11_prod_name()</b> - returns lower case of the first instance found.</dd> 
<dt>$dot11-&gt;<b>os_ver()</b></dt> 
<dd>Tries to discover the operating system version from <b>dot11_prod_ver()</b> - returns string of numeric and decimals in the first instance found.</dd>
</dl> <h2>TABLE METHODS</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p>
<dl> 
<dt>$dot11-&gt;<b>i_ssidlist()</b></dt> 
<dd>Returns reference to hash. SSID's recognized by the radio interface. <p>(&quot;dot11DesiredSSID&quot;)</p> </dd> 
<dt>$dot11-&gt;<b>i_80211channel()</b></dt> 
<dd>Returns reference to hash. Current operating frequency channel of the radio interface.</dd> 
<dt>$dot11-&gt;<b>dot11_cur_tx_pwr_mw()</b></dt> 
<dd>Returns reference to hash. Current transmit power, in milliwatts, of the radio interface.</dd>
</dl> <h3>Dot11 Phy OFDM Table (&quot;dot11PhyOFDMTable&quot;)</h3>
<dl> 
<dt>$dot11-&gt;<b>dot11_cur_freq()</b></dt> 
<dd>(&quot;dot11CurrentFrequency&quot;)</dd>
</dl> <h3>Dot11 Phy DSSS Table (&quot;dot11PhyDSSSTable&quot;)</h3>
<dl> 
<dt>$dot11-&gt;<b>dot11_cur_ch()</b></dt> 
<dd>(&quot;dot11CurrentChannel&quot;)</dd>
</dl> <h3>Dot11 Phy Operation Table (&quot;dot11PhyOperationTable&quot;)</h3>
<dl> 
<dt>$dot11-&gt;<b>dot11_phy_type()</b></dt> 
<dd>(&quot;dot11PHYType&quot;)</dd> 
<dt>$dot11-&gt;<b>dot11_reg_dom()</b></dt> 
<dd>(&quot;dot11CurrentRegDomain&quot;)</dd>
</dl> <h3>Dot11 Resource Information Table (&quot;dot11ResourceInfoTable&quot;)</h3>
<dl> 
<dt>$dot11-&gt;<b>dot11_prod_ver()</b></dt> 
<dd>(&quot;dot11manufacturerProductVersion&quot;)</dd> 
<dt>$dot11-&gt;<b>dot11_prod_name()</b></dt> 
<dd>(&quot;dot11manufacturerProductName&quot;)</dd> 
<dt>$dot11-&gt;<b>dot11_man_name()</b></dt> 
<dd>(&quot;dot11manufacturerName&quot;)</dd>
</dl> <h3>Dot11 Operation Table (&quot;dot11OperationTable&quot;)</h3>
<dl> 
<dt>$dot11-&gt;<b>dot11_mac()</b></dt> 
<dd>(&quot;dot11MACAddress&quot;)</dd>
</dl> <h3>Dot11 Station Configuration Table (&quot;dot11StationConfigTable&quot;)</h3>
<dl> 
<dt>$dot11-&gt;<b>dot11_bss_type()</b></dt> 
<dd>(&quot;dot11DesiredBSSType&quot;)</dd> 
<dt>$dot11-&gt;<b>dot11_pwr_mode()</b></dt> 
<dd>(&quot;dot11PowerManagementMode&quot;)</dd> 
<dt>$dot11-&gt;<b>dot11_sta_id()</b></dt> 
<dd>(&quot;dot11StationID&quot;)</dd>
</dl> <h3>Dot11 Transmission Power Table (&quot;dot11PhyTxPowerTable&quot;)</h3>
<dl> 
<dt>$dot11-&gt;<b>dot11_cur_tx_pwr()</b></dt> 
<dd>(&quot;dot11CurrentTxPowerLevel&quot;)</dd> 
<dt>$dot11-&gt;<b>dot11_tx_pwr_level_1()</b></dt> 
<dd>(&quot;dot11TxPowerLevel1&quot;)</dd> 
<dt>$dot11-&gt;<b>dot11_tx_pwr_level_2()</b></dt> 
<dd>(&quot;dot11TxPowerLevel2&quot;)</dd> 
<dt>$dot11-&gt;<b>dot11_tx_pwr_level_3()</b></dt> 
<dd>(&quot;dot11TxPowerLevel3&quot;)</dd> 
<dt>$dot11-&gt;<b>dot11_tx_pwr_level_4()</b></dt> 
<dd>(&quot;dot11TxPowerLevel4&quot;)</dd> 
<dt>$dot11-&gt;<b>dot11_tx_pwr_level_5()</b></dt> 
<dd>(&quot;dot11TxPowerLevel5&quot;)</dd> 
<dt>$dot11-&gt;<b>dot11_tx_pwr_level_6()</b></dt> 
<dd>(&quot;dot11TxPowerLevel6&quot;)</dd> 
<dt>$dot11-&gt;<b>dot11_tx_pwr_level_7()</b></dt> 
<dd>(&quot;dot11TxPowerLevel7&quot;)</dd> 
<dt>$dot11-&gt;<b>dot11_tx_pwr_level_8()</b></dt> 
<dd>(&quot;dot11TxPowerLevel8&quot;)</dd>
</dl>
