---
title: "saquery(8)"
name: "saquery"
section: "8"
letter: "s"
url: "/docs/linux/man/8-saquery/"
description: "saquery – query InfiniBand subnet administration attributes"
---

<p>saquery - query InfiniBand subnet administration attributes</p> <h2>SYNOPSIS</h2>
<pre><code>saquery [options] [&lt;name&gt; | &lt;lid&gt; | &lt;guid&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>saquery issues the selected SA query. Node records are queried by default.</p> <h2>OPTIONS</h2> <dl> 
<dt><b><b>-p</b></b></dt> 
<dd>get PathRecord info</dd> 
<dt><b><b>-N</b></b></dt> 
<dd>get NodeRecord info</dd> 
<dt><b><b>-D, --list</b></b></dt> 
<dd>get NodeDescriptions of CAs only</dd> 
<dt><b><b>-S</b></b></dt> 
<dd>get ServiceRecord info</dd> 
<dt><b><b>-I</b></b></dt> 
<dd>get InformInfoRecord (subscription) info</dd> 
<dt><b><b>-L</b></b></dt> 
<dd>return the Lids of the name specified</dd> 
<dt><b><b>-l</b></b></dt> 
<dd>return the unique Lid of the name specified</dd> 
<dt><b><b>-G</b></b></dt> 
<dd>return the Guids of the name specified</dd> 
<dt><b><b>-O</b></b></dt> 
<dd>return the name for the Lid specified</dd> 
<dt><b><b>-U</b></b></dt> 
<dd>return the name for the Guid specified</dd> 
<dt><b><b>-c</b></b></dt> 
<dd>get the SA's class port info</dd> 
<dt><b><b>-s</b></b></dt> 
<dd>return the PortInfoRecords with isSM or isSMdisabled capability mask bit on</dd> 
<dt><b><b>-g</b></b></dt> 
<dd>get multicast group info</dd> 
<dt><b><b>-m</b></b></dt> 
<dd>get multicast member info. If a group is specified, limit the output to the group specified and print one line containing only the GUID and node description for each entry. Example: saquery -m 0xc000</dd> 
<dt><b><b>-x</b></b></dt> 
<dd>get LinkRecord info</dd> 
<dt><b><b>--src-to-dst &lt;src:dst&gt;</b></b></dt> 
<dd>get a PathRecord for &lt;src:dst&gt; where src and dst are either node names or LIDs</dd> 
<dt><b><b>--sgid-to-dgid &lt;sgid:dgid&gt;</b></b></dt> 
<dd>get a PathRecord for <b>sgid</b> to <b>dgid</b> where both GIDs are in an IPv6 format acceptable to <b>inet_pton (3)</b></dd> 
<dt><b><b>--smkey &lt;val&gt;</b></b></dt> 
<dd>use SM_Key value for the query. Will be used only with &quot;trusted&quot; queries. If non-numeric value (like 'x') is specified then saquery will prompt for a value. Default (when not specified here or in /etc/infiniband-diags/ibdiag.conf) is to use SM_Key == 0 (or &quot;untrusted&quot;)</dd>
</dl><dl> 
<dt><b><b>-K, --show_keys</b></b></dt> 
<dd>show security keys (mkey, smkey, etc.) associated with the request.</dd>
</dl><p><b>--slid &lt;lid&gt;</b> Source LID (PathRecord)</p>
<p><b>--dlid &lt;lid&gt;</b> Destination LID (PathRecord)</p>
<p><b>--mlid &lt;lid&gt;</b> Multicast LID (MCMemberRecord)</p>
<p><b>--sgid &lt;gid&gt;</b> Source GID (IPv6 format) (PathRecord)</p>
<p><b>--dgid &lt;gid&gt;</b> Destination GID (IPv6 format) (PathRecord)</p>
<p><b>--gid &lt;gid&gt;</b> Port GID (MCMemberRecord)</p>
<p><b>--mgid &lt;gid&gt;</b> Multicast GID (MCMemberRecord)</p>
<p><b>--reversible</b> Reversible path (PathRecord)</p>
<p><b>--numb_path</b> Number of paths (PathRecord)</p> <dl> 
<dt><b><b>--pkey</b> P_Key (PathRecord, MCMemberRecord). If non-numeric value (like 'x')</b></dt> 
<dd>is specified then saquery will prompt for a value. Note this is the P_Key <i>value</i> queried for, not the P_Key table index of the request MAD itself (see <b>--pkey-idx</b>).</dd>
</dl><p><b>--qos_class</b> QoS Class (PathRecord)</p>
<p><b>--sl</b> Service level (PathRecord, MCMemberRecord)</p>
<p><b>--mtu</b> MTU and selector (PathRecord, MCMemberRecord)</p>
<p><b>--rate</b> Rate and selector (PathRecord, MCMemberRecord)</p>
<p><b>--pkt_lifetime</b> Packet lifetime and selector (PathRecord, MCMemberRecord)</p> <dl> 
<dt><b><b>--qkey</b> Q_Key (MCMemberRecord). If non-numeric value (like 'x') is specified</b></dt> 
<dd>then saquery will prompt for a value</dd>
</dl><p><b>--tclass</b> Traffic Class (PathRecord, MCMemberRecord)</p>
<p><b>--flow_label</b> Flow Label (PathRecord, MCMemberRecord)</p>
<p><b>--hop_limit</b> Hop limit (PathRecord, MCMemberRecord)</p>
<p><b>--scope</b> Scope (MCMemberRecord)</p>
<p><b>--join_state</b> Join state (MCMemberRecord)</p>
<p><b>--proxy_join</b> Proxy join (MCMemberRecord)</p>
<p><b>--service_id</b> ServiceID (PathRecord)</p>
<p>Supported query names (and aliases):</p> 
<pre>ClassPortInfo (CPI)
NodeRecord (NR) [lid]
PortInfoRecord (PIR) [[lid]/[port]/[options]]
SL2VLTableRecord (SL2VL) [[lid]/[in_port]/[out_port]]
PKeyTableRecord (PKTR) [[lid]/[port]/[block]]
VLArbitrationTableRecord (VLAR) [[lid]/[port]/[block]]
InformInfoRecord (IIR)
LinkRecord (LR) [[from_lid]/[from_port]] [[to_lid]/[to_port]]
ServiceRecord (SR)
PathRecord (PR)
MCMemberRecord (MCMR)
LFTRecord (LFTR) [[lid]/[block]]
MFTRecord (MFTR) [[mlid]/[position]/[block]]
GUIDInfoRecord (GIR) [[lid]/[block]]
SwitchInfoRecord (SWIR) [lid]
SMInfoRecord (SMIR) [lid]
</pre>
<h3>Port Selection flags</h3>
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
<p><b>-t, --timeout &lt;timeout_ms&gt;</b> override the default timeout for the solicited mads.</p> <dl> 
<dt><b><b>--outstanding_smps, -o &lt;val&gt;</b></b></dt> 
<dd>Specify the number of outstanding SMP's which should be issued during the scan <p>Default: 2</p> </dd>
</dl><p><b>--node-name-map &lt;node-name-map&gt;</b> Specify a node name map.</p> <p>This file maps GUIDs to more user friendly names. See FILES section.</p><p><b>--config, -z &lt;config_file&gt;</b> Specify alternate config file.</p> <p>Default: /etc/infiniband-diags/ibdiag.conf</p><h2>COMMON FILES</h2> <h3>CONFIG FILE</h3>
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
<h2>DEPENDENCIES</h2>
<p>OpenSM (or other running SM/SA), libosmcomp, libibumad, libibmad</p> <h2>AUTHORS</h2> <dl> 
<dt><b>Ira Weiny</b></dt> 
<dd>&lt; &lt;ira.weiny@intel.com&gt; &gt;</dd> 
<dt><b>Hal Rosenstock</b></dt> 
<dd>&lt; &lt;halr@mellanox.com&gt; &gt;</dd>
</dl>
