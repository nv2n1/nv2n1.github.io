---

title: "pmdaunbound(1)"
name: "pmdaunbound"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmdaunbound/"
description: "pmdaunbound – Unbound resolver PMDA"
---

<p><b>pmdaunbound</b> - Unbound resolver PMDA</p> <h2>DESCRIPTION</h2>
<p><b>pmdaunbound</b> is a Performance Metrics Domain Agent (PMDA) which exports metric values about the Unbound DNS resolver using the <b><a href="/docs/linux/man/8-unbound-control/">unbound-control</a></b>(8) <b>stats_noreset</b> command.</p>
<p>This gives lots of insight into query types, response time, cache hits/misses, etc. Please see the <b><a href="/docs/linux/man/8-unbound-control/">unbound-control</a></b>(8) man page for explanation about each statistics counter.</p>
<p>Further details on the Unbound DNS resolver can be found at <b>https://unbound.net/</b>.</p> <h2>INSTALLATION</h2>
<p>Install the Unbound PMDA by using the Install script as root:</p>
 <pre># cd $PCP_PMDAS_DIR/unbound
# ./Install</pre> 
<p>To uninstall, do the following as root:</p>
 <pre># cd $PCP_PMDAS_DIR/unbound
# ./Remove</pre> <p><b>pmdaunbound</b> is launched by <i><a href="/docs/linux/man/1-pmcd/">pmcd</a></i>(1) and should never be executed directly. The Install and Remove scripts notify <i><a href="/docs/linux/man/1-pmcd/">pmcd</a></i>(1) when the agent is installed or removed.</p> <h2>FILES</h2>
<dl> 
<dt><b>$PCP_PMDAS_DIR/unbound/Install</b></dt> 
<dd>installation script for the <b>pmdaunbound</b> agent</dd> 
<dt><b>$PCP_PMDAS_DIR/unbound/Remove</b></dt> 
<dd>undo installation script for the <b>pmdaunbound</b> agent</dd> 
<dt><b>$PCP_LOG_DIR/pmcd/unbound.log</b></dt> 
<dd>default log file for error messages from <b>pmdaunbound</b></dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by <b>PCP</b>. On each installation, the file <b>/etc/pcp.conf</b> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <i><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></i>(5).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b><a href="/docs/linux/man/8-unbound/">unbound</a></b>(8) and <b><a href="/docs/linux/man/8-unbound-control/">unbound-control</a></b>(8).</p>
