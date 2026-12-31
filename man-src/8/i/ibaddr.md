---
title: "ibaddr(8)"
name: "ibaddr"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ibaddr/"
description: "IBADDR – query InfiniBand address(es)"
---

<p>IBADDR - query InfiniBand address(es)</p> <h2>SYNOPSIS</h2>
<pre><code>ibaddr [options]</code></pre><h2>DESCRIPTION</h2>
<p>Display the lid (and range) as well as the GID address of the port specified (by DR path, lid, or GUID) or the local port by default.</p>
<p>Note: this utility can be used as simple address resolver.</p> <h2>OPTIONS</h2>
<p><b>--gid_show, -g</b> show gid address only</p>
<p><b>--lid_show, -l</b> show lid range only</p>
<p><b>--Lid_show, -L</b> show lid range (in decimal) only</p> <h3>Addressing Flags</h3>
<p><b>-D, --Direct</b> The address specified is a directed route</p> 
<pre>Examples:
   [options] -D [options] &quot;0&quot;          # self port
   [options] -D [options] &quot;0,1,2,1,4&quot;  # out via port 1, then 2, ...
   (Note the second number in the path specified must match the port being
   used.  This can be specified using the port selection flag '-P' or the
   port found through the automatic selection process.)
</pre>
<p><b>-G, --Guid</b> The address specified is a Port GUID</p>
<p><b>-s, --sm_port &lt;smlid&gt;</b> use 'smlid' as the target lid for SA queries.</p> <h3>Debugging flags</h3> <dl> 
<dt><b>-d</b></dt> 
<dd>raise the IB debugging level. May be used several times (-ddd or -d -d -d).</dd>
</dl><dl> 
<dt><b>-e</b></dt> 
<dd>show send and receive errors (timeouts and others)</dd>
</dl><p><b>-h, --help</b> show the usage message</p> <dl> 
<dt><b><b>-v, --verbose</b></b></dt> 
<dd>increase the application verbosity level. May be used several times (-vv or -v -v -v)</dd>
</dl><p><b>-V, --version</b> show the version info.</p> <h3>Port Selection flags</h3>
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
</dl><p><b>-t, --timeout &lt;timeout_ms&gt;</b> override the default timeout for the solicited mads.</p>
<p><b>--config, -z &lt;config_file&gt;</b> Specify alternate config file.</p> <p>Default: /etc/infiniband-diags/ibdiag.conf</p><h2>FILES</h2> <h3>CONFIG FILE</h3>
<p>/etc/infiniband-diags/ibdiag.conf</p>
<p>A global config file is provided to set some of the common options for all tools. See supplied config file for details.</p> <h2>EXAMPLES</h2> 
<pre>ibaddr                  # local port\'s address
ibaddr 32               # show lid range and gid of lid 32
ibaddr -G 0x8f1040023   # same but using guid address
ibaddr -l 32            # show lid range only
ibaddr -L 32            # show decimal lid range only
ibaddr -g 32            # show gid address only
</pre>
<h2>SEE ALSO</h2>
<p><b>ibroute (8), ibtracert (8)</b></p> <h2>AUTHOR</h2> <dl> 
<dt><b>Hal Rosenstock</b></dt> 
<dd>&lt; &lt;halr@voltaire.com&gt; &gt;</dd>
</dl>
