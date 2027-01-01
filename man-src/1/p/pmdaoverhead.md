---
title: "pmdaoverhead(1)"
name: "pmdaoverhead"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmdaoverhead/"
description: "pmdaoverhead – performance metrics domain agent (PMDA) exporting resource consumption metrics for groups of processes"
---

<p><b>pmdaoverhead</b> - performance metrics domain agent (PMDA) exporting resource consumption metrics for groups of processes</p> <h2>SYNOPSIS</h2>
<pre><code>$PCP_PMDAS_DIR/overhead/pmdaoverhead [-C] [-c config] [-D debug] [-d domain] [-l logfile] [-R interval]</code></pre><h2>DESCRIPTION</h2>
<p><b>pmdaoverhead</b> is a configurable Performance Metrics Domain Agent (PMDA) for exporting resource consumption for groups of related processes.</p>
<p>The <b>pmdaoverhead</b> command line options are:</p>
<dl> 
<dt><b>-C</b></dt> 
<dd>parse the configuration file(s) and exit after reporting any errors.</dd> 
<dt><b>-c</b></dt> 
<dd>configuration file(s), <i>config</i> may be either a file or a directory; in the latter case all the files within <i>config</i> are assumed to be configuration files for <b>pmdaoverhead</b> and they will all be processed.</dd>
</dl> <p>Each configuration file defines one or more ``groups'' of processes of interest, using the syntax described in the ``CONFIGURATION'' section below.</p>
<p>By default all configuration files below the <i>$PCP_SYSCONF_DIR/overhead/conf.d/</i> directory are used.</p> <dl> 
<dt><b>-d</b></dt> 
<dd>It is absolutely crucial that the performance metrics <i>domain</i> number specified here is unique and consistent. That is, <i>domain</i> should be different for every PMDA on the one host, and the same <i>domain</i> number should be used for the same PMDA on all hosts.</dd> 
<dt><b>-l</b></dt> 
<dd>Location of the log file. By default, a log file named <i>overhead.log</i> is written in the current directory of <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) when <b>pmdaoverhead</b> is started, i.e. <b>$PCP_LOG_DIR/pmcd</b>. If the log file cannot be created or is not writable, output is written to the standard error instead.</dd> 
<dt><b>-R</b></dt> 
<dd>The PMDA uses a separate thread to periodically scan all processes to determine which processes are deemed ``interesting'' in each group, and extracting resource consumption for those processes. The <i>interval</i> (in seconds) determines how often this scanning and resource calculation is done, the default is 60 (seconds).</dd>
</dl> <h2>CONFIGURATION</h2>
<p>Each configuration file defines one or more ``groups'' of processes. The file format is simple and follows the following rules.</p>
<dl> 
<dt>1.</dt> 
<dd>Lines beginning with a hash ``#'' are treated as comments. More generally, except for the <b>pattern:</b> clause described below, all text between a hash and the end of line is treated as a comment.</dd> 
<dt>2.</dt> 
<dd>White space (spaces or tabs or newlines) are required to separate lexical components. Spaces and tabs are otherwise ignored. Other than terminating comments and the <i>regex</i> in a <b>pattern:</b> clause, newlines are also ignored.</dd> 
<dt>3.</dt> 
<dd>Each group is introduced by a <b>group</b> clause that has the form <br/> <b>group</b> <i>name</i> <b>{</b> <i>parameters</i> <b>}</b> <br/> where <i>name</i> is a unique name for the group across all groups in the <b>pmdaoverhead</b> configuration files. As <i>name</i> becomes embedded in the Performance Metrics Name Space (PMNS) if must follow the rules for metric name components as described in <b><a href="/docs/linux/man/5-pmns/">PMNS</a></b>(5), namely beginning with an alphabetic character, followed by zero or more characters drawn from the alphabetics, numerics and the underscore ``_'' character.</dd> 
<dt>4.</dt> 
<dd>The <i>parameters</i> must include one <b>id:</b> clause and one <b>pattern:</b> clause.</dd> 
<dt>5.</dt> 
<dd>An <b>id:</b> clause has the form <br/> <b>id:</b> <i>ident</i> <br/> where <i>ident</i> is a unique identifier number for the group across all groups in the <b>pmdaoverhead</b> configuration files. Valid values for <i>ident</i> are in the range 0 to 4094 (inclusive).</dd> 
<dt>6.</dt> 
<dd>A <b>pattern:</b> clause has the form <br/> <b>pattern:</b> <i>regex</i> <br/> where <i>regex</i> is an extended regular expression notation in the style of <b><a href="/docs/linux/man/1-egrep/">egrep</a></b>(1). The <i>regex</i> starts at the first non-whitespace character after <b>pattern:</b> and extends to the next newline.</dd>
</dl> <p>The processes that are considered to be members of the group are those for which the command name, as reported by <br/> $ pminfo -f proc.psinfo.cmd <br/> is matched by <i>regex</i> <b>plus</b> all the descendents of those processes. So for example the <i>regex</i> <b>^pmcd$</b> will match <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) and all the PMDA processes launched by <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) and any of their children, etc.</p> <h2>INSTALLATION</h2>
<p>If you want access to the names, help text and values for the overhead performance metrics, do the following as root:</p>

<pre># cd $PCP_PMDAS_DIR/overhead
# ./Install
</pre>
<p>If you want to undo the installation, do the following as root:</p>

<pre># cd $PCP_PMDAS_DIR/overhead
# ./Remove
</pre>
<p><b>pmdaoverhead</b> is launched by <b>pmcd</b> and should never be executed directly. The Install and Remove scripts notify <b>pmcd</b> when the agent is installed or removed.</p> <h2>FILES</h2>
<dl> 
<dt><b>$PCP_PMCDCONF_PATH</b></dt> 
<dd>command line options used to launch <b>pmdaoverhead</b></dd> 
<dt><b>$PCP_PMDAS_DIR/overhead/Install</b></dt> 
<dd>installation script for the <b>pmdaoverhead</b> agent</dd> 
<dt><b>$PCP_PMDAS_DIR/overhead/Remove</b></dt> 
<dd>undo installation script for the <b>pmdaoverhead</b> agent</dd> 
<dt><b>$PCP_LOG_DIR/pmcd/overhead.log</b></dt> 
<dd>default log file for error messages and other information from <b>pmdaoverhead</b></dd> 
<dt><b>$PCP_SYSCONF_DIR/overhead/conf.d</b></dt> 
<dd>directory containing configuration files for the overhead metrics</dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p> <h2>DEBUGGING OPTIONS</h2>
<p>The <b>-D</b> or <b>--debug</b> option enables the output of additional diagnostics on <i>stderr</i> to help triage problems, although the information is sometimes cryptic and primarily intended to provide guidance for developers rather than for end-users. <i>debug</i> is a comma separated list of debugging options; use <b><a href="/docs/linux/man/1-pmdbg/">pmdbg</a></b>(1) with the <b>-l</b> option to obtain a list of the available debugging options and their meaning.</p>
<p>Debugging options specific to <b>pmdaoverhead</b> are as follows:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Option</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">appl0</td> <td><i>configfile</i> parsing</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">appl1</td> <td>refresh() start-end timestamps</td> </tr> <tr> <td style="border-right-style: solid;">appl2</td> <td>/proc selection in refresh()</td> </tr>
</table> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b><a href="/docs/linux/man/1-pmdaproc/">pmdaproc</a></b>(1), <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5), <b><a href="/docs/linux/man/5-pcp-env/">pcp.env</a></b>(5) and <b><a href="/docs/linux/man/5-pmns/">PMNS</a></b>(5).</p>
