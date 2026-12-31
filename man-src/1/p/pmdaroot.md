---

title: "pmdaroot(1)"
name: "pmdaroot"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmdaroot/"
description: "pmdaroot – a privileged PMCD helper performance metrics domain agent"
---

<p><b>pmdaroot</b> - a privileged PMCD helper performance metrics domain agent</p> <h2>SYNOPSIS</h2>
<pre><code>$PCP_PMDAS_DIR/root/pmdaroot [-D debug] [-d domain] [-l logfile] [-s sockname]</code></pre><h2>DESCRIPTION</h2>
<p><b>pmdaroot</b> is a special Performance Metrics Domain Agent (PMDA) which cooperates closely with <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) and other PMDAs to provide limited privileged services to these unprivileged processes.</p>
<p>In this role it is used to discover operating system containers running on the local host. It also enables access to performance data from within those containers by other PMDAs running on the bare-metal host, using the <b><a href="/docs/linux/man/3-pmdarootconnect/">pmdaRootConnect</a></b>(3) and the associated namespace interfaces.</p>
<p>Like all other PMDAs, it also exports performance metrics from the domain it controls. Currently, this is limited to information about the containers on the local system; currently Docker and LXC containers can be detected.</p>
<p>If a non-default Docker parent-cgroup name is being used, this value can be indicated to <b>pmdaroot</b> through addition of a <b>$PCP_SYSTEMD_CGROUP</b> variable in <i>/etc/pcp.conf</i>.</p>
<dl> 
<dt><b>-d</b></dt> 
<dd>It is absolutely crucial that the performance metrics <i>domain</i> number specified here is unique and consistent. That is, <i>domain</i> should be different for every PMDA on the one host, and the same <i>domain</i> number should be used for the same PMDA on all hosts.</dd> 
<dt><b>-l</b></dt> 
<dd>Location of the log file. By default, a log file named <i>root.log</i> is written in the current directory of <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) when <b>pmdaroot</b> is started, i.e. <b>$PCP_LOG_DIR/pmcd</b>. If the log file cannot be created or is not writable, output is written to the standard error instead.</dd> 
<dt><b>-s</b></dt> 
<dd>Location of the <b><a href="/docs/linux/man/7-unix/">unix</a></b>(7) domain socket for communication with clients seeking privileged operations. By default, a socket file named <b>$PCP_TMP_DIR/pmcd/root.socket</b> is used.</dd>
</dl> <h2>INSTALLATION</h2>
<p>Access to the names, help text and values for the kernel performance metrics is available by default - unlike most other agents, no action is required to enable them and they should not be removed.</p> <h2>FILES</h2>
<dl> 
<dt><b>$PCP_PMDAS_DIR/root/help</b></dt> 
<dd>default help text file for metrics exported by the root PMDA.</dd> 
<dt><b>$PCP_LOG_DIR/pmcd/root.log</b></dt> 
<dd>default log file for error messages and other information from the root PMDA.</dd> 
<dt><b>$PCP_VAR_DIR/pmcd/root.socket</b></dt> 
<dd>default socket file for communication with root PMDA clients.</dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p> <h2>DEBUGGING OPTIONS</h2>
<p>The <b>-D</b> or <b>--debug</b> option enables the output of additional diagnostics on <i>stderr</i> to help triage problems, although the information is sometimes cryptic and primarily intended to provide guidance for developers rather than for end-users. <i>debug</i> is a comma separated list of debugging options; use <b><a href="/docs/linux/man/1-pmdbg/">pmdbg</a></b>(1) with the <b>-l</b> option to obtain a list of the available debugging options and their meaning.</p>
<p>Debugging options specific to <b>pmdaroot</b> are as follows:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Option</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">appl0</td> <td>interactions with <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1)</td> </tr> <tr> <td style="border-right-style: solid;">appl1</td> <td>PMDA startup processing</td> </tr>
</table> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b><a href="/docs/linux/man/3-pmda/">PMDA</a></b>(3), <b><a href="/docs/linux/man/3-pmdarootconnect/">pmdaRootConnect</a></b>(3), <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5) and <b><a href="/docs/linux/man/7-unix/">unix</a></b>(7).</p>
