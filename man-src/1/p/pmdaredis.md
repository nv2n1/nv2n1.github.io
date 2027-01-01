---
title: "pmdaredis(1)"
name: "pmdaredis"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmdaredis/"
description: "pmdaredis – Redis performance metrics domain agent (PMDA)"
---

<p><b>pmdaredis</b> - Redis performance metrics domain agent (PMDA)</p> <h2>DESCRIPTION</h2>
<p>This PMDA extracts performance data from sending the INFO command to a Redis (redis.io) server, which includes:</p>
<dl> 
<dt>•</dt> 
<dd>General information about the Redis server</dd> 
<dt>•</dt> 
<dd>Client connections</dd> 
<dt>•</dt> 
<dd>Memory consumption</dd> 
<dt>•</dt> 
<dd>Persistence statistics</dd> 
<dt>•</dt> 
<dd>Replication statistics</dd> 
<dt>•</dt> 
<dd>CPU consumption statistics</dd> 
<dt>•</dt> 
<dd>Redis command statistics</dd> 
<dt>•</dt> 
<dd>Redis Cluster statistics</dd> 
<dt>•</dt> 
<dd>Database related statistics</dd>
</dl>
<p>The hostname (localhost), port (6379 by default) and other configuration information must be specified in the $PCP_PMDAS_DIR/redis/redis.conf file.</p>
 <pre># cd $PCP_PMDAS_DIR/redis
# [ edit redis.conf ]
  host=localhost.localdomain:6379</pre> <p>Once this is setup, you can access the names and values for the redis performance metrics by doing the following as root:</p>
 <pre># cd $PCP_PMDAS_DIR/redis
# ./Install</pre> <p>To uninstall, the following must be done as root:</p>
 <pre># cd $PCP_PMDAS_DIR/redis
# ./Remove</pre> <p><b>pmdaredis</b> is launched by <i><a href="/docs/linux/man/1-pmcd/">pmcd</a></i>(1) and should never be executed directly. The Install and Remove scripts notify <i><a href="/docs/linux/man/1-pmcd/">pmcd</a></i>(1) when the agent is installed or removed.</p> <h2>FILES</h2>
<dl> 
<dt><b>$PCP_PMDAS_DIR/redis/redis.conf</b></dt> 
<dd>mandatory configuration file listing monitored redis instances</dd> 
<dt><b>$PCP_PMDAS_DIR/redis/Install</b></dt> 
<dd>installation script for the <b>pmdaredis</b> agent</dd> 
<dt><b>$PCP_PMDAS_DIR/redis/Remove</b></dt> 
<dd>undo installation script for the <b>pmdaredis</b> agent</dd> 
<dt><b>$PCP_LOG_DIR/pmcd/redis.log</b></dt> 
<dd>default log file for error messages from <b>pmdaredis</b></dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by <b>PCP</b>. On each installation, the file <b>/etc/pcp.conf</b> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <i><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></i>(5).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1) and <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1).</p>
