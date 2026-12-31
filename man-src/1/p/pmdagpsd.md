---

title: "pmdagpsd(1)"
name: "pmdagpsd"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmdagpsd/"
description: "pmdagpsd – gpsd performance metrics domain agent (PMDA)"
---

<p>pmdagpsd – gpsd performance metrics domain agent (PMDA)</p> <h2>DESCRIPTION</h2>
<p><b>pmdagpsd</b> is a Performance Metrics Domain Agent (PMDA) which exports values from the gpsd daemon.</p> <h2>INSTALLATION</h2>
<p>If you want access to the names and values for gpsd, do the following as root:</p>

<pre>    # cd $PCP_PMDAS_DIR/gpsd
    # ./Install
</pre>
<p>If you want to undo the installation, do the following as root:</p>

<pre>    # cd $PCP_PMDAS_DIR/gpsd
    # ./Remove
</pre>
<p><b>pmdagpsd</b> is launched by <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) and should never be executed directly. The Install and Remove scripts notify <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) when the agent is installed or removed.</p> <h2>FILES</h2>
<dl> 
<dt>$PCP_PMDAS_DIR/gpsd/Install</dt> 
<dd>installation script for the <b>pmdagpsd</b> agent</dd> 
<dt>$PCP_PMDAS_DIR/gpsd/Remove</dt> 
<dd>undo installation script for the <b>pmdagpsd</b> agent</dd> 
<dt>$PCP_LOG_DIR/pmcd/gpsd.log</dt> 
<dd>default log file for error messages from <b>pmdagpsd</b></dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1).</p>
