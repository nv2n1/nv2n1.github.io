---
title: "pmdadb2(1)"
name: "pmdadb2"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmdadb2/"
description: "pmdadb2 – IBM Db2 database PMDA"
---

<p><b>pmdadb2</b> - IBM Db2 database PMDA</p> <h2>DESCRIPTION</h2>
<p><b>pmdadb2</b> is a Performance Co-Pilot (PCP) Performance Metrics Domain Agent (PMDA) which extracts live performance data from a running IBM Db2 database server using the Db2 monitoring table functions (<b>MON_GET_*</b>).</p>
<p>Metrics are organised into the following groups:</p>
<dl> 
<dt><b>db2.instance</b></dt> 
<dd>Instance-level identity metrics from <b>ENV_GET_INSTANCE_INFO</b>, covering the instance name, full service level (version) string, and operating platform. These are <b>PM_SEM_DISCRETE</b> metrics: they are logged once at recording start and only when changed.</dd> 
<dt><b>db2.database</b></dt> 
<dd>Database-wide aggregate counters from <b>MON_GET_DATABASE</b>, covering transactions, row operations, sort activity, locking, package cache efficiency, and direct I/O. The instance domain contains one entry per monitored database name.</dd> 
<dt><b>db2.bufferpool</b></dt> 
<dd>Per-buffer-pool counters from <b>MON_GET_BUFFERPOOL</b>, covering logical and physical reads and writes for data, index, and column-organised pages, together with pool read/write times and unread prefetch pages. Instance names are <i>dbname</i>::<i>bpname</i>.</dd> 
<dt><b>db2.table</b></dt> 
<dd>Per-table counters from <b>MON_GET_TABLE</b>, covering row operations, lock activity, overflow accesses, and full-table scans. System tables (schema prefix <b>SYS</b>) are excluded. Instance names are <i>dbname</i>::<i>tabschema.tabname</i>.</dd> 
<dt><b>db2.workload</b></dt> 
<dd>Per-workload counters from <b>MON_GET_WORKLOAD</b>, covering row operations, CPU time, and transaction counts. Instance names are <i>dbname</i>::<i>workload_name</i>.</dd> 
<dt><b>db2.tablespace</b></dt> 
<dd>Per-tablespace I/O counters from <b>MON_GET_TABLESPACE</b>, covering buffer pool and direct read/write operations and times. Instance names are <i>dbname</i>::<i>tablespace_name</i>.</dd> 
<dt><b>db2.connection</b></dt> 
<dd>Per-connection counters from <b>MON_GET_CONNECTION</b>, covering CPU time, row operations, lock activity, and transaction counts. Instance names are <i>dbname</i>::<i>appname</i>::<i>handle</i>.</dd> 
<dt><b>db2.latch</b></dt> 
<dd>Per-latch-type extended wait statistics from <b>MON_GET_LATCH</b>, covering cumulative wait time and event count. Only latch types that have experienced at least one extended wait event appear in the instance domain. Instance names are <i>dbname</i>::<i>latch_name</i>.</dd> 
<dt><b>db2.log</b></dt> 
<dd>Transaction log I/O counters from <b>MON_GET_TRANSACTION_LOG</b>, covering log write and read operations, physical I/O counts, buffer-full events, and current used and available log space. The instance domain contains one entry per monitored database name.</dd> 
<dt><b>db2.pkg_cache</b></dt> 
<dd>Package cache aggregate counters from <b>MON_GET_PKG_CACHE_STMT</b>, summarising the entire statement cache without a per-statement instance domain: cached statement count, total executions, CPU time, rows read, sort operations, and sort overflows. The instance domain contains one entry per monitored database name.</dd>
</dl> <h2>CONFIGURATION</h2>
<p>Firstly, <b>pmdadb2</b> requires installation of the <b>ibm_db</b> Python package, which provides the IBM Db2 driver for Python.</p>
<p><b>pmdadb2</b> reads a mandatory ini-style configuration file:</p>
<dl> 
 
 
 
<dd><i>$PCP_SYSCONF_DIR/db2/db2.conf</i></dd>
</dl>
<p>This file has two sections.</p>
<p><b>[connection]</b> specifies how to reach the Db2 server (default values shown in parentheses):</p>
<dl> 
<dt><b>hostname (<i>localhost</i>)</b></dt> 
<dd>Hostname or IP address of the Db2 instance.</dd> 
<dt><b>port (<i>50000</i>)</b></dt> 
<dd>TCP port number of the Db2 instance listener.</dd> 
<dt><b>timeout (<i>5</i>)</b></dt> 
<dd>Connection timeout in seconds.</dd>
</dl>
<p><b>[databases]</b> specifies which databases on the instance to monitor:</p>
<dl> 
<dt><b>names</b></dt> 
<dd>Space-separated list of Db2 database names to monitor. All databases must be reachable at the configured hostname and port using the same credentials. The database name appears as the instance name for <b>db2.database.*</b>, <b>db2.log.*</b> and <b>db2.pkg_cache.*</b> metrics, and as the <i>dbname::</i> prefix in all per-object instance domains (buffer pools, tables, tablespaces, workloads, connections, latches).</dd>
</dl>
<p><b>[authentication]</b> specifies the Db2 user credentials:</p>
<dl> 
<dt><b>username</b></dt> 
<dd>Db2 username to authenticate as. The user must have <b>EXECUTE</b> privilege on the <b>MON_GET_*</b> table functions and <b>DATAACCESS</b> or the appropriate <b>MON_*</b> authorities on the target database.</dd> 
<dt><b>password</b></dt> 
<dd>Password for the above username.</dd>
</dl> <h2>INSTALLATION</h2>
<p>To install, the following must be done as root:</p>
 <pre># cd $PCP_PMDAS_DIR/db2
# ./Install</pre> <p>To uninstall, the following must be done as root:</p>
 <pre># cd $PCP_PMDAS_DIR/db2
# ./Remove</pre> <p><b>pmdadb2</b> is launched by <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) and should never be executed directly. The <b>Install</b> and <b>Remove</b> scripts notify <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) when the agent is installed or removed.</p>
<p><b>pmdadb2</b> will automatically attempt to reconnect to the Db2 server if the connection is lost.</p> <h2>FILES</h2>
<dl> 
<dt><i>$PCP_SYSCONF_DIR/db2/db2.conf</i></dt> 
<dd>configuration file for the <b>pmdadb2</b> agent</dd> 
<dt><i>$PCP_PMDAS_DIR/db2/Install</i></dt> 
<dd>installation script for the <b>pmdadb2</b> agent</dd> 
<dt><i>$PCP_PMDAS_DIR/db2/Remove</i></dt> 
<dd>undo installation script for the <b>pmdadb2</b> agent</dd> 
<dt><i>$PCP_LOG_DIR/pmcd/db2.log</i></dt> 
<dd>default log file for messages from the <b>pmdadb2</b> agent</dd>
</dl>
<p>Note that the usual/default value for <b>$PCP_SYSCONF_DIR</b> is <b>/etc/pcp</b> the default for <b>$PCP_PMDAS_DIR</b> is <b>/var/lib/pcp/pmdas</b> and the default for <b>$PCP_LOG_DIR</b> is <b>/var/log/pcp</b> but these settings are platform dependent.</p> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b>pmdamssql</b>(1) and <b><a href="/docs/linux/man/1-pmdapostgresql/">pmdapostgresql</a></b>(1).</p>
