---
title: "pcp-summary(1)"
name: "pcp-summary"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pcp-summary/"
description: "pcp, pcp-summary – run a command or summarize an installation"
---

<p><b>pcp</b>, <b>pcp-summary</b> - run a command or summarize an installation</p> <h2>SYNOPSIS</h2>
<pre><code>pcp [pcp options...] pcp-command [command options...]
pcp [-LPV?] [-a archive] [-D debug] [-h host] [-O origin] [-n pmnsfile]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>pcp</b> command is used in one of two modes. By default, it summarizes the Performance Co-Pilot (PCP) installation on the local host. This mode can also be used to summarize the installation from a remote <i>host</i>, or a historical installation from a set of PCP <i>archives</i>. This mode indirectly invokes the <b>pcp-summary</b> <i>command</i> (in the absence of any other requested command).</p>
<p>Alternatively, a <i>command</i> can be passed to <b>pcp</b> to run, again possibly in the context of a remote <i>host</i> or set of historical <i>archives</i>.</p> <h2>COMMAND MODE</h2>
<p>When <b>pcp</b> is invoked with a command to run, it will search for the named <i>command</i> in <b>$PCP_BINADM_DIR</b> and also <b>$HOME/.pcp/bin</b> (these are usually scripts, and are installed with a &quot;pcp-&quot; prefix). This mode of operation allows system performance tools to be implemented using <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3) services, while still preserving all of their usual command line options. These options are thus (indirectly) augmented with the standard PCP option set, as described in <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1).</p>
<p>This provides a convenient mechanism for obtaining retrospective or remote monitoring capabilities while preserving the behaviour of the system tools.</p>
<p>For example, the <b><a href="/docs/linux/man/1-pcp-free/">pcp-free</a></b>(1) utility can be invoked as follows, for recorded data from host <i>munch</i>:</p>

<pre>$ pcp -a $PCP_LOG_DIR/pmlogger/<i>munch</i>/20140317 -O 11:35:50am <b>free -m</b>
             total       used       free     shared    buffers     cached
Mem:         23960      14554       9406          0        176       2137
-/+ buffers/cache:      12240      11720
Swap         12047          0      12047
</pre>
<p>A complete list of the available and installed tools is provided along with the <b><a href="/docs/linux/man/1-pcp/">pcp</a></b>(1) usage message, but some examples include: <b><a href="/docs/linux/man/1-pcp-free/">pcp-free</a></b>(1), <b><a href="/docs/linux/man/1-pcp-uptime/">pcp-uptime</a></b>(1) and <b><a href="/docs/linux/man/1-pcp-numastat/">pcp-numastat</a></b>(1).</p> <h2>SUMMARY MODE</h2>
<p>The summary report includes: the OS version, a summary of the hardware inventory, the local timezone, the PCP software version, the state of the <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) process and associated Performance Metrics Domain Agents (PMDAs), as well as information about any local PCP archivers (<b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1)), remote PCP archivers (<b><a href="/docs/linux/man/1-pmproxy/">pmproxy</a></b>(1)), and PCP inference engines (<b><a href="/docs/linux/man/1-pmie/">pmie</a></b>(1)) that are running.</p>
<p>All of the displayed values are performance <i>metric</i> values and further information for each can be obtained using the command: <br/>
</p>
<pre>$ pminfo -dtT <i>metric</i>
</pre><p><br/>
The complete set of <i>metric</i>s required by <b>pcp</b> to produce its output is contained in <b>$PCP_VAR_DIR/config/pmlogconf/tools/pcp-summary</b>.</p><h2>SUMMARY MODE OPTIONS</h2>
<p>With no arguments, <b>pcp</b> reports on the local host, however the following options are accepted:</p>
<dl> 
<dt><b>-a</b> <i>archive</i>, <b>--archive</b>=<i>archive</i></dt> 
<dd>Report the PCP configuration as described in the set of PCP archives, <i>archive</i>, which is a comma-separated list of names, each of which may be the base name of an archive or the name of a directory containing one or more archives.</dd> 
<dt><b>-h</b> <i>host</i>, <b>--host</b>=<i>host</i></dt> 
<dd>Report the PCP configuration on <i>host</i> rather than the local host.</dd> 
<dt><b>-L</b>, <b>--local-PMDA</b></dt> 
<dd>Use a local context to collect metrics from DSO PMDAs on the local host without PMCD.</dd> 
<dt><b>-n</b> <i>pmnsfile</i>, <b>--namespace</b>=<i>pmnsfile</i></dt> 
<dd>Load an alternative Performance Metrics Name Space (<b><a href="/docs/linux/man/5-pmns/">PMNS</a></b>(5)) from the file <i>pmnsfile</i>.</dd> 
<dt><b>-O</b> <i>origin</i>, <b>--origin</b>=<i>origin</i></dt> 
<dd>When reporting archived metrics, start reporting at <i>origin</i> within the time window.</dd> 
<dt><b>-P</b>, <b>--pmie</b></dt> 
<dd>Display <b><a href="/docs/linux/man/1-pmie/">pmie</a></b>(1) performance information - counts of rules evaluating to true, false, or indeterminate, as well as the expected rate of rule calculation, for each <b>pmie</b> process running on the default host. Refer to the individual metric help text for full details on these values.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Display version number and exit.</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Display usage message and exit.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p><b>pcp</b> will terminate with an exit status of <b>1</b> if <b>pmcd</b> on the target host could not be reached or the set of archives could not be opened, or <b>2</b> for any other error.</p> <h2>FILES</h2>
<dl> 
<dt><i>$HOME/.pcp/bin</i></dt> 
<dd>Per-user location for <i>command</i> scripts.</dd> 
<dt><i>$PCP_BINADM_DIR</i></dt> 
<dd>System location for installed <i>command</i> scripts.</dd> 
<dt><i>$PCP_VAR_DIR/config/pmlogconf/tools/pcp-summary</i></dt> 
<dd><b><a href="/docs/linux/man/1-pmlogconf/">pmlogconf</a></b>(1) configuration file for collecting all of the metrics required by <b>pcp</b></dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p>
<p>For environment variables affecting PCP tools, see <b>pmGetOptions</b>(3).</p> <h2>DEBUGGING OPTIONS</h2>
<p>The <b>-D</b> or <b>--debug</b> option enables the output of additional diagnostics on <i>stderr</i> to help triage problems, although the information is sometimes cryptic and primarily intended to provide guidance for developers rather than for end-users. <i>debug</i> is a comma separated list of debugging options; use <b><a href="/docs/linux/man/1-pmdbg/">pmdbg</a></b>(1) with the <b>-l</b> option to obtain a list of the available debugging options and their meaning.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pcp-free/">pcp-free</a></b>(1), <b><a href="/docs/linux/man/1-pcp-numastat/">pcp-numastat</a></b>(1), <b><a href="/docs/linux/man/1-pcp-python/">pcp-python</a></b>(1), <b><a href="/docs/linux/man/1-pcp-uptime/">pcp-uptime</a></b>(1), <b><a href="/docs/linux/man/1-pcp-verify/">pcp-verify</a></b>(1), <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b><a href="/docs/linux/man/1-pmie/">pmie</a></b>(1), <b><a href="/docs/linux/man/1-pmlogconf/">pmlogconf</a></b>(1), <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1), <b><a href="/docs/linux/man/1-pmproxy/">pmproxy</a></b>(1), <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5), <b><a href="/docs/linux/man/5-pcp-env/">pcp.env</a></b>(5) and <b><a href="/docs/linux/man/5-pmns/">PMNS</a></b>(5).</p>
