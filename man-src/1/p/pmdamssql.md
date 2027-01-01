---
title: "pmdamssql(1)"
name: "pmdamssql"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmdamssql/"
description: "pmdamssql – Microsoft SQL Server database PMDA"
---

<p><b>pmdamssql</b> - Microsoft SQL Server database PMDA</p> <h2>DESCRIPTION</h2>
<p><b>pmdamssql</b> is a Performance Co-Pilot (PCP) Performance Metrics Domain Agent (PMDA) which extracts live performance data from a running Microsoft SQL Server database server.</p> <h2>CONFIGURATION</h2>
<p>Firstly, <b>pmdamssql</b> requires installation of these support packages:</p>
<dl> 
<dt><b>mssql-server</b></dt> 
<dd>The primary Microsoft SQL Server database package.</dd> 
<dt><b>msodbcsql18</b>, <b>msodbcsql17</b> or <b>msodbcsql</b></dt> 
<dd>Microsoft SQL Server ODBC bindings.</dd> 
<dt><b>pyodbc</b></dt> 
<dd>General Python ODBC module with Microsoft SQL Server support enabled.</dd>
</dl>
<p>Next, <b>pmdamssql</b> reads an optional ini-style configuration file:</p>
<dl> 
 
 
 
<dd><i>$PCP_PMDAS_DIR/mssql/mssql.conf</i></dd>
</dl>
<p>This file currently allows for two sections, one for configuring the library that connects to SQL server, the other for authenticating with SQL server.</p>
<p><b>[connection]</b> section specifies values for the following settings (their default values are shown in parenthesis):</p>
<dl> 
<dt><b>driver (<i>{ODBC Driver 17 for SQL Server}</i>)</b></dt> 
<dd>ODBC driver string.</dd> 
<dt><b>server (<i>tcp:localhost</i>)</b></dt> 
<dd>SQL Server socket connection string.</dd> 
<dt><b>timeout (<i>2</i>)</b></dt> 
<dd>Connection timeout setting, in seconds.</dd>
</dl>
<p><b>[authentication]</b> section specifies values for the two supported modes of authentication with SQL Server.</p>
<p>The default is to use SQL Server authentication, which requires a username and password to be provided. These are the following configuration settings (their default values are shown in parenthesis):</p>
<dl> 
<dt><b>username (<i>pcp</i>)</b></dt> 
<dd>Username to connect to the database.</dd> 
<dt><b>password (empty)</b></dt> 
<dd>Password to connect to the database.</dd>
</dl>
<p>Note that if a SQL Server Assessments API configuration file is found at <i>/var/opt/mssql/secrets/assessment</i>, then <b>pmdamssql</b> reads the username and password from that file preferentially. The format is simply a two line text file, the first containing the username and the second the password.</p>
<p>The second option is Windows authentication mode, where logins are created in SQL Server that are not based on operating system user accounts.</p>
<dl> 
<dt><b>trusted (<i>false</i>)</b></dt> 
<dd>Set to <i>true</i> to use Windows authentication when connecting to the database.</dd>
</dl>
<p>This is a Kerberos-style connection and credentials must be available before the PMDA is started (see <b><a href="/docs/linux/man/1-kinit/">kinit</a></b>(1) for further details).</p> <h2>INSTALLATION</h2>
<p>To install, the following must be done as root:</p>
 <pre># cd $PCP_PMDAS_DIR/mssql
# ./Install</pre> <p>To uninstall, the following must be done as root:</p>
 <pre># cd $PCP_PMDAS_DIR/mssql
# ./Remove</pre> <p><b>pmdamssql</b> is launched by <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) and should never be executed directly. The <b>Install</b> and <b>Remove</b> scripts notify <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) when the agent is installed or removed.</p>
<p><b>pmdamssql</b> will automatically attempt to reconnect to the SQL Server if its connection is lost - e.g. if the SQL Server service is restarted.</p> <h2>FILES</h2>
<dl> 
<dt><i>$PCP_PMDAS_DIR/mssql/mssql.conf</i></dt> 
<dd>configuration file for the <b>pmdamssql</b> agent</dd> 
<dt><i>$PCP_PMDAS_DIR/mssql/Install</i></dt> 
<dd>installation script for the <b>pmdamssql</b> agent</dd> 
<dt><i>$PCP_PMDAS_DIR/mssql/Remove</i></dt> 
<dd>undo installation script for the <b>pmdamssql</b> agent</dd> 
<dt><i>$PCP_LOG_DIR/pmcd/mssql.log</i></dt> 
<dd>default log file for messages from the <b>pmdamssql</b> agent</dd>
</dl>
<p>Note that the usual/default value for <b>$PCP_PMDAS_DIR</b> is <b>/var/lib/pcp/pmdas</b> and the default for <b>$PCP_LOG_DIR</b> is <b>/var/log/pcp</b> but these settings are platform dependent.</p> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-kinit/">kinit</a></b>(1) and <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1).</p>
