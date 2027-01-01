---
title: "SNMP::Info::CiscoBGP(3)"
name: "snmp-info-ciscobgp"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-ciscobgp/"
description: "SNMP::Info::CiscoBGP – SNMP Interface to Cisco's BGP MIBs"
---

<p>SNMP::Info::CiscoBGP – SNMP Interface to Cisco's BGP MIBs</p> <h2>AUTHOR</h2>
<p>Alexander Hartmaier</p> <h2>SYNOPSIS</h2>
<pre><code># Let SNMP::Info determine the correct subclass for you. my $device = SNMP::Info-&gt;(
AutoSpecify =&gt; 1,
Debug =&gt; 1,
DestHost =&gt; 'myswitch',
Community =&gt; 'public',
Version =&gt; 2 ) or die "Can't connect to DestHost.\n";
my $remoteas_for_index = $device-&gt;cisco_bgp_peer2_remoteas;</code></pre><p>for my $index (keys $remoteas_for_index-&gt;%*) { my ($type, $addrlength, $ip) = $device-&gt;parse_cisco_bgp_peer2_entry_index($index); printf('remote: %-39s type: %-4s remote AS: %5d', $ip, $type, $remoteas_for_index-&gt;{$index}); }</p><h2>DESCRIPTION</h2>
<p>SNMP::Info::CiscoBGP is a subclass of SNMP::Info that provides information about a cisco device's BGP configuration and state.</p>
<p>Use or create in a subclass of SNMP::Info. Do not use directly.</p> <h3>Inherited Classes</h3>
<p>none.</p> <h3>Required MIBs</h3>
<dl> 
<dt><i>CISCO-BGP4-MIB</i></dt> 

</dl> <h2>GLOBALS</h2>
<p>None</p> <h2>TABLE METHODS</h2> <h3>Cisco BGP Peer 2 Table (cbgpPeer2Table)</h3>
<p>This table contains, one entry per BGP peer, information about the connections with BGP peers.</p>
<dl> 
<dt>cisco_bgp_peer2_state (cbgpPeer2State)</dt> 
 
<dt>cisco_bgp_peer2_adminstatus (cbgpPeer2AdminStatus)</dt> 
 
<dt>cisco_bgp_peer2_localaddr (cbgpPeer2LocalAddr)</dt> 
 
<dt>cisco_bgp_peer2_localport (cbgpPeer2LocalPort)</dt> 
 
<dt>cisco_bgp_peer2_localas (cbgpPeer2LocalAs)</dt> 
 
<dt>cisco_bgp_peer2_localidentifier (cbgpPeer2LocalIdentifier)</dt> 
 
<dt>cisco_bgp_peer2_remoteport (cbgpPeer2RemotePort)</dt> 
 
<dt>cisco_bgp_peer2_remoteas (cbgpPeer2RemoteAs)</dt> 
 
<dt>cisco_bgp_peer2_remoteidentifier (cbgpPeer2RemoteIdentifier)</dt> 
 
<dt>cisco_bgp_peer2_inupdates (cbgpPeer2InUpdates)</dt> 
 
<dt>cisco_bgp_peer2_outupdates (cbgpPeer2OutUpdates)</dt> 
 
<dt>cisco_bgp_peer2_intotalmessages (cbgpPeer2InTotalMessages)</dt> 
 
<dt>cisco_bgp_peer2_outtotalmessages (cbgpPeer2OutTotalMessages)</dt> 
 
<dt>cisco_bgp_peer2_lasterror (cbgpPeer2LastError)</dt> 
 
<dt>cisco_bgp_peer2_fsmestablishedtransitions (cbgpPeer2FsmEstablishedTransitions)</dt> 
 
<dt>cisco_bgp_peer2_fsmestablishedtime (cbgpPeer2FsmEstablishedTime)</dt> 
 
<dt>cisco_bgp_peer2_connectretryinterval (cbgpPeer2ConnectRetryInterval)</dt> 
 
<dt>cisco_bgp_peer2_holdtime (cbgpPeer2HoldTime)</dt> 
 
<dt>cisco_bgp_peer2_keepalive (cbgpPeer2KeepAlive)</dt> 
 
<dt>cisco_bgp_peer2_holdtimeconfigured (cbgpPeer2HoldTimeConfigured)</dt> 
 
<dt>cisco_bgp_peer2_keepaliveconfigured (cbgpPeer2KeepAliveConfigured)</dt> 
 
<dt>cisco_bgp_peer2_minasoriginationinterval (cbgpPeer2MinASOriginationInterval)</dt> 
 
<dt>cisco_bgp_peer2_inupdatelapsedtime (cbgpPeer2InUpdateElapsedTime)</dt> 
 
<dt>cisco_bgp_peer2_lasterrortxt (cbgpPeer2LastErrorTxt)</dt> 
 
<dt>cisco_bgp_peer2_prevstate (cbgpPeer2PrevState)</dt> 

</dl> <h3>Cisco BGP Peer 2 Address Family Prefix Table (cbgpPeer2AddrFamilyPrefixTable)</h3>
<p>This table contains prefix related information related to address families supported by a peer.</p>
<dl> 
<dt>cisco_bgp_peer2_acceptedprefixes (cbgpPeer2AcceptedPrefixes)</dt> 
 
<dt>cisco_bgp_peer2_deniedprefixes (cbgpPeer2DeniedPrefixes)</dt> 
 
<dt>cisco_bgp_peer2_prefixadminlimit (cbgpPeer2PrefixAdminLimit)</dt> 
 
<dt>cisco_bgp_peer2_prefixthreshold (cbgpPeer2PrefixThreshold)</dt> 
 
<dt>cisco_bgp_peer2_prefixclearthreshold (cbgpPeer2PrefixClearThreshold)</dt> 
 
<dt>cisco_bgp_peer2_advertisedprefixes (cbgpPeer2AdvertisedPrefixes)</dt> 
 
<dt>cisco_bgp_peer2_suppressedprefixes (cbgpPeer2SuppressedPrefixes)</dt> 
 
<dt>cisco_bgp_peer2_withdrawnprefixes (cbgpPeer2WithdrawnPrefixes)</dt> 

</dl> <h3>METHODS</h3>
<dl> 
<dt>parse_cisco_bgp_peer2_entry_index</dt> 
<dd>Takes a cbgpPeer2Entry index as returned by all methods of the Cisco BGP Peer 2 Table methods. <p>Returns a list of type (numeric, cbgpPeer2Type), address length (in bytes: 4 for IPv4, 16 for IPv6) and the remote IP address as string.</p> </dd>
</dl>
