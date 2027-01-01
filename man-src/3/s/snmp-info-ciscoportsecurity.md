---
title: "SNMP::Info::CiscoPortSecurity(3)"
name: "snmp-info-ciscoportsecurity"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-ciscoportsecurity/"
description: "SNMP::Info::CiscoPortSecurity – SNMP Interface to data from CISCO-PORT-SECURITY-MIB, CISCO-PAE-MIB and CISCO-ERR-DISABLE-MIB."
---

<p>SNMP::Info::CiscoPortSecurity – SNMP Interface to data from CISCO-PORT-SECURITY-MIB, CISCO-PAE-MIB and CISCO-ERR-DISABLE-MIB.</p> <h2>AUTHOR</h2>
<p>Eric Miller</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $cps = new SNMP::Info(
                        AutoSpecify =&gt; 1,
                        Debug       =&gt; 1,
                        DestHost    =&gt; 'myswitch',
                        Community   =&gt; 'public',
                        Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
 my $class      = $cps-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>SNMP::Info::CiscoPortSecurity is a subclass of SNMP::Info that provides an interface to the <i>CISCO-PORT-SECURITY-MIB</i>, <i>CISCO-PAE-MIB</i> and <i>CISCO-ERR-DISABLE-MIB</i>. These MIBs are used across the Catalyst family under CatOS and IOS.</p>
<p>Use or create in a subclass of SNMP::Info. Do not use directly.</p> <h3>Inherited Classes</h3>
<p>None.</p> <h3>Required MIBs</h3>
<dl> 
<dt><i>CISCO-PORT-SECURITY-MIB</i></dt> 
 
<dt><i>CISCO-PAE-MIB</i></dt> 
 
<dt><i>IEEE8021-PAE-MIB</i></dt> 
 
<dt><i>CISCO-ERR-DISABLE-MIB</i></dt> 

</dl> <h2>GLOBALS</h2>
<p>These are methods that return scalar values from SNMP</p> <h3><i>CISCO-PORT-SECURITY-MIB</i> globals</h3>
<dl> 
<dt>$cps-&gt;<b>cps_clear()</b></dt> 
<dd>(&quot;cpsGlobalClearSecureMacAddresses&quot;)</dd> 
<dt>$cps-&gt;<b>cps_notify()</b></dt> 
<dd>(&quot;cpsGlobalSNMPNotifControl&quot;)</dd> 
<dt>$cps-&gt;<b>cps_rate()</b></dt> 
<dd>(&quot;cpsGlobalSNMPNotifRate&quot;)</dd> 
<dt>$cps-&gt;<b>cps_enable()</b></dt> 
<dd>(&quot;cpsGlobalPortSecurityEnable&quot;)</dd> 
<dt>$cps-&gt;<b>cps_mac_count()</b></dt> 
<dd>(&quot;cpsGlobalTotalSecureAddress&quot;)</dd> 
<dt>$cps-&gt;<b>cps_mac_max()</b></dt> 
<dd>(&quot;cpsGlobalMaxSecureAddress&quot;)</dd>
</dl> <h2>TABLE METHODS</h2> <h3>&quot;CISCO-PORT-SECURITY-MIB&quot; - Interface Config Table</h3>
<dl> 
<dt>$cps-&gt;<b>cps_i_limit_val()</b></dt> 
<dd>(&quot;cpsIfInvalidSrcRateLimitValue&quot;)</dd> 
<dt>$cps-&gt;<b>cps_i_limit()</b></dt> 
<dd>(&quot;cpsIfInvalidSrcRateLimitEnable&quot;)</dd> 
<dt>$cps-&gt;<b>cps_i_sticky()</b></dt> 
<dd>(&quot;cpsIfStickyEnable&quot;)</dd> 
<dt>$cps-&gt;<b>cps_i_clear_type()</b></dt> 
<dd>(&quot;cpsIfClearSecureMacAddresses&quot;)</dd> 
<dt>$cps-&gt;<b>cps_i_shutdown()</b></dt> 
<dd>(&quot;cpsIfShutdownTimeout&quot;)</dd> 
<dt>$cps-&gt;<b>cps_i_flood()</b></dt> 
<dd>(&quot;cpsIfUnicastFloodingEnable&quot;)</dd> 
<dt>$cps-&gt;<b>cps_i_clear()</b></dt> 
<dd>(&quot;cpsIfClearSecureAddresses&quot;)</dd> 
<dt>$cps-&gt;<b>cps_i_mac()</b></dt> 
<dd>(&quot;cpsIfSecureLastMacAddress&quot;)</dd> 
<dt>$cps-&gt;<b>cps_i_count()</b></dt> 
<dd>(&quot;cpsIfViolationCount&quot;)</dd> 
<dt>$cps-&gt;<b>cps_i_action()</b></dt> 
<dd>(&quot;cpsIfViolationAction&quot;)</dd> 
<dt>$cps-&gt;<b>cps_i_mac_static()</b></dt> 
<dd>(&quot;cpsIfStaticMacAddrAgingEnable&quot;)</dd> 
<dt>$cps-&gt;<b>cps_i_mac_type()</b></dt> 
<dd>(&quot;cpsIfSecureMacAddrAgingType&quot;)</dd> 
<dt>$cps-&gt;<b>cps_i_mac_age()</b></dt> 
<dd>(&quot;cpsIfSecureMacAddrAgingTime&quot;)</dd> 
<dt>$cps-&gt;<b>cps_i_mac_count()</b></dt> 
<dd>(&quot;cpsIfCurrentSecureMacAddrCount&quot;)</dd> 
<dt>$cps-&gt;<b>cps_i_mac_max()</b></dt> 
<dd>(&quot;cpsIfMaxSecureMacAddr&quot;)</dd> 
<dt>$cps-&gt;<b>cps_i_status()</b></dt> 
<dd>(&quot;cpsIfPortSecurityStatus&quot;)</dd> 
<dt>$cps-&gt;<b>cps_i_enable()</b></dt> 
<dd>(&quot;cpsIfPortSecurityEnable&quot;)</dd>
</dl> <h3>&quot;CISCO-PORT-SECURITY-MIB::cpsIfVlanTable&quot;</h3>
<dl> 
<dt>$cps-&gt;<b>cps_i_v_mac_count()</b></dt> 
<dd>(&quot;cpsIfVlanCurSecureMacAddrCount&quot;)</dd> 
<dt>$cps-&gt;<b>cps_i_v_mac_max()</b></dt> 
<dd>(&quot;cpsIfVlanMaxSecureMacAddr&quot;)</dd>
</dl> <h3>&quot;CISCO-PORT-SECURITY-MIB::cpsIfVlanSecureMacAddrTable&quot;</h3>
<dl> 
<dt>$cps-&gt;<b>cps_i_v_mac_status()</b></dt> 
<dd>(&quot;cpsIfVlanSecureMacAddrRowStatus&quot;)</dd> 
<dt>$cps-&gt;<b>cps_i_v_mac_age()</b></dt> 
<dd>(&quot;cpsIfVlanSecureMacAddrRemainAge&quot;)</dd> 
<dt>$cps-&gt;<b>cps_i_v_mac_type()</b></dt> 
<dd>(&quot;cpsIfVlanSecureMacAddrType&quot;)</dd>
</dl> <h3>&quot;CISCO-PORT-SECURITY-MIB::cpsSecureMacAddressTable&quot;</h3>
<dl> 
<dt>$cps-&gt;<b>cps_m_status()</b></dt> 
<dd>(&quot;cpsSecureMacAddrRowStatus&quot;)</dd> 
<dt>$cps-&gt;<b>cps_m_age()</b></dt> 
<dd>(&quot;cpsSecureMacAddrRemainingAge&quot;)</dd> 
<dt>$cps-&gt;<b>cps_m_type()</b></dt> 
<dd>(&quot;cpsSecureMacAddrType&quot;)</dd>
</dl> <h3>&quot;IEEE8021-PAE-MIB::dot1xPaePortEntry&quot;</h3>
<dl> 
<dt>$cps-&gt;<b>pae_i_capabilities()</b></dt> 
<dd>&quot;dot1xPaePortCapabilities&quot; <p>Indicates the PAE functionality that this Port supports and that may be managed through this MIB munged to return either 'dot1xPaePortAuthCapable' or 'dot1xPaePortSuppCapable'.</p> </dd> 
<dt>$cps-&gt;<b>pae_i_last_eapol_frame_source()</b></dt> 
<dd>&quot;dot1xAuthLastEapolFrameSource&quot; <p>The source MAC address carried in the most recently received EAPOL frame.</p> </dd>
</dl> <h3>&quot;CISCO-ERR-DISABLE-MIB::cErrDisableIfStatusEntry&quot;</h3>
<dl> 
<dt>$cps-&gt;<b>cerr_i_cause()</b></dt> 
<dd>&quot;cErrDisableIfStatusCause&quot; <p>Indicates the feature/event that caused the {interface, vlan} (or the entire interface) to be error-disabled.</p> </dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>&quot;i_err_disable_cause&quot;</dt> 
<dd>Returns a HASH reference mapping ifIndex to err-disabled cause. The returned data is sparse, so if the ifIndex is not present in the return value, the port is not err-disabled.</dd>
</dl> <h2>Data Munging Callback Subroutines</h2>
<dl> 
<dt>$cps-&gt;<b>munge_pae_capabilities()</b></dt> 
<dd>Return either 'dot1xPaePortAuthCapable' or 'dot1xPaePortSuppCapable' based upon bit value.</dd>
</dl>
