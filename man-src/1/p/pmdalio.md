---
title: "pmdalio(1)"
name: "pmdalio"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmdalio/"
description: "pmdalio – Linux LIO subsystem PMDA"
---

<p><b>pmdalio</b> - Linux LIO subsystem PMDA</p> <h2>DESCRIPTION</h2>
<p><b>pmdalio</b> is a Performance Metrics Domain Agent (PMDA) which exports metric values about the Linux I/O target subsystem, which provides for protocols like iSCSI, FCP, FCoE. These allow storage available on one host to be exported and consumed by other hosts using industry standard protocols.</p>
<p>This PMDA exports summary metrics which are performance value aggregations and configuration per LIO target instance. Additionally, it provides per LUN performance metrics including IOPS, and READ and WRITE throughput.</p>
<p>The LIO configuration is maintained within the kernel's <b>configfs</b> virtual filesystem. The <i>python-rtslib</i> module provides an interface to <b>configfs</b>, allowing tools like <b>pmdalio</b> to interact with the settings and metadata held in <b>configfs</b>.</p> <h2>INSTALLATION</h2>
<p>Install the lio PMDA by using the Install script as root:</p>
 <pre># cd $PCP_PMDAS_DIR/lio
# ./Install</pre> 
<p>To uninstall, do the following as root:</p>
 <pre># cd $PCP_PMDAS_DIR/lio
# ./Remove</pre> <p><b>pmdalio</b> is launched by <i><a href="/docs/linux/man/1-pmcd/">pmcd</a></i>(1) and should never be executed directly. The Install and Remove scripts notify <i><a href="/docs/linux/man/1-pmcd/">pmcd</a></i>(1) when the agent is installed or removed.</p> <h2>FILES</h2>
<dl> 
<dt><b>$PCP_PMDAS_DIR/lio/Install</b></dt> 
<dd>installation script for the <b>pmdalio</b> agent</dd> 
<dt><b>$PCP_PMDAS_DIR/lio/Remove</b></dt> 
<dd>undo installation script for the <b>pmdalio</b> agent</dd> 
<dt><b>$PCP_LOG_DIR/pmcd/lio.log</b></dt> 
<dd>default log file for error messages from <b>pmdalio</b></dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by <b>PCP</b>. On each installation, the file <b>/etc/pcp.conf</b> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <i><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></i>(5).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b><a href="/docs/linux/man/1-pminfo/">pminfo</a></b>(1) and <b><a href="/docs/linux/man/1-pmpython/">pmpython</a></b>(1).</p>
