---

title: "pmdaoracle(1)"
name: "pmdaoracle"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmdaoracle/"
description: "pmdaoracle – Oracle database PMDA"
---

<p><b>pmdaoracle</b> - Oracle database PMDA</p> <h2>DESCRIPTION</h2>
<p><b>pmdaoracle</b> is a Performance Co-Pilot PMDA which extracts live performance data from a running Oracle database.</p> <h2>INSTALLATION</h2>
<p><b>pmdaoracle</b> uses a configuration file from (in this order):</p>
<ul> <li>/etc/pcpdbi.conf</li> <li>$PCP_PMDAS_DIR/oracle/oracle.conf</li> <li>./oracle.conf</li>
</ul>
<p>This file can contain overridden values (Perl code) for the settings listed at the start of pmdaoracle.pl, for example:</p>
<ul> <li>$username - username to connect to the database [default: 'SYSTEM']</li> <li>$password - password to connect to the database [default: 'manager']</li> <li>$host - host the database is running on [default: 'localhost']</li> <li>$port - port the database is listening on [default: '1521']</li> <li>$os_user - operating system username (PMDA will run with the corresponding user id) [default: oracle]</li> <li>@sids - an array of $ORACLE_SID database identifiers [default: ('master')]</li>
</ul>
<p>In order to test your local settings, a simple script is provided that will connect and disconnect from the database - verifying fundamental configuration is in place before continuing on. If the <b>$PCP_PMDAS_DIR/oracle/connect.pl</b> script cannot connect, do not proceed with installation of the PMDA as it will be unsuccessful. Correct your local settings first.</p>
<p>Once this is setup, you can access the names and values for the oracle performance metrics by doing the following as root:</p>
 <pre># cd $PCP_PMDAS_DIR/oracle
# ./Install</pre> <p>To uninstall, the following must be done as root:</p>
 <pre># cd $PCP_PMDAS_DIR/oracle
# ./Remove</pre> <p><b>pmdaoracle</b> is launched by <i><a href="/docs/linux/man/1-pmcd/">pmcd</a></i>(1) and should never be executed directly. The Install and Remove scripts notify <i><a href="/docs/linux/man/1-pmcd/">pmcd</a></i>(1) when the agent is installed or removed.</p> <h2>CONNECTION STATE</h2>
<p>By default, <b>pmdaoracle</b> will aggressively attempt to maintain persistent connections to Oracle to ensure timely responses to its queries, and will automatically re-connect if a connection drops.</p>
<p>However, in certain circumstances this may be undesirable, so a manual <b><a href="/docs/linux/man/3-pmstore/">pmStore</a></b>(3) mechanism is provided to explicitly control disconnecting and reconnecting to an Oracle instance. This can be used, for example, to ensure that <b>pmdaoracle</b> is not connected at shutdown, to ensure a clean Oracle shutdown process.</p>
<p>The <b>pmstore (1)</b> command can be used to disconnect and reconnect. Using the individual instances of the oracle.control.connected metric, one can set the connection state to either up (1) or down (0). Additionally, <b><a href="/docs/linux/man/1-pminfo/">pminfo</a></b>(1) can report on the current status of Oracle connections.</p>

<pre># pminfo ‐f oracle.control.connected
oracle.control.connected
    inst [0 or &quot;master&quot;] value 1
# pmstore oracle.control.connected 0
oracle.control.connected inst [0 or &quot;master&quot;] old value=1 new value=0
</pre> <h2>FILES</h2>
<dl> 
<dt><b>/etc/pcpdbi.conf</b></dt> 
<dd>configuration file for all PCP database monitors</dd> 
<dt><b>$PCP_PMDAS_DIR/oracle/oracle.conf</b></dt> 
<dd>configuration file for <b>pmdaoracle</b></dd> 
<dt><b>$PCP_PMDAS_DIR/oracle/sample.conf</b></dt> 
<dd>example configuration file for <b>pmdaoracle</b> using $LD_LIBRARY_PATH</dd> 
<dt><b>$PCP_PMDAS_DIR/oracle/connect.pl</b></dt> 
<dd>configuration test script for <b>Oracle</b> database connectivity</dd> 
<dt><b>$PCP_PMDAS_DIR/oracle/Install</b></dt> 
<dd>installation script for the <b>pmdaoracle</b> agent</dd> 
<dt><b>$PCP_PMDAS_DIR/oracle/Remove</b></dt> 
<dd>undo installation script for the <b>pmdaoracle</b> agent</dd> 
<dt><b>$PCP_LOG_DIR/pmcd/oracle.log</b></dt> 
<dd>default log file for error messages from <b>pmdaoracle</b></dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by <b>PCP</b>. On each installation, the file <b>/etc/pcp.conf</b> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <i><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></i>(5).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pmdadbping/">pmdadbping</a></b>(1), <b><a href="/docs/linux/man/1-pminfo/">pminfo</a></b>(1), <b><a href="/docs/linux/man/1-pmstore/">pmstore</a></b>(1), <b><a href="/docs/linux/man/3-dbi/">DBI</a></b>(3) and <b><a href="/docs/linux/man/3-pmstore/">pmStore</a></b>(3).</p>
