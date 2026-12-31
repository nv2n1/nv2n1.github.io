---

title: "pmdabonding(1)"
name: "pmdabonding"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmdabonding/"
description: "pmdabonding – Linux bonded interface performance metrics domain agent (PMDA)"
---

<p><b>pmdabonding</b> - Linux bonded interface performance metrics domain agent (PMDA)</p> <h2>DESCRIPTION</h2>
<p><b>pmdabonding</b> is a Performance Metrics Domain Agent (PMDA) which exports metric values from bonded network interfaces in the Linux kernel.</p> <h2>INSTALLATION</h2>
<p>Install the bonding PMDA by using the Install script as root:</p>
 <pre># cd $PCP_PMDAS_DIR/bonding
# ./Install</pre> <p>To uninstall, the following must be done as root:</p>
 <pre># cd $PCP_PMDAS_DIR/bonding
# ./Remove</pre> <p><b>pmdabonding</b> is launched by <i><a href="/docs/linux/man/1-pmcd/">pmcd</a></i>(1) and should never be executed directly. The Install and Remove scripts notify <i><a href="/docs/linux/man/1-pmcd/">pmcd</a></i>(1) when the agent is installed or removed.</p> <h2>FILES</h2>
<dl> 
<dt><b>$PCP_PMDAS_DIR/bonding/Install</b></dt> 
<dd>installation script for the <b>pmdabonding</b> agent</dd> 
<dt><b>$PCP_PMDAS_DIR/bonding/Remove</b></dt> 
<dd>undo installation script for the <b>pmdabonding</b> agent</dd> 
<dt><b>$PCP_LOG_DIR/pmcd/bonding.log</b></dt> 
<dd>default log file for error messages from <b>pmdabonding</b></dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by <b>PCP</b>. On each installation, the file <b>/etc/pcp.conf</b> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <i><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></i>(5).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) and <b><a href="/docs/linux/man/8-ifenslave/">ifenslave</a></b>(8).</p>
