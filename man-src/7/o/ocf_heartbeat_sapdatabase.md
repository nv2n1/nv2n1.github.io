---
title: "ocf_heartbeat_sapdatabase(7)"
name: "ocf_heartbeat_sapdatabase"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_sapdatabase/"
description: "ocf_heartbeat_SAPDatabase – Manages a SAP database instance as an HA resource."
---

<p>ocf_heartbeat_SAPDatabase – Manages a SAP database instance as an HA resource.</p> <h2>SYNOPSIS</h2>
<pre><code>SAPDatabase [start | stop | status | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>Resource script for SAP databases. It manages a SAP database of any type as an HA resource.</p>
<p>The purpose of the resource agent is to start, stop and monitor the database instance of a SAP system. Together with the RDBMS system it will also control the related network service for the database. Like the Oracle Listener and the xserver of MaxDB. The resource agent expects a standard SAP installation of the database and therefore needs less parameters to configure. The resource agent supports the following databases:</p>
<p>- Oracle 10.2, 11.2 and 12</p>
<p>- DB/2 UDB for Windows and Unix 9.x</p>
<p>- SAP-DB / MaxDB 7.x</p>
<p>- Sybase ASE 15.7</p>
<p>- SAP HANA Database since 1.00 - with SAP note 1625203 (http://sdn.sap.com)</p>
<p>In fact this resource agent does not run any database commands directly. It uses the SAP standard process SAPHostAgent to control the database. The SAPHostAgent must be installed on each cluster node locally. It will not work, if you try to run the SAPHostAgent also as a HA resource. Please follow SAP note 1031096 for the installation of SAPHostAgent. The required minimum version of SAPHostAgent is: Release: 7.20 Patch Number: 90 or compile time after: Dec 17 2011</p>
<p>To exemplify the usage, for a HANA database with SID &quot;TST&quot; and instance number &quot;10&quot;, the resource configuration using crmsh syntax looks like:</p>
<p>primitive rsc_SAPDatabase_TST_HDB10 ocf:heartbeat:SAPDatabase \ params DBTYPE=&quot;HDB&quot; SID=&quot;TST&quot; \ op start interval=&quot;0&quot; timeout=&quot;3600&quot; \ op monitor interval=&quot;120&quot; timeout=&quot;700&quot; \ op stop interval=&quot;0&quot; timeout=&quot;600&quot;</p>
<p>Make sure to tune the operations timeout values accordingly with your chosen Database and available infrastructure.</p>
<p>Note that the same configuration can be achieved using any other CLI tool for cluster configuration available, like pcs or cibadmin.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>SID</b></p>
<p>The unique database system identifier. e.g. P01</p><p>(unique, required, string, no default)</p> <p><b>DIR_EXECUTABLE</b></p>
<p>The full qualified path where to find saphostexec and saphostctrl. Usually you can leave this empty. Then the default: /usr/sap/hostctrl/exe is used.</p><p>(optional, string, default &quot;/usr/sap/hostctrl/exe&quot;)</p> <p><b>DBTYPE</b></p>
<p>The name of the database vendor you use. Set either: ADA, DB6, ORA, SYB, HDB</p><p>(required, string, no default)</p> <p><b>DBINSTANCE</b></p>
<p>Must be used for special database implementations, when database instance name is not equal to the SID (e.g. Oracle DataGuard)</p><p>(unique, optional, string, no default)</p> <p><b>DBOSUSER</b></p>
<p>The parameter can be set, if the database processes on operating system level are not executed with the default user of the used database type. Defaults: ADA=taken from /etc/opt/sdb, DB6=db2SID, ORA=oraSID and oracle, SYB=sybSID, HDB=SIDadm</p><p>(unique, optional, string, no default)</p> <p><b>NETSERVICENAME</b></p>
<p>Deprecated - do not use anymore. This parameter will be deleted in one of the next releases.</p><p>(optional, string, no default)</p> <p><b>DBJ2EE_ONLY</b></p>
<p>Deprecated - do not use anymore. This parameter will be deleted in one of the next releases.</p><p>(optional, boolean, default false)</p> <p><b>JAVA_HOME</b></p>
<p>Deprecated - do not use anymore. This parameter will be deleted in one of the next releases.</p><p>(optional, string, no default)</p> <p><b>STRICT_MONITORING</b></p>
<p>This controls how the resource agent monitors the database. If set to true, it will use 'saphostctrl -function GetDatabaseStatus' to test the database state. If set to false, only operating system processes are monitored.</p><p>(optional, boolean, default false)</p> <p><b>AUTOMATIC_RECOVER</b></p>
<p>If you set this to true, 'saphostctrl -function StartDatabase' will always be called with the '-force' option.</p><p>(optional, boolean, default false)</p> <p><b>MONITOR_SERVICES</b></p>
<p>Defines which services are monitored by the SAPDatabase resource agent. Service names must correspond with the output of the 'saphostctrl -function GetDatabaseStatus' command. The default MONITOR_SERVICES value is derived from the database type DBTYPE. For reference:</p><p>- DBTYPE &quot;ORA&quot; sets MONITOR_SERVICES=&quot;Instance|Database|Listener&quot;;</p>
<p>- DBTYPE &quot;HDB&quot; sets MONITOR_SERVICES=&quot;hdbindexserver|hdbnameserver&quot;;</p>
<p>- DBTYPE &quot;ADA&quot; sets MONITOR_SERVICES=&quot;Database&quot;;</p>
<p>- DBTYPE &quot;DB6&quot; sets MONITOR_SERVICES=&quot;{SID}|{db2sid}&quot;;</p>
<p>- DBTYPE &quot;SYB&quot; sets MONITOR_SERVICES=&quot;Server&quot;.</p>
<p>This parameter should be set ONLY if is needed to monitor different services than the ones listed above.</p>
<p>(optional, string, no default)</p> <p><b>DIR_BOOTSTRAP</b></p>
<p>Deprecated - do not use anymore. This parameter will be deleted in one of the next releases.</p><p>(optional, string, no default)</p> <p><b>DIR_SECSTORE</b></p>
<p>Deprecated - do not use anymore. This parameter will be deleted in one of the next releases.</p><p>(optional, string, no default)</p> <p><b>DB_JARS</b></p>
<p>Deprecated - do not use anymore. This parameter will be deleted in one of the next releases.</p><p>(optional, string, no default)</p> <p><b>PRE_START_USEREXIT</b></p>
<p>The full qualified path where to find a script or program which should be executed before this resource gets started.</p><p>(optional, string, no default)</p> <p><b>POST_START_USEREXIT</b></p>
<p>The full qualified path where to find a script or program which should be executed after this resource got started.</p><p>(optional, string, no default)</p> <p><b>PRE_STOP_USEREXIT</b></p>
<p>The full qualified path where to find a script or program which should be executed before this resource gets stopped.</p><p>(optional, string, no default)</p> <p><b>POST_STOP_USEREXIT</b></p>
<p>The full qualified path where to find a script or program which should be executed after this resource got stopped.</p><p>(optional, string, no default)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 1800s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 1800s.</p>
<p><b>status</b></p>
<p>Performs a status check. Suggested minimum timeout: 60s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 60s. Suggested interval: 120s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 5s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p>
<p><b>methods</b></p>
<p>Suggested minimum timeout: 5s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a SAPDatabase resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_SAPDatabase ocf:heartbeat:SAPDatabase \
  params \
    SID=<i>string</i> \
    DBTYPE=<i>string</i> \
  op monitor depth=&quot;0&quot; timeout=&quot;60s&quot; interval=&quot;120s&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a SAPDatabase resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_SAPDatabase ocf:heartbeat:SAPDatabase \
  SID=<i>string</i> \
  DBTYPE=<i>string</i> \
  op monitor OCF_CHECK_LEVEL=&quot;0&quot; timeout=&quot;60s&quot; interval=&quot;120s&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
