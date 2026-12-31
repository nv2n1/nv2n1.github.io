---

title: "pmdanamed(1)"
name: "pmdanamed"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmdanamed/"
description: "pmdanamed – BIND (named) PMDA"
---

<p>pmdanamed – BIND (named) PMDA</p> <h2>DESCRIPTION</h2>
<p><b>pmdanamed</b> is a Performance Metrics Domain Agent (PMDA) which exports metric values from the BIND DNS server. Further details on BIND can be found at http://isc.org/.</p> <h2>INSTALLATION</h2>
<p>If you want access to the names and values for the named performance metrics, do the following as root:</p>

<pre>        # cd $PCP_PMDAS_DIR/named
        # ./Install
</pre>
<p>If you want to undo the installation, do the following as root:</p>

<pre>        # cd $PCP_PMDAS_DIR/named
        # ./Remove
</pre>
<p><b>pmdanamed</b> is launched by <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) and should never be executed directly. The Install and Remove scripts notify <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) when the agent is installed or removed.</p> <h2>FILES</h2>
<dl> 
<dt>/var/named/data/named_stats.txt</dt> 
<dd>statistics file showing values exported from named</dd> 
<dt>/var/named/chroot/var/named/data/named_stats.txt</dt> 
<dd>chroot variant of statistics file showing values exported from named</dd> 
<dt>$PCP_PMDAS_DIR/named/Install</dt> 
<dd>installation script for the <b>pmdanamed</b> agent</dd> 
<dt>$PCP_PMDAS_DIR/named/Remove</dt> 
<dd>undo installation script for the <b>pmdanamed</b> agent</dd> 
<dt>$PCP_LOG_DIR/pmcd/named.log</dt> 
<dd>default log file for error messages from <b>pmdanamed</b></dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b><a href="/docs/linux/man/5-named-conf/">named.conf</a></b>(5), <b><a href="/docs/linux/man/8-named/">named</a></b>(8).</p>
