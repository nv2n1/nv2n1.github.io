---

title: "pmdazimbra(1)"
name: "pmdazimbra"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmdazimbra/"
description: "pmdazimbra – Zimbra Collaboration Suite (ZCS) PMDA"
---

<p><b>pmdazimbra</b> - Zimbra Collaboration Suite (ZCS) PMDA</p> <h2>DESCRIPTION</h2>
<p><b>pmdazimbra</b> is a Performance Metrics Domain Agent (PMDA) which exports metric values from several subsystems of the Zimbra Suite.</p>
<p>Further details on Zimbra can be found at <b>http://www.zimbra.com/</b>.</p> <h2>INSTALLATION</h2>
<p>Install the zimbra PMDA by using the Install script as root:</p>
 <pre># cd $PCP_PMDAS_DIR/zimbra
# ./Install</pre> 
<p>To uninstall, do the following as root:</p>
 <pre># cd $PCP_PMDAS_DIR/zimbra
# ./Remove</pre> <p><b>pmdazimbra</b> is launched by <i><a href="/docs/linux/man/1-pmcd/">pmcd</a></i>(1) and should never be executed directly. The Install and Remove scripts notify <i><a href="/docs/linux/man/1-pmcd/">pmcd</a></i>(1) when the agent is installed or removed.</p> <h2>FILES</h2>
<dl> 
<dt><b>/opt/zimbra/zmstat/*</b></dt> 
<dd>comma-separated value files containing Zimbra performance data</dd> 
<dt><b>$PCP_PMDAS_DIR/zimbra/Install</b></dt> 
<dd>installation script for the <b>pmdazimbra</b> agent</dd> 
<dt><b>$PCP_PMDAS_DIR/zimbra/Remove</b></dt> 
<dd>undo installation script for the <b>pmdazimbra</b> agent</dd> 
<dt><b>$PCP_LOG_DIR/pmcd/zimbra.log</b></dt> 
<dd>default log file for error messages from <b>pmdazimbra</b></dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by <b>PCP</b>. On each installation, the file <b>/etc/pcp.conf</b> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <i><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></i>(5).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1) and <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1).</p>
