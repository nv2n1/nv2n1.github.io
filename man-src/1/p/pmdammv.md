---

title: "pmdammv(1)"
name: "pmdammv"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmdammv/"
description: "pmdammv – memory mapped values performance metrics domain agent (PMDA)"
---

<p><b>pmdammv</b> - memory mapped values performance metrics domain agent (PMDA)</p> <h2>SYNOPSIS</h2>
<pre><code>$PCP_PMDAS_DIR/mmv/pmdammv [-D debug] [-d domain] [-l logfile] [-U username]</code></pre><h2>DESCRIPTION</h2>
<p><b>pmdammv</b> is a Performance Metrics Domain Agent (PMDA) which exports application level performance metrics using memory mapped files. It offers an extremely low overhead instrumentation facility that is well-suited to long running, mission critical applications where it is desirable to have performance metrics and availability information permanently enabled.</p>
<p>The <b>mmv</b> PMDA exports instrumentation that has been added to an application using the MMV APIs (refer to <b><a href="/docs/linux/man/3-mmv_stats_init/">mmv_stats_init</a></b>(3) and <b><a href="/docs/linux/man/5-mmv/">mmv</a></b>(5) for further details). These APIs can be called from several languages, including C, C++, Perl, Python, Java (via the separate ``Parfait'' class library) and GoLang (via the separate ``Speed'' library).</p>
<p>A brief description of the <b>pmdammv</b> command line options follows:</p>
<dl> 
<dt><b>-d</b></dt> 
<dd>It is absolutely crucial that the performance metrics <i>domain</i> number specified here is unique and consistent. That is, <i>domain</i> should be different for every PMDA on the one host, and the same <i>domain</i> number should be used for the same PMDA on all hosts.</dd> 
<dt><b>-l</b></dt> 
<dd>Location of the log file. By default, a log file named <i>mmv.log</i> is written in the current directory of <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) when <b>pmdammv</b> is started, i.e. <b>$PCP_LOG_DIR/pmcd</b>. If the log file cannot be created or is not writable, output is written to the standard error instead.</dd> 
<dt><b>-U</b></dt> 
<dd>User account under which to run the agent. The default is the unprivileged &quot;pcp&quot; account in current versions of PCP, but in older versions the superuser account (&quot;root&quot;) was used by default.</dd>
</dl> <h2>INSTALLATION</h2>
<p>Firstly, a security model for interprocess communication between instrumented applications and <b>pmdammv</b> (running as a shared library inside <b>pmcd</b>) must be chosen and established.</p>
<p>This communication occurs through memory mapped files in a location known to both <b>pmdammv</b> and the instrumented applications. That location is <i>$PCP_TMP_DIR/mmv</i>, although that is often hidden behind application APIs such as ``Parfait'' and <b><a href="/docs/linux/man/3-mmv_stats_init/">mmv_stats_init</a></b>(3). The permissions set on this directory indicate the security model in use.</p>
<p>The more secure method is to use an existing unprivileged group which is shared by instrumented applications, <b>pmcd</b> and <b>pmdammv</b> such as the &quot;pcp&quot; group.</p>

<pre># . /etc/pcp.env
# mkdir -m 775 $PCP_TMP_DIR/mmv
# chgrp pcp $PCP_TMP_DIR/mmv
</pre>
<p>Since this method requires instrumented applications to use this non-default group (see <b><a href="/docs/linux/man/1-newgrp/">newgrp</a></b>(1) and <b><a href="/docs/linux/man/2-setgid/">setgid</a></b>(2)) a common alternative involves the use of a world-writable <i>$PCP_TMP_DIR/mmv</i> directory with the sticky-bit set (similar to <i>/tmp</i> and <i>/var/tmp</i>, for example).</p>
<p>This allows any application, running under any user account, to communicate with the PMDA (which runs under the &quot;pcp&quot; account by default). This may not be desirable for all environments and one should consider the security implications of any directory setup like this (similar classes of issues exist as those that affect the system temporary file directories).</p>
<p><b>pmdammv</b> is enabled by default on all modern PCP installations, and thus the names, help text and values for the mmv performance metrics are available without the usual PMDA ./Install process.</p>
<p>If the <i>$PCP_TMP_DIR/mmv</i> directory does not exist, then the ./Install script can be used to create a world-writable sticky-bit-set directory for communication. This is for backwards compatibility, as well as ease of use - to use this mechanism, do the following as root:</p>

<pre># rmdir $PCP_TMP_DIR/mmv
# cd $PCP_PMDAS_DIR/mmv
# ./Install
</pre>
<p>This installation process will not overwrite any existing <i>$PCP_TMP_DIR/mmv</i> directory.</p>
<p>If you want to undo the installation, do the following as root:</p>

<pre># cd $PCP_PMDAS_DIR/mmv
# ./Remove
</pre>
<p><b>pmdammv</b> is launched by <b>pmcd</b> and should never be executed directly. The Install and Remove scripts notify <b>pmcd</b> when the agent is installed or removed.</p> <h2>FILES</h2>
<dl> 
<dt><b>$PCP_PMCDCONF_PATH</b></dt> 
<dd>command line options used to launch <b>pmdammv</b></dd> 
<dt><b>$PCP_TMP_DIR/mmv</b></dt> 
<dd>directory housing memory mapped value files</dd> 
<dt><b>$PCP_PMDAS_DIR/mmv/help</b></dt> 
<dd>default help text file for the mmv metrics</dd> 
<dt><b>$PCP_PMDAS_DIR/mmv/Install</b></dt> 
<dd>installation script for the <b>pmdammv</b> agent</dd> 
<dt><b>$PCP_PMDAS_DIR/mmv/Remove</b></dt> 
<dd>undo installation script for the <b>pmdammv</b> agent</dd> 
<dt><b>$PCP_LOG_DIR/pmcd/mmv.log</b></dt> 
<dd>default log file for error messages and other information from <b>pmdammv</b></dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p> <h2>DEBUGGING OPTIONS</h2>
<p>The <b>-D</b> or <b>--debug</b> option enables the output of additional diagnostics on <i>stderr</i> to help triage problems, although the information is sometimes cryptic and primarily intended to provide guidance for developers rather than for end-users. <i>debug</i> is a comma separated list of debugging options; use <b><a href="/docs/linux/man/1-pmdbg/">pmdbg</a></b>(1) with the <b>-l</b> option to obtain a list of the available debugging options and their meaning.</p>
<p>Debugging options specific to <b>pmdammv</b> are as follows:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Option</td> <td>Description</td> </tr> <tr> <td style="border-right-style: solid;">appl0</td> <td>verbose diagnostics</td> </tr>
</table> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b><a href="/docs/linux/man/1-newgrp/">newgrp</a></b>(1), <b><a href="/docs/linux/man/2-setgid/">setgid</a></b>(2), <b><a href="/docs/linux/man/3-mmv_stats_init/">mmv_stats_init</a></b>(3), <b><a href="/docs/linux/man/5-mmv/">mmv</a></b>(5), <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5) and <b><a href="/docs/linux/man/5-pcp-env/">pcp.env</a></b>(5).</p>
