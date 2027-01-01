---
title: "SNMP::Info::AdslLine(3)"
name: "snmp-info-adslline"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-adslline/"
description: "SNMP::Info::AdslLine – SNMP Interface to the ADSL-LINE-MIB"
---

<p>SNMP::Info::AdslLine – SNMP Interface to the ADSL-LINE-MIB</p> <h2>AUTHOR</h2>
<p>Alexander Hartmaier</p> <h2>SYNOPSIS</h2>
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
<p>SNMP::Info::AdslLine is a subclass of SNMP::Info that provides information about the adsl interfaces of a device.</p>
<p>Use or create in a subclass of SNMP::Info. Do not use directly.</p> <h3>Inherited Classes</h3>
<p>none.</p> <h3>Required MIBs</h3>
<dl> 
<dt><i>ADSL-LINE-MIB</i></dt> 

</dl> <h2>GLOBALS</h2>
<dl> 
<dt>none</dt> 

</dl> <h2>TABLE METHODS</h2> <h3>ATUC channel table (&quot;adslAtucChanTable&quot;)</h3>
<p>This table provides one row for each ATUC channel. ADSL channel interfaces are those &quot;ifEntries&quot; where &quot;ifType&quot; is equal to adslInterleave(124) or adslFast(125).</p>
<dl> 
<dt>$info-&gt;<b>adsl_atuc_interleave_delay()</b></dt> 
<dd>(&quot;adslAtucChanInterleaveDelay&quot;)</dd> 
<dt>$info-&gt;<b>adsl_atuc_curr_tx_rate()</b></dt> 
<dd>(&quot;adslAtucChanCurrTxRate&quot;)</dd> 
<dt>$info-&gt;<b>adsl_atuc_prev_tx_rate()</b></dt> 
<dd>(&quot;adslAtucChanPrevTxRate&quot;)</dd> 
<dt>$info-&gt;<b>adsl_atuc_crc_block_len()</b></dt> 
<dd>(&quot;adslAtucChanCrcBlockLength&quot;)</dd>
</dl> <h3>ATUR channel table (&quot;adslAturChanTable&quot;)</h3>
<p>This table provides one row for each ATUR channel. ADSL channel interfaces are those &quot;ifEntries&quot; where &quot;ifType&quot; is equal to adslInterleave(124) or adslFast(125).</p>
<dl> 
<dt>$info-&gt;<b>adsl_atur_interleave_delay()</b></dt> 
<dd>(&quot;adslAturChanInterleaveDelay&quot;)</dd> 
<dt>$info-&gt;<b>adsl_atur_curr_tx_rate()</b></dt> 
<dd>(&quot;adslAturChanCurrTxRate&quot;)</dd> 
<dt>$info-&gt;<b>adsl_atur_prev_tx_rate()</b></dt> 
<dd>(&quot;adslAturChanPrevTxRate&quot;)</dd> 
<dt>$info-&gt;<b>adsl_atur_crc_block_len()</b></dt> 
<dd>(&quot;adslAturChanCrcBlockLength&quot;)</dd>
</dl>
