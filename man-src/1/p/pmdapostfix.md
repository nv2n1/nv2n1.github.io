---

title: "pmdapostfix(1)"
name: "pmdapostfix"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmdapostfix/"
description: "pmdapostfix – Postfix performance metrics domain agent (PMDA)"
---

<p><b>pmdapostfix</b> - Postfix performance metrics domain agent (PMDA)</p> <h2>DESCRIPTION</h2>
<p><b>pmdapostfix</b> is a Performance Metrics Domain Agent (PMDA) which exports mail queue sizes as reported by <b><a href="/docs/linux/man/1-qshape/">qshape</a></b>(1), as well as aggregate statistics collected from mail.log.</p> <h2>INSTALLATION</h2>
<p>If you want access to the names and values for the Postfix performance metrics, do the following as root:</p>
 <pre># cd $PCP_PMDAS_DIR/postfix
# ./Install</pre> <p>To uninstall, the following must be done as root:</p>
 <pre># cd $PCP_PMDAS_DIR/postfix
# ./Remove</pre> <p><b>pmdapostfix</b> is launched by <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) and should never be executed directly. The Install and Remove scripts notify <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) when the agent is installed or removed.</p> <h2>FILES</h2>
<dl> 
<dt><b>$PCP_PMDAS_DIR/postfix/Install</b></dt> 
<dd>installation script for the <b>pmdapostfix</b> agent</dd> 
<dt><b>$PCP_PMDAS_DIR/postfix/Remove</b></dt> 
<dd>undo installation script for the <b>pmdapostfix</b> agent</dd> 
<dt><b>$PCP_LOG_DIR/pmcd/postfix.log</b></dt> 
<dd>default log file for error messages from <b>pmdapostfix</b></dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by <b>PCP</b>. On each installation, the file <b>/etc/pcp.conf</b> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <i><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></i>(5).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) and <b><a href="/docs/linux/man/1-qshape/">qshape</a></b>(1).</p>
