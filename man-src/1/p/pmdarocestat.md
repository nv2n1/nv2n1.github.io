---
title: "pmdarocestat(1)"
name: "pmdarocestat"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmdarocestat/"
description: "pmdarocestat – Performance Metrics Domain Agent (PMDA) for RoCE devices"
---

<p><b>pmdarocestat</b> - Performance Metrics Domain Agent (PMDA) for RoCE devices</p> <h2>SYNOPSIS</h2>
<pre><code>$PCP_PMDAS_DIR/rocestat/pmdarocestat</code></pre><h2>DESCRIPTION</h2>
<p>The <b>Rocestat PMDA</b> (Performance Metrics Domain Agent) is a Performance Co-Pilot (PCP) module that collects and exports performance statistics for RDMA over Converged Ethernet (RoCE) devices. It provides insights into network performance, error conditions, and congestion events, aiding in the diagnosis and monitoring of RoCE-based communication.</p>
<p>This PMDA reports software-aggregated InfiniBand port statistics, including received/transmitted bytes and packets, link errors, and congestion-related drops, helping to identify potential bottlenecks and failures. Additionally, it includes hardware-level counters, which track low-level transmission metrics, duplicate requests, NAKs, and physical/constraint errors, offering a deeper view into the underlying transport reliability and efficiency.</p>
<p>Furthermore, Rocestat PMDA collects priority-based lane metrics from ethtool -S &lt;interface&gt;, filtering statistics related to priority lanes in RoCE traffic. These metrics provide visibility into traffic distribution across lanes, helping diagnose congestion hotspots and optimize workload balancing across different lanes</p>
<p>By integrating Rocestat PMDA into a PCP monitoring environment, users can efficiently analyze RoCE network behavior, detect performance anomalies, and optimize high-speed RDMA workloads in data center and HPC environments.</p>
 <h2>INSTALLATION</h2>
<p>To install the Rocestat PMDA, follow these steps:</p> <pre># cd $PCP_PMDAS_DIR/rocestat
# ./Install</pre> <p>To verify that the PMDA is running:</p> <pre>$ pminfo -t rocestat</pre>  <h2>USAGE</h2>
<p>To query Rocestat metrics, use the following command:</p> <pre>$ pminfo rocestat</pre><p>To retrieve specific metric values:</p><pre>$ pmval rocestat.hw.rcv.port_rcv_packets</pre>  <h2>FILES</h2>
<dl> 
<dt><i>$PCP_PMDAS_DIR/rocestat/Install</i></dt> 
<dd>Installation script for Rocestat PMDA.</dd> 
<dt><i>$PCP_PMDAS_DIR/rocestat/Remove</i></dt> 
<dd>Uninstallation script.</dd> 
<dt><i>$PCP_LOG_DIR/pmcd/rocestat.log</i></dt> 
<dd>Log file for Rocestat PMDA events and errors.  </dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix PCP_ are used to parameterize the file and directory names used by PCP. On each installation, the file /etc/pcp.conf contains the local values for these variables. The $PCP_CONF variable may be used to specify an alternative configuration file, as described in <a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a>(5).</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b><a href="/docs/linux/man/1-pminfo/">pminfo</a></b>(1) and <b><a href="/docs/linux/man/3-pmda/">PMDA</a></b>(3).</p>
