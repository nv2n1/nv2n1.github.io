---
title: "pmdanixl(1)"
name: "pmdanixl"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmdanixl/"
description: "pmdanixl – NVIDIA NIXL Performance Metrics Domain Agent"
---

<p><b>pmdanixl</b> - NVIDIA NIXL Performance Metrics Domain Agent</p> <h2>SYNOPSIS</h2>
<pre><code>$PCP_PMDAS_DIR/nixl/pmdanixl</code></pre><h2>DESCRIPTION</h2>
<p><b>pmdanixl</b> is a Performance Co-Pilot (PCP) Performance Metrics Domain Agent (PMDA) that collects performance telemetry from one or more running NIXL (NVIDIA Inference Xfer Library) agents.</p>
<p>NIXL agents write per-event telemetry into shared-memory ring buffers located in the directory specified by the <b>NIXL_TELEMETRY_DIR</b> environment variable (default <b>/var/tmp</b>). The PMDA discovers agent files in that directory, drains new events on each fetch, and accumulates them into per-agent running counters. Each discovered agent appears as a separate instance in the <b>nixl.agents</b> instance domain, so metrics from different agents can be monitored independently.</p>
<p>Metrics are organised into four groups:</p>
<dl> 
<dt><b>nixl.transfer.*</b></dt> 
<dd>Data transfer byte and request counts (TX and RX).</dd> 
<dt><b>nixl.memory.*</b></dt> 
<dd>Memory registration and deregistration sizes.</dd> 
<dt><b>nixl.performance.*</b></dt> 
<dd>Accumulated transfer time measurements (in microseconds).</dd> 
<dt><b>nixl.errors.*</b></dt> 
<dd>Error event counts, broken down by error type.</dd>
</dl> <h2>NIXL CONFIGURATION</h2>
<p>NIXL telemetry is disabled by default. The following environment variables must be set in each NIXL application process before it creates its agent for telemetry data to be written to shared memory and discovered by this PMDA.</p>
<dl> 
<dt><b>NIXL_TELEMETRY_ENABLE=1</b></dt> 
<dd>Activates telemetry collection. Accepted values are <b>1</b>, <b>yes</b>, <b>on</b>, <b>true</b>, or <b>enable</b> (case-insensitive).</dd> 
<dt><b>NIXL_TELEMETRY_DIR=<i>dir</i></b></dt> 
<dd>Directory in which NIXL writes its shared-memory telemetry files, one file per agent, named after the agent name supplied at agent creation time. This must match the <b>telemetry_dir</b> setting in <i>$PCP_SYSCONF_DIR/nixl/nixl.conf</i>. Defaults to <b>/var/tmp</b>.</dd> 
<dt><b>NIXL_TELEMETRY_BUFFER_SIZE=<i>N</i></b></dt> 
<dd>Number of events the ring buffer can hold before older events are silently overwritten. Increase this value if the application produces bursts of telemetry faster than the PMDA drains them. Defaults to <b>4096</b>.</dd> 
<dt><b>NIXL_TELEMETRY_RUN_INTERVAL=<i>ms</i></b></dt> 
<dd>Flush interval in milliseconds used by the NIXL exporter thread. Defaults to <b>100</b>.</dd>
</dl>
<p>A minimal setup for a single application is:</p> <pre>export NIXL_TELEMETRY_ENABLE=1
export NIXL_TELEMETRY_DIR=/var/tmp
./my_nixl_application</pre> <p>With multiple applications writing to the same directory, each agent file will be discovered automatically and reported as its own instance. The PMDA user (set via <b>user</b> in <i>nixl.conf</i>) should match the user running the NIXL applications so that file permissions align without requiring world-writable telemetry files.</p> <h2>INSTALLATION</h2>
<p>Once NIXL applications are configured to export telemetry, install the PMDA:</p> <pre># cd $PCP_PMDAS_DIR/nixl
# ./Install</pre><p>If <b>NIXL_TELEMETRY_DIR</b> is not the default <b>/var/tmp</b>, set it in the environment before running <b>Install</b> so it is recorded in the PMDA's startup configuration.</p><p>To verify the PMDA is running and instances are visible:</p> <pre>$ pminfo -t nixl
$ pminfo -f nixl.transfer.tx_bytes</pre> <h2>REMOVAL</h2> <pre># cd $PCP_PMDAS_DIR/nixl
# ./Remove</pre> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>NIXL_TELEMETRY_DIR</b></dt> 
<dd>Overrides <b>telemetry_dir</b> from <i>nixl.conf</i> at runtime. Defaults to <b>/var/tmp</b>.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>$PCP_SYSCONF_DIR/nixl/nixl.conf</i></dt> 
<dd>PMDA configuration file.</dd> 
<dt><i>$PCP_PMDAS_DIR/nixl/Install</i></dt> 
<dd>Installation script.</dd> 
<dt><i>$PCP_PMDAS_DIR/nixl/Remove</i></dt> 
<dd>Removal script.</dd> 
<dt><i>$PCP_LOG_DIR/pmcd/nixl.log</i></dt> 
<dd>PMDA log file.</dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b><a href="/docs/linux/man/1-pminfo/">pminfo</a></b>(1), <b>pmval</b>(1) and <b><a href="/docs/linux/man/3-pmda/">PMDA</a></b>(3).</p>
