---
title: "pmdadenki(1)"
name: "pmdadenki"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmdadenki/"
description: "pmdadenki – metrics related to the systems electrical consumption"
---

<p><b>pmdadenki</b> - metrics related to the systems electrical consumption</p> <h2>SYNOPSIS</h2>
<pre><code>$PCP_PMDAS_DIR/denki/pmdadenki [-D debug] [-d domain] [-l logfile]</code></pre><h2>DESCRIPTION</h2>
<p><b>pmdadenki</b> is a Performance Metrics Domain Agent (PMDA) which extracts electricity related performance metrics.</p>
<p>Currently, metrics from the Running Average Power Limit (RAPL) Intel CPU feature, and battery charge values are available, if supported by the hardware.</p>
<p><b>-l</b> Location of the log file. By default, a log file named <i>denki.log</i> is written in the current directory of <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) when <b>pmdadenki</b> is started, i.e. <b>$PCP_LOG_DIR/pmcd</b>. If the log file cannot be created or is not writable, output is written to the standard error instead.</p> <h2>INSTALLATION</h2>
<p>The <b>denki</b> PMDA is installed and available by default on Linux. If you want to undo the installation, do the following as root:</p>

<pre># cd $PCP_PMDAS_DIR/denki
# ./Remove
</pre>
<p>If you want to establish access to the names, help text and values for the denki metrics once more, after removal, do the following as root:</p>

<pre># cd $PCP_PMDAS_DIR/denki
# ./Install
</pre>
<p><b>pmdadenki</b> is launched by <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) and should never be executed directly. The Install and Remove scripts notify <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) when the agent is installed or removed.</p> <h2>FILES</h2>
<dl> 
<dt><b>$PCP_PMCDCONF_PATH</b></dt> 
<dd>command line options used to launch <b>pmdadenki</b></dd> 
<dt><b>$PCP_PMDAS_DIR/denki/help</b></dt> 
<dd>default help text file for the denki metrics</dd> 
<dt><b>$PCP_PMDAS_DIR/denki/Install</b></dt> 
<dd>installation script for the <b>pmdadenki</b> agent</dd> 
<dt><b>$PCP_PMDAS_DIR/denki/Remove</b></dt> 
<dd>undo installation script for the <b>pmdadenki</b> agent</dd> 
<dt><b>$PCP_LOG_DIR/pmcd/denki.log</b></dt> 
<dd>default log file for error messages and other information from <b>pmdadenki</b></dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p> <h2>DEBUGGING OPTIONS</h2>
<p>The <b>-D</b> or <b>--debug</b> option enables the output of additional diagnostics on <i>stderr</i> to help triage problems, although the information is sometimes cryptic and primarily intended to provide guidance for developers rather than for end-users. <i>debug</i> is a comma separated list of debugging options; use <b><a href="/docs/linux/man/1-pmdbg/">pmdbg</a></b>(1) with the <b>-l</b> option to obtain a list of the available debugging options and their meaning.</p>
<p>Debugging options specific to <b>pmdadenki</b> are as follows:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Option</td> <td>Description</td> </tr> <tr> <td style="border-right-style: solid;">appl0</td> <td>verbose diagnostics</td> </tr>
</table> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b>denki/README</b>file <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5) and <b><a href="/docs/linux/man/5-pcp-env/">pcp.env</a></b>(5).</p>
