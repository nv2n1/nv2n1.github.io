---

title: "pmdaelasticsearch(1)"
name: "pmdaelasticsearch"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmdaelasticsearch/"
description: "pmdaelasticsearch – elasticsearch performance metrics domain agent (PMDA)"
---

<p><b>pmdaelasticsearch</b> - elasticsearch performance metrics domain agent (PMDA)</p> <h2>DESCRIPTION</h2>
<p><b>pmdaelasticsearch</b> is a Performance Metrics Domain Agent (PMDA) which exports performance metrics from elasticsearch.</p> <h2>INSTALLATION</h2>
<p>This PMDA requires that elasticsearch is running on the local host and is accepting queries on TCP port 9200.</p>
<p>Install the elasticsearch PMDA by using the Install script as root:</p>
<p>  # cd $PCP_PMDAS_DIR/elasticsearch <br/>   # ./Install</p>
<p>To uninstall, do the following as root:</p>
<p>  # cd $PCP_PMDAS_DIR/elasticsearch <br/>   # ./Remove</p>
<p><b>pmdaelasticsearch</b> is launched by <i><a href="/docs/linux/man/1-pmcd/">pmcd</a></i>(1) and should never be executed directly. The Install and Remove scripts notify <i><a href="/docs/linux/man/1-pmcd/">pmcd</a></i>(1) when the agent is installed or removed.</p> <h2>FILES</h2>
<dl> 
<dt><b>$PCP_PMDAS_DIR/elasticsearch/elasticsearch.conf</b></dt> 
<dd>optional configuration file for <b>pmdaelasticsearch</b></dd> 
<dt><b>$PCP_PMDAS_DIR/elasticsearch/Install</b></dt> 
<dd>installation script for the <b>pmdaelasticsearch</b> agent</dd> 
<dt><b>$PCP_PMDAS_DIR/elasticsearch/Remove</b></dt> 
<dd>undo installation script for the <b>pmdaelasticsearch</b> agent</dd> 
<dt><b>$PCP_LOG_DIR/pmcd/elasticsearch.log</b></dt> 
<dd>default log file for error messages from <b>pmdaelasticsearch</b></dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by <b>PCP</b>. On each installation, the file <b>/etc/pcp.conf</b> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <i><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></i>(5).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1) and <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1).</p>
