---
title: "SNMP::Info::CiscoStpExtensions(3)"
name: "snmp-info-ciscostpextensions"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-ciscostpextensions/"
description: "SNMP::Info::CiscoStpExtensions – SNMP Interface to \"CISCO-STP-EXTENSIONS-MIB\""
---

<p>SNMP::Info::CiscoStpExtensions – SNMP Interface to &quot;CISCO-STP-EXTENSIONS-MIB&quot;</p> <h2>AUTHOR</h2>
<p>Carlos Vicente</p> <h2>SYNOPSIS</h2>
<pre><code>   my $stpx = new SNMP::Info(
                         AutoSpecify =&gt; 1,
                         Debug       =&gt; 1,
                         DestHost    =&gt; 'myswitch',
                         Community   =&gt; 'public',
                         Version     =&gt; 2
                       )
   or die "Can't connect to DestHost.\n";
   my $class = $stpx-&gt;class();
   print " Using device sub class : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>Create or use a subclass of SNMP::Info that inherits this class. Do not use directly.</p>
<p>For debugging you can call <b>new()</b> directly as you would in SNMP::Info</p>

<pre> my $stpx = new SNMP::Info::CiscoStpExtensions(...);
</pre> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info</dt> 
 
<dt>SNMP::Info::Bridge</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt><i>CISCO-STP-EXTENSIONS-MIB</i></dt> 

</dl> <h2>GLOBALS</h2>
<p>These are methods that return scalar values from SNMP</p>
<dl> 
<dt>$stpx-&gt;<b>stp_ver()</b></dt> 
<dd>Returns the particular STP version running on this device. Meant to override <b>SNMP::Info::Brigde::stp_ver()</b> <p>Values: &quot;pvstPlus&quot;, &quot;mistp&quot;, &quot;mistpPvstPlus&quot;, &quot;mst&quot;, &quot;rapidPvstPlus&quot;</p> <p>(&quot;stpxSpanningTreeType&quot;)</p> </dd>
</dl> <h2>TABLE METHODS</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p>
<dl> 
<dt>$stpx-&gt;<b>mst_config_digest()</b></dt> 
<dd>Returns the Multiple Spanning Tree (MST) configuration digest <p>(&quot;stpxSMSTConfigDigest&quot;)</p> </dd> 
<dt>$stpx-&gt;<b>mst_region_name()</b></dt> 
<dd>Returns the Multiple Spanning Tree (MST) region name <p>(&quot;stpxMSTRegionName&quot;)</p> </dd> 
<dt>$stpx-&gt;<b>mst_region_rev()</b></dt> 
<dd>Returns the Multiple Spanning Tree (MST) region name <p>(&quot;stpxSMSTRegionRevision&quot;)</p> </dd> 
<dt>$stpx-&gt;<b>mst_vlan2instance()</b></dt> 
<dd>Returns the mapping of vlan to MST instance in the form of a hash reference with key = VLAN id, value = STP instance</dd> 
<dt>$stpx-&gt;<b>i_rootguard_enabled()</b></dt> 
<dd>Returns 1 or 0 depending on whether &quot;RootGuard&quot; is enabled on a given port. Format is a hash reference with key = &quot;ifIndex&quot;, value = [1|0] <p>(&quot;stpxRootGuardConfigEnabled&quot;)</p> </dd> 
<dt>$stpx-&gt;<b>i_loopguard_enabled()</b></dt> 
<dd>Returns 1 or 0 depending on whether &quot;LoopGuard&quot; is enabled on a given port. Format is a hash reference with key = &quot;ifIndex&quot;, value = [1|0] <p>(&quot;stpxLoopGuardConfigEnabled&quot;)</p> </dd> 
<dt>$stpx-&gt;<b>i_bpduguard_enabled()</b></dt> 
<dd>Returns 1 or 0 depending on whether &quot;BpduGuard&quot; is enabled on a given port. Format is a hash reference with key = &quot;ifIndex&quot;, value = [1|0] <p>(&quot;stpxFastStartPortBpduGuardMode&quot;)</p> </dd> 
<dt>$stpx-&gt;<b>i_bpdufilter_enabled()</b></dt> 
<dd>Returns 1 or 0 depending on whether &quot;BpduFilter&quot; is enabled on a given port. Format is a hash reference with key = &quot;ifIndex&quot;, value = [1|0] <p>(&quot;stpxFastStartBpduFilterEnable&quot;)</p> </dd> 
<dt>$stpx-&gt;<b>i_faststart_enabled()</b></dt> 
<dd>Returns 1 or 0 depending on whether FastStart (aka PortFast) is enabled on a given port. Format is a hash reference with key = &quot;ifIndex&quot;, value = [1|0] <p>(&quot;stpxFastStartPortEnable&quot; and &quot;stpxFastStartPortMode&quot;)</p> </dd>
</dl> <h2>MUNGES</h2>
<dl> 
<dt><b>oct2str()</b></dt> 
<dd>Unpacks H* into a string</dd>
</dl>
