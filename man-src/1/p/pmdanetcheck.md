---
title: "pmdanetcheck(1)"
name: "pmdanetcheck"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmdanetcheck/"
description: "pmdanetcheck – netcheck PMDA"
---

<p><b>pmdanetcheck</b> - netcheck PMDA</p> <h2>DESCRIPTION</h2>
<p><b>pmdanetcheck</b> is a Performance Co-Pilot (PCP) Performance Metrics Domain Agent (PMDA) which does basic network checks on the local host by using simple Python modules and, in some cases, external utilities such as <b>ping</b>(1).</p>
<p><b>pmdanetcheck</b> loads and acts as a bridge for any number of configured, separate PCP netcheck PMDA Python modules running Python code or external programs. Existing Python modules and programs should be possible to be utilized with PCP netcheck PMDA modules with minimal effort.</p>
<p>Note that on SELinux enabled systems for <b>pmdanetcheck</b> to be able to use the <b>ping</b>(1) command the <b>pcp</b> group must be able to create ICMP Echo sockets; please make sure the group id for <b>pcp</b> is included in the range at <i>/proc/sys/net/ipv4/ping_group_range</i> and refer to <b><a href="/docs/linux/man/7-icmp/">icmp</a></b>(7) for more details on this.</p> <h2>CONFIGURATION</h2>
<p><b>pmdanetcheck</b> reads a mandatory ini-style configuration file:</p>
<dl> 
 
 
 
<dd><i>$PCP_PMDAS_DIR/netcheck/netcheck.conf</i></dd>
</dl>
<p>This file must contain a <b>[pmda]</b> section. The following PMDA options are available (their default values are shown in parenthesis), options marked with asterisk (<b>*</b>) can be overridden in module-specific configuration sections:</p>
<dl> 
<dt><b>modules (unset)</b></dt> 
<dd>The <b>pmdanetcheck</b> PMDA reads module-specific configuration for each module listed in the comma-separated list of <b>modules</b> (mandatory).</dd> 
<dt><b>hosts (<i>DGW,DNS</i>) *</b></dt> 
<dd>A comma-separated list of <b>hosts</b> (optional) specifies the hosts to run the checks for. The special values <b>DGW</b>, <b>DNS</b>, <b>NTP</b> will be translated to the default gateway, nameservers listed in <b>/etc/resolv.conf</b>, and timeservers listed in <b>/etc/chrony.conf</b>, respectively, on PMDA startup.</dd> 
<dt><b>background_check (<i>True</i>) *</b></dt> 
<dd>A boolean value for <b>background_check</b> (optional) controls whether to run checks constantly in the background or only on demand. Refer to the default configuration file for more discussion about this.</dd> 
<dt><b>check_hosts_parallel (<i>True</i>) *</b></dt> 
<dd><b>check_hosts_parallel</b> (optional) controls whether modules should check hosts one by one or in parallel.</dd> 
<dt><b>check_interval (<i>1m</i>) *</b></dt> 
<dd><b>check_interval</b> (optional) specifies the time interval between two consecutive checks for hosts when checks are done in the background. Refer to <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1) for a complete description of the syntax for the time interval.</dd> 
<dt><b>align_interval (<i>True</i>) *</b></dt> 
<dd><b>align_interval</b> (optional) specifies whether to take the previous check duration into account when pausing between checks.</dd> 
<dt><b>module_failure_fatal (<i>True</i>)</b></dt> 
<dd>A boolean value for <b>module_failure_fatal</b> (optional) controls whether a module failing to initialize should cause the whole PMDA to abort (this is the default) or to start up with possibly remaining functional modules. Module configuration errors and internal errors (such as failing to register the provided PMNS metrics, see <b><a href="/docs/linux/man/5-pmns/">pmns</a></b>(5)) will always cause the PMDA to fail to start.</dd>
</dl>
<p>For each <i>module</i> listed in <b>modules</b> a corresponding <i>[module]</i> section must be defined. Each <i>[module]</i> section can contain at least the following options (their default values are shown in parenthesis):</p>
<dl> 
<dt><b>timeout (<i>1</i>)</b></dt> 
<dd>Force a hard <b>timeout</b> (optional) for each individual network check operation.</dd> 
<dt><b>debug (<i>False</i>)</b></dt> 
<dd>Enable logging of internal <b>debug</b> messages (rarely used).</dd>
</dl>
<p>The module-specific options modules accept are described in the default configuration file.</p>
<p>Modules expect basic network functionality to be present on the system, for example the <b>localhost</b> address being reachable.</p> <h2>INSTALLATION</h2>
<p>To install, the following must be done as root:</p>
 <pre># cd $PCP_PMDAS_DIR/netcheck
# ./Install</pre> <p>To uninstall, the following must be done as root:</p>
 <pre># cd $PCP_PMDAS_DIR/netcheck
# ./Remove</pre> <p><b>pmdanetcheck</b> is launched by <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) and should never be executed directly. The <b>Install</b> and <b>Remove</b> scripts notify <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) when the agent is installed or removed.</p>
<p>In case <b>module_failure_fatal</b> is set to <b>False</b>, the PMDA installation will be considered successful if some (but not all) configured modules fail to load, in such cases metrics provided by the failing modules will not be available. The <b>pmdanetcheck</b> agent log file (see below) will contain detailed information about activation of each module.</p>
<p>Modules will provide real values only after having collected data. For example, for the <b>ping</b> module the metric value is the exit value of the <b>ping</b>(1) command and for <b>ping_latency</b> the average packet latency as reported by <b>ping</b>(1). For metrics indicating status, <b>0</b> denotes success. In case a check has not finished yet its metric value is <b>-1</b>. If a check was terminated during execution due to timeout the value is <b>-2</b>.</p> <h2>FILES</h2>
<dl> 
<dt><i>$PCP_PMDAS_DIR/netcheck/netcheck.conf</i></dt> 
<dd>configuration file for the <b>pmdanetcheck</b> agent</dd> 
<dt><i>$PCP_PMDAS_DIR/netcheck/netcheck/*.{py,python}</i></dt> 
<dd>PCP netcheck PMDA Python modules for the <b>pmdanetcheck</b> agent</dd> 
<dt><i>$PCP_PMDAS_DIR/netcheck/Install</i></dt> 
<dd>installation script for the <b>pmdanetcheck</b> agent</dd> 
<dt><i>$PCP_PMDAS_DIR/netcheck/Remove</i></dt> 
<dd>undo installation script for the <b>pmdanetcheck</b> agent</dd> 
<dt><i>$PCP_LOG_DIR/pmcd/netcheck.log</i></dt> 
<dd>default log file for messages from the <b>pmdanetcheck</b> agent</dd>
</dl>
<p>Note that the usual/default value for <b>$PCP_PMDAS_DIR</b> is <b>/var/lib/pcp/pmdas</b> and the default for <b>$PCP_LOG_DIR</b> is <b>/var/log/pcp</b> but these settings are platform dependent.</p> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b>ping</b>(1), <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b><a href="/docs/linux/man/3-getaddrinfo/">getaddrinfo</a></b>(3), <b><a href="/docs/linux/man/3-resolver/">resolver</a></b>(3), <b><a href="/docs/linux/man/5-gai-conf/">gai.conf</a></b>(5), <b><a href="/docs/linux/man/5-resolv-conf/">resolv.conf</a></b>(5), <b><a href="/docs/linux/man/5-resolver/">resolver</a></b>(5), <b><a href="/docs/linux/man/7-icmp/">icmp</a></b>(7) and <b><a href="/docs/linux/man/8-ip/">ip</a></b>(8).</p>
