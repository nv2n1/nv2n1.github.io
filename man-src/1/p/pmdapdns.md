---

title: "pmdapdns(1)"
name: "pmdapdns"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmdapdns/"
description: "pmdapdns – PowerDNS performance metrics domain agent (PMDA)"
---

<p>pmdapdns – PowerDNS performance metrics domain agent (PMDA)</p> <h2>DESCRIPTION</h2>
<p><b>pmdapdns</b> is a Performance Metrics Domain Agent (PMDA) which exports metric values from the PowerDNS authoritative daemon as well as the recursive resolver.</p> <h2>INSTALLATION</h2>
<p>If you want access to the names and values for the PowerDNS performance metrics, do the following as root:</p>

<pre>        # cd $PCP_PMDAS_DIR/pdns
        # ./Install
</pre>
<p>If you want to undo the installation, do the following as root:</p>

<pre>        # cd $PCP_PMDAS_DIR/pdns
        # ./Remove
</pre>
<p><b>pmdapdns</b> is launched by <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) and should never be executed directly. The Install and Remove scripts notify <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) when the agent is installed or removed.</p> <h2>FILES</h2>
<dl> 
<dt>$PCP_PMDAS_DIR/pdns/Install</dt> 
<dd>installation script for the <b>pmdapdns</b> agent</dd> 
<dt>$PCP_PMDAS_DIR/pdns/Remove</dt> 
<dd>undo installation script for the <b>pmdapdns</b> agent</dd> 
<dt>$PCP_LOG_DIR/pmcd/pdns.log</dt> 
<dd>default log file for error messages from <b>pmdapdns</b></dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b>pdns_control</b>(8), and <b><a href="/docs/linux/man/1-rec_control/">rec_control</a></b>(1).</p>
