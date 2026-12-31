---
title: "perfquery(8)"
name: "perfquery"
section: "8"
letter: "p"
url: "/docs/linux/man/8-perfquery/"
description: "perfquery – query InfiniBand port counters on a single port"
---

<p>perfquery - query InfiniBand port counters on a single port</p> <h2>SYNOPSIS</h2>
<pre><code>perfquery [options] [&lt;lid|guid&gt; [[port(s)] [reset_mask]]]</code></pre><h2>DESCRIPTION</h2>
<p>perfquery uses PerfMgt GMPs to obtain the PortCounters (basic performance and error counters), PortExtendedCounters, PortXmitDataSL, PortRcvDataSL, PortRcvErrorDetails, PortXmitDiscardDetails, PortExtendedSpeedsCounters, or PortSamplesControl from the PMA at the node/port specified. Optionally shows aggregated counters for all ports of node. Finally it can, reset after read, or just reset the counters.</p>
<p>Note: In PortCounters, PortCountersExtended, PortXmitDataSL, and PortRcvDataSL, components that represent Data (e.g. PortXmitData and PortRcvData) indicate octets divided by 4 rather than just octets.</p>
<p>Note: Inputting a port of 255 indicates an operation be performed on all ports.</p>
<p>Note: For PortCounters, ExtendedCounters, and resets, multiple ports can be specified by either a comma separated list or a port range. See examples below.</p> <h2>OPTIONS</h2> <dl> 
<dt><b><b>-x, --extended</b></b></dt> 
<dd>show extended port counters rather than (basic) port counters. Note that extended port counters attribute is optional.</dd> 
<dt><b><b>-X, --xmtsl</b></b></dt> 
<dd>show transmit data SL counter. This is an optional counter for QoS.</dd> 
<dt><b><b>-S, --rcvsl</b></b></dt> 
<dd>show receive data SL counter. This is an optional counter for QoS.</dd> 
<dt><b><b>-D, --xmtdisc</b></b></dt> 
<dd>show transmit discard details. This is an optional counter.</dd> 
<dt><b><b>-E, --rcverr</b></b></dt> 
<dd>show receive error details. This is an optional counter.</dd> 
<dt><b><b>-D, --xmtdisc</b></b></dt> 
<dd>show transmit discard details. This is an optional counter.</dd> 
<dt><b><b>-T, --extended_speeds</b></b></dt> 
<dd>show extended speeds port counters. This is an optional counter.</dd> 
<dt><b><b>--oprcvcounters</b></b></dt> 
<dd>show Rcv Counters per Op code. This is an optional counter.</dd> 
<dt><b><b>--flowctlcounters</b></b></dt> 
<dd>show flow control counters. This is an optional counter.</dd> 
<dt><b><b>--vloppackets</b></b></dt> 
<dd>show packets received per Op code per VL. This is an optional counter.</dd> 
<dt><b><b>--vlopdata</b></b></dt> 
<dd>show data received per Op code per VL. This is an optional counter.</dd> 
<dt><b><b>--vlxmitflowctlerrors</b></b></dt> 
<dd>show flow control update errors per VL. This is an optional counter.</dd> 
<dt><b><b>--vlxmitcounters</b></b></dt> 
<dd>show ticks waiting to transmit counters per VL. This is an optional counter.</dd> 
<dt><b><b>--swportvlcong</b></b></dt> 
<dd>show sw port VL congestion. This is an optional counter.</dd> 
<dt><b><b>--rcvcc</b></b></dt> 
<dd>show Rcv congestion control counters. This is an optional counter.</dd> 
<dt><b><b>--slrcvfecn</b></b></dt> 
<dd>show SL Rcv FECN counters. This is an optional counter.</dd> 
<dt><b><b>--slrcvbecn</b></b></dt> 
<dd>show SL Rcv BECN counters. This is an optional counter.</dd> 
<dt><b><b>--xmitcc</b></b></dt> 
<dd>show Xmit congestion control counters. This is an optional counter.</dd> 
<dt><b><b>--vlxmittimecc</b></b></dt> 
<dd>show VL Xmit Time congestion control counters. This is an optional counter.</dd> 
<dt><b><b>-c, --smplctl</b></b></dt> 
<dd>show port samples control.</dd> 
<dt><b><b>-a, --all_ports</b></b></dt> 
<dd>show aggregated counters for all ports of the destination lid, reset all counters for all ports, or if multiple ports are specified, aggregate the counters of the specified ports. If the destination lid does not support the AllPortSelect flag, all ports will be iterated through to emulate AllPortSelect behavior.</dd> 
<dt><b><b>-l, --loop_ports</b></b></dt> 
<dd>If all ports are selected by the user (either through the <b>-a</b> option or port 255) or multiple ports are specified iterate through each port rather than doing than aggregate operation.</dd> 
<dt><b><b>-r, --reset_after_read</b></b></dt> 
<dd>reset counters after read</dd> 
<dt><b><b>-R, --Reset_only</b></b></dt> 
<dd>only reset counters</dd>
</dl><h3>Addressing Flags</h3>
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
<p><b>-t, --timeout &lt;timeout_ms&gt;</b> override the default timeout for the solicited mads.</p> <dl> 
<dt><b><b>-y, --m_key &lt;key&gt;</b></b></dt> 
<dd>use the specified M_key for requests. If non-numeric value (like 'x') is specified then a value will be prompted for.</dd>
</dl><p><b>--config, -z &lt;config_file&gt;</b> Specify alternate config file.</p> <p>Default: /etc/infiniband-diags/ibdiag.conf</p><h2>FILES</h2> <h3>CONFIG FILE</h3>
<p>/etc/infiniband-diags/ibdiag.conf</p>
<p>A global config file is provided to set some of the common options for all tools. See supplied config file for details.</p> <h2>EXAMPLES</h2> 
<pre>perfquery                # read local port performance counters
perfquery 32 1           # read performance counters from lid 32, port 1
perfquery -x 32 1        # read extended performance counters from lid 32, port 1
perfquery -a 32          # read perf counters from lid 32, all ports
perfquery -r 32 1        # read performance counters and reset
perfquery -x -r 32 1     # read extended performance counters and reset
perfquery -R 0x20 1      # reset performance counters of port 1 only
perfquery -x -R 0x20 1   # reset extended performance counters of port 1 only
perfquery -R -a 32       # reset performance counters of all ports
perfquery -R 32 2 0x0fff # reset only error counters of port 2
perfquery -R 32 2 0xf000 # reset only non-error counters of port 2
perfquery -a 32 1-10     # read performance counters from lid 32, port 1-10, aggregate output
perfquery -l 32 1-10     # read performance counters from lid 32, port 1-10, output each port
perfquery -a 32 1,4,8    # read performance counters from lid 32, port 1, 4, and 8, aggregate output
perfquery -l 32 1,4,8    # read performance counters from lid 32, port 1, 4, and 8, output each port
</pre>
<h2>AUTHOR</h2> <dl> 
<dt><b>Hal Rosenstock</b></dt> 
<dd>&lt; &lt;hal.rosenstock@gmail.com&gt; &gt;</dd>
</dl>
