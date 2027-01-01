---
title: "pmdards(1)"
name: "pmdards"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmdards/"
description: "pmdards – Performance Metrics Domain Agent (PMDA) for RDS"
---

<p><b>pmdards</b> - Performance Metrics Domain Agent (PMDA) for RDS</p> <h2>DESCRIPTION</h2>
<p>The <b>RDS PMDA</b> is a Performance Co-Pilot (PCP) module that collects and exports performance statistics for Reliable Datagram Sockets (RDS).</p> <h2>INSTALLATION</h2>
<p>To install the RDS PMDA, follow these steps:</p> <pre># cd $PCP_PMDAS_DIR/rds
# ./Install</pre> <p>To verify that the PMDA is running:</p> <pre>$ pminfo -t rds</pre>  <h2>USAGE</h2>
<p>To query RDS metrics, use the following command:</p> <pre>$ pminfo rds</pre><p>To retrieve specific metric values:</p><pre>$ pmval rds.packet.tx.send_queued</pre>  <h2>FILES</h2>
<dl> 
<dt><i>$PCP_PMDAS_DIR/rds/Install</i></dt> 
<dd>Installation script for RDS PMDA.</dd> 
<dt><i>$PCP_PMDAS_DIR/rds/Remove</i></dt> 
<dd>Uninstallation script.</dd> 
<dt><i>$PCP_LOG_DIR/pmcd/rds.log</i></dt> 
<dd>Log file for Rocestat PMDA events and errors.  </dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix PCP_ are used to parameterize the file and directory names used by PCP. On each installation, the file /etc/pcp.conf contains the local values for these variables. The $PCP_CONF variable may be used to specify an alternative configuration file, as described in <a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a>(5).</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b><a href="/docs/linux/man/1-pminfo/">pminfo</a></b>(1) and <b><a href="/docs/linux/man/3-pmda/">PMDA</a></b>(3).</p>
