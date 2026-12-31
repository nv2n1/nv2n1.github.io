---

title: "pmdalmsensors(1)"
name: "pmdalmsensors"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmdalmsensors/"
description: "pmdalmsensors – Linux hardware monitoring performance metrics domain agent (PMDA)"
---

<p><b>pmdalmsensors</b> - Linux hardware monitoring performance metrics domain agent (PMDA)</p> <h2>SYNOPSIS</h2>
<pre><code>$PCP_PMDAS_DIR/lmsensors/pmdalmsensors [debug]</code></pre><h2>DESCRIPTION</h2>
<p><b>pmdalmsensors</b> is a Performance Metrics Domain Agent (PMDA) which extracts performance metrics describing the state of hardware using the lm-sensors software on compatible motherboards.</p>
<p>The <b>lmsensors</b> PMDA exports metrics that measure fan speeds and core temperatures.</p> <h2>INSTALLATION</h2>
<p>If you want access to the names, help text and values for the lmsensors performance metrics, do the following as root:</p>

<pre># cd $PCP_PMDAS_DIR/lmsensors
# ./Install
</pre>
<p>If you want to undo the installation, do the following as root:</p>

<pre># cd $PCP_PMDAS_DIR/lmsensors
# ./Remove
</pre>
<p>pmdalmsensors.python is usually launched by pmcd (1), and not executed directly. Direct execution is mostly used for debugging purposes.</p>
<p>The Install and Remove scripts notify pmcd (1) when the agent is installed or removed.</p> <h2>OPTIONS</h2>
<p>pmdalmsensors.python supports the following options.</p>
<dl> 
<dt><b>-i</b>, <b>--inject</b></dt> 
<dd>inject data from file instead of using sensors</dd> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>debug level: 0 (default), 1 or 2</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show a help message <p>To use options while pmdalmsensors.python is run from PMCD, you might want to use 'args' in the 'Install' stript, for example</p> <p>args=&quot;-i /path/static_sensors_output.txt&quot;</p> </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>$PCP_PMCDCONF_PATH</b></dt> 
<dd>command line options used to launch <b>pmdalmsensors</b></dd> 
<dt><b>$PCP_PMDAS_DIR/lmsensors/help</b></dt> 
<dd>default help text file for the lmsensors metrics</dd> 
<dt><b>$PCP_PMDAS_DIR/lmsensors/Install</b></dt> 
<dd>installation script for the <b>pmdalmsensors</b> agent</dd> 
<dt><b>$PCP_PMDAS_DIR/lmsensors/Remove</b></dt> 
<dd>undo installation script for the <b>pmdalmsensors</b> agent</dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5), <b><a href="/docs/linux/man/5-pcp-env/">pcp.env</a></b>(5) and <b><a href="/docs/linux/man/1-sensors/">sensors</a></b>(1).</p>
