---

title: "pmfind(1)"
name: "pmfind"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmfind/"
description: "pmfind – find PCP services on the network"
---

<p><b>pmfind</b> - find PCP services on the network</p> <h2>SYNOPSIS</h2>
<pre><code>pmfind [-CqrSV?] [-D debug] [-m mechanism] [-s service] [-t timeout]</code></pre><h2>DESCRIPTION</h2>
<p><b>pmfind</b> searches for instances of the specified PCP service being advertised on the network and prints a list of URLs corresponding to the services discovered. It can be used in conjunction with <b>pmfind_check</b>(1) to automate the monitoring of remote PCP collector systems.</p> <h2>OPTIONS</h2>
<p>The available command line options are:</p>
<dl> 
<dt><b>-C</b>, <b>--containers</b></dt> 
<dd>Performs containers discovery as well, for each discovered <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) service.</dd> 
<dt><b>-m</b> <i>mechanism</i>, <b>--mechanism</b>=<i>mechanism</i></dt> 
<dd>This option sets the <i>mechanism</i> that <b>pmfind</b> uses when performing service discovery. By default, or if the keyword <i>all</i> is specified, every available mechanism will be used (iteratively). See the ``MECHANISMS'' section for a description of each available discovery mechanism.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>This option suppresses all output on the standard output stream.</dd> 
<dt><b>-r</b>, <b>--resolve</b></dt> 
<dd>Requests that DNS name resolution be attempted for the addresses of any discovered services. The default is to display the network addresses of any discovered services.</dd> 
<dt><b>-s</b> <i>service</i>, <b>--service</b>=<i>service</i></dt> 
<dd>By default <b>pmfind</b> will search for all supported PCP services, however a specific PCP <i>service</i> to discover can be specified using the <b>-s</b> option. Supported services are <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), and <b><a href="/docs/linux/man/1-pmproxy/">pmproxy</a></b>(1).</dd> 
<dt><b>-S</b>, <b>--sources</b></dt> 
<dd>Reports source identifiers for each discovered <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) service. These identifiers are unique for each host, and are formed using the (non-optional) context labels available for every PCP collector. Because the discovery process will often identify multiple paths to an individual collector host, this option is an important part of the process of using <b>pmfind</b> in conjunction with <b>pmfind_check</b>(1), to ensure only one <b><a href="/docs/linux/man/1-pmie/">pmie</a></b>(1) and/or <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1) process is started for each discovered collector host. The source identifiers reported by <b>pmfind</b> are the same as the source identifiers reported by the <b><a href="/docs/linux/man/1-pminfo/">pminfo</a></b>(1) and <b>pmseries</b>(1) commands.</dd> 
<dt><b>-t</b> <i>seconds</i>, <b>--timeout</b>=<i>seconds</i></dt> 
<dd>Sets the maximum amount of time in <i>seconds</i> that <b>pmfind</b> will take before interrupting the service discovery. The <i>time</i> argument is a floating point number representing the number of seconds before timing out. The default is to take as much time as is needed to complete the process.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Display version number and exit.</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Display usage message and exit.</dd>
</dl> <h2>MECHANISMS</h2>
<p>Supported mechanisms for service discovery are:</p>
<dl> 
<dt><b>probe=&lt;net-address&gt;/&lt;mask-bits&gt;</b></dt> 
<dd>Actively probes the given subnet for the requested PCP service(s). <b>&lt;net-address&gt;</b> is an Inet or IPv6 network address and <b>&lt;mask-bits&gt;</b> is the number of bits used to define the subnet. For example, 192.168.1.0/24 defines an 8 bit subnet consisting of the addresses 192.168.1.0 through 192.168.1.255. An optional suffix <b>&quot;,maxThreads=N&quot;</b> may be added to limit the number of threads used while probing. The default is the value of FD_SETSIZE (which is typically 1024) or the number of addresses in the subnet, whichever is less. An optional suffix <b>&quot;,timeout=N&quot;</b> may be added to limit the amount of time spent waiting for each connection attempt. N is a floating point number specifying the number of seconds to wait. The default is 0.02 seconds (20 milliseconds).</dd> 
<dt><b>shell</b></dt> 
<dd>Probes the list of addresses provided by scripts for requested PCP service(s). Several optional, comma-separated parameters can also be provided. The <b>&quot;path=DIR&quot;</b> option specifies the directory where commands like <b>pcp-kube-pods</b>(1) are located (defaults to <i>$PCP_BINADM_DIR/discover/</i>). This setting can be further restricted to an individual command using the <b>command=CMD</b> option, but the default is to use all available commands from the <b>path</b>. The <b>&quot;maxThreads=N&quot;</b> option limits the number of threads used while probing. The default is the value of FD_SETSIZE (which is typically 1024) or the number of addresses returned by the scripts, whichever is less. The <b>&quot;timeout=N&quot;</b> option may be added to limit the amount of time spent waiting for each connection attempt. N is a floating point number specifying the number of seconds to wait. The default is 0.02 seconds (20 milliseconds).</dd>
</dl> <h2>SIGNALS</h2>
<p><b>pmfind</b> will interrupt the service discovery process when one of the following signals is received: SIGHUP, SIGPIPE, SIGINT, SIGTERM, SIGXFSZ, SIGXCPU. <b>pmfind</b> will report any results which were discovered up to point of the interruption.</p> <h2>DIAGNOSTICS</h2>
<p>The value of the exit status from the command is zero when services were successfully located, one if no services were found, and two if an error occurred.</p>
<p>In the event of an error a message will be generated on standard error that is intended to be self-explanatory.</p> <h2>FILES</h2>
<dl> 
<dt><i>$PCP_BINADM_DIR/discover</i></dt> 
<dd>default path to address discovery scripts</dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p> <h2>DEBUGGING OPTIONS</h2>
<p>The <b>-D</b> or <b>--debug</b> option enables the output of additional diagnostics on <i>stderr</i> to help triage problems, although the information is sometimes cryptic and primarily intended to provide guidance for developers rather than for end-users. <i>debug</i> is a comma separated list of debugging options; use <b><a href="/docs/linux/man/1-pmdbg/">pmdbg</a></b>(1) with the <b>-l</b> option to obtain a list of the available debugging options and their meaning.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b>pmfind_check</b>(1), <b><a href="/docs/linux/man/1-pmie/">pmie</a></b>(1), <b><a href="/docs/linux/man/1-pminfo/">pminfo</a></b>(1), <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1), <b><a href="/docs/linux/man/1-pmproxy/">pmproxy</a></b>(1), <b>pmseries</b>(1), <b>pcp-kube-pods</b>(1), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmwebapi/">PMWEBAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmdiscoverservices/">pmDiscoverServices</a></b>(3), <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5) and <b><a href="/docs/linux/man/5-pcp-env/">pcp.env</a></b>(5).</p>
