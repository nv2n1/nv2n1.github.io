---

title: "pmdacifs(1)"
name: "pmdacifs"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmdacifs/"
description: "pmdacifs – Common Internet Filesystem (CIFS) PMDA"
---

<p><b>pmdacifs</b> - Common Internet Filesystem (CIFS) PMDA</p> <h2>SYNOPSIS</h2>
<pre><code>$PCP_PMDAS_DIR/cifs/pmdacifs [-D debug]</code></pre><h2>DESCRIPTION</h2>
<p><b>pmdacifs</b> is a Performance Metrics Domain Agent (PMDA) which exports metric values about mounted CIFS shares from the /proc/fs/cifs directory. This PMDA requires at least the CIFS kernel module to be loaded to return some metric values and at least one mounted CIFS share in order to provide data for all metrics.</p> <h2>INSTALLATION</h2>
<p>Install the CIFS PMDA by using the Install script as root:</p>
 <pre># cd $PCP_PMDAS_DIR/cifs
# ./Install</pre> <p>To uninstall, the following must be done as root:</p>
 <pre># cd $PCP_PMDAS_DIR/cifs
# ./Remove</pre> <p><b>pmdacifs</b> is launched by <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) and should never be executed directly. The Install and Remove scripts notify <b>pmcd</b> when the agent is installed or removed.</p> <h2>FILES</h2>
<dl> 
<dt><b>$PCP_PMDAS_DIR/cifs/help</b></dt> 
<dd>default help text file for the CIFS metrics</dd> 
<dt><b>$PCP_PMDAS_DIR/cifs/Install</b></dt> 
<dd>installation script for the <b>pmdacifs</b> agent</dd> 
<dt><b>$PCP_PMDAS_DIR/cifs/Remove</b></dt> 
<dd>undo installation script for the <b>pmdacifs</b> agent</dd> 
<dt><b>$PCP_LOG_DIR/pmcd/cifs.log</b></dt> 
<dd>default log file for error messages from <b>pmdacifs</b></dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by <b>PCP</b>. On each installation, the file <b>/etc/pcp.conf</b> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <i><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></i>(5).</p> <h2>DEBUGGING OPTIONS</h2>
<p>The <b>-D</b> or <b>--debug</b> option enables the output of additional diagnostics on <i>stderr</i> to help triage problems, although the information is sometimes cryptic and primarily intended to provide guidance for developers rather than for end-users. <i>debug</i> is a comma separated list of debugging options; use <b><a href="/docs/linux/man/1-pmdbg/">pmdbg</a></b>(1) with the <b>-l</b> option to obtain a list of the available debugging options and their meaning.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b><a href="/docs/linux/man/1-pmstore/">pmstore</a></b>(1) and <b><a href="/docs/linux/man/8-mount-cifs/">mount.cifs</a></b>(8).</p>
