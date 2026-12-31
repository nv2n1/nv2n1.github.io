---
title: "smpquery(8)"
name: "smpquery"
section: "8"
letter: "s"
url: "/docs/linux/man/8-smpquery/"
description: "smpquery – query InfiniBand subnet management attributes"
---

<p>smpquery - query InfiniBand subnet management attributes</p> <h2>SYNOPSIS</h2>
<pre><code>smpquery [options] &lt;op&gt; &lt;dest dr_path|lid|guid&gt; [op params]</code></pre><h2>DESCRIPTION</h2>
<p>smpquery allows a basic subset of standard SMP queries including the following: node info, node description, switch info, port info. Fields are displayed in human readable format.</p> <h2>OPTIONS</h2>
<p>Current supported operations (case insensitive) and their parameters:</p> 
<pre>Nodeinfo (NI) &lt;addr&gt;
Nodedesc (ND) &lt;addr&gt;
Portinfo (PI) &lt;addr&gt; [&lt;portnum&gt;]     # default port is zero
PortInfoExtended (PIE) &lt;addr&gt; [&lt;portnum&gt;]
Switchinfo (SI) &lt;addr&gt;
PKeyTable (PKeys) &lt;addr&gt; [&lt;portnum&gt;]
SL2VLTable (SL2VL) &lt;addr&gt; [&lt;portnum&gt;]
VLArbitration (VLArb) &lt;addr&gt; [&lt;portnum&gt;]
GUIDInfo (GI) &lt;addr&gt;
MlnxExtPortInfo (MEPI) &lt;addr&gt; [&lt;portnum&gt;]  # default port is zero
</pre>
<dl> 
<dt><b><b>-c, --combined</b></b></dt> 
<dd>Use Combined route address argument <b>&lt;lid&gt; &lt;DR_Path&gt;</b></dd> 
<dt><b><b>-x, --extended</b></b></dt> 
<dd>Set SMSupportsExtendedSpeeds bit 31 in AttributeModifier (only impacts PortInfo queries).</dd>
</dl><dl> 
<dt><b><b>-K, --show_keys</b></b></dt> 
<dd>show security keys (mkey, smkey, etc.) associated with the request.</dd>
</dl><h3>Addressing Flags</h3>
<p><b>-D, --Direct</b> The address specified is a directed route</p> 
<pre>Examples:
   [options] -D [options] &quot;0&quot;          # self port
   [options] -D [options] &quot;0,1,2,1,4&quot;  # out via port 1, then 2, ...
   (Note the second number in the path specified must match the port being
   used.  This can be specified using the port selection flag '-P' or the
   port found through the automatic selection process.)
</pre>
<p><b>-G, --Guid</b> The address specified is a Port GUID</p>
<p><b>-L, --Lid</b> The address specified is a LID</p>
<p><b>-s, --sm_port &lt;smlid&gt;</b> use 'smlid' as the target lid for SA queries.</p> <h3>Port Selection flags</h3>
<p><b>-C, --Ca &lt;ca_name&gt;</b> use the specified ca_name.</p>
<p><b>-P, --Port &lt;ca_port&gt;</b> use the specified ca_port.</p> <dl> 
<dt><b><b>-Y, --pkey-idx &lt;idx&gt;</b></b></dt> 
<dd>P_Key table index (0-65535, default 0) used for the outgoing SA/GMP MADs. SMP (SMI directed-route/LID-routed) MADs always use P_Key index 0.</dd>
</dl><h3>Local port Selection</h3>
<p>Multiple port/Multiple CA support: when no IB device or port is specified (see the &quot;local umad parameters&quot; below), the libibumad library selects the port to use by the following criteria:</p> <dl> 
<dt>1.</dt> 
<dd>the first port that is ACTIVE.</dd> 
<dt>2.</dt> 
<dd>if not found, the first port that is UP (physical link up).</dd>
</dl>
<p>If a port and/or CA name is specified, the libibumad library attempts to fulfill the user request, and will fail if it is not possible.</p>
<p>For example:</p> 
<pre>ibaddr                 # use the first port (criteria #1 above)
ibaddr -C mthca1       # pick the best port from &quot;mthca1&quot; only.
ibaddr -P 2            # use the second (active/up) port from the first available IB device.
ibaddr -C mthca0 -P 2  # use the specified port only.
</pre>
<h3>Debugging flags</h3> <dl> 
<dt><b>-d</b></dt> 
<dd>raise the IB debugging level. May be used several times (-ddd or -d -d -d).</dd>
</dl><dl> 
<dt><b>-e</b></dt> 
<dd>show send and receive errors (timeouts and others)</dd>
</dl><p><b>-h, --help</b> show the usage message</p> <dl> 
<dt><b><b>-v, --verbose</b></b></dt> 
<dd>increase the application verbosity level. May be used several times (-vv or -v -v -v)</dd>
</dl><p><b>-V, --version</b> show the version info.</p> <h3>Configuration flags</h3>
<p><b>-t, --timeout &lt;timeout_ms&gt;</b> override the default timeout for the solicited mads.</p>
<p><b>--node-name-map &lt;node-name-map&gt;</b> Specify a node name map.</p> <p>This file maps GUIDs to more user friendly names. See FILES section.</p><dl> 
<dt><b><b>-y, --m_key &lt;key&gt;</b></b></dt> 
<dd>use the specified M_key for requests. If non-numeric value (like 'x') is specified then a value will be prompted for.</dd>
</dl><p><b>--config, -z &lt;config_file&gt;</b> Specify alternate config file.</p> <p>Default: /etc/infiniband-diags/ibdiag.conf</p><h2>FILES</h2> <h3>CONFIG FILE</h3>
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
<h2>EXAMPLES</h2> 
<pre>smpquery portinfo 3 1                     # portinfo by lid, with port modifier
smpquery -G switchinfo 0x2C9000100D051 1  # switchinfo by guid
smpquery -D nodeinfo 0                    # nodeinfo by direct route
smpquery -c nodeinfo 6 0,12               # nodeinfo by combined route
</pre>
<h2>SEE ALSO</h2>
<p>smpdump (8)</p> <h2>AUTHOR</h2> <dl> 
<dt><b>Hal Rosenstock</b></dt> 
<dd>&lt; &lt;hal@mellanox.com&gt; &gt;</dd>
</dl>
