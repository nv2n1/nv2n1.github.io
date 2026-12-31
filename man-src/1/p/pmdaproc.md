---

title: "pmdaproc(1)"
name: "pmdaproc"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmdaproc/"
description: "pmdaproc – process performance metrics domain agent (PMDA)"
---

<p><b>pmdaproc</b> - process performance metrics domain agent (PMDA)</p> <h2>SYNOPSIS</h2>
<pre><code>$PCP_PMDAS_DIR/proc/pmdaproc [-AL] [-D debug] [-d domain] [-l logfile] [-r cgroup] [-U username]</code></pre><h2>DESCRIPTION</h2>
<p><b>pmdaproc</b> is a Performance Metrics Domain Agent (PMDA) which extracts performance metrics describing the state of the individual processes running on a Linux system.</p>
<p>The <b>proc</b> PMDA exports metrics that measure the memory, processor and other resource use of each process, as well as summary information collated across all of the running processes. This includes per-process NUMA placement summaries from <i>/proc/&lt;pid&gt;/numa_maps</i> via the <b>proc.numa_maps.* metrics.</b> The PMDA uses credentials passed from the <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3) monitoring tool identifying the user requesting the information, to ensure that only values the user is allowed to access are returned by the PMDA. This involves the PMDA temporarily changing its effective user and group identifiers for the duration of requests for instances and values. In other words, system calls to extract information are performed as the user originating the request and not as a privileged user. The mechanisms available for transfer of user credentials are described further in the <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1) page.</p>
<p>A brief description of the <b>pmdaproc</b> command line options follows:</p>
<dl> 
<dt><b>-A</b></dt> 
<dd>Disables use of the credentials provided by <b>PMAPI</b> client tools and simply runs everything under the &quot;root&quot; account. Refer to the ACCESS CONFIGURATION section below for finer grained control when using <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) with remote client authentication. Only enable this option if you understand the risks involved, and are sure that all remote accesses will be from benevolent users. If enabled, unauthenticated remote <b>PMAPI</b> clients will be able to access potentially sensitive performance metric values which an unauthenticated <b>PMAPI</b> client usually would not be able to. Refer to CVE-2011-2495 and CVE-2012-3419 for additional details.</dd> 
<dt><b>-L</b></dt> 
<dd>Changes the per-process instance domain used by most <b>pmdaproc</b> metrics to include threads as well.</dd> 
<dt><b>-d</b></dt> 
<dd>It is absolutely crucial that the performance metrics <i>domain</i> number specified here is unique and consistent. That is, <i>domain</i> should be different for every PMDA on the one host, and the same <i>domain</i> number should be used for the same PMDA on all hosts.</dd> 
<dt><b>-l</b></dt> 
<dd>Location of the log file. By default, a log file named <i>proc.log</i> is written in the current directory of <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) when <b>pmdaproc</b> is started, i.e. <b>$PCP_LOG_DIR/pmcd</b>. If the log file cannot be created or is not writable, output is written to the standard error instead.</dd> 
<dt><b>-r</b></dt> 
<dd>Restrict the set of processes exported in the per-process instance domain to only those processes that are contained by the specified <i>cgroup</i> resource container. This option provides an optional finer granularity to the monitoring, and can also be used to reduce the resources consumed by <i>pmdaproc</i> during requests for instances and values.</dd> 
<dt><b>-U</b></dt> 
<dd>User account under which to run the agent. The default is the privileged &quot;root&quot; account, with seteuid (2) and setegid (2) switching for accessing most information.</dd>
</dl> <h2>HOTPROC OVERVIEW</h2>
<p>The <b>pmdaproc</b> Performance Metrics Domain Agent (PMDA) includes an additional set of per-process metrics with an instance domain of processes restricted to an &quot;interesting&quot; or &quot;hot&quot; set. Unlike the stock metrics exported by the <b>proc</b> PMDA, which have an instance domain equal to the current processes, <b>hot</b> metrics have an instance domain which is a subset of this. This <b>hotproc</b> instance domain is determined by a configurable predicate evaluated over some refresh interval.</p>
<p>As well as the equivalent per-process <b>proc</b> metrics, <b>hotproc</b> provides a <b>cpuburn</b> metric which specifies the CPU utilization of the process over the refresh interval, <b>total</b> metrics which indicate how much of the available CPU time the &quot;interesting&quot; processes account for, <b>predicate</b> metrics which show the values of the reserved variables (see below) that are being used in the hotproc predicate, and <b>control</b> metrics for controlling the agent.</p> <h2>HOTPROC CONFIGURATION</h2>
<p>The configuration file consists of one predicate used to determine if a process should be in the interesting set or not.</p>
<p>An example configuration file may be found at <b>$PCP_PMDAS_DIR/proc/samplehotproc.conf</b></p>
<p>This file with any modifications can be copied to <b>$PCP_PMDAS_DIR/proc/hotproc.conf</b> in order to configure the <b>hot</b> metrics. The <b><a href="/docs/linux/man/1-pmstore/">pmstore</a></b>(1) and <b><a href="/docs/linux/man/3-pmstore/">pmStore</a></b>(3) interfaces can be used as well (described below).</p>
<p>The predicate is described using the language specified below. The symbols are based on those used by the <b><a href="/docs/linux/man/1-c/">C</a></b>(1) and <b><a href="/docs/linux/man/1-awk/">awk</a></b>(1) languages.</p>
<dl> 
<dt>Boolean Connectives</dt> 
<dd><b>&amp;&amp;</b> (and), <b>||</b> (or), <b>!</b> (not), <b>()</b> (precedence overriding)</dd> 
<dt>Number comparators</dt> 
<dd><b>&lt;</b> , <b>&lt;=</b> , <b>&gt;</b> , <b>&gt;=</b> , <b>==</b> , <b>!=</b></dd> 
<dt>String comparators</dt> 
<dd><b>==</b> , <b>!=</b></dd> 
<dt>String/Pattern comparators</dt> 
<dd><b>~</b> (string matches pattern) , <b>!~</b> (string does not match pattern)</dd> 
<dt>Reserved variables</dt> 
<dd><b>uid</b> (user id; type integer) <b>uname</b> (user name; type string), <b>gid</b> (group id; type integer) <b>gname</b> (group name; type string), <b>fname</b> (process file name; type string), <b>psargs</b> (process file name with args; type string), <b>cpuburn</b> (cpu utilization; type float), <b>iodemand</b> (I/O demand - Kbytes read/written per second; type float), <b>ctxswitch</b> (number of context switches per second; type float), <b>syscalls</b> (number of system calls per second; type float), <b>virtualsize</b> (virtual size in Kbytes; type float), <b>residentsize</b> (resident size in Kbytes; type float), <b>iowait</b> (blocked and raw io wait in secs/sec; type float), <b>schedwait</b> (time waiting in run queue in secs/sec; type float).</dd> 
<dt>Literal values</dt> 
<dd><b>1234</b> (positive integer), <b>0.35</b> (positive float), <b>&quot;foobar&quot;</b> (string; delimited by <b>&quot;</b>), <b>/[fF](o)+bar/</b> (pattern; delimited by <b>/</b>), <b>true</b> (boolean), <b>false</b> (boolean)</dd> 
<dt>Comments</dt> 
<dd><b>#this is a comment</b> (from <b>#</b> to the end of the line).</dd> 
<dt>Examples</dt> 
<dd>cpuburn &gt; 0.2 # cpu utilization of more than 20% <br/> cpuburn &gt; 0.2 &amp;&amp; uname == &quot;root&quot; <br/> cpuburn &gt; 0.2 &amp;&amp; (uname == &quot;root&quot; || uname == &quot;hot&quot;) <br/> psargs ~ /pmda/ &amp;&amp; cpuburn &gt; 0.4  </dd>
</dl>
<p>The <b>hotproc.predicate</b> metrics may be used to see what the values of the reserved variables are that were used by the predicate at the last refresh. They do not cover the reserved variables which are already exported elsewhere. A <b>hotproc.predicate</b> metric may not have a value if it is not referenced in the configuration predicate.</p>
 <h2>DYNAMIC CONFIGURATION</h2>
