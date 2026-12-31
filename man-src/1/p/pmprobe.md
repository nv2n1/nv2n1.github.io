---

title: "pmprobe(1)"
name: "pmprobe"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmprobe/"
description: "pmprobe – lightweight probe for performance metrics"
---

<p><b>pmprobe</b> - lightweight probe for performance metrics</p> <h2>SYNOPSIS</h2>
<pre><code>pmprobe [-dfFiILvVz?] [-a archive] [-b batchsize] [--container=name] [-D debug] [--derived=file] [-h hostname] [-K spec] [-n pmnsfile] [-O time] [-Z timezone] [metricname ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>pmprobe</b> determines the availability of performance metrics exported through the facilities of the Performance Co-Pilot (PCP).</p>
<p>The metrics of interest are named in the <i>metricname</i> arguments. If <i>metricname</i> is a non-leaf node in the Performance Metrics Name Space (<b><a href="/docs/linux/man/5-pmns/">PMNS</a></b>(5)), then <b>pmprobe</b> will recursively descend the PMNS and report on all leaf nodes. If no <i>metricname</i> argument is given, the root of the namespace is used.</p>
<p>This recursive expansion of the PMNS can be inhibited by the <b>-F</b> (go faster) option, which reduces the number of roundtrips to <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) when the <i>metricname</i> arguments are known to be leaf nodes ahead of time.</p>
<p>The output format is spartan and intended for use in wrapper scripts creating configuration files for other PCP tools. By default, there is one line of output per metric, with the metric name followed by a count of the number of available values. Error conditions are encoded as a negative value count (as per the <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3) protocols, but may be decoded using <b><a href="/docs/linux/man/1-pmerr/">pmerr</a></b>(1)) and followed by a textual description of the error.</p>
<p>Unless directed to another host by the <b>-h</b> option, <b>pmprobe</b> will contact the Performance Metrics Collector Daemon (PMCD) on the local host.</p>
<p>The <b>-a</b> option causes <b>pmprobe</b> to use the specified set of archives rather than connecting to a PMCD.</p>
<p>The <b>-L</b> option causes <b>pmprobe</b> to use a local context to collect metrics from PMDAs on the local host without PMCD. Only some metrics are available in this mode.</p>
<p>The <b>-a</b>, <b>-h</b> and <b>-L</b> options are mutually exclusive.</p> <h2>OPTIONS</h2>
<p>The available command line options are:</p>
<dl> 
<dt><b>-a</b> <i>archive</i>, <b>--archive</b>=<i>archive</i></dt> 
<dd>Performance metric values are retrieved from the set of Performance Co-Pilot (PCP) archive files identified by the <i>archive</i> argument, which is a comma-separated list of names, each of which may be the base name of an archive or the name of a directory containing one or more archives.</dd> 
<dt><b>-b</b>, <b>--batch</b></dt> 
<dd>This option may be used to define the maximum number of metrics to be fetched in a single request for the <b>-v</b> option and any <b><a href="/docs/linux/man/3-pmlookupname/">pmLookupName</a></b>(3) request that <b>pmprobe</b> calls with a list of leaf metric names. The default value for <i>batchsize</i> is 128. This option is useful to avoid limitations on PDU request sizes and also to stagger fetches, which may otherwise timeout if <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) or a PMDA is slow to respond, particularly if a large number of metrics are probed.</dd> 
<dt><b>--container</b>=<i>container</i></dt> 
<dd>Specify an individual <i>container</i> to be queried.</dd> 
<dt><b>-d</b>, <b>--version</b></dt> 
<dd>Display version number and exit.</dd> 
<dt><b>--derived</b>=<i>dmfile</i></dt> 
<dd>The <i>dmfile</i> argument specifies a file that contains derived metric definitions in the format described for <b><a href="/docs/linux/man/3-pmloadderivedconfig/">pmLoadDerivedConfig</a></b>(3). This option provides a way to load derived metric definitions that is an alternative to the more generic use of the <b>PCP_DERIVED_CONFIG</b> environment variable as described in <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1). Using the <b>--derived</b> option and the <b>PCP_DERIVED_CONFIG</b> environment variable to specify the <b>same</b> configuration is a bad idea, so choose one or the other method.</dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>When used with <b>-i</b> or <b>-I</b> the set of instances reported will be all of those known at the source of the performance data. By default the set of reported instances are those for which values are currently available, which may be smaller than the set reported with <b>-f</b>.</dd> 
<dt><b>-F</b>, <b>--faster</b></dt> 
<dd>Assume given metric names are PMNS leaf nodes.</dd> 
<dt><b>-h</b> <i>host</i>, <b>--host</b>=<i>host</i></dt> 
<dd>Connect to <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) on <i>host</i>, rather than on the default localhost.</dd> 
<dt><b>-i</b>, <b>--internal</b></dt> 
<dd>Report the internal identifiers for each instance. The values are in decimal and prefixed by ``?''. As a special case, the literal string <b>PM_IN_NULL</b> is reported for singular metrics.</dd> 
<dt><b>-I</b>, <b>--external</b></dt> 
<dd>Report the external identifiers for each instance. The literal string <b>PM_IN_NULL</b> is reported for singular metrics.</dd> 
<dt><b>-K</b> <i>spec</i>, <b>--spec-local</b>=<i>spec</i></dt> 
<dd>When using the <b>-L/</b> option to fetch metrics from a local context, this option controls the DSO PMDAs that should be made accessible. The <i>spec</i> argument conforms to the syntax described in <b>pmSpecLocalPMDA</b>(3). More than one <b>-K</b> option may be used.</dd> 
<dt><b>-L</b>, <b>--local-PMDA</b></dt> 
<dd>Use a local context to collect metrics from DSO PMDAs on the local host without PMCD. See also <b>-K</b>.</dd> 
<dt><b>-n</b> <i>pmnsfile</i>, <b>--namespace</b>=<i>pmnsfile</i></dt> 
<dd>Normally <b>pmprobe</b> operates on the distributed Performance Metrics Name Space (PMNS), however, if the <b>-n</b> option is specified an alternative local PMNS file is loaded from the file <i>pmnsfile</i>.</dd> 
<dt><b>-O</b> <i>time</i>, <b>--origin</b>=<i>time</i></dt> 
<dd>When used in conjunction with an archive source of metrics and the options <b>-f/</b>, the <i>time</i> argument defines a time origin at which the metrics should be fetched from the set of archives. Refer to <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1) for a complete description of this option, and the syntax for the <i>time</i> argument.</dd> 
<dt><b>-v</b>, <b>--values</b></dt> 
<dd>Report the value for each instance, as per the formatting rules of <b><a href="/docs/linux/man/3-pmprintvalue/">pmPrintValue</a></b>(3). When fetching from a set of archives, only those instances present in the first archive record for a metric will be displayed; see also the <b>-O</b> option. The <b>-v</b> option is mutually exclusive with either the <b>-I</b> or <b>-i</b> options.</dd> 
<dt><b>-V</b>, <b>--verbose</b></dt> 
<dd>This option provides a cryptic summary of the number of messages sent and received across the PMAPI interface.</dd> 
<dt><b>-z</b>, <b>--hostzone</b></dt> 
<dd>Change the reporting timezone to the local timezone at the host that is the source of the performance metrics, as identified via either the <b>-h</b> or <b>-a</b> options.</dd> 
<dt><b>-Z</b> <i>timezone</i>, <b>--timezone</b>=<i>timezone</i></dt> 
<dd>By default, <b>pmprobe</b> reports the time of day according to the local timezone on the system where <b>pmprobe</b> is run. The <b>-Z</b> option changes the timezone to <i>timezone</i> in the format of the environment variable TZ as described in <b><a href="/docs/linux/man/7-environ/">environ</a></b>(7).</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Display usage message and exit.</dd>
</dl> <h2>EXAMPLES</h2>
<pre>$ pmprobe disk.dev
disk.dev.read 2
disk.dev.write 2
disk.dev.total 2
disk.dev.blkread 2
disk.dev.blkwrite 2
disk.dev.blktotal 2
disk.dev.active 2
disk.dev.response 2

