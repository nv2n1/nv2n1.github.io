---

title: "pmdapostgresql(1)"
name: "pmdapostgresql"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmdapostgresql/"
description: "pmdapostgresql – PostgreSQL database PMDA"
---

<p><b>pmdapostgresql</b> - PostgreSQL database PMDA</p> <h2>DESCRIPTION</h2>
<p><b>pmdapostgresql</b> is a Performance Co-Pilot (PCP) Performance Metrics Domain Agent (PMDA) which extracts live performance data from a running PostgreSQL database server.</p>
<p>Many of the statistics available from a PostgreSQL server may not be enabled by default. Refer to the online documentation <b>https://postgresql.org/docs/current/static/monitoring-stats.html</b> which describes each of the available parameters related to statistics collection and how to enable them.</p> <h2>CONFIGURATION</h2>
<p><b>pmdapostgresql</b> reads a mandatory ini-style configuration file:</p>
<dl> 
 
 
 
<dd><i>$PCP_PMDAS_DIR/postgresql/postgresql.conf</i></dd>
</dl>
<p>This file currently contains only one section <b>[authentication]</b> which specifies values for the following settings (their default values are shown in parenthesis):</p>
<dl> 
<dt><b>host (<i>local</i>)</b></dt> 
<dd>Hostname to connect to.</dd> 
<dt><b>port (<i>5432</i>)</b></dt> 
<dd>Port number to use.</dd> 
<dt><b>dbname (<i>postgres</i>)</b></dt> 
<dd>Database name.</dd> 
<dt><b>username (<i>postgres</i>)</b></dt> 
<dd>Username to run as and to connect to the database.</dd> 
<dt><b>password (<i>password</i>)</b></dt> 
<dd>Password to connect to the database.</dd> 
<dt><b>osuser (unset)</b></dt> 
<dd>Operating system user the PMDA runs as.</dd>
</dl>
<p>The defaults (as above) will result in the PMDA running as the current user, using a UNIX domain socket connection to the PostgreSQL server on the localhost.</p>
<p>If <b>osuser</b> is not specified in the configuration file, the PMDA will run as the current user. A host specification of <i>local</i> will use a UNIX domain socket, which uses peer authentication, see comments in the <b>pg_hba.conf</b> file. In this case, the <b>osuser</b> setting should probably be set to <b>postgres</b>.</p>
<p>It is generally not necessary to alter the default configuration file for monitoring the local PostgreSQL server instance with a default server configuration. Note that the port number is required even for a UNIX domain connection because it's used as the socket filename by the server.</p> <h2>INSTALLATION</h2>
<p>To install, the following must be done as root:</p>
 <pre># cd $PCP_PMDAS_DIR/postgresql
# ./Install</pre> <p>To uninstall, the following must be done as root:</p>
 <pre># cd $PCP_PMDAS_DIR/postgresql
# ./Remove</pre> <p><b>pmdapostgresql</b> is launched by <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) and should never be executed directly. The <b>Install</b> and <b>Remove</b> scripts notify <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) when the agent is installed or removed.</p>
<p><b>pmdapostgresql</b> will automatically attempt to reconnect to the PostgreSQL server if its connection is lost - e.g. if the PostgreSQL service is restarted.</p> <h2>SUPPORTED VERSIONS</h2>
<p>This version of <b>pmdapostgresql</b> has been tested and verified with PostgreSQL server version <b>10.2</b> and earlier. Later versions will probably also work correctly because the PMDA probes the various performance tables on start-up to determine the column ordering. It also tolerates missing or renamed tables and/or columns.</p> <h2>FILES</h2>
<dl> 
<dt><i>$PCP_PMDAS_DIR/postgresql/pmdapostgresql.conf</i></dt> 
<dd>configuration file for the <b>pmdapostgresql</b> agent</dd> 
<dt><i>$PCP_PMDAS_DIR/postgresql/Install</i></dt> 
<dd>installation script for the <b>pmdapostgresql</b> agent</dd> 
<dt><i>$PCP_PMDAS_DIR/postgresql/Remove</i></dt> 
<dd>undo installation script for the <b>pmdapostgresql</b> agent</dd> 
<dt><i>$PCP_LOG_DIR/pmcd/postgresql.log</i></dt> 
<dd>default log file for messages from the <b>pmdapostgresql</b> agent</dd>
</dl>
<p>Note that the usual/default value for <b>$PCP_PMDAS_DIR</b> is <b>/var/lib/pcp/pmdas</b> and the default for <b>$PCP_LOG_DIR</b> is <b>/var/log/pcp</b> but these settings are platform dependent.</p> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) and <b>https://postgresql.org/docs/current/static/monitoring-stats.html</b>.</p>
