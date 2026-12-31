---
title: "ibccquery(8)"
name: "ibccquery"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ibccquery/"
description: "IBCCQUERY – query congestion control settings/info"
---

<p>IBCCQUERY - query congestion control settings/info</p> <h2>SYNOPSIS</h2>
<pre><code>ibccquery [common_options] [-c cckey] &lt;op&gt; &lt;lid|guid&gt; [port]</code></pre><h2>DESCRIPTION</h2>
<p>ibccquery support the querying of settings and other information related to congestion control.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>Current supported operations and their parameters:</b></dt> 
<dd>CongestionInfo (CI) &lt;addr&gt; CongestionKeyInfo (CK) &lt;addr&gt; CongestionLog (CL) &lt;addr&gt; SwitchCongestionSetting (SS) &lt;addr&gt; SwitchPortCongestionSetting (SP) &lt;addr&gt; [&lt;portnum&gt;] CACongestionSetting (CS) &lt;addr&gt; CongestionControlTable (CT) &lt;addr&gt; Timestamp (TI) &lt;addr&gt;</dd>
</dl><p><b>--cckey, -c &lt;cckey&gt;</b> Specify a congestion control (CC) key. If none is specified, a key of 0 is used.</p> <h3>Debugging flags</h3> <dl> 
<dt><b>-d</b></dt> 
<dd>raise the IB debugging level. May be used several times (-ddd or -d -d -d).</dd>
</dl><dl> 
<dt><b>-e</b></dt> 
<dd>show send and receive errors (timeouts and others)</dd>
</dl><p><b>-h, --help</b> show the usage message</p> <dl> 
<dt><b><b>-v, --verbose</b></b></dt> 
<dd>increase the application verbosity level. May be used several times (-vv or -v -v -v)</dd>
</dl><p><b>-V, --version</b> show the version info.</p> <h3>Addressing Flags</h3>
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
<h3>Configuration flags</h3> <dl> 
<dt><b><b>-y, --m_key &lt;key&gt;</b></b></dt> 
<dd>use the specified M_key for requests. If non-numeric value (like 'x') is specified then a value will be prompted for.</dd>
</dl><p><b>--config, -z &lt;config_file&gt;</b> Specify alternate config file.</p> <p>Default: /etc/infiniband-diags/ibdiag.conf</p><h2>FILES</h2> <h3>CONFIG FILE</h3>
<p>/etc/infiniband-diags/ibdiag.conf</p>
<p>A global config file is provided to set some of the common options for all tools. See supplied config file for details.</p> <h2>EXAMPLES</h2> 
<pre>ibccquery CongestionInfo 3              # Congestion Info by lid
ibccquery SwitchPortCongestionSetting 3 # Query all Switch Port Congestion Settings
ibccquery SwitchPortCongestionSetting 3 1 # Query Switch Port Congestion Setting for port 1
</pre>
<h2>AUTHOR</h2> <dl> 
<dt><b>Albert Chu</b></dt> 
<dd>&lt; &lt;chu11@llnl.gov&gt; &gt;</dd>
</dl>
