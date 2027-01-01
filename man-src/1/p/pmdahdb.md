---
title: "pmdahdb(1)"
name: "pmdahdb"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmdahdb/"
description: "pmdahdb – SAP HANA PMDA"
---

<p><b>pmdahdb</b> - SAP HANA PMDA</p> <h2>DESCRIPTION</h2>
<p><b>pmdahdb</b> is a Performance Metrics Domain Agent (PMDA) which exports metric values about an SAP HANA (<b>H</b>igh-performance <b>AN</b>alytic <b>A</b>ppliance) database, a multi-model database that stores data in its memory instead of keeping it on a disk.</p>
<p>This PMDA can be used in scale-out scenarios. All metrics are Host and Port aware. Host and Port are included in the instance names (&lt;host&gt;.&lt;port&gt;.&lt;instance&gt;).</p>
<p><b>pmdahdb</b> currently does not support Multitenant Database Container (MDC) systems. The agent can only target a single database container at the moment (this container can be a tenant database).</p> <h2>INSTALLATION</h2>
<p>The hdb configuration is maintained with <i>hdb.conf.</i> Currently there is only one hdb section that contains the SAP HANA connection parameters. Quoted passwords are supported. For more information about quoted passwords, see: <i>https://help.sap.com/docs/SAP_HANA_ONE/</i> <br/> <i>102d9916bf77407ea3942fef93a47da8/</i> <br/> <i>61662e3032ad4f8dbdb5063a21a7d706.html#password-layout</i>.</p>
<p>Install the hdb PMDA by using the Install script as root:</p>
 <pre># cd $PCP_PMDAS_DIR/hdb
# ./Install</pre> 
<p>To uninstall, do the following as root:</p>
 <pre># cd $PCP_PMDAS_DIR/hdb
# ./Remove</pre> <p><b>pmdahdb</b> is launched by <i><a href="/docs/linux/man/1-pmcd/">pmcd</a></i>(1) and should never be executed directly. The Install and Remove scripts notify <i><a href="/docs/linux/man/1-pmcd/">pmcd</a></i>(1) when the agent is installed or removed.</p> <h2>FILES</h2>
<dl> 
<dt><b>$PCP_SYSCONF_DIR/hdb/hdb.conf</b></dt> 
<dd>configuration file for the <b>pmdahdb</b> agent</dd> 
<dt><b>$PCP_PMDAS_DIR/hdb/Install</b></dt> 
<dd>installation script for the <b>pmdahdb</b> agent</dd> 
<dt><b>$PCP_PMDAS_DIR/hdb/Remove</b></dt> 
<dd>undo installation script for the <b>pmdahdb</b> agent</dd> 
<dt><b>$PCP_LOG_DIR/pmcd/hdb.log</b></dt> 
<dd>default log file for error messages from <b>pmdahdb</b></dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by <b>PCP</b>. On each installation, the file <b>/etc/pcp.conf</b> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <i><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></i>(5).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b><a href="/docs/linux/man/1-pminfo/">pminfo</a></b>(1) and <b><a href="/docs/linux/man/1-pmpython/">pmpython</a></b>(1).</p>
