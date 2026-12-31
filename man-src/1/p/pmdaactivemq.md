---

title: "pmdaactivemq(1)"
name: "pmdaactivemq"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmdaactivemq/"
description: "pmdaactivemq – ActiveMQ performance metrics domain agent (PMDA)"
---

<p><b>pmdaactivemq</b> - ActiveMQ performance metrics domain agent (PMDA)</p> <h2>DESCRIPTION</h2>
<p><b>pmdaactivemq</b> is a Performance Metrics Domain Agent (PMDA) which exports performance metrics from ActiveMQ.</p> <h2>INSTALLATION</h2>
<p>This PMDA requires that ActiveMQ has been installed with the Jolokia JMX-HTTP bridge enabled. By default the PMDA will connect to localhost at port 8161 with a username and password of 'admin'. This can be configured in PCP_PMDAS_DIR/activemq/activemq.conf</p>
<p>Install the ActiveMQ PMDA by using the Install script as root:</p>
 <pre># cd $PCP_PMDAS_DIR/activemq
# ./Install</pre> 
<p>To uninstall, do the following as root:</p>
 <pre># cd $PCP_PMDAS_DIR/activemq
# ./Remove</pre> <p><b>pmdaactivemq</b> is launched by <i><a href="/docs/linux/man/1-pmcd/">pmcd</a></i>(1) and should never be executed directly. The Install and Remove scripts notify <i><a href="/docs/linux/man/1-pmcd/">pmcd</a></i>(1) when the agent is installed or removed.</p> <h2>FILES</h2>
<dl> 
<dt><b>$PCP_PMDAS_DIR/activemq/activemq.conf</b></dt> 
<dd>optional configuration file for <b>pmdaactivemq</b></dd> 
<dt><b>$PCP_PMDAS_DIR/activemq/Install</b></dt> 
<dd>installation script for the <b>pmdaactivemq</b> agent</dd> 
<dt><b>$PCP_PMDAS_DIR/activemq/Remove</b></dt> 
<dd>undo installation script for the <b>pmdaactivemq</b> agent</dd> 
<dt><b>$PCP_LOG_DIR/pmcd/activemq.log</b></dt> 
<dd>default log file for error messages from <b>pmdaactivemq</b></dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by <b>PCP</b>. On each installation, the file <b>/etc/pcp.conf</b> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <i><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></i>(5).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1) and <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1).</p>
