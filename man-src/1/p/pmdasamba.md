---

title: "pmdasamba(1)"
name: "pmdasamba"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmdasamba/"
description: "pmdasamba – Samba performance metrics domain agent (PMDA)"
---

<p>pmdasamba – Samba performance metrics domain agent (PMDA)</p> <h2>DESCRIPTION</h2>
<p><b>pmdasamba</b> is a Performance Metrics Domain Agent (PMDA) which exports metric values from Samba, a Windows SMB/CIFS server for UNIX.</p>
<p>In order for values to be made available by this PMDA, Samba must have been built with profiling support (WITH_PROFILE in &quot;smbd -b&quot; output). This PMDA dynamically enumerates much of its metric hierarchy, based on the contents of &quot;smbstatus --profile&quot;.</p>
<p>When the agent is installed (see below), the Install script will attempt to enable Samba statistics gathering, using &quot;smbcontrol --profile&quot;.</p> <h2>INSTALLATION</h2>
<p>If you want access to the names and values for the samba performance metrics, do the following as root:</p>

<pre>        # cd $PCP_PMDAS_DIR/samba
        # ./Install
</pre>
<p>If you want to undo the installation, do the following as root:</p>

<pre>        # cd $PCP_PMDAS_DIR/samba
        # ./Remove
</pre>
<p><b>pmdasamba</b> is launched by <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) and should never be executed directly. The Install and Remove scripts notify <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) when the agent is installed or removed.</p> <h2>FILES</h2>
<dl> 
<dt>$PCP_PMDAS_DIR/samba/Install</dt> 
<dd>installation script for the <b>pmdasamba</b> agent</dd> 
<dt>$PCP_PMDAS_DIR/samba/Remove</dt> 
<dd>undo installation script for the <b>pmdasamba</b> agent</dd> 
<dt>$PCP_LOG_DIR/pmcd/samba.log</dt> 
<dd>default log file for error messages from <b>pmdasamba</b></dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b><a href="/docs/linux/man/7-samba/">samba</a></b>(7) and <b><a href="/docs/linux/man/8-smbd/">smbd</a></b>(8).</p>
