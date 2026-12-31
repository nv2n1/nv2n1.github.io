---

title: "pmdasnmp(1)"
name: "pmdasnmp"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmdasnmp/"
description: "pmdasnmp – Gateway from SNMP to PCP (PMDA)"
---

<p>pmdasnmp – Gateway from SNMP to PCP (PMDA)</p> <h2>DESCRIPTION</h2>
<p><b>pmdasnmp</b> is a Performance Metrics Domain Agent (PMDA) which provides a generic gateway from PCP queries from a PCP client to SNMP queries to one or more SNMP agents.</p> <h2>INSTALLATION</h2>
<p>If you want access to the SNMP gateway performance metrics, do the following as root:</p>

<pre>        # cd $PCP_PMDAS_DIR/snmp
        # ./Install
</pre>
<p>If you want to undo the installation, do the following as root:</p>

<pre>        # cd $PCP_PMDAS_DIR/snmp
        # ./Remove
</pre>
<p><b>pmdasnmp</b> is launched by <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) and should never be executed directly. The Install and Remove scripts notify <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) when the agent is installed or removed.</p> <h2>CONFIGURATION</h2>
<p>TODO: define config file format here - map/set/host/... etc</p> <h2>FILES</h2>
<dl> 
<dt>$PCP_PMDAS_DIR/snmp/snmp.conf</dt> 
<dd>optional configuration file for <b>pmdasnmp</b></dd> 
<dt>$PCP_PMDAS_DIR/snmp/Install</dt> 
<dd>installation script for the <b>pmdasnmp</b> agent</dd> 
<dt>$PCP_PMDAS_DIR/snmp/Remove</dt> 
<dd>undo installation script for the <b>pmdasnmp</b> agent</dd> 
<dt>$PCP_LOG_DIR/pmcd/snmp.log</dt> 
<dd>default log file for error and <b>warn()</b> messages from <b>pmdasnmp</b></dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) and SNMP</p>

<pre> +ok+ foo
</pre>
