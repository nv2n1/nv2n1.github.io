---

title: "pmdamysql(1)"
name: "pmdamysql"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmdamysql/"
description: "pmdamysql – MySQL and MariaDB database PMDA"
---

<p><b>pmdamysql</b> - MySQL and MariaDB database PMDA</p> <h2>DESCRIPTION</h2>
<p><b>pmdamysql</b> is a Performance Co-Pilot PMDA which extracts live performance data from a running MySQL or MariaDB database.</p> <h2>INSTALLATION</h2>
<p><b>pmdamysql</b> uses a configuration file from (in this order):</p>
<ul> <li>/etc/pcpdbi.conf</li> <li>$PCP_PMDAS_DIR/mysql/mysql.conf</li>
</ul>
<p>This file can contain overridden values (Perl code) for the settings listed at the start of pmdamysql.pl, namely:</p>
<ul> <li>database name (see <i><a href="/docs/linux/man/3-dbi/">DBI</a></i>(3) for details, default is &quot;DBI:mysql:mysql&quot;)</li> <li>database username (default is &quot;dbmonitor&quot;)</li> <li>database password (default is &quot;dbmonitor&quot;)</li> <li>login account (default is &quot;pcp&quot;)</li>
</ul>
<p>On some versions of MariaDB (10+) the performance schema is disabled by default, and must be enabled for the PMDA to function. This is achieved by adding the string &quot;performance_schema&quot; into the &quot;[mysqld]&quot; section of the MariaDB configuration file (either <i>my.cnf</i> or <i>my.ini</i>). The &quot;SHOW ENGINES&quot; SQL statement shows support for the performance schema.</p>
<p>Once these initial setup actions are complete, you can access the names and values for the mysql performance metrics by doing the following as root:</p>
 <pre># cd $PCP_PMDAS_DIR/mysql
# ./Install</pre> <p>To uninstall, the following must be done as root:</p>
 <pre># cd $PCP_PMDAS_DIR/mysql
# ./Remove</pre> <p><b>pmdamysql</b> is launched by <i><a href="/docs/linux/man/1-pmcd/">pmcd</a></i>(1) and should never be executed directly. The Install and Remove scripts notify <i><a href="/docs/linux/man/1-pmcd/">pmcd</a></i>(1) when the agent is installed or removed.</p> <h2>Binary Status values in text</h2>
<p>Some of the status values are in the form of YES/NO or ON/OFF.</p>
<p>Since these cannot be interpreted by tools like <b><a href="/docs/linux/man/1-pmie/">pmie</a></b>(1), they have been duplicated with a _num extension and the values of 1 (YES/ON) or 0 (NO/OFF).</p> <h3>Eg:</h3>
<ul> <li>mysql.slave_status.slave_io_running</li> <li>mysql.slave_status.slave_io_running_num</li>
</ul> <h2>FILES</h2>
<dl> 
<dt><b>/etc/pcpdbi.conf</b></dt> 
<dd>configuration file for all PCP database monitors</dd> 
<dt><b>$PCP_PMDAS_DIR/mysql/mysql.conf</b></dt> 
<dd>configuration file for <b>pmdamysql</b></dd> 
<dt><b>$PCP_PMDAS_DIR/mysql/Install</b></dt> 
<dd>installation script for the <b>pmdamysql</b> agent</dd> 
<dt><b>$PCP_PMDAS_DIR/mysql/Remove</b></dt> 
<dd>undo installation script for the <b>pmdamysql</b> agent</dd> 
<dt><b>$PCP_LOG_DIR/pmcd/mysql.log</b></dt> 
<dd>default log file for error messages from <b>pmdamysql</b></dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by <b>PCP</b>. On each installation, the file <b>/etc/pcp.conf</b> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <i><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></i>(5).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b><a href="/docs/linux/man/1-pmdadbping/">pmdadbping</a></b>(1), <b><a href="/docs/linux/man/1-pmie/">pmie</a></b>(1) and <b><a href="/docs/linux/man/3-dbi/">DBI</a></b>(3).</p>