$ pmprobe -I disk.dev.read disk.dev.write disk.all.total
disk.dev.read 2 &quot;sda&quot; &quot;sdb&quot;
disk.dev.write 2 &quot;sda&quot; &quot;sdb&quot;
disk.all.total 1 PM_IN_NULL

$ pmprobe -v pmcd.numagents pmcd.version pmcd.control.timeout
pmcd.numagents 1 9
pmcd.version 1 &quot;5.0.0&quot;
pmcd.control.timeout 1 5

$ pmprobe -v disk.dev.total disk.all.total
disk.dev.total -1012 Unknown metric name
disk.all.total 1 4992466</pre> <h2>FILES</h2>
<dl> 
<dt><i>$PCP_VAR_DIR/pmns/*</i></dt> 
<dd>default PMNS specification files</dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p>
<p>For environment variables affecting PCP tools, see <b>pmGetOptions</b>(3).</p> <h2>DEBUGGING OPTIONS</h2>
<p>The <b>-D</b> or <b>--debug</b> option enables the output of additional diagnostics on <i>stderr</i> to help triage problems, although the information is sometimes cryptic and primarily intended to provide guidance for developers rather than for end-users. <i>debug</i> is a comma separated list of debugging options; use <b><a href="/docs/linux/man/1-pmdbg/">pmdbg</a></b>(1) with the <b>-l</b> option to obtain a list of the available debugging options and their meaning.</p>
<p>Debugging options specific to <b>pmprobe</b> are as follows:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Option</td> <td>Description</td> </tr> <tr> <td style="border-right-style: solid;">appl0</td> <td>batch information when <b>-b</b> used</td> </tr>
</table> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b><a href="/docs/linux/man/1-pminfo/">pminfo</a></b>(1), <b>pmlogdump</b>(1), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmerrstr/">pmErrStr</a></b>(3), <b>pmGetOptions</b>(3), <b>pmSpecLocalPMDA</b>(3), <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5), <b><a href="/docs/linux/man/5-pcp-env/">pcp.env</a></b>(5) and <b><a href="/docs/linux/man/5-pmns/">PMNS</a></b>(5).</p>
