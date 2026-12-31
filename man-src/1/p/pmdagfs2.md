---

title: "pmdagfs2(1)"
name: "pmdagfs2"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmdagfs2/"
description: "pmdagfs2 – Global Filesystem v2 (GFS2) PMDA"
---

<p><b>pmdagfs2</b> - Global Filesystem v2 (GFS2) PMDA</p> <h2>SYNOPSIS</h2>
<pre><code>$PCP_PMDAS_DIR/gfs2/pmdagfs2 [-D debug]</code></pre><h2>DESCRIPTION</h2>
<p><b>pmdagfs2</b> is a Performance Metrics Domain Agent (PMDA) which exports metric values about mounted GFS2 filesystems from the debugfs filesystem. This PMDA requires debugfs along with at least one mounted GFS2 filesystem to be mounted in order to be able to provide metric data.</p>
<p>This PMDA can be used with GFS2 filesystems which are both mounted as local filesystems and filesystems which are mounted as shared storage within a clustered environment. However there are some metrics which specifically require GFS2 to be setup in a clustered environment to be able to provide metric data. This is due to them expecting locking messages to be passed via the distributed lock manager (DLM) between nodes of a cluster in order to generate their output.</p>
<p>These cluster-environment-only metrics can be distinguished by the inclusion of their corresponding control metrics so that they can be optionally enabled or disabled on systems where they are not desired to be monitored or not supported.</p>
<p><b><a href="/docs/linux/man/3-pmstore/">pmstore</a></b>(3) can be used to assign values to these control metrics in order to enable (1) or disable (0) them. This mechanism is also useful on distributions that do not currently have full support for the GFS2 trace-points or provide older versions of the GFS2 driver.</p> <h2>INSTALLATION</h2>
<p>Install the GFS2 PMDA by using the Install script as root:</p>
 <pre># cd $PCP_PMDAS_DIR/gfs2
# ./Install</pre> 
<p>To uninstall, do the following as root:</p>
 <pre># cd $PCP_PMDAS_DIR/gfs2
# ./Remove</pre> 
<p><b>pmdagfs2</b> is launched by <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) and should never be executed directly. The Install and Remove scripts notify <b>pmcd</b> when the agent is installed or removed.</p> <h2>FILES</h2>
<dl> 
<dt><b>$PCP_PMDAS_DIR/gfs2/help</b></dt> 
<dd>default help text file for the GFS2 metrics</dd> 
<dt><b>$PCP_PMDAS_DIR/gfs2/Install</b></dt> 
<dd>installation script for the <b>pmdagfs2</b> agent</dd> 
<dt><b>$PCP_PMDAS_DIR/gfs2/Remove</b></dt> 
<dd>undo installation script for the <b>pmdagfs2</b> agent</dd> 
<dt><b>$PCP_LOG_DIR/pmcd/gfs2.log</b></dt> 
<dd>default log file for error messages from <b>pmdagfs2</b></dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by <b>PCP</b>. On each installation, the file <b>/etc/pcp.conf</b> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <i><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></i>(5). [<b>-D</b> <i>debug</i>]</p> <h2>DEBUGGING OPTIONS</h2>
<p>The <b>-D</b> or <b>--debug</b> option enables the output of additional diagnostics on <i>stderr</i> to help triage problems, although the information is sometimes cryptic and primarily intended to provide guidance for developers rather than for end-users. <i>debug</i> is a comma separated list of debugging options; use <b><a href="/docs/linux/man/1-pmdbg/">pmdbg</a></b>(1) with the <b>-l</b> option to obtain a list of the available debugging options and their meaning.</p>
<p>Debugging options specific to <b>pmdagfs2</b> are as follows:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Option</td> <td>Description</td> </tr> <tr> <td style="border-right-style: solid;">appl0</td> <td>details of sbstats and worst_glock fetching and refreshing</td> </tr>
</table> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b><a href="/docs/linux/man/1-pmstore/">pmstore</a></b>(1) and <b><a href="/docs/linux/man/5-gfs2/">gfs2</a></b>(5).</p>
