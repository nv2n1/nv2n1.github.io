---
title: "ibportstate(8)"
name: "ibportstate"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ibportstate/"
description: "IBPORTSTATE – handle port (physical) state and link speed of an InfiniBand port"
---

<p>IBPORTSTATE - handle port (physical) state and link speed of an InfiniBand port</p> <h2>SYNOPSIS</h2>
<pre><code>ibportstate [options] &lt;dest dr_path|lid|guid&gt; &lt;portnum&gt; [&lt;op&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>ibportstate allows the port state and port physical state of an IB port to be queried (in addition to link width and speed being validated relative to the peer port when the port queried is a switch port), or a switch port to be disabled, enabled, or reset. InfiniBand HCA port state may be changed locally without the knowledge of the Subnet Manager. It also allows the link speed/width enabled on any IB port to be adjusted.</p> <h2>OPTIONS</h2> <dl> 
<dt><b><b>&lt;op&gt;</b></b></dt> 

</dl> <dl> 
<dt><b>Supported ops: enable, disable, reset, speed, espeed, fdr10, width, query,</b></dt> 
<dd>on, off, down, arm, active, vls, mtu, lid, smlid, lmc, mkey, mkeylease, mkeyprot (Default is query)</dd>
</dl>
<p><b>enable, disable, and reset</b> change or reset a switch or HCA port state (You must specify the CA name and Port number when locally change CA port state.)</p>
<p><b>off</b> change the port state to disable.</p>
<p><b>on</b> change the port state to enable(only when the current state is disable).</p>
<p><b>speed and width</b> are allowed on any port</p>
<p><b>speed</b> values are the legal values for PortInfo:LinkSpeedEnabled (An error is indicated if PortInfo:LinkSpeedSupported does not support this setting)</p>
<p><b>espeed</b> is allowed on any port supporting extended link speeds</p>
<p><b>fdr10</b> is allowed on any port supporting fdr10 (An error is indicated if port's capability mask indicates extended link speeds are not supported or if PortInfo:LinkSpeedExtSupported does not support this setting)</p>
<p><b>width</b> values are legal values for PortInfo:LinkWidthEnabled (An error is indicated if PortInfo:LinkWidthSupported does not support this setting) (NOTE: Speed and width changes are not effected until the port goes through link renegotiation)</p>
<p><b>query</b> also validates port characteristics (link width, speed, espeed, and fdr10) based on the peer port. This checking is done when the port queried is a switch port as it relies on combined routing (an initial LID route with directed routing to the peer) which can only be done on a switch. This peer port validation feature of query op requires LID routing to be functioning in the subnet.</p>
<p><b>mkey, mkeylease, and mkeyprot</b> are only allowed on CAs, routers, or switch port 0 (An error is generated if attempted on external switch ports). Hexadecimal and octal mkeys may be specified by prepending the key with '0x' or '0', respectively. If a non-numeric value (like 'x') is specified for the mkey, then ibportstate will prompt for a value.</p><h3>Addressing Flags</h3>
<p><b>-L, --Lid</b> The address specified is a LID</p>
<p><b>-G, --Guid</b> The address specified is a Port GUID</p>
<p><b>-D, --Direct</b> The address specified is a directed route</p> 
<pre>Examples:
   [options] -D [options] &quot;0&quot;          # self port
   [options] -D [options] &quot;0,1,2,1,4&quot;  # out via port 1, then 2, ...
   (Note the second number in the path specified must match the port being
   used.  This can be specified using the port selection flag '-P' or the
   port found through the automatic selection process.)
</pre>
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
<h3>Configuration flags</h3>
<p><b>--config, -z &lt;config_file&gt;</b> Specify alternate config file.</p> <p>Default: /etc/infiniband-diags/ibdiag.conf</p><p><b>-t, --timeout &lt;timeout_ms&gt;</b> override the default timeout for the solicited mads.</p> <dl> 
<dt><b><b>-y, --m_key &lt;key&gt;</b></b></dt> 
<dd>use the specified M_key for requests. If non-numeric value (like 'x') is specified then a value will be prompted for.</dd>
</dl><h3>Debugging flags</h3>
<p><b>-h, --help</b> show the usage message</p> <dl> 
<dt><b>-d</b></dt> 
<dd>raise the IB debugging level. May be used several times (-ddd or -d -d -d).</dd>
</dl><dl> 
<dt><b>-e</b></dt> 
<dd>show send and receive errors (timeouts and others)</dd>
</dl><dl> 
<dt><b><b>-K, --show_keys</b></b></dt> 
<dd>show security keys (mkey, smkey, etc.) associated with the request.</dd>
</dl><dl> 
<dt><b><b>-v, --verbose</b></b></dt> 
<dd>increase the application verbosity level. May be used several times (-vv or -v -v -v)</dd>
</dl><p><b>-V, --version</b> show the version info.</p> <h2>FILES</h2> <h3>CONFIG FILE</h3>
<p>/etc/infiniband-diags/ibdiag.conf</p>
<p>A global config file is provided to set some of the common options for all tools. See supplied config file for details.</p> <h2>EXAMPLES</h2> 
<pre>ibportstate -C qib0 -P 1 3 1 disable     # by CA name, CA Port Number, lid, physical port number
ibportstate -C qib0 -P 1 3 1 enable      # by CA name, CA Port Number, lid, physical port number
ibportstate -D 0 1                       # (query) by direct route
ibportstate 3 1 reset                    # by lid
ibportstate 3 1 speed 1                  # by lid
ibportstate 3 1 width 1                  # by lid
ibportstate -D 0 1 lid 0x1234 arm        # by direct route
</pre>
<h2>AUTHOR</h2> <dl> 
<dt><b>Hal Rosenstock</b></dt> 
<dd>&lt; &lt;hal.rosenstock@gmail.com&gt; &gt;</dd>
</dl>
