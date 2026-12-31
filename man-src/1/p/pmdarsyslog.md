---

title: "pmdarsyslog(1)"
name: "pmdarsyslog"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmdarsyslog/"
description: "pmdarsyslog – rsyslog (reliable and extended syslog) PMDA"
---

<p><b>pmdarsyslog</b> - rsyslog (reliable and extended syslog) PMDA</p> <h2>DESCRIPTION</h2>
<p><b>pmdarsyslog</b> is a Performance Metrics Domain Agent (PMDA) which exports metric values from the <b><a href="/docs/linux/man/8-rsyslogd/">rsyslogd</a></b>(8) server.</p>
<p>Further details about rsyslog can be found at <b>http://www.rsyslog.com/</b>.</p> <h2>INSTALLATION</h2>
<p>If you want access to the names and values for the rsyslog performance metrics, do the following as root:</p>
 <pre># cd $PCP_PMDAS_DIR/rsyslog
# ./Install</pre> 
<p>To uninstall, do the following as root:</p>
 <pre># cd $PCP_PMDAS_DIR/rsyslog
# ./Remove</pre> <p><b>pmdarsyslog</b> is launched by <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) and should never be executed directly. The Install and Remove scripts notify <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) when the agent is installed or removed.</p>
<p>In order to use this agent, rsyslog stats gathering must be enabled. This is done by adding the lines:</p>
 <pre>module(load=&quot;impstats&quot; interval=&quot;10&quot; severity=&quot;7&quot;)
if $syslogtag contains 'rsyslogd-pstats' then {
    action(
        name=&quot;pstats-for-pcp&quot;
        type=&quot;ompipe&quot;
        template=&quot;RSYSLOG_FileFormat&quot;
        pipe=&quot;/var/log/pcp/rsyslog/stats&quot;
    )
    stop
}</pre> <p>to your <i><a href="/docs/linux/man/5-rsyslog-conf/">rsyslog.conf</a></i>(5) configuration file after installing the PMDA.</p> <h2>FILES</h2>
<dl> 
<dt><b>$PCP_LOG_DIR/rsyslog/stats</b></dt> 
<dd>named pipe containing statistics exported from rsyslog, usually created by the PMDA Install script.</dd> 
<dt><b>$PCP_PMDAS_DIR/rsyslog/rsyslog.conf</b></dt> 
<dd>optional configuration file for <b>pmdarsyslog</b></dd> 
<dt><b>$PCP_PMDAS_DIR/rsyslog/Install</b></dt> 
<dd>installation script for the <b>pmdarsyslog</b> agent</dd> 
<dt><b>$PCP_PMDAS_DIR/rsyslog/Remove</b></dt> 
<dd>undo installation script for the <b>pmdarsyslog</b> agent</dd> 
<dt><b>$PCP_LOG_DIR/pmcd/rsyslog.log</b></dt> 
<dd>default log file for error messages from <b>pmdarsyslog</b></dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by <b>PCP</b>. On each installation, the file <b>/etc/pcp.conf</b> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <i><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></i>(5).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) and <b>rsyslogd</b>(1).</p>
