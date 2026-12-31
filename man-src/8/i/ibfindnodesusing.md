---
title: "ibfindnodesusing(8)"
name: "ibfindnodesusing"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ibfindnodesusing/"
description: "ibfindnodesusing – find a list of end nodes which are routed through the specified switch and port"
---

<p>ibfindnodesusing - find a list of end nodes which are routed through the specified switch and port</p> <h2>SYNOPSIS</h2>
<pre><code>ibfindnodesusing.pl [options] &lt;switch_guid|switch_name&gt; &lt;port&gt;</code></pre><h2>DESCRIPTION</h2>
<p>ibfindnodesusing.pl uses ibroute and detects the current nodes which are routed through both directions of the link specified. The link is specified by one switch port end; the script finds the remote end automatically.</p> <h2>OPTIONS</h2> <dl> 
<dt><b><b>-h</b></b></dt> 
<dd>show help</dd> 
<dt><b><b>-R</b></b></dt> 
<dd>Recalculate the ibnetdiscover information, ie do not use the cached information. This option is slower but should be used if the diag tools have not been used for some time or if there are other reasons to believe that the fabric has changed.</dd>
</dl><p><b>-C &lt;ca_name&gt;</b> use the specified ca_name.</p>
<p><b>-P &lt;ca_port&gt;</b> use the specified ca_port.</p> <h2>FILES</h2> <h3>CONFIG FILE</h3>
<p>/etc/infiniband-diags/ibdiag.conf</p>
<p>A global config file is provided to set some of the common options for all tools. See supplied config file for details.</p> <h3>NODE NAME MAP FILE FORMAT</h3>
<p>The node name map is used to specify user friendly names for nodes in the output. GUIDs are used to perform the lookup.</p>
<p>This functionality is provided by the opensm-libs package. See <b>opensm(8)</b> for the file location for your installation.</p>
<p><b>Generically:</b></p> 
<pre># comment
&lt;guid&gt; &quot;&lt;name&gt;&quot;
</pre>
<p><b>Example:</b></p> 
<pre># IB1
# Line cards
0x0008f104003f125c &quot;IB1 (Rack 11 slot 1   ) ISR9288/ISR9096 Voltaire sLB-24D&quot;
0x0008f104003f125d &quot;IB1 (Rack 11 slot 1   ) ISR9288/ISR9096 Voltaire sLB-24D&quot;
0x0008f104003f10d2 &quot;IB1 (Rack 11 slot 2   ) ISR9288/ISR9096 Voltaire sLB-24D&quot;
0x0008f104003f10d3 &quot;IB1 (Rack 11 slot 2   ) ISR9288/ISR9096 Voltaire sLB-24D&quot;
0x0008f104003f10bf &quot;IB1 (Rack 11 slot 12  ) ISR9288/ISR9096 Voltaire sLB-24D&quot;
# Spines
0x0008f10400400e2d &quot;IB1 (Rack 11 spine 1   ) ISR9288 Voltaire sFB-12D&quot;
0x0008f10400400e2e &quot;IB1 (Rack 11 spine 1   ) ISR9288 Voltaire sFB-12D&quot;
0x0008f10400400e2f &quot;IB1 (Rack 11 spine 1   ) ISR9288 Voltaire sFB-12D&quot;
0x0008f10400400e31 &quot;IB1 (Rack 11 spine 2   ) ISR9288 Voltaire sFB-12D&quot;
0x0008f10400400e32 &quot;IB1 (Rack 11 spine 2   ) ISR9288 Voltaire sFB-12D&quot;
# GUID   Node Name
0x0008f10400411a08 &quot;SW1  (Rack  3) ISR9024 Voltaire 9024D&quot;
0x0008f10400411a28 &quot;SW2  (Rack  3) ISR9024 Voltaire 9024D&quot;
0x0008f10400411a34 &quot;SW3  (Rack  3) ISR9024 Voltaire 9024D&quot;
0x0008f104004119d0 &quot;SW4  (Rack  3) ISR9024 Voltaire 9024D&quot;
</pre>
<h2>AUTHOR</h2> <dl> 
<dt><b>Ira Weiny</b></dt> 
<dd>&lt; &lt;ira.weiny@intel.com&gt; &gt;</dd>
</dl>
