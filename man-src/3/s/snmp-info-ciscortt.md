---
title: "SNMP::Info::CiscoRTT(3)"
name: "snmp-info-ciscortt"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-ciscortt/"
description: "SNMP::Info::CiscoRTT – SNMP Interface to Cisco's Round Trip Time MIBs"
---

<p>SNMP::Info::CiscoRTT – SNMP Interface to Cisco's Round Trip Time MIBs</p> <h2>AUTHOR</h2>
<p>Alexander Hartmaier</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $rtt = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'myswitch',
                          Community   =&gt; 'public',
                          Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
 my $class = $rtt-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>SNMP::Info::CiscoRTT is a subclass of SNMP::Info that provides information about a cisco device's RTT values.</p>
<p>Use or create in a subclass of SNMP::Info. Do not use directly.</p> <h3>Inherited Classes</h3>
<p>none.</p> <h3>Required MIBs</h3>
<dl> 
<dt><i>CISCO-RTTMON-MIB</i></dt> 

</dl> <h2>GLOBALS</h2>
<p>None</p> <h2>TABLE METHODS</h2> <h3>Overall Control Group Table</h3>
<p>This table is from &quot;CISCO-RTTMON-MIB::rttMonCtrlAdminTable&quot;</p>
<dl> 
<dt>$rtt-&gt;<b>rtt_desc()</b></dt> 
<dd>(&quot;rttMonCtrlAdminOwner&quot;)</dd>
</dl> <h3>Overall Control Group Table</h3>
<p>This table is from &quot;CISCO-RTTMON-MIB::rttMonCtrl&quot;</p>
<dl> 
<dt>$rtt-&gt;<b>rtt_last()</b></dt> 
<dd>(&quot;rttMonLatestRttOperCompletionTime&quot;)</dd>
</dl>