<p>The <b>hot</b> process metrics can also be configured at runtime through the <b><a href="/docs/linux/man/1-pmstore/">pmstore</a></b>(1) interface (and, implicitly, the <b><a href="/docs/linux/man/3-pmstore/">pmStore</a></b>(3) API)</p>
<dl> 
<dt>Examples</dt> 
<dd>pmstore hotproc.control.config 'fname == &quot;mingetty&quot;' <br/> pmstore hotproc.control.config 'uid == 0'</dd> 
<dt>To force the config file to be reloaded:</dt> 
<dd>pmstore hotproc.control.reload_config &quot;1&quot;</dd>
</dl> <h2>ACCESS CONFIGURATION</h2>
<p>Access to per-process metrics is controlled by several factors.</p>
<p>When using automatically authenticating local connections, such as through the &quot;unix:&quot; or &quot;local:&quot; style context, then client tools will have full access to these metrics as if sampling the metrics directly as the user running the client tool.</p>
<p>When using <b>pmcd</b> with remote, authenticated clients it is possible to specify a set of user names that are allowed access to the process metrics.</p>
<p>A configuration file <b>$PCP_SYSCONF_DIR/proc/access.conf</b> can be used to fine-tune this behaviour, and it supports two keywords:</p>
<dl> 
<dt><b>allowed</b></dt> 
<dd>A comma-separated list of authenticated user names that will be allowed access to per-process metrics. Sampling is performed as the root user.</dd> 
<dt><b>mapped</b></dt> 
<dd>A boolean value, when true indicating that authenticated user names will be mapped to local system user account names (this requires a one-to-one user name mapping between the account and the SASL-based authenticated user name enforced by <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1)). Sampling is performed as that local user.</dd>
</dl> <h2>INSTALLATION</h2>
<p>The <b>proc</b> PMDA is installed and available by default. If you want to undo the installation, do the following as root:</p>

