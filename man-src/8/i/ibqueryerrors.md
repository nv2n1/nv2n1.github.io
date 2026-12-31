---
title: "ibqueryerrors(8)"
name: "ibqueryerrors"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ibqueryerrors/"
description: "IBQUERYERRORS – query and report IB port counters"
---

<p>IBQUERYERRORS - query and report IB port counters</p> <h2>SYNOPSIS</h2>
<pre><code>ibqueryerrors [options]</code></pre><h2>DESCRIPTION</h2>
<p>The default behavior is to report the port error counters which exceed a threshold for each port in the fabric. The default threshold is zero (0). Error fields can also be suppressed entirely.</p>
<p>In addition to reporting errors on every port. ibqueryerrors can report the port transmit and receive data as well as report full link information to the remote port if available.</p> <h2>OPTIONS</h2>
<p><b>-s, --suppress &lt;err1,err2,...&gt;</b> Suppress the errors listed in the comma separated list provided.</p>
<p><b>-c, --suppress-common</b> Suppress some of the common &quot;side effect&quot; counters. These counters usually do not indicate an error condition and can be usually be safely ignored.</p>
<p><b>-r, --report-port</b> Report the port information. This includes LID, port, external port (if applicable), link speed setting, remote GUID, remote port, remote external port (if applicable), and remote node description information.</p>
<p><b>--data</b> Include the optional transmit and receive data counters.</p>
<p><b>--threshold-file &lt;filename&gt;</b> Specify an alternate threshold file. The default is /etc/infiniband-diags/error_thresholds</p>
<p><b>--switch</b> print data for switch's only</p>
<p><b>--ca</b> print data for CA's only</p>
<p><b>--skip-sl</b> Use the default sl for queries. This is not recommended when using a QoS aware routing engine as it can cause a credit deadlock.</p>
<p><b>--router</b> print data for routers only</p>
<p><b>--clear-errors -k</b> Clear error counters after read.</p>
<p><b>--clear-counts -K</b> Clear data counters after read.</p>
<p><b>CAUTION</b> clearing data or error counters will occur regardless of if they are printed or not. See <b>--counters</b> and <b>--data</b> for details on controlling which counters are printed.</p>
<p><b>--details</b> include receive error and transmit discard details</p>
<p><b>--counters</b> print data counters only</p> <h3>Partial Scan flags</h3>
<p>The node to start a partial scan can be specified with the following addresses.</p>
<p><b>--port-guid, -G &lt;port_guid&gt;</b> Specify a port_guid</p>
<p><b>-D, --Direct &lt;dr_path&gt;</b> The address specified is a directed route</p> 
<pre>Examples:
   -D &quot;0&quot;          # self port
   -D &quot;0,1,2,1,4&quot;  # out via port 1, then 2, ...
   (Note the second number in the path specified must match the port being
   used.  This can be specified using the port selection flag '-P' or the
   port found through the automatic selection process.)
</pre>
<p><b>Note:</b> For switches results are printed for all ports not just switch port 0.</p>
<p><b>-S &lt;port_guid&gt;</b> same as &quot;-G&quot;. (provided only for backward compatibility)</p> <h3>Cache File flags</h3>
<p><b>--load-cache &lt;filename&gt;</b> Load and use the cached ibnetdiscover data stored in the specified filename. May be useful for outputting and learning about other fabrics or a previous state of a fabric.</p> <h3>Port Selection flags</h3>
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
<p><b>--config, -z &lt;config_file&gt;</b> Specify alternate config file.</p> <p>Default: /etc/infiniband-diags/ibdiag.conf</p><dl> 
<dt><b><b>--outstanding_smps, -o &lt;val&gt;</b></b></dt> 
<dd>Specify the number of outstanding SMP's which should be issued during the scan <p>Default: 2</p> </dd>
</dl><p><b>--node-name-map &lt;node-name-map&gt;</b> Specify a node name map.</p> <p>This file maps GUIDs to more user friendly names. See FILES section.</p><p><b>-t, --timeout &lt;timeout_ms&gt;</b> override the default timeout for the solicited mads.</p> <dl> 
<dt><b><b>-y, --m_key &lt;key&gt;</b></b></dt> 
<dd>use the specified M_key for requests. If non-numeric value (like 'x') is specified then a value will be prompted for.</dd>
</dl><h3>Debugging flags</h3> <dl> 
<dt><b>-d</b></dt> 
<dd>raise the IB debugging level. May be used several times (-ddd or -d -d -d).</dd>
</dl><dl> 
<dt><b>-e</b></dt> 
<dd>show send and receive errors (timeouts and others)</dd>
</dl><p><b>-h, --help</b> show the usage message</p> <dl> 
<dt><b><b>-v, --verbose</b></b></dt> 
<dd>increase the application verbosity level. May be used several times (-vv or -v -v -v)</dd>
</dl><p><b>-V, --version</b> show the version info.</p>
<p><b>-R</b> (This option is obsolete and does nothing)</p> <h2>EXIT STATUS</h2>
<p><b>-1</b> if scan fails.</p>
<p><b>0</b> if scan succeeds without errors beyond thresholds</p>
<p><b>1</b> if errors are found beyond thresholds or inconsistencies are found in check mode.</p> <h2>FILES</h2> <h3>ERROR THRESHOLD</h3>
<p>/etc/infiniband-diags/error_thresholds</p>
<p>Define threshold values for errors. File format is simple &quot;name=val&quot;. Comments begin with '#'</p>
<p><b>Example:</b></p> 
<pre># Define thresholds for error counters
SymbolErrorCounter=10
LinkErrorRecoveryCounter=10
VL15Dropped=100
</pre>
<h3>CONFIG FILE</h3>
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
