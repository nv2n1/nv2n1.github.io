---

title: "pmdadbping(1)"
name: "pmdadbping"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmdadbping/"
description: "pmdadbping – database response time and availability PMDA"
---

<p><b>pmdadbping</b> - database response time and availability PMDA</p> <h2>DESCRIPTION</h2>
<p><b>pmdadbping</b> is a database response time measurement PMDA.</p>
<p><b>pmdadbping</b> runs <b><a href="/docs/linux/man/1-dbprobe/">dbprobe</a></b>(1), and exports the performance measurements it makes available as PCP metrics.</p>
<p><b><a href="/docs/linux/man/1-dbprobe/">dbprobe</a></b>(1) should be configured to use the type of DBI appropriate for the local database, which includes: RDBMS flavour, user/password, delay between &quot;ping&quot; requests, and the SQL statement to use.</p> <h2>INSTALLATION</h2>
<p>Configure <b><a href="/docs/linux/man/1-dbprobe/">dbprobe</a></b>(1) - it uses a configuration file from (in this order):</p>
<ul> <li>/etc/pcpdbi.conf</li> <li>$PCP_PMDAS_DIR/dbping/dbprobe.conf</li>
</ul>
<p>This file can contain overridden values (Perl code) for the settings listed at the start of <i>dbprobe.pl</i>, namely:</p>
<ul> <li>database name (see <b><a href="/docs/linux/man/3-dbi/">DBI</a></b>(3) for details)</li> <li>database user name</li> <li>database pass word</li> <li>SQL statement to measure (probe)</li> <li>delay between probes</li>
</ul>
<p>Once this is setup, you can access the names and values for the dbping performance metrics by doing the following as root:</p>
 <pre># cd $PCP_PMDAS_DIR/dbping
# ./Install</pre> <p>To uninstall, the following must be done as root:</p>
 <pre># cd $PCP_PMDAS_DIR/dbping
# ./Remove</pre> <p><b>pmdadbping</b> is launched by <i><a href="/docs/linux/man/1-pmcd/">pmcd</a></i>(1) and should never be executed directly. The Install and Remove scripts notify <i><a href="/docs/linux/man/1-pmcd/">pmcd</a></i>(1) when the agent is installed or removed.</p> <h2>FILES</h2>
<dl> 
<dt><b>$PCP_PMDAS_DIR/dbping/dbprobe.conf</b></dt> 
<dd>probe configuration file for <i><a href="/docs/linux/man/1-dbprobe/">dbprobe</a></i>(1), used indirectly by <b>pmdadbping</b></dd> 
<dt><b>$PCP_PMDAS_DIR/dbping/Install</b></dt> 
<dd>installation script for the <b>pmdadbping</b> agent</dd> 
<dt><b>$PCP_PMDAS_DIR/dbping/Remove</b></dt> 
<dd>undo installation script for the <b>pmdadbping</b> agent</dd> 
<dt><b>$PCP_LOG_DIR/pmcd/dbping.log</b></dt> 
<dd>default log file for error messages from <b>pmdadbping</b></dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by <b>PCP</b>. On each installation, the file <b>/etc/pcp.conf</b> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <i><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></i>(5).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b><a href="/docs/linux/man/1-dbprobe/">dbprobe</a></b>(1) and <b><a href="/docs/linux/man/3-dbi/">DBI</a></b>(3).</p>
