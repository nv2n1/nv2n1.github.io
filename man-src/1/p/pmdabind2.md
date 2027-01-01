---
title: "pmdabind2(1)"
name: "pmdabind2"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmdabind2/"
description: "pmdabind2 – BIND performance metrics domain agent (PMDA)"
---

<p><b>pmdabind2</b> - BIND performance metrics domain agent (PMDA)</p> <h2>DESCRIPTION</h2>
<p>This PMDA extracts performance data from BIND (Berkeley Internet Name Domain). It enables collection of most of the statistics metrics from the Bind server version 9 or later, which includes:</p>
<dl> 
<dt>•</dt> 
<dd>overall memory statistics</dd> 
<dt>•</dt> 
<dd>overall per-query statistics (general queries, EDNS/truncated responses, Update/Notify/AXFR/IXFR messages)</dd> 
<dt>•</dt> 
<dd>overall error statistics (Rejected, SERVFAIL, Update/XFR failures ...)</dd> 
<dt>•</dt> 
<dd>overall statistics per transport protocol, EDNS and per version of IP protocol</dd> 
<dt>•</dt> 
<dd>resolver statistics (successes, errors, round-trip times in several ranges)</dd> 
<dt>•</dt> 
<dd>detailed per-socket statistics with respect to the transport protocol and IP version including errors</dd> 
<dt>•</dt> 
<dd>detailed per-file-descriptor statistics including errors</dd>
</dl>
<p>The PMDA performs per-second collection of the whole data set (148 metrics on the test environment) with modest requirements (2% CPU usage on Intel i7-4700MQ @2.4 GHz, cca 30 MB RAM).</p>
<p>If more than 1 requests/sec is performed, the memoized values are used so that the statistics interface of the Bind server does not get overloaded.</p> <h2>INSTALLATION</h2>
<p>Configure BIND to export XML statistics via its REST interface. This requires BIND configuration to enable statistics exporting locally (at least).</p>
 <pre>statistics-channels {
    inet 127.0.0.1 port 8080 allow { 127.0.0.1; };
}
options { zone-statistics yes; }
# ./Install</pre> <p>The hostname (localhost), port (8080 above) and other configuration information must be specified in both the BIND configuration file as well as the $PCP_PMDAS_DIR/bind2/bind2.conf file.</p>
 <pre># cd $PCP_PMDAS_DIR/bind2
# [ edit bind2.conf ]
  host=localhost.localdomain:8080</pre> <p>Once this is setup, you can access the names and values for the bind2 performance metrics by doing the following as root:</p>
 <pre># cd $PCP_PMDAS_DIR/bind2
# ./Install</pre> <p>To uninstall, the following must be done as root:</p>
 <pre># cd $PCP_PMDAS_DIR/bind2
# ./Remove</pre> <p><b>pmdabind2</b> is launched by <i><a href="/docs/linux/man/1-pmcd/">pmcd</a></i>(1) and should never be executed directly. The Install and Remove scripts notify <i><a href="/docs/linux/man/1-pmcd/">pmcd</a></i>(1) when the agent is installed or removed.</p> <h2>FILES</h2>
<dl> 
<dt><b>$PCP_PMDAS_DIR/bind2/bind2.conf</b></dt> 
<dd>mandatory configuration file listing monitored bind2 instances</dd> 
<dt><b>$PCP_PMDAS_DIR/bind2/Install</b></dt> 
<dd>installation script for the <b>pmdabind2</b> agent</dd> 
<dt><b>$PCP_PMDAS_DIR/bind2/Remove</b></dt> 
<dd>undo installation script for the <b>pmdabind2</b> agent</dd> 
<dt><b>$PCP_LOG_DIR/pmcd/bind2.log</b></dt> 
<dd>default log file for error messages from <b>pmdabind2</b></dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by <b>PCP</b>. On each installation, the file <b>/etc/pcp.conf</b> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <i><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></i>(5).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b><a href="/docs/linux/man/1-pmdanamed/">pmdanamed</a></b>(1), <b><a href="/docs/linux/man/5-named-conf/">named.conf</a></b>(5) and <b><a href="/docs/linux/man/8-named/">named</a></b>(8).</p>
