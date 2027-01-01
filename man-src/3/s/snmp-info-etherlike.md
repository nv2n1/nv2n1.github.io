---
title: "SNMP::Info::EtherLike(3)"
name: "snmp-info-etherlike"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-etherlike/"
description: "SNMP::Info::EtherLike – SNMP Interface to SNMP ETHERLIKE-MIB RFC 1398"
---

<p>SNMP::Info::EtherLike – SNMP Interface to SNMP ETHERLIKE-MIB RFC 1398</p> <h2>AUTHOR</h2>
<p>Max Baker</p> <h2>SYNOPSIS</h2>
<pre><code> my $el = new SNMP::Info (
                             AutoSpecify =&gt; 1,
                             Debug       =&gt; 1,
                             DestHost    =&gt; 'router',
                             Community   =&gt; 'public',
                             Version     =&gt; 2
                           );
 my $class = $el-&gt;class();
 print " Using device sub class : $class\n";
 # Find the duplex setting for a port on a device that implements
 # ETHERLIKE-MIB
 my $interfaces = $el-&gt;interfaces();
 my $el_index   = $el-&gt;el_index();
 my $el_duplex  = $el-&gt;el_duplex();
 foreach my $el_port (keys %$el_duplex){
    my $duplex = $el_duplex-&gt;{$el_port};
    my $iid    = $el_index-&gt;{$el_port};
    my $port   = $interfaces-&gt;{$iid};
    print "PORT:$port set to duplex:$duplex\n";
 }</code></pre><h2>DESCRIPTION</h2>
<p>SNMP::Info::EtherLike is a subclass of SNMP::Info that supplies access to the <i>ETHERLIKE-MIB</i> used by some Layer 3 Devices such as Cisco routers.</p>
<p>See RFC 1398 for more details.</p>
<p>Use or create a subclass of SNMP::Info that inherits this one. Do not use directly.</p> <h3>Inherited Classes</h3>
<p>None.</p> <h3>Required MIBs</h3>
<dl> 
<dt><i>ETHERLIKE-MIB</i></dt> 

</dl> <h2>GLOBALS</h2>
<p>These are methods that return scalar values from SNMP</p>
<dl> 
<dt>None</dt> 

</dl> <h2>TABLE METHODS</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p> <h3>ETHERLIKE STATS TABLE (&quot;dot3StatsTable&quot;)</h3>
<dl> 
<dt>$el-&gt;<b>el_index()</b></dt> 
<dd>Returns reference to hash. Indexes Stats Table to the interface index (iid). <p>(&quot;dot3StatsIndex&quot;)</p> </dd> 
<dt>$el-&gt;<b>el_duplex()</b></dt> 
<dd>Returns reference to hash. Indexes Stats Table to Duplex Status of port. <p>(&quot;dot3StatsDuplexStatus&quot;)</p> </dd> 
<dt>$el-&gt;<b>el_chipset()</b></dt> 
<dd>(&quot;dot3StatsEtherChipSet&quot;)</dd> 
<dt>$el-&gt;<b>el_coll_excess()</b></dt> 
<dd>(&quot;dot3StatsExcessiveCollisions&quot;)</dd> 
<dt>$el-&gt;<b>el_coll_late()</b></dt> 
<dd>(&quot;dot3StatsLateCollisions&quot;)</dd> 
<dt>$el-&gt;<b>el_coll_mult()</b></dt> 
<dd>(&quot;dot3StatsMultipleCollisionFrames&quot;)</dd> 
<dt>$el-&gt;<b>el_coll_single()</b></dt> 
<dd>(&quot;dot3StatsSingleCollisionFrames&quot;)</dd> 
<dt>$el-&gt;<b>el_error_alignment()</b></dt> 
<dd>(&quot;dot3StatsAlignmentErrors&quot;)</dd> 
<dt>$el-&gt;<b>el_error_fcs()</b></dt> 
<dd>(&quot;dot3StatsFCSErrors&quot;)</dd> 
<dt>$el-&gt;<b>el_error_cs()</b></dt> 
<dd>(&quot;dot3StatsCarrierSenseErrors&quot;)</dd> 
<dt>$el-&gt;<b>el_error_frame()</b></dt> 
<dd>(&quot;dot3StatsFrameTooLongs&quot;)</dd> 
<dt>$el-&gt;<b>el_error_mac_rec()</b></dt> 
<dd>(&quot;dot3StatsInternalMacReceiveErrors&quot;)</dd> 
<dt>$el-&gt;<b>el_error_mac_xmit()</b></dt> 
<dd>(&quot;dot3StatsInternalMacTransmitErrors&quot;)</dd> 
<dt>$el-&gt;<b>el_error_sqe()</b></dt> 
<dd>(&quot;dot3StatsSQETestErrors&quot;)</dd> 
<dt>$el-&gt;<b>el_error_symbol()</b></dt> 
<dd>(&quot;dot3StatsSymbolErrors&quot;)</dd> 
<dt>$el-&gt;<b>el_xmit_defer()</b></dt> 
<dd>(&quot;dot3StatsDeferredTransmissions&quot;)</dd> 
<dt>$el-&gt;<b>el_coll_count()</b></dt> 
<dd>(&quot;dot3CollCount&quot;)</dd> 
<dt>$el-&gt;<b>el_coll_freq()</b></dt> 
<dd>(&quot;dot3CollFrequencies&quot;)</dd>
</dl> <h2>Data Munging Callback Subroutines</h2>
<dl> 
<dt>$el-&gt;<b>munge_el_duplex()</b></dt> 
<dd>Removes 'Duplex' from the end of a string.</dd>
</dl>
