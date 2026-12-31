---

title: "pmdads389log(1)"
name: "pmdads389log"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmdads389log/"
description: "pmdads389log – 389 Directory Server Log PMDA"
---

<p><b>pmdads389log</b> - 389 Directory Server Log PMDA</p> <h2>DESCRIPTION</h2>
<p><b>pmdads389log</b> is a Performance Metrics Domain Agent (PMDA) which extracts statistics from 389 Directory Server access log using the <b><a href="/docs/linux/man/1-logconv-pl/">logconv.pl</a></b>(1) utility.</p> <h2>INSTALLATION</h2>
<p><b>pmdads389log</b> reads configuration file</p>
<dl> 
 

</dl> <dl> 
<dt>•</dt> 
<dd><i>$PCP_PMDAS_DIR/ds389log/ds389log.conf</i></dd>
</dl> <p>This file can contain overridden values (Perl code) for the settings listed at the start of <i>pmdads389log.pl</i>, namely:</p>
<dl> 
 

</dl> <ul> <li><b>logconv.pl</b> parameters</li> <li>minimal query interval</li> <li>389 DS access log to use</li> <li>389 DS log directory to use (used if no file specified)</li> <li>non-root user having read access to the access log file</li>
</ul> <p>Once this is setup, you can access the names and values for the 389 DS performance metrics by doing the following as root:</p>
 <pre># cd $PCP_PMDAS_DIR/ds389log
# ./Install</pre> <p>To uninstall, do the following as root:</p>
 <pre># cd $PCP_PMDAS_DIR/ds389log
# ./Remove</pre> <p><b>pmdads389log</b> is launched by <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) and should never be executed directly. The Install and Remove scripts notify <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) when the agent is installed or removed.</p> <h2>FILES</h2>
<dl> 
<dt><i>$PCP_PMDAS_DIR/ds389log/ds389log.conf</i></dt> 
<dd>configuration file for the <b>pmdads389log</b> agent</dd> 
<dt><i>$PCP_PMDAS_DIR/ds389log/Install</i></dt> 
<dd>installation script for the <b>pmdads389log</b> agent</dd> 
<dt><i>$PCP_PMDAS_DIR/ds389log/Remove</i></dt> 
<dd>undo installation script for the <b>pmdads389log</b> agent</dd> 
<dt><i>$PCP_LOG_DIR/pmcd/ds389log.log</i></dt> 
<dd>default log file for error messages from <b>pmdads389log</b></dd> 
<dt><i>/var/log/dirsrv/slapd-.../access</i></dt> 
<dd>389 Directory Server access log parsed by <b>logconv.pl</b></dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-logconv-pl/">logconv.pl</a></b>(1), <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) and <b><a href="/docs/linux/man/1-pmdads389/">pmdads389</a></b>(1).</p>
