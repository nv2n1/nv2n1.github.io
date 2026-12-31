---

title: "pmdagluster(1)"
name: "pmdagluster"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmdagluster/"
description: "pmdagluster – Gluster Filesystem PMDA"
---

<p><b>pmdagluster</b> - Gluster Filesystem PMDA</p> <h2>DESCRIPTION</h2>
<p><b>pmdagluster</b> is a Performance Metrics Domain Agent (PMDA) which exports metric values about mounted gluster filesystems using the <b><a href="/docs/linux/man/8-gluster/">gluster</a></b>(8) command. This PMDA exports metrics about volumes and bricks both local and remote to the node where pmdagluster is running.</p>
<p>The gluster filesystem supports fine-grained control over enabling statistics on individual volumes, so that the values are optionally enabled or disabled on systems where they are not desired to be monitored.</p>
<p>The <b><a href="/docs/linux/man/1-pmstore/">pmstore</a></b>(1) command can be used to enable and disable profiling of volumes. Using the individual instances of the gluster.volume.profile metric, one can set their values (and associated profiling) either on (1) or off (0). Additionally, <b><a href="/docs/linux/man/1-pminfo/">pminfo</a></b>(1) can report on the current status of profiling of each volume.</p>

<pre># pminfo ‐f gluster.volume.profile
gluster.volume.profile
    inst [0 or &quot;gv0&quot;] value 0
    inst [1 or &quot;gv1&quot;] value 1
# pmstore ‐i &quot;gv0&quot; gluster.volume.profile 1
gluster.volume.profile inst [0 or &quot;gv0&quot;] old value=0 new value=1
</pre>
<p>Further details on the gluster filesystem can be found at <b>http://www.gluster.org</b>.</p> <h2>INSTALLATION</h2>
<p>Install the gluster PMDA by using the Install script as root:</p>
 <pre># cd $PCP_PMDAS_DIR/gluster
# ./Install</pre> 
<p>To uninstall, do the following as root:</p>
 <pre># cd $PCP_PMDAS_DIR/gluster
# ./Remove</pre> <p><b>pmdagluster</b> is launched by <i><a href="/docs/linux/man/1-pmcd/">pmcd</a></i>(1) and should never be executed directly. The Install and Remove scripts notify <i><a href="/docs/linux/man/1-pmcd/">pmcd</a></i>(1) when the agent is installed or removed.</p> <h2>FILES</h2>
<dl> 
<dt><b>$PCP_PMDAS_DIR/gluster/Install</b></dt> 
<dd>installation script for the <b>pmdagluster</b> agent</dd> 
<dt><b>$PCP_PMDAS_DIR/gluster/Remove</b></dt> 
<dd>undo installation script for the <b>pmdagluster</b> agent</dd> 
<dt><b>$PCP_LOG_DIR/pmcd/gluster.log</b></dt> 
<dd>default log file for error messages from <b>pmdagluster</b></dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by <b>PCP</b>. On each installation, the file <b>/etc/pcp.conf</b> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <i><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></i>(5).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b><a href="/docs/linux/man/1-pminfo/">pminfo</a></b>(1), <b><a href="/docs/linux/man/1-pmstore/">pmstore</a></b>(1) and <b><a href="/docs/linux/man/8-gluster/">gluster</a></b>(8).</p>
