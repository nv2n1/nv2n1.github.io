---
title: "pmdasockets(1)"
name: "pmdasockets"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmdasockets/"
description: "pmdasockets – sockets statistics PMDA"
---

<p><b>pmdasockets</b> - sockets statistics PMDA</p> <h2>SYNOPSIS</h2>
<pre><code>$PCP_PMDAS_DIR/sockets/pmdasockets [-D debug]</code></pre><h2>DESCRIPTION</h2>
<p><b>pmdasockets</b> is a Performance Metrics Domain Agent (PMDA) which exports metric values for current sockets on the local system.</p>
<p>This PMDA currently collects its data through the <b><a href="/docs/linux/man/8-ss/">ss</a></b>(8) utility and requires that the program is installed in order to function. This dependency may change in the future.</p> <h2>INSTALLATION</h2>
<p>To install (enable) the <b>sockets</b> PMDA, do the following as root:</p>
 <pre># cd $PCP_PMDAS_DIR/sockets
# ./Install</pre> <p>To uninstall (disable), do the following as root:</p>
 <pre># cd $PCP_PMDAS_DIR/sockets
# ./Remove</pre> <p><b>pmdasockets</b> is launched by <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) and should never be executed directly. The Install and Remove scripts notify <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) when the agent is installed or removed.</p> <h2>FILTER CONFIGURATION</h2>
<p>The string valued metric <b>network.persocket.filter</b> specifies the <b>ss</b>(1) filter to be applied to optionally select socket states, IP addresses and other options that <b>pmdasockets</b> will collect (to populate it's instance domain). This is loaded on PMDA startup from the file <b>$(PCP_SYSCONF_DIR)/sockets/filter.conf</b> (typically <b>/etc/pcp/sockets/filter.conf</b>) and defaults to <b>state connected</b> meaning only sockets in the <b>connected</b> state will be included. This can be changed persistently by editing <b>filter.conf</b> as the root user. The filter can also be changed dynamically after the PMDA has started by using <b><a href="/docs/linux/man/1-pmstore/">pmstore</a></b>(1) to store a new filter string in the <b>network.persocket.filter</b> metric. E.g. <br/>
</p>
 <pre># pmstore network.persocket.filter &quot;state all&quot;</pre> <p>will change the filter to include sockets in all states. Note a dynamically stored filter is not persisted across PMDA restarts or reboots (edit the config file for a persistent change). For further details of the filter syntax and options, consult <b><a href="/docs/linux/man/8-ss/">ss</a></b>(8).</p> <h2>LOGGING CONFIGURATION</h2>
<p>The <b><a href="/docs/linux/man/1-pmlogconf/">pmlogconf</a></b>(1) configuration file for <b>pmdasockets</b> is <b>$PCP_VAR_DIR/config/pmlogconf/networking/persocket-linux</b> (where <b>$PCP_VAR_DIR</b> is typically <b>/var/lib/pcp</b>) which specifies to log all metrics below <b>network.persocket</b> in the PCP namespace with a default sampling interval of 60 seconds. The logging interval and metrics to be logged can be changed by editing that file and then restarting the <b>pmlogger</b> service. For details of the syntax, see <b><a href="/docs/linux/man/1-pmlogconf/">pmlogconf</a></b>(1).</p> <h2>METRICS</h2>
<p>The metrics and metadata supported by <b>pmdasockets</b> correspond to fields reported by <b>ss -noemitauOH</b> and are also available as help text provided by the PMDA, e.g. to list all metrics, metadata descriptors and help text: <br/>
</p>
 <pre># pminfo -fmdtT network.persocket</pre> <p>Note that the PMDA must be installed (enabled) for this command to work correctly, see above.</p> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by <b>PCP</b>. On each installation, the file <b>/etc/pcp.conf</b> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <i><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></i>(5).</p> <h2>DEBUGGING OPTIONS</h2>
<p>The <b>-D</b> or <b>--debug</b> option enables the output of additional diagnostics on <i>stderr</i> to help triage problems, although the information is sometimes cryptic and primarily intended to provide guidance for developers rather than for end-users. <i>debug</i> is a comma separated list of debugging options; use <b><a href="/docs/linux/man/1-pmdbg/">pmdbg</a></b>(1) with the <b>-l</b> option to obtain a list of the available debugging options and their meaning.</p>
<p>Debugging options specific to <b>pmdasockets</b> are as follows:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Option</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">appl0</td> <td>loading socket state filter from $PCP_SYSCONF_DIR/filter.conf and source of data</td> </tr> <tr> <td style="border-right-style: solid;">appl1</td> <td>parsing output from data source</td> </tr>
</table> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1) and <b><a href="/docs/linux/man/8-ss/">ss</a></b>(8).</p>
