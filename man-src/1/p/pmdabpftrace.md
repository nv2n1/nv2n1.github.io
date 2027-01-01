---
title: "pmdabpftrace(1)"
name: "pmdabpftrace"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmdabpftrace/"
description: "pmdabpftrace – bpftrace PMDA"
---

<p><b>pmdabpftrace</b> - bpftrace PMDA</p> <h2>DESCRIPTION</h2>
<p><b>pmdabpftrace</b> is a Performance Co-Pilot (PCP) Performance Metrics Domain Agent (PMDA) which exports metrics from <b><a href="/docs/linux/man/8-bpftrace/">bpftrace</a></b>(8) scripts.</p> <h2>CONFIGURATION</h2>
<p><b>pmdabpftrace</b> reads an optional ini-style configuration file:</p>
<dl> 
 
 
 
<dd><i>$PCP_PMDAS_DIR/bpftrace/bpftrace.conf</i></dd>
</dl>
<p>This file may contain <b>[bpftrace]</b> and <b>[dynamic_scripts]</b> sections. If you enable the <b>dynamic scripts</b> functionality, please refer to <b>https://pcp.io/docs/lab.auth.html</b> on how to setup authentication. This is <b>highly recommended</b>, as otherwise anyone could run any <b><a href="/docs/linux/man/8-bpftrace/">bpftrace</a></b>(8) script as <b>root</b>.</p>
<p><b>[bpftrace]</b> section specifies values for the following settings (their default values are shown in parenthesis):</p>
<dl> 
<dt><b>bpftrace_path (<i>bpftrace</i>)</b></dt> 
<dd>Path to the <b><a href="/docs/linux/man/8-bpftrace/">bpftrace</a></b>(8) executable.</dd> 
<dt><b>script_expiry_time (<i>60</i>)</b></dt> 
<dd>Unnamed scripts are removed after this period of time (in seconds) in case there has been no requests for their values.</dd> 
<dt><b>max_throughput (<i>2097152</i>)</b></dt> 
<dd>Maximum throughput of bpftrace scripts in bytes.</dd>
</dl>
<p><b>[dynamic_scripts]</b> section specifies values for the following settings (their default values are shown in parenthesis):</p>
<dl> 
<dt><b>enabled (<i>false</i>)</b></dt> 
<dd>A boolean value to specify whether script should be started on demand, by executing pmStore (3) bpftrace.control.register. This feature needs to be enabled for the PCP bpftrace datasource in grafana-pcp.</dd> 
<dt><b>auth_enabled (<i>true</i>)</b></dt> 
<dd>A boolean value to specify whether authentication is required or not. Please see the note above on authentication setup.</dd> 
<dt><b>allowed_users (<i>root</i>)</b></dt> 
<dd>A comma-separated list of usernames which are allowed to register <b><a href="/docs/linux/man/8-bpftrace/">bpftrace</a></b>(8) scripts.</dd>
</dl> <h2>INSTALLATION</h2>
<p>To install, the following must be done as root:</p>
 <pre># cd $PCP_PMDAS_DIR/bpftrace
# ./Install</pre> <p>To uninstall, the following must be done as root:</p>
 <pre># cd $PCP_PMDAS_DIR/bpftrace
# ./Remove</pre> <p><b>pmdabpftrace</b> is launched by <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) and should never be executed directly. The <b>Install</b> and <b>Remove</b> scripts notify <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) when the agent is installed or removed.</p> <h2>FILES</h2>
<dl> 
<dt><i>$PCP_PMDAS_DIR/bpftrace/bpftrace.conf</i></dt> 
<dd>configuration file for the <b>pmdabpftrace</b> agent</dd> 
<dt><i>$PCP_PMDAS_DIR/bpftrace/Install</i></dt> 
<dd>installation script for the <b>pmdabpftrace</b> agent</dd> 
<dt><i>$PCP_PMDAS_DIR/bpftrace/Remove</i></dt> 
<dd>undo installation script for the <b>pmdabpftrace</b> agent</dd> 
<dt><i>$PCP_LOG_DIR/pmcd/bpftrace.log</i></dt> 
<dd>default log file for messages from the <b>pmdabpftrace</b> agent</dd>
</dl>
<p>Note that the usual/default value for <b>$PCP_PMDAS_DIR</b> is <b>/var/lib/pcp/pmdas</b> and the default for <b>$PCP_LOG_DIR</b> is <b>/var/log/pcp</b> but these settings are platform dependent.</p> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) and <b><a href="/docs/linux/man/8-bpftrace/">bpftrace</a></b>(8).</p>
