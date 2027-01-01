---
title: "pmdauwsgi(1)"
name: "pmdauwsgi"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmdauwsgi/"
description: "pmdauwsgi – uwsgi performance metrics domain agent (PMDA)"
---

<p><b>pmdauwsgi</b> - uwsgi performance metrics domain agent (PMDA)</p> <h2>DESCRIPTION</h2>
<p><b>pmdauwsgi</b> is a Performance Metrics Domain Agent (PMDA) which exports performance metrics from uwsgi. uWSGI is often used in conjunction with web servers such Nginx, which offer direct support for uWSGI's native uwsgi protocol, to serve Python web applications such as Django.</p>
<p><b>pmdauwsgi</b> reads an optional ini-style configuration file:</p>
<dl> 
 
 
 
<dd><i>$PCP_SYSCONF_DIR/uwsgi/uwsgi.conf</i></dd>
</dl>
<p>This file has a [pmda] section</p>
<p><b>[pmda]</b></p>
<dl> 
<dt><b>host = (<i>127.0.0.1</i>)</b></dt> 
<dd>Connect uwsgi stats server on the given hostname.</dd> 
<dt><b>port = (<i>9051</i>)</b></dt> 
<dd>Connect to the uwsgi stats server on the given port.</dd>
</dl>
 <h2>INSTALLATION</h2>
<p>This PMDA requires that uwsgi is running on the local host with a uwsgi stats server running on TCP port 9051 (by default) and stats-http enabled.</p>
<p>Install the uwsgi PMDA by using the Install script as root:</p>
<p>  # cd $PCP_PMDAS_DIR/uwsgi <br/>   # ./Install</p>
<p>To uninstall, do the following as root:</p>
<p>  # cd $PCP_PMDAS_DIR/uwsgi <br/>   # ./Remove</p>
<p><b>pmdauwsgi</b> is launched by <i><a href="/docs/linux/man/1-pmcd/">pmcd</a></i>(1) and should never be executed directly. The Install and Remove scripts notify <i><a href="/docs/linux/man/1-pmcd/">pmcd</a></i>(1) when the agent is installed or removed.</p> <h2>FILES</h2>
<dl> 
<dt><b>$PCP_PMDAS_DIR/uwsgi/Install</b></dt> 
<dd>installation script for the <b>pmdauwsgi</b> agent</dd> 
<dt><b>$PCP_PMDAS_DIR/uwsgi/Remove</b></dt> 
<dd>undo installation script for the <b>pmdauwsgi</b> agent</dd> 
<dt><b>$PCP_LOG_DIR/pmcd/uwsgi.log</b></dt> 
<dd>default log file for error messages from <b>pmdauwsgi</b></dd> 
<dt><b>$PCP_SYSCONF_DIR/uwsgi/uwsgi.conf</b></dt> 
<dd>optional configuration file for <b>pmdauwsgi</b> agent</dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by <b>PCP</b>. On each installation, the file <b>/etc/pcp.conf</b> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <i><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></i>(5).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1) and <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1).</p>
