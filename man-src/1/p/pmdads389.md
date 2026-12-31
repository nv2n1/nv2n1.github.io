---

title: "pmdads389(1)"
name: "pmdads389"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmdads389/"
description: "pmdads389 – 389 Directory Server PMDA"
---

<p><b>pmdads389</b> - 389 Directory Server PMDA</p> <h2>DESCRIPTION</h2>
<p><b>pmdads389</b> is a Performance Metrics Domain Agent (PMDA) which extracts live performance data from a running 389 Directory Server instance.</p>
<p>See the Red Hat Directory Server Administration Guide for description for each metric.</p> <h2>INSTALLATION</h2>
<p><b>pmdads389</b> reads an optional configuration file</p>
<dl> 
 

</dl> <dl> 
<dt>•</dt> 
<dd><i>$PCP_PMDAS_DIR/ds389/ds389.conf</i></dd>
</dl> <p>This file can contain overridden values (Perl code) for the settings listed at the start of <i>pmdads389.pl</i>, namely:</p>
<dl> 
 

</dl> <ul> <li>LDAP server</li> <li>bind DN</li> <li>bind password</li> <li>default search scope</li> <li>default search base</li> <li>default search filter</li> <li>query interval</li> <li>List of sources</li> <li>List of attributes to display for each source</li>
</ul> <p>Please use the provided ds389.conf.example as a starting point. Once this is setup, you can access the names and values for the 389 DS performance metrics by doing the following as root:</p>
 <pre># cd $PCP_PMDAS_DIR/ds389
# ./Install</pre> 
<p>To uninstall, do the following as root:</p>
 <pre># cd $PCP_PMDAS_DIR/ds389
# ./Remove</pre> 
<p><b>pmdads389</b> is launched by <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) and should never be executed directly. The Install and Remove scripts notify <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) when the agent is installed or removed.</p> <h2>FILES</h2>
<dl> 
<dt><i>$PCP_PMDAS_DIR/ds389/ds389.conf.example</i></dt> 
<dd>example configuration file for the <b>pmdads389</b> agent</dd> 
<dt><i>$PCP_PMDAS_DIR/ds389/ds389.conf</i></dt> 
<dd>configuration file for the <b>pmdads389</b> agent</dd> 
<dt><i>$PCP_PMDAS_DIR/ds389/Install</i></dt> 
<dd>installation script for the <b>pmdads389</b> agent</dd> 
<dt><i>$PCP_PMDAS_DIR/ds389/Remove</i></dt> 
<dd>undo installation script for the <b>pmdads389</b> agent</dd> 
<dt><i>$PCP_LOG_DIR/pmcd/ds389.log</i></dt> 
<dd>default log file for error messages from <b>pmdads389</b></dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-ldapsearch/">ldapsearch</a></b>(1), <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) and <b><a href="/docs/linux/man/8-ns-slapd/">ns-slapd</a></b>(8).</p>
