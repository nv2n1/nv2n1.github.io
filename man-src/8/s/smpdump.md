---
title: "smpdump(8)"
name: "smpdump"
section: "8"
letter: "s"
url: "/docs/linux/man/8-smpdump/"
description: "smpdump – dump InfiniBand subnet management attributes"
---

<p>smpdump - dump InfiniBand subnet management attributes</p> <h2>SYNOPSIS</h2>
<pre><code>smpdump [options] &lt;dlid|dr_path&gt; &lt;attribute&gt; [attribute_modifier]</code></pre><h2>DESCRIPTION</h2>
<p>smpdump is a general purpose SMP utility which gets SM attributes from a specified SMA. The result is dumped in hex by default.</p> <h2>OPTIONS</h2> <dl> 
<dt><b><b>dlid|drpath</b></b></dt> 
<dd>LID or DR path to SMA</dd> 
<dt><b><b>attribute</b></b></dt> 
<dd>IBA attribute ID for SM attribute</dd> 
<dt><b><b>attribute_modifier</b></b></dt> 
<dd>IBA modifier for SM attribute</dd> 
<dt><b><b>-s, --string</b></b></dt> 
<dd>Print strings in packet if possible</dd>
</dl><h3>Addressing Flags</h3>
<p><b>-D, --Direct</b> The address specified is a directed route</p> 
<pre>Examples:
   [options] -D [options] &quot;0&quot;          # self port
   [options] -D [options] &quot;0,1,2,1,4&quot;  # out via port 1, then 2, ...
   (Note the second number in the path specified must match the port being
   used.  This can be specified using the port selection flag '-P' or the
   port found through the automatic selection process.)
</pre>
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
<p><b>-t, --timeout &lt;timeout_ms&gt;</b> override the default timeout for the solicited mads.</p>
<p><b>--config, -z &lt;config_file&gt;</b> Specify alternate config file.</p> <p>Default: /etc/infiniband-diags/ibdiag.conf</p><h2>FILES</h2> <h3>CONFIG FILE</h3>
<p>/etc/infiniband-diags/ibdiag.conf</p>
<p>A global config file is provided to set some of the common options for all tools. See supplied config file for details.</p> <h2>EXAMPLES</h2>
<p>Direct Routed Examples</p> 
<pre>smpdump -D 0,1,2,3,5 16 # NODE DESC
smpdump -D 0,1,2 0x15 2 # PORT INFO, port 2
</pre>
<p>LID Routed Examples</p> 
<pre>smpdump 3 0x15 2        # PORT INFO, lid 3 port 2
smpdump 0xa0 0x11       # NODE INFO, lid 0xa0
</pre>
<h2>SEE ALSO</h2>
<p>smpquery (8)</p> <h2>AUTHOR</h2> <dl> 
<dt><b>Hal Rosenstock</b></dt> 
<dd>&lt; &lt;halr@voltaire.com&gt; &gt;</dd>
</dl>
