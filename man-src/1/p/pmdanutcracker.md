---
title: "pmdanutcracker(1)"
name: "pmdanutcracker"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmdanutcracker/"
description: "pmdanutcracker – NutCracker performance metrics domain agent (PMDA)"
---

<p><b>pmdanutcracker</b> - NutCracker performance metrics domain agent (PMDA)</p> <h2>DESCRIPTION</h2>
<p>This PMDA extracts performance data from NutCracker (or TwemProxy), a fast and lightweight proxy for memcached and Redis protocol.</p> <h2>INSTALLATION</h2>
<p>Configure to export statistics via its stats interface (see --stats-port option to the <b>nutcracker</b> server). The corresponding configuration must be reflected in the $PCP_PMDAS_DIR/nutcracker/nutcracker.conf file.</p>
 <pre># cd $PCP_PMDAS_DIR/nutcracker
# [ edit nutcracker.conf ]</pre> <p>Once this is setup, you can access the names and values for the nutcracker performance metrics by doing the following as root:</p>
 <pre># cd $PCP_PMDAS_DIR/nutcracker
# ./Install</pre> <p>To uninstall, the following must be done as root:</p>
 <pre># cd $PCP_PMDAS_DIR/nutcracker
# ./Remove</pre> <p><b>pmdanutcracker</b> is launched by <i><a href="/docs/linux/man/1-pmcd/">pmcd</a></i>(1) and should never be executed directly. The Install and Remove scripts notify <i><a href="/docs/linux/man/1-pmcd/">pmcd</a></i>(1) when the agent is installed or removed.</p> <h2>FILES</h2>
<dl> 
<dt><b>$PCP_PMDAS_DIR/nutcracker/nutcracker.conf</b></dt> 
<dd>mandatory configuration file listing monitored memcache or Redis instances</dd> 
<dt><b>$PCP_PMDAS_DIR/nutcracker/Install</b></dt> 
<dd>installation script for the <b>pmdanutcracker</b> agent</dd> 
<dt><b>$PCP_PMDAS_DIR/nutcracker/Remove</b></dt> 
<dd>undo installation script for the <b>pmdanutcracker</b> agent</dd> 
<dt><b>$PCP_LOG_DIR/pmcd/nutcracker.log</b></dt> 
<dd>default log file for error messages from <b>pmdanutcracker</b></dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by <b>PCP</b>. On each installation, the file <b>/etc/pcp.conf</b> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <i><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></i>(5).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b><a href="/docs/linux/man/1-pmdamemcache/">pmdamemcache</a></b>(1) and <b>pmdaredis</b>(1).</p>
