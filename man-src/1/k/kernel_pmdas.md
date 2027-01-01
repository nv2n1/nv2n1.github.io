---
title: "KERNEL_PMDAS(1)"
name: "kernel_pmdas"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kernel_pmdas/"
description: "pmdaaix, pmdadarwin, pmdafreebsd, pmdalinux, pmdanetbsd, pmdaopenbsd, pmdasolaris, pmdawindows – operating system kernel performance metrics domain agents"
---

<p><b>pmdaaix</b>, <b>pmdadarwin</b>, <b>pmdafreebsd</b>, <b>pmdalinux</b>, <b>pmdanetbsd</b>, <b>pmdaopenbsd</b>, <b>pmdasolaris</b>, <b>pmdawindows</b> - operating system kernel performance metrics domain agents</p> <h2>SYNOPSIS</h2>
<pre><code>$PCP_PMDAS_DIR/aix/pmdaaix [-D debug] [-d domain] [-l logfile] [-U username]
$PCP_PMDAS_DIR/darwin/pmdadarwin [-D debug] [-d domain] [-l logfile] [-U username]
$PCP_PMDAS_DIR/freebsd/pmdafreebsd [-D debug] [-d domain] [-l logfile] [-U username]
$PCP_PMDAS_DIR/linux/pmdalinux [-A] [-D debug] [-d domain] [-l logfile] [-U username]
$PCP_PMDAS_DIR/netbsd/pmdanetbsd [-D debug] [-d domain] [-l logfile] [-U username]
$PCP_PMDAS_DIR/netbsd/pmdaopenbsd [-D debug] [-d domain] [-l logfile] [-U username]
$PCP_PMDAS_DIR/solaris/pmdasolaris [-D debug] [-d domain] [-l logfile] [-U username]
$PCP_PMDAS_DIR/windows/pmdawindows [-D debug] [-d domain] [-l logfile] [-U username]</code></pre><h2>DESCRIPTION</h2>
<p>Each supported platform has a kernel Performance Metrics Domain Agent (PMDA) which extracts performance metrics from the kernel of that platfrom. A variety of platform-specific metrics are available, with an equally varied set of access mechanisms - typically this involves special system calls, or reading from files in kernel virtual filesystems such as the Linux <i>sysfs</i> and <i>procfs</i> filesystems.</p>
<p>The platform kernel PMDA is one of the most critical components of the PCP installation, and must be as efficient and reliable as possible. In all installations the default kernel PMDA will be installed as a shared library and thus executes directly within the <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) process. This slightly reduces overheads associated with querying the metadata and values associated with these metrics (no message passing is required).</p>
<p>Unlike many other PMDAs, the kernel PMDA exports a number of metric namespace subtrees, such as kernel, network, swap, mem, ipc, filesys, nfs, disk and hinv (hardware inventory).</p>
<p>Despite usually running as shared libraries, most installations also include a stand-alone executable for the kernel PMDA. This is to aid profiling and debugging activities, with <b><a href="/docs/linux/man/1-dbpmda/">dbpmda</a></b>(1) for example. In this case (but not for shared libraries), the following command line options are available:</p>
<dl> 
<dt><b>-A</b></dt> 
<dd>Disables use of the credentials provided by <b>PMAPI</b> client tools, and simply runs everything under the &quot;root&quot; account. Only enable this option if you understand the risks involved, and are sure that all remote accesses will be from benevolent users. If enabled, unauthenticated remote <b>PMAPI</b> clients will be able to access potentially sensitive performance metric values which an unauthenticated <b>PMAPI</b> client usually would not be able to. Refer to CVE-2012-3419 for additional details.</dd> 
<dt><b>-d</b></dt> 
<dd>It is absolutely crucial that the performance metrics <i>domain</i> number specified here is unique and consistent. That is, <i>domain</i> should be different for every PMDA on the one host, and the same <i>domain</i> number should be used for the same PMDA on all hosts.</dd> 
<dt><b>-l</b></dt> 
<dd>Location of the log file. By default, a log file named <i>[platform].log</i> is written in the current directory of <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) when <b>pmda[platform]</b> is started, i.e. <b>$PCP_LOG_DIR/pmcd</b>. If the log file cannot be created or is not writable, output is written to the standard error instead.</dd> 
<dt><b>-U</b></dt> 
<dd>User account under which to run the agent. The default is either the privileged &quot;root&quot; account on some platforms (Linux, for example) or the unprivileged &quot;pcp&quot; account (wherever possible).</dd>
</dl> <h2>INSTALLATION</h2>
<p>Access to the names, help text and values for the kernel performance metrics is available by default - unlike most other agents, no action is required to enable them and they should not be removed.</p> <h2>FILES</h2>
<dl> 
<dt><b>$PCP_PMDAS_DIR/[platform]/help</b></dt> 
<dd>default help text file for the the kernel metrics</dd> 
<dt><b>$PCP_LOG_DIR/pmcd/[platform].log</b></dt> 
<dd>default log file for error messages and other information from the kernel PMDA.</dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p> <h2>DEBUGGING OPTIONS</h2>
<p>The <b>-D</b> or <b>--debug</b> option enables the output of additional diagnostics on <i>stderr</i> to help triage problems, although the information is sometimes cryptic and primarily intended to provide guidance for developers rather than for end-users. <i>debug</i> is a comma separated list of debugging options; use <b><a href="/docs/linux/man/1-pmdbg/">pmdbg</a></b>(1) with the <b>-l</b> option to obtain a list of the available debugging options and their meaning.</p>
<p>Debugging options specific to <b>pmdaaix</b>, <b>pmdafreebsd</b>, <b>pmdanetbsd</b>, <b>pmdaopenbsd</b> and <b>pmdasolaris</b> are as follows:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Option</td> <td>Description</td> </tr> <tr> <td style="border-right-style: solid;">appl0</td> <td>verbose diagnostics</td> </tr>
</table>
<p>Debugging options specific to <b>pmdalinux</b> are as follows:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Option</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">appl1</td> <td>disk-related metrics</td> </tr> <tr> <td style="border-right-style: solid;">appl8</td> <td>filesys metrics</td> </tr>
</table>  <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-dbpmda/">dbpmda</a></b>(1), <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5) and <b><a href="/docs/linux/man/5-pcp-env/">pcp.env</a></b>(5).</p>
