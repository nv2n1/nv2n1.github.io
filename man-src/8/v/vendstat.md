---
title: "vendstat(8)"
name: "vendstat"
section: "8"
letter: "v"
url: "/docs/linux/man/8-vendstat/"
description: "vendstat – query InfiniBand vendor specific functions"
---

<p>vendstat - query InfiniBand vendor specific functions</p> <h2>SYNOPSIS</h2>
<pre><code>vendstat [options] &lt;lid|guid&gt;</code></pre><h2>DESCRIPTION</h2>
<p>vendstat uses vendor specific MADs to access beyond the IB spec vendor specific functionality. Currently, there is support for Mellanox InfiniSwitch-III (IS3) and InfiniSwitch-IV (IS4).</p> <h2>OPTIONS</h2> <dl> 
<dt><b><b>-N</b></b></dt> 
<dd>show IS3 or IS4 general information.</dd> 
<dt><b><b>-w</b></b></dt> 
<dd>show IS3 port xmit wait counters.</dd> 
<dt><b><b>-i</b></b></dt> 
<dd>show IS4 counter group info.</dd> 
<dt><b><b>-c &lt;num,num&gt;</b></b></dt> 
<dd>configure IS4 counter groups. <p>Configure IS4 counter groups 0 and 1. Such configuration is not persistent across IS4 reboot. First number is for counter group 0 and second is for counter group 1.</p> <p>Group 0 counter config values:</p> </dd>
</dl>
<pre>        0 - PortXmitDataSL0-7
        1 - PortXmitDataSL8-15
        2 - PortRcvDataSL0-7
Group 1 counter config values:
</pre>

<pre>1 - PortXmitDataSL8-15
2 - PortRcvDataSL0-7
8 - PortRcvDataSL8-15
</pre>
<dl> 
<dt><b><b>-R, --Read &lt;addr,mask&gt;</b></b></dt> 
<dd>Read configuration space record at addr</dd> 
<dt><b><b>-W, --Write &lt;addr,val,mask&gt;</b></b></dt> 
<dd>Write configuration space record at addr</dd>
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
<p><b>-t, --timeout &lt;timeout_ms&gt;</b> override the default timeout for the solicited mads.</p>
<p><b>--config, -z &lt;config_file&gt;</b> Specify alternate config file.</p> <p>Default: /etc/infiniband-diags/ibdiag.conf</p><h2>FILES</h2> <h3>CONFIG FILE</h3>
<p>/etc/infiniband-diags/ibdiag.conf</p>
<p>A global config file is provided to set some of the common options for all tools. See supplied config file for details.</p> <h2>EXAMPLES</h2> 
<pre>vendstat -N 6           # read IS3 or IS4 general information
vendstat -w 6           # read IS3 port xmit wait counters
vendstat -i 6 12        # read IS4 port 12 counter group info
vendstat -c 0,1 6 12    # configure IS4 port 12 counter groups for PortXmitDataSL
vendstat -c 2,8 6 12    # configure IS4 port 12 counter groups for PortRcvDataSL
</pre>
<h2>AUTHOR</h2> <dl> 
<dt><b>Hal Rosenstock</b></dt> 
<dd>&lt; &lt;hal.rosenstock@gmail.com&gt; &gt;</dd>
</dl>
