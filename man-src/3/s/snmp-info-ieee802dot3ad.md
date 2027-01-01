---
title: "SNMP::Info::IEEE802dot3ad(3)"
name: "snmp-info-ieee802dot3ad"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-ieee802dot3ad/"
description: "SNMP::Info::IEEE802dot3ad – SNMP Interface to IEEE Aggregated Links"
---

<p>SNMP::Info::IEEE802dot3ad – SNMP Interface to IEEE Aggregated Links</p> <h2>AUTHOR</h2>
<p>SNMP::Info Developers</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $info = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'myrouter',
                          Community   =&gt; 'public',
                          Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
 my $class = $info-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>This class provides access to Aggregated Links configuration on devices implementing &quot;IEEE8023-LAG-MIB&quot;.</p>
<p>Use or create in a subclass of SNMP::Info. Do not use directly.</p> <h3>Inherited Classes</h3>
<p>SNMP::Info::Aggregate</p> <h3>Required MIBs</h3>
<dl> 
<dt><i>IEEE8023-LAG-MIB</i></dt> 

</dl> <h2>METHODS</h2>
<dl> 
<dt>&quot;agg_ports_lag&quot;</dt> 
<dd>Returns a HASH reference mapping from slave to master port for each member of a port bundle on the device. Keys are ifIndex of the slave ports, Values are ifIndex of the corresponding master ports.</dd>
</dl>