<pre># cd $PCP_PMDAS_DIR/proc
# ./Remove
</pre>
<p>If you want to establish access to the names, help text and values for the proc performance metrics once more, after removal, do the following as root:</p>

<pre># cd $PCP_PMDAS_DIR/proc
# ./Install
</pre>
<p><b>pmdaproc</b> is launched by <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) and should never be executed directly. The Install and Remove scripts notify <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) when the agent is installed or removed.</p> <h2>FILES</h2>
<dl> 
<dt><b>$PCP_PMCDCONF_PATH</b></dt> 
<dd>command line options used to launch <b>pmdaproc</b></dd> 
<dt><b>$PCP_PMDAS_DIR/proc/help</b></dt> 
<dd>default help text file for the proc metrics</dd> 
<dt><b>$PCP_PMDAS_DIR/proc/Install</b></dt> 
<dd>installation script for the <b>pmdaproc</b> agent</dd> 
<dt><b>$PCP_PMDAS_DIR/proc/Remove</b></dt> 
<dd>undo installation script for the <b>pmdaproc</b> agent</dd> 
<dt><b>$PCP_LOG_DIR/pmcd/proc.log</b></dt> 
<dd>default log file for error messages and other information from <b>pmdaproc</b></dd> 
<dt><b>$PCP_PMDAS_DIR/proc/samplehotproc.conf</b></dt> 
<dd>simple sample hotproc configuration</dd> 
<dt><b>$PCP_PMDAS_DIR/proc/hotproc.conf</b></dt> 
<dd>default hotproc configuration file</dd> 
<dt><b>$PCP_SYSCONF_DIR/proc/access.conf</b></dt> 
<dd>default access control configuration file</dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p> <h2>DEBUGGING OPTIONS</h2>
<p>The <b>-D</b> or <b>--debug</b> option enables the output of additional diagnostics on <i>stderr</i> to help triage problems, although the information is sometimes cryptic and primarily intended to provide guidance for developers rather than for end-users. <i>debug</i> is a comma separated list of debugging options; use <b><a href="/docs/linux/man/1-pmdbg/">pmdbg</a></b>(1) with the <b>-l</b> option to obtain a list of the available debugging options and their meaning.</p>
<p>Debugging options specific to <b>pmdaproc</b> are as follows:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Option</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">appl0</td> <td>cgroup handling</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">appl1</td> <td>refresh processing, including hotproc metrics</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">appl2</td> <td>PMNS operations</td> </tr> <tr> <td style="border-right-style: solid;">appl3</td> <td>process accounting metrics</td> </tr>
</table> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b><a href="/docs/linux/man/1-pmstore/">pmstore</a></b>(1), <b><a href="/docs/linux/man/2-seteuid/">seteuid</a></b>(2), <b><a href="/docs/linux/man/2-setegid/">setegid</a></b>(2), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5) and <b><a href="/docs/linux/man/5-pcp-env/">pcp.env</a></b>(5).</p>
