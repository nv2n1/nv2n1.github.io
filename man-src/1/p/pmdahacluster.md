---
title: "pmdahacluster(1)"
name: "pmdahacluster"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmdahacluster/"
description: "pmdahacluster – High Availability Cluster PMDA"
---

<p><b>pmdahacluster</b> - High Availability Cluster PMDA</p> <h2>SYNOPSIS</h2>
<pre><code>$PCP_PMDAS_DIR/hacluster/pmdahacluster [-D debug]</code></pre><h2>DESCRIPTION</h2>
<p><b>pmdahacluster</b> is capable of collecting metric information to enable the monitoring of Pacemaker based HA Clusters through Performance Co-Pilot.</p>
<p>The PMDA collects it's metric data from the following components that make up a Pacemaker based HA Cluster: Pacemaker, Corosync, SBD, DRBD.</p>
<p>For more detailed information regarding the metrics available please see the included pmns and helpfile with the PMDA.</p> <h2>INSTALLATION</h2>
<p>Install the HA Cluster PMDA by using the Install script as root:</p>
 <pre># cd $PCP_PMDAS_DIR/hacluster
# ./Install</pre> 
<p>To uninstall, do the following as root:</p>
 <pre># cd $PCP_PMDAS_DIR/hacluster
# ./Remove</pre> 
<p><b>pmdahacluster</b> is launched by <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) and should never be executed directly. The Install and Remove scripts notify <b>pmcd</b> when the agent is installed or removed.</p> <h2>FILES</h2>
<dl> 
<dt><b>$PCP_PMDAS_DIR/hacluster/help</b></dt> 
<dd>default help text file for the HA Cluster metrics</dd> 
<dt><b>$PCP_PMDAS_DIR/hacluster/Install</b></dt> 
<dd>installation script for the <b>pmdahacluster</b> agent</dd> 
<dt><b>$PCP_PMDAS_DIR/hacluster/Remove</b></dt> 
<dd>undo installation script for the <b>pmdahacluster</b> agent</dd> 
<dt><b>$PCP_LOG_DIR/pmcd/hacluster.log</b></dt> 
<dd>default log file for error messages from <b>pmdahacluster</b></dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by <b>PCP</b>. On each installation, the file <b>/etc/pcp.conf</b> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <i><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></i>(5).</p> <h2>DEBUGGING OPTIONS</h2>
<p>The <b>-D</b> or <b>--debug</b> option enables the output of additional diagnostics on <i>stderr</i> to help triage problems, although the information is sometimes cryptic and primarily intended to provide guidance for developers rather than for end-users. <i>debug</i> is a comma separated list of debugging options; use <b><a href="/docs/linux/man/1-pmdbg/">pmdbg</a></b>(1) with the <b>-l</b> option to obtain a list of the available debugging options and their meaning.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) and <b><a href="/docs/linux/man/1-pmstore/">pmstore</a></b>(1).</p>
