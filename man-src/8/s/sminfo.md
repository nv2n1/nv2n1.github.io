---
title: "sminfo(8)"
name: "sminfo"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sminfo/"
description: "sminfo – query InfiniBand SMInfo attribute"
---

<p>sminfo - query InfiniBand SMInfo attribute</p> <h2>SYNOPSIS</h2>
<pre><code>sminfo [options] sm_lid | sm_dr_path [modifier]</code></pre><h2>DESCRIPTION</h2>
<p>Optionally set and display the output of a sminfo query in human readable format. The target SM is the one listed in the local port info, or the SM specified by the optional SM lid or by the SM direct routed path.</p>
<p>Note: using sminfo for any purposes other then simple query may be very dangerous, and may result in a malfunction of the target SM.</p> <h2>OPTIONS</h2> <dl> 
<dt><b><b>-s, --state &lt;state&gt;</b> set SM state</b></dt> 
<dd>0 not active <p>1 discovering</p> <p>2 standby</p> <p>3 master</p> </dd>
</dl><p><b>-p, --priority &lt;priority&gt;</b> set priority (0-15)</p>
<p><b>-a, --activity &lt;val&gt;</b> set activity count</p> <h3>Addressing Flags</h3>
<p><b>-D, --Direct</b> The address specified is a directed route</p> 
<pre>Examples:
   [options] -D [options] &quot;0&quot;          # self port
   [options] -D [options] &quot;0,1,2,1,4&quot;  # out via port 1, then 2, ...
   (Note the second number in the path specified must match the port being
   used.  This can be specified using the port selection flag '-P' or the
   port found through the automatic selection process.)
</pre>
<p><b>-G, --Guid</b> The address specified is a Port GUID</p>
<p><b>-L, --Lid</b> The address specified is a LID</p> <h3>Port Selection flags</h3>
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
<dt><b><b>-y, --m_key &lt;key&gt;</b></b></dt> 
<dd>use the specified M_key for requests. If non-numeric value (like 'x') is specified then a value will be prompted for.</dd>
</dl><p><b>--config, -z &lt;config_file&gt;</b> Specify alternate config file.</p> <p>Default: /etc/infiniband-diags/ibdiag.conf</p><h2>FILES</h2> <h3>CONFIG FILE</h3>
<p>/etc/infiniband-diags/ibdiag.conf</p>
<p>A global config file is provided to set some of the common options for all tools. See supplied config file for details.</p> <h2>EXAMPLES</h2> 
<pre>sminfo                  # local port\'s sminfo
sminfo 32               # show sminfo of lid 32
sminfo  -G 0x8f1040023  # same but using guid address
</pre>
<h2>SEE ALSO</h2>
<p>smpdump (8)</p> <h2>AUTHOR</h2> <dl> 
<dt><b>Hal Rosenstock</b></dt> 
<dd>&lt; &lt;halr@voltaire.com&gt; &gt;</dd>
</dl>
