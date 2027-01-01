---
title: "pmdabpf(1)"
name: "pmdabpf"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmdabpf/"
description: "pmdabpf – eBPF PMDA"
---

<p><b>pmdabpf</b> - eBPF PMDA</p> <h2>SYNOPSIS</h2>
<pre><code>$PCP_PMDAS_DIR/bpf/pmdabpf [-D debug]</code></pre><h2>DESCRIPTION</h2>
<p><b>pmdabpf</b> is a Performance Co-Pilot (PCP) Performance Metrics Domain Agent (PMDA) which extracts live performance data from eBPF programs utilizing BPF CO-RE (libbpf and BTF).</p>
<p><b>pmdabpf</b> loads and acts as a bridge for any number of configured, separate bpf PMDA modules. Existing libbpf tools should be possible to be utilized with the bpf PMDA modules with reasonable effort.</p>
<p>See the eBPF, libbpf and BPF CO-RE documentation for detailed descriptions.</p> <h2>CONFIGURATION</h2>
<p><b>pmdabpf</b> reads a mandatory ini-style configuration file:</p>
<dl> 
 
 
 
<dd><i>$PCP_PMDAS_DIR/bpf/bpf.conf</i></dd>
</dl>
<p>Each section of the file corresponds to one bpf PMDA module. The following global options are available for every module (their default values are shown in parenthesis):</p>
<dl> 
<dt><b>enabled (unset)</b></dt> 
<dd>A boolean value to specify whether this bpf PMDA module should be started or not.</dd>
</dl>
<p>Modules may also support additional module-specific configuration options, refer to the default configuration file for their supported options.</p> <h2>INSTALLATION</h2>
<p>To install, the following must be done as root:</p>
 <pre># cd $PCP_PMDAS_DIR/bpf
# ./Install</pre> <p>To uninstall, the following must be done as root:</p>
 <pre># cd $PCP_PMDAS_DIR/bpf
# ./Remove</pre> <p><b>pmdabpf</b> is launched by <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) and should never be executed directly. The <b>Install</b> and <b>Remove</b> scripts notify <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) when the agent is installed or removed.</p>
<p>Some modules will start providing values only after having collected data from related system activity.</p> <h2>FILES</h2>
<dl> 
<dt><i>$PCP_PMDAS_DIR/bpf/bpf.conf</i></dt> 
<dd>configuration file for the <b>pmdabpf</b> agent</dd> 
<dt><i>$PCP_PMDAS_DIR/bpf/modules/*.{o,so}</i></dt> 
<dd>bpf PMDA modules available for the <b>pmdabpf</b> agent</dd> 
<dt><i>$PCP_PMDAS_DIR/bpf/Install</i></dt> 
<dd>installation script for the <b>pmdabpf</b> agent</dd> 
<dt><i>$PCP_PMDAS_DIR/bpf/Remove</i></dt> 
<dd>undo installation script for the <b>pmdabpf</b> agent</dd> 
<dt><i>$PCP_LOG_DIR/pmcd/bpf.log</i></dt> 
<dd>default log file for messages from the <b>pmdabpf</b> agent</dd>
</dl>
<p>Note that the usual/default value for <b>$PCP_PMDAS_DIR</b> is <b>/var/lib/pcp/pmdas</b> and the default for <b>$PCP_LOG_DIR</b> is <b>/var/log/pcp</b> but these settings are platform dependent.</p> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p> <h2>DEBUGGING OPTIONS</h2>
<p>The <b>-D</b> or <b>--debug</b> option enables the output of additional diagnostics on <i>stderr</i> to help triage problems, although the information is sometimes cryptic and primarily intended to provide guidance for developers rather than for end-users. <i>debug</i> is a comma separated list of debugging options; use <b><a href="/docs/linux/man/1-pmdbg/">pmdbg</a></b>(1) with the <b>-l</b> option to obtain a list of the available debugging options and their meaning.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b>bpf</b>(1) and <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1).</p>
