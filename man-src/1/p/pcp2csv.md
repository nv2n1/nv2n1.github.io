---
title: "pcp2csv(1)"
name: "pcp2csv"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pcp2csv/"
description: "pmrep, pcp2csv – performance metrics reporter"
---

<p><b>pmrep</b>, <b>pcp2csv</b> - performance metrics reporter</p> <h2>SYNOPSIS</h2>
<pre><code>pmrep [-12357CdgGHIjkLmnprRuUvVxz?] [-4 action] [-6 sort-metric] [-8|-9 limit] [-a archive] [-A align] [--archive-folio folio] [-b|-B space-scale] [-c config] [--container container] [--csv-unit-info] [-D debug] [--daemonize] [-e derived] [-E lines] [-f format] [-F outfile] [-h host] [-i instances] [--include-texts] [-J rank] [-K spec] [-l delimiter] [-N predicate] [--no-inst-info] [-o output] [-O origin] [-P|-0 precision] [-q|-Q count-scale] [-s samples] [-S starttime] [-t interval] [-T endtime] [-w|-W width] [-X label] [-y|-Y time-scale] [-Z timezone] metricspec [...]</code></pre><h2>DESCRIPTION</h2>
<p><b>pmrep</b> is a customizable performance metrics reporting tool. Any available performance metric, live or archived, system and/or application, can be selected for reporting using one of the output alternatives listed below together with applicable formatting options.</p>
<p><b>pmrep</b> collects selected metric values through the facilities of the Performance Co-Pilot (PCP), see <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1). The metrics to be reported are specified on the command line, in configuration files, or both. Metrics can be automatically converted and scaled using the PCP facilities, either by default or by per-metric scaling specifications. In addition to the existing metrics, derived metrics can be defined using the arithmetic expressions described in <b><a href="/docs/linux/man/3-pmregisterderived/">pmRegisterDerived</a></b>(3).</p>
<p>A wide range of metricsets (see below) is included by default, providing reports on per-process details, NUMA performance, mimicking other tools like <b><a href="/docs/linux/man/1-sar/">sar</a>(1)</b> and more, see the <b>pmrep</b> configuration files in <i>$PCP_SYSCONF_DIR/pmrep</i> (typically <i>/etc/pcp/pmrep</i>) for details. Tab completion for options, metrics, and metricsets is available for bash and zsh.</p>
<p>Unless directed to another host by the <b>-h</b> option, <b>pmrep</b> will contact the Performance Metrics Collector Daemon (PMCD, see <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1)) on the local host.</p>
<p>The <b>-a</b> option causes <b>pmrep</b> to use the specified set of archives rather than connecting to a PMCD. The <b>-a</b> and <b>-h</b> options are mutually exclusive.</p>
<p>The <b>-L</b> option causes <b>pmrep</b> to use a local context to collect metrics from DSO PMDAs (Performance Metrics Domain Agents, ``plugins'') on the local host without PMCD. Only some metrics are available in this mode. The <b>-a</b>, <b>-h</b>, and <b>-L</b> options are mutually exclusive.</p>
<p>The metrics of interest are named in the <i>metricspec</i> argument(s). If a metricspec specifies a non-leaf node in the Performance Metrics Name Space (PMNS), then <b>pmrep</b> will recursively descend the PMNS and report on all leaf nodes (i.e. metrics) for that metricspec. Use <b><a href="/docs/linux/man/1-pminfo/">pminfo</a></b>(1) to list all the metrics (PMNS lead nodes) and their descriptions.</p>
<p>A <i>metricspec</i> has three different forms. First, on the command line it can start with a colon (``:'') to indicate a <i>metricset</i> to be read from <b>pmrep</b> configuration files (see <b>-c</b> and <b><a href="/docs/linux/man/5-pmrep-conf/">pmrep.conf</a></b>(5)), which may then consist of any number of metrics. Second, a <i>metricspec</i> starting with non-colon specifies a PMNS node as described above, optionally followed by metric output formatting definitions. This so-called <i>compact form</i> of a metricspec is defined as follows:</p>

<pre>metric[,label[,instances[,unit/scale[,type[,width[,precision[,limit]]]]]]]</pre><p>A valid PMNS node (<i>metric</i>) is mandatory. It may be followed by a text <i>label</i> used with <i>stdout</i> output. The optional <i>instances</i> definition restricts <i>csv</i> and <i>stdout</i> reporting to the specified instances of the metric so non-matching instances will be filtered out (see <b>-i</b>). An optional <i>unit/scale</i> is applicable for dimension-compatible, non-string metrics. See below for supported <i>unit/scale</i> specifications. By default, cumulative counter metrics are converted to rates, an optional <i>type</i> can be set to <b>raw</b> to disable this rate conversion. For <i>stdout</i> output a numeric <i>width</i> can be used to set the width of the output column for this metric. Too wide strings in the output will be truncated to fit the column. A metric-specific <i>precision</i> can be provided for numeric non-integer output values. Lastly, a metric-specific <i>limit</i> can be set for filtering out numeric values per the limit.</p>
<p>As a special case for metrics that are counters with time units (nanoseconds to hours), the <i>unit/scale</i> can be used to change the default reporting (for example, milliseconds / second) to normalize to the range zero to one by setting this to <b>sec</b> (see also <b>-y</b> and <b>-Y</b>).</p>
<p>The following <i>metricspec</i> requests the metric <b>kernel.all.sysfork</b> to be reported under the text label <b>forks</b>, converting to the metric default rate count/s in an <b>8</b> wide column. Although the definitions in this <i>compact form</i> are optional, they must always be provided in the order specified above, thus the commas.</p>

<pre>kernel.all.sysfork,forks,,,,8</pre><p>The third form of a metricspec, <i>verbose form</i>, is described and valid only in <b><a href="/docs/linux/man/5-pmrep-conf/">pmrep.conf</a></b>(5).</p>
<p>Derived metrics are specified like regular PMNS leaf node metrics.</p>
<p>Options via environment values (see <b>pmGetOptions</b>(3)) override the corresponding built-in default values (if any). Configuration file options override the corresponding environment variables (if any). Command line options override the corresponding configuration file options (if any).</p>
<p><b>pcp2csv</b> is an alias for <b>pmrep</b>.</p> <h2>OPTIONS</h2>
<p>The available command line options are:</p>
<dl> 
<dt><b>-0</b> <i>precision</i>, <b>--precision-force</b>=<i>precision</i></dt> 
<dd>Like <b>-P</b> but this option <i>will</i> override per-metric specifications.</dd> 
<dt><b>-1</b>, <b>--dynamic-header</b></dt> 
<dd>Print a new dynamically adjusted header every time changes in the availability of metric and instance values occur. By default a static header that never changes is printed once. See also <b>-4</b>, <b>-7</b>, and <b>-E</b>.</dd> 
<dt><b>-2</b>, <b>--overall-rank</b></dt> 
<dd>Perform overall ranking of instances in archive. By default ranking (see <b>-J</b>) and reporting happens on each interval. With this option all instances and values are ranked before a summary is reported. See <b><a href="/docs/linux/man/1-pmlogsummary/">pmlogsummary</a></b>(1) for further archive summary reporting alternatives, including averages and peak times for values.</dd> 
<dt><b>-3</b>, <b>--overall-rank-alt</b></dt> 
<dd>Like <b>-2</b> but print metric instances in <b>pmrep</b> <i>metricspec</i> format, to allow easily selecting the instances for further investigation.</dd> 
<dt><b>-4</b> <i>action</i>, <b>--names-change</b>=<i>action</i></dt> 
<dd>Specify which <i>action</i> to take on receiving a metric names change event during sampling. These events occur when a PMDA discovers new metrics sometime after starting up, and informs running client tools like <b>pmrep</b>. Valid values for <i>action</i> are <b>update</b> (refresh metrics being sampled), <b>ignore</b> (do nothing - the default behaviour) and <b>abort</b> (exit the program if such an event occurs). <i>update</i> implies <b>--dynamic-header</b>.</dd> 
<dt><b>-5</b>, <b>--ignore-unknown</b></dt> 
<dd>A metric that <b>pmrep</b> is asked to report may be ``unknown'' for a number of reasons: the metric is not in the PMNS of the requested source of metrics (<b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) for live metrics from a host, or a PCP archive for historical metrics), or one or more operand metrics in a derived metric definition is not available, or a derived metric definition contains syntax errors. By default, <b>pmrep</b> will report errors and exit if <b>any</b> requested metric is unknown. The <b>-5</b> option changes the default behaviour and <b>pmrep</b> will silently ignore any metric that is unknown, provided at least one known metric remains to be reported.</dd>
</dl> <p>If an unknown metric is associated with a derived metric definition, refer to <b>pmRegisterDerivedMetric</b>(3) for a deeper explanation of derived metrics and the options available for diagnosing issues with their definition and evaluation.</p> <dl> 
<dt><b>-6</b>, <b>--sort-metric</b>=<i>sort-metric</i></dt> 
<dd>Specify a sort reference metric to sort output by values with <b>-X</b>. By default sorting order is descending, prepending the metric name with the minus sign (``-'') will change the order to be ascending. See also <b>-J</b> and <b>-N</b>.</dd> 
<dt><b>-7</b>, <b>--fixed-header</b></dt> 
<dd>With <b>-X</b> print a fixed header once (unless using <b>-E</b>) including all metrics being reported. Unlike with the default (static) header, only instances with values available are reported. Unlike with the dynamic header, the header is not updated even if values for some metrics later become (un)available. See also <b>-1</b> and <b>-E</b>.</dd> 
<dt><b>-8</b> <i>limit</i>, <b>--limit-filter</b>=<i>limit</i></dt> 
<dd>Limit results to instances with values above/below <i>limit</i>. A positive integer will include instances with values at or above the limit in reporting. A negative integer will include instances with values at or below the limit in reporting. A value of zero performs no limit filtering. This option will <i>not</i> override possible per-metric specifications. See also <b>-J</b> and <b>-N</b>.</dd> 
<dt><b>-9</b> <i>limit</i>, <b>--limit-filter-force</b>=<i>limit</i></dt> 
<dd>Like <b>-8</b> but this option <i>will</i> override per-metric specifications.</dd> 
<dt><b>-a</b> <i>archive</i>, <b>--archive</b>=<i>archive</i></dt> 
<dd>Performance metric values are retrieved from the set of Performance Co-Pilot (PCP) archive files identified by the <i>archive</i> argument, which is a comma-separated list of names, each of which may be the base name of an archive or the name of a directory containing one or more archives. See also <b>-u</b>.</dd> 
<dt><b>-A</b> <i>align</i>, <b>--align</b>=<i>align</i></dt> 
<dd>Force the initial sample to be aligned on the boundary of a natural time unit <i>align</i>. Refer to <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1) for a complete description of the syntax for <i>align</i>.</dd> 
<dt><b>--archive-folio</b>=<i>folio</i></dt> 
<dd>Read metric source archives from the PCP archive <i>folio</i> created by tools like <b><a href="/docs/linux/man/1-pmchart/">pmchart</a></b>(1) or, less often, manually with <b><a href="/docs/linux/man/1-mkaf/">mkaf</a></b>(1).</dd> 
<dt><b>-b</b> <i>scale</i>, <b>--space-scale</b>=<i>scale</i></dt> 
<dd><i>Unit/scale</i> for space (byte) metrics, possible values include <b>bytes</b>, <b>Kbytes</b>, <b>KB</b>, <b>Mbytes</b>, <b>MB</b>, and so forth. This option will <i>not</i> override possible per-metric specifications. See also <b><a href="/docs/linux/man/3-pmparseunitsstr/">pmParseUnitsStr</a></b>(3).</dd> 
<dt><b>-B</b> <i>scale</i>, <b>--space-scale-force</b>=<i>scale</i></dt> 
<dd>Like <b>-b</b> but this option <i>will</i> override per-metric specifications.</dd> 
<dt><b>-c</b> <i>config</i>, <b>--config</b>=<i>config</i></dt> 
<dd>Specify the <i>config</i> file or directory to use. In case <i>config</i> is a directory all files in it ending <b>.conf</b> will be included. The default is the first found of: <i>./pmrep.conf</i>, <i>$HOME/.pmrep.conf</i>, <i>$HOME/pcp/pmrep.conf</i>, <i>$PCP_SYSCONF_DIR/pmrep/pmrep.conf</i>, and <i>$PCP_SYSCONF_DIR/pmrep</i>. See <b><a href="/docs/linux/man/5-pmrep-conf/">pmrep.conf</a></b>(5).</dd> 
<dt><b>--container</b>=<i>container</i></dt> 
<dd>Fetch performance metrics from the specified <i>container</i>, either local or remote (see <b>-h</b>).</dd> 
<dt><b>--csv-unit-info</b></dt> 
<dd>Append unit strings to metric names in the CSV header using the form <i>metric(unit)</i> or <i>metric[inst](unit)</i>. See also <b>-k</b>.</dd> 
<dt><b>-C</b>, <b>--check</b></dt> 
<dd>Exit before reporting any values, but after parsing the configuration and metrics and printing possible headers.</dd> 
<dt><b>-d</b>, <b>--delay</b></dt> 
<dd>When replaying from an archive, this option requests that the prevailing real-time delay be applied between samples (see <b>-t</b>) to effect a pause, rather than the default behaviour of replaying at full speed.</dd> 
<dt><b>--daemonize</b></dt> 
<dd>Daemonise on startup.</dd> 
<dt><b>-e</b> <i>derived</i>, <b>--derived</b>=<i>derived</i></dt> 
<dd>Specify <i>derived</i> performance metrics. If <i>derived</i> starts with a slash (``/'') or with a dot (``.'') it will be interpreted as a PCP derived metrics configuration file, otherwise it will be interpreted as comma- or semicolon-separated derived metric expressions. For complete description of derived metrics and PCP derived metrics configuration files see <b><a href="/docs/linux/man/3-pmloadderivedconfig/">pmLoadDerivedConfig</a></b>(3) and <b><a href="/docs/linux/man/3-pmregisterderived/">pmRegisterDerived</a></b>(3). Alternatively, using <b><a href="/docs/linux/man/5-pmrep-conf/">pmrep.conf</a></b>(5) configuration syntax allows defining derived metrics as part of metricsets.</dd>
</dl> <p>In case of issues with derived metrics, review the aforementioned manual pages in detail and ensure all the required metrics are available, especially when using archives. Use <b>-Dderive</b> to see additional debug information about parsing and evaluating derived metrics.</p> <dl> 
<dt><b>-E</b> <i>lines</i>, <b>--repeat-header</b>=<i>lines</i></dt> 
<dd>Repeat the header every <i>lines</i> of output. When not using <b>-1</b> or <b>-7</b> use <b>auto</b> to repeat the header based on terminal height. See also <b>-1</b> and <b>-7</b>.</dd> 
<dt><b>-f</b> <i>format</i>, <b>--timestamp-format</b>=<i>format</i></dt> 
<dd>Use the <i>format</i> string for formatting the timestamp. The format will be used with Python's <b>datetime.strftime</b> method which is mostly the same as that described in <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3). An empty <i>format</i> string (i.e. &quot;&quot;) will remove the timestamps from the output. Defaults to <b>%H:%M:%S</b> when using the <i>stdout</i> output target. Defaults to <b>%Y-%m-%d %H:%M:%S</b> when using the <i>csv</i> output target.</dd> 
<dt><b>-F</b> <i>outfile</i>, <b>--output-file</b>=<i>outfile</i></dt> 
<dd>Specify the output file <i>outfile</i>. See <b>-o</b>.</dd> 
<dt><b>-g</b>, <b>--separate-header</b></dt> 
<dd>Output the column number and complete metric information, one-per-line, before printing the metric values.</dd> 
<dt><b>-G</b>, <b>--no-globals</b></dt> 
<dd>Do not include global metrics in reporting (see <b><a href="/docs/linux/man/5-pmrep-conf/">pmrep.conf</a></b>(5)).</dd> 
<dt><b>-h</b> <i>host</i>, <b>--host</b>=<i>host</i></dt> 
<dd>Fetch performance metrics from <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) on <i>host</i>, rather than from the default localhost.</dd> 
<dt><b>-H</b>, <b>--no-header</b></dt> 
<dd>Do not print any headers.</dd> 
<dt><b>-i</b> <i>instances</i>, <b>--instances</b>=<i>instances</i></dt> 
<dd>Retrieve and report only the specified metric <i>instances</i>. By default all initially present instances are reported, except when writing an archive (see <b>-o</b>), where also all future instances will be reported.</dd>
</dl> <p>The specified <i>instances</i> are filtered from the initially present instances when the tool is starting up. Thus instances which would match the filter appearing after the tool has started up will not be reported, use <b>-j</b> to change this.</p>
<p>This is a global option that is used for all set-valued metrics unless a metric-specific instance filter is provided as part of a <i>metricspec</i>. By default single-valued ``flat'' metrics without instances are still reported as usual, use <b>-v</b> to change this.</p>
<p><i>instances</i> is a comma-separated list of one or more instance filter specifications. Filters containing commas or whitespace must be quoted with single (') or double (&quot;) quotes. Note that as part of a <i>metricspec</i> on command line a list with more than one filter both the list and each filter must be quoted as shown below. It is also possible to define a single filter with bars (|) as instance separating regex in order to make quoting easier, see below.</p>
<p>Multiple <b>-i</b> options are allowed as an alternative way of specifying more than one non-metric-specific instance filters.</p>
<p>An individual instance filter can be one of the following:</p>
<dl> 
<dt><i>name</i></dt> 
<dd>Full instance name. For example, <b>sda</b> for <i>disk.dev</i> instances or <b>eth0</b> for <i>network.interface</i> instances.</dd> 
<dt><i>PID</i></dt> 
<dd>Process ID for <i>proc</i> instances.</dd> 
<dt><i>command</i></dt> 
<dd>Base name of a process for <i>proc</i> instances. For example, <b>pmcd</b> would match all <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) processes regardless of their path or PID.</dd> 
<dt><i>regex</i></dt> 
<dd>Regular expression. For example, <b>.*python.*</b> would match all instances having the string <b>python</b> as part of their instance name, meaning that this would match all Python processes regardless of their path, PID, or version.</dd>
</dl>
<p>As an example, the following would report the same instances: <br/>
</p>

<pre>$ pmrep -i '. minute' kernel.all.load
$ pmrep -i '1 minute','5 minute' kernel.all.load
$ pmrep -i &quot;'1 minute','5 minute'&quot; kernel.all.load
$ pmrep -i '1 minute' -i '5 minute' kernel.all.load
$ pmrep kernel.all.load,,&quot;'1 minute','5 minute'&quot;
$ pmrep kernel.all.load,,'1 minute|5 minute'</pre>

<p>However, this would report only the 1-minute instance: <br/>
</p>

<pre>$ pmrep -i '1 minute','5 minute' kernel.all.load,,'1 minute'</pre>

<p>And this would report all instances (due to per-metric regex): <br/>
</p>

<pre>$ pmrep -i '1 minute','5 minute' 'kernel.all.load,,.*'</pre>
 <dl> 
<dt><b>-I</b>, <b>--ignore-incompat</b></dt> 
<dd>Similar to unknown metrics described above for the <b>-5</b> option, a metric that <b>pmrep</b> is asked to report may be considered ``incompatible'' for a number of reasons: a metric type that is not supported by <b>pmrep</b> (e.g. PM_TYPE_AGGREGATE or PM_TYPE_EVENT), or a derived metric definition that contains semantic errors, or the metric is known in the PMNS but the metric's metadata is not available. By default, <b>pmrep</b> will report errors and exit if <b>any</b> requested metric is incompatible. The <b>-I</b> option changes the default behaviour and <b>pmrep</b> will silently ignore any metric that is incompatible, provided at least one compatible metric remains to be reported. This may be especially useful when requesting non-leaf nodes of the PMNS tree for reporting when the associated metrics have different metadata.</dd> 
<dt><b>--include-texts</b></dt> 
<dd>When writing a PCP archive, include PCP metric help texts in the created archive.</dd> 
<dt><b>-j</b>, <b>--live-filter</b></dt> 
<dd>Perform instance live filtering. This allows capturing all named instances even if processes are restarted at some point (unlike without live filtering). Performing live filtering over a huge number of instances will add some internal overhead so a bit of user caution is advised. See also <b>-1</b> and <b>-n</b>.</dd> 
<dt><b>-J</b> <i>rank</i>, <b>--rank</b>=<i>rank</i></dt> 
<dd>Limit results to highest/lowest <i>rank</i>ed instances of set-valued metrics. A positive integer will include highest valued instances in reporting. A negative integer will include lowest valued instances in reporting. A value of zero performs no ranking. Ranking does not imply sorting, see <b>-6</b>. See also <b>-2</b> and <b>-8</b>.</dd> 
<dt><b>-k</b>, <b>--extended-csv</b></dt> 
<dd>Write extended CSV output, similar to <b><a href="/docs/linux/man/1-sadf/">sadf</a></b>(1). See also <b>--csv-unit-info</b>.</dd> 
<dt><b>-K</b> <i>spec</i>, <b>--spec-local</b>=<i>spec</i></dt> 
<dd>When fetching metrics from a local context (see <b>-L</b>), the <b>-K</b> option may be used to control the DSO PMDAs that should be made accessible. The <i>spec</i> argument conforms to the syntax described in <b>pmSpecLocalPMDA</b>(3). More than one <b>-K</b> option may be used.</dd> 
<dt><b>-l</b> <i>delimiter</i>, <b>--delimiter</b>=<i>delimiter</i></dt> 
<dd>Specify the <i>delimiter</i> that separates each column of <i>csv</i> or <i>stdout</i> output. The default for <i>stdout</i> is two spaces (`` '') and comma (``,'') for <i>csv</i>. When using a non-whitespace delimiter, all instances of the delimiter in string values will be replaced by the underscore (``_'') character. Note that many default metricsets specify a delimiter (that may not be a comma) so it might be necessary to use this option with metricsets to explicitly set the delimiter as comma for CSV output, i.e. . <b>--delimiter=,</b></dd> 
<dt><b>-L</b>, <b>--local-PMDA</b></dt> 
<dd>Use a local context to collect metrics from DSO PMDAs on the local host without PMCD. See also <b>-K</b>.</dd> 
<dt><b>-m</b>, <b>--include-labels</b></dt> 
<dd>Include PCP metric labels in the output.</dd> 
<dt><b>-n</b>, <b>--invert-filter</b></dt> 
<dd>Perform ranking before live filtering. By default instance live filtering (when requested, see <b>-j</b>) happens before instance ranking (when requested, see <b>-J</b>). With this option the logic is inverted and ranking happens before live filtering.</dd> 
<dt><b>-N</b> <i>predicate</i>, <b>--predicate</b>=<i>predicate</i></dt> 
<dd>Specify a comma-separated list of <i>predicate</i> filter reference metrics. By default ranking (see <b>-J</b>) happens for each metric individually. With predicates, ranking is done only for the specified predicate metrics. When reporting, rest of the metrics sharing the same <i>instance domain</i> (see <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1)) as the predicate will include only the highest/lowest ranking instances of the corresponding predicate. Ranking does not imply sorting, see <b>-6</b>.</dd>
</dl> <p>So for example, using <b>proc.memory.rss</b> (resident memory size of process) as the <i>predicate</i> metric together with <b>proc.io.total_bytes</b> and <b>mem.util.used</b> as metrics to be reported, only the processes using most/least (as per <b>-J</b>) memory will be included when reporting total bytes written by processes. Since <b>mem.util.used</b> is a single-valued metric (thus not sharing the same instance domain as the process related metrics), it will be reported as usual.</p> <dl> 
<dt><b>--no-inst-info</b></dt> 
<dd>Omit instance information from headers. Not applicable with separate header (see <b>-g</b>).</dd> 
<dt><b>-o</b> <i>output</i>, <b>--output</b>=<i>output</i></dt> 
<dd>Use <i>output</i> target for reporting. The default target is <i>stdout</i>. The available output target alternatives are:</dd>
</dl> <dl> 
<dt><i>archive</i></dt> 
<dd>Record metrics into a PCP archive which can later be replayed with PCP tools, including <b>pmrep</b> itself. See <b>LOGARCHIVE</b>(5) and <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1) for details about PCP archive files. Requires <b>-F</b>.</dd> 
<dt><i>csv</i></dt> 
<dd>Print metrics in CSV format (subject to formatting options).</dd> 
<dt><i>stdout</i></dt> 
<dd>Print metrics to stdout (format subject to formatting options).</dd>
</dl> <dl> 
<dt><b>-O</b> <i>origin</i>, <b>--origin</b>=<i>origin</i></dt> 
<dd>When reporting archived metrics, start reporting at <i>origin</i> within the time window (see <b>-S</b> and <b>-T</b>). Refer to <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1) for a complete description of the syntax for <i>origin</i>.</dd> 
<dt><b>-p</b>, <b>--timestamps</b></dt> 
<dd>Print timestamps. By default no timestamps are printed.</dd> 
<dt><b>-P</b> <i>precision</i>, <b>--precision</b>=<i>precision</i></dt> 
<dd>Use <i>precision</i> for numeric non-integer output values. If the value is too wide for its column width, <i>precision</i> is reduced one by one until the value fits, or not printed at all if it does not. The default is to use 3 decimal places (when applicable). This option will <i>not</i> override possible per-metric specifications.</dd> 
<dt><b>-q</b> <i>scale</i>, <b>--count-scale</b>=<i>scale</i></dt> 
<dd><i>Unit/scale</i> for count metrics, possible values include <b>count x 10^-1</b>, <b>count</b>, <b>count x 10</b>, <b>count x 10^2</b>, and so forth from <b>10^-8</b> to <b>10^7</b>. (These values are currently space-sensitive.) This option will <i>not</i> override possible per-metric specifications. See also <b><a href="/docs/linux/man/3-pmparseunitsstr/">pmParseUnitsStr</a></b>(3).</dd> 
<dt><b>-Q</b> <i>scale</i>, <b>--count-scale-force</b>=<i>scale</i></dt> 
<dd>Like <b>-q</b> but this option <i>will</i> override per-metric specifications.</dd> 
<dt><b>-r</b>, <b>--raw</b></dt> 
<dd>Output raw metric values, do not convert cumulative counters to rates. When writing archives, raw values are always used. This option <i>will</i> override possible per-metric specifications.</dd> 
<dt><b>-R</b>, <b>--raw-prefer</b></dt> 
<dd>Like <b>-r</b> but this option will <i>not</i> override per-metric specifications.</dd> 
<dt><b>-s</b> <i>samples</i>, <b>--samples</b>=<i>samples</i></dt> 
<dd>The <i>samples</i> argument defines the number of samples to be retrieved and reported. If <i>samples</i> is 0 or <b>-s</b> is not specified, <b>pmrep</b> will sample and report continuously (in real time mode) or until the end of the set of PCP archives (in archive mode). See also <b>-T</b>.</dd> 
<dt><b>-S</b> <i>starttime</i>, <b>--start</b>=<i>starttime</i></dt> 
<dd>When reporting archived metrics, the report will be restricted to those records logged at or after <i>starttime</i>. Refer to <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1) for a complete description of the syntax for <i>starttime</i>.</dd> 
<dt><b>-t</b> <i>interval</i>, <b>--interval</b>=<i>interval</i></dt> 
<dd>Set the reporting <i>interval</i> to something other than the default 1 second. The <i>interval</i> argument follows the syntax described in <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), and in the simplest form may be an unsigned integer (the implied units in this case are seconds). See also the <b>-T</b> and <b>-u</b> options.</dd> 
<dt><b>-T</b> <i>endtime</i>, <b>--finish</b>=<i>endtime</i></dt> 
<dd>When reporting archived metrics, the report will be restricted to those records logged before or at <i>endtime</i>. Refer to <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1) for a complete description of the syntax for <i>endtime</i>.</dd>
</dl> <p>When used to define the runtime before <b>pmrep</b> will exit, if no <i>samples</i> is given (see <b>-s</b>) then the number of reported samples depends on <i>interval</i> (see <b>-t</b>). If <i>samples</i> is given then <i>interval</i> will be adjusted to allow reporting of <i>samples</i> during runtime. In case all of <b>-T</b>, <b>-s</b>, and <b>-t</b> are given, <i>endtime</i> determines the actual time <b>pmrep</b> will run.</p> <dl> 
<dt><b>-u</b>, <b>--no-interpol</b></dt> 
<dd>When reporting archived metrics, by default values are reported according to the selected sample interval (<b>-t</b> option), not according to the actual record interval in an archive. To this effect PCP interpolates the values to be reported based on the records in the archive. With the <b>-u</b> option uninterpolated reporting is enabled, every recorded value for the selected metrics is reported and the requested sample interval (<b>-t</b>) is ignored.</dd>
</dl> <p>So for example, if a PCP archive contains recorded values for every 10 seconds and the requested sample interval is 1 hour, by default <b>pmrep</b> will use an interpolation scheme to compute the values of the requested metrics from the values recorded in the proximity of these requested metrics and values for every 1 hour are reported. With <b>-u</b> every record every 10 seconds are reported as such (the reported values are still subject to rate conversion, use <b>-r</b> or <b>-R</b> to disable).</p> <dl> 
<dt><b>-U</b>, <b>--no-unit-info</b></dt> 
<dd>Omit unit information from <i>stdout</i> headers.</dd> 
<dt><b>-v</b>, <b>--omit-flat</b></dt> 
<dd>Report only set-valued metrics with instances (e.g. disk.dev.read) and omit single-valued ``flat'' metrics without instances (e.g. kernel.all.sysfork). See <b>-i</b> and <b>-I</b>.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Display version number and exit.</dd> 
<dt><b>-w</b> <i>width</i>, <b>--width</b>=<i>width</i></dt> 
<dd>Set the <i>stdout</i> output column <i>width</i>. Strings will be truncated to this width. The default <i>width</i> is the shortest that can fit the metric text label, the forced minimum is 3. This option will <i>not</i> override possible per-metric specifications.</dd> 
<dt><b>-W</b> <i>width</i>, <b>--width-force</b>=<i>width</i></dt> 
<dd>Like <b>-w</b> but this option <i>will</i> override per-metric specifications.</dd> 
<dt><b>-x</b>, <b>--extended-header</b></dt> 
<dd>Print extended header.</dd> 
<dt><b>-X</b> <i>label</i>, <b>--colxrow</b>=<i>label</i></dt> 
<dd>Swap columns and rows in <i>stdout</i> output, reporting one instance per line, using <i>label</i> as the text label for the instance column. Use an empty string (&quot;&quot;) to enable swapping without a specific column label. This change in output allows using <b><a href="/docs/linux/man/1-grep/">grep</a></b>(1) to filter results or to more closely mimic other tools. See also <b>-i</b> and <b>-6</b>.</dd> 
<dt><b>-y</b> <i>scale</i>, <b>--time-scale</b>=<i>scale</i></dt> 
<dd><i>Unit/scale</i> for time metrics, possible values include <b>nanosec</b>, <b>ns</b>, <b>microsec</b>, <b>us</b>, <b>millisec</b>, <b>ms</b>, and so forth up to <b>hour</b>, <b>hr</b>. This option will <i>not</i> override possible per-metric specifications. See also <b><a href="/docs/linux/man/3-pmparseunitsstr/">pmParseUnitsStr</a></b>(3).</dd> 
<dt><b>-Y</b> <i>scale</i>, <b>--time-scale-force</b>=<i>scale</i></dt> 
<dd>Like <b>-y</b> but this option <i>will</i> override per-metric specifications.</dd> 
<dt><b>-z</b>, <b>--hostzone</b></dt> 
<dd>Use the local timezone of the host that is the source of the performance metrics, as identified by either the <b>-h</b> or the <b>-a</b> options. The default is to use the timezone of the local host.</dd> 
<dt><b>-Z</b> <i>timezone</i>, <b>--timezone</b>=<i>timezone</i></dt> 
<dd>Use <i>timezone</i> for the date and time. <i>Timezone</i> is in the format of the environment variable <b>TZ</b> as described in <b><a href="/docs/linux/man/7-environ/">environ</a></b>(7). Note that when including a timezone string in output, ISO 8601 -style UTC offsets are used (so something like -Z EST+5 will become UTC-5).</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Display usage message and exit.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following examples use the standard PCP facilities for collecting the metric values, no external utilities are needed. The referenced colon-starting <i>metricsets</i> are part of the default <b>pmrep</b> configuration. With bash and zsh tab completes available options, metrics, and after a colon metricsets.</p>
<p>Display network interface metrics on the local host:</p> <pre>$ pmrep network.interface.total.bytes</pre> <p>Display all outgoing network metrics for the <i>wlan0</i> interface:</p> <pre>$ pmrep -i wlan0 -v network.interface.out</pre> <p>Display the slab total usage (in MB) of two specific slab instances:</p> <pre>$ pmrep mem.slabinfo.slabs.total_size,,'kmalloc-4k|xfs_inode',MB</pre> <p>Display timestamped <b><a href="/docs/linux/man/8-vmstat/">vmstat</a></b>(8) like information using megabytes instead of kilobytes and also include the number of inodes used:</p> <pre>$ pmrep -p -B MB :vmstat vfs.inodes.count</pre> <p>Display per-device disk reads and writes from the host <i>server1</i> using two seconds interval and <b><a href="/docs/linux/man/1-sadf/">sadf</a></b>(1) like CSV output format:</p> <pre>$ pmrep -h server1 -t 2s -o csv -k disk.dev.read disk.dev.write</pre> <p>Display processes using at least 100MB of memory using dynamic headers, additionally use <b>-g</b> to display instance (process) names in full:</p> <pre>$ pmrep -b MB --limit-filter 100 --dynamic-header proc.memory.rss</pre> <p>Display the predefined set of metrics from the default <b><a href="/docs/linux/man/5-pmrep-conf/">pmrep.conf</a></b>(5) containing details about I/O requests by current <i>pmlogger</i> process(es):</p> <pre>$ pmrep -gp -i pmlogger :proc-io</pre> <p>Display the three most CPU-using processes:</p> <pre>$ pmrep -1gUJ 3 proc.hog.cpu</pre> <p>Display <b>sar -w</b> and <b>sar -W</b> like information at the same time from the PCP archive <i>./20150921.09.13</i> showing values recorded between 3 - 5 PM:</p> <pre>$ pmrep -a ./20150921.09.13 -S @15:00 -T @17:00 :sar-w :sar-W</pre> <p>Record most relevant CPU, memory, and I/O related information about every Java process on the system, present and future, to an archive <i>./a</i> on one minute interval at every full minute in a background process:</p> <pre>$ pmrep --daemonize -A 1m -t 1m -i '.*java.*' -j -o archive -F ./a \
    :proc-info :proc-cpu :proc-mem :proc-io</pre> <p>Record all 389 Directory Server, XFS file system, and CPU/memory/disk metrics every five seconds for five minutes to a PCP archive <i>./a</i>:</p> <pre>$ pmrep -t 5s -T 5m -o archive -F ./a ds389 xfs kernel.all.cpu mem disk</pre> <p>Record process memory and I/O information for those processes which are the three most memory-consuming processes:</p> <pre>$ pmrep -o archive -F ./a -J 3 -N proc.memory.rss proc.memory proc.io</pre> <h2>FILES</h2>
<dl> 
<dt><i>pmrep.conf</i></dt> 
<dd><b>pmrep</b> configuration file (see <b>-c</b>)</dd> 
<dt><i>$PCP_SYSCONF_DIR/pmrep/*.conf</i></dt> 
<dd>system provided default <b>pmrep</b> configuration files</dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p>
<p>For environment variables affecting PCP tools, see <b>pmGetOptions</b>(3).</p>
<p>Of particular note, <b>PCP_DISCRETE_ONCE</b> can be set to ensure that discrete metric values are reported only once, unless they change at some point.</p> <h2>DEBUGGING OPTIONS</h2>
<p>The <b>-D</b> or <b>--debug</b> option enables the output of additional diagnostics on <i>stderr</i> to help triage problems, although the information is sometimes cryptic and primarily intended to provide guidance for developers rather than for end-users. <i>debug</i> is a comma separated list of debugging options; use <b><a href="/docs/linux/man/1-pmdbg/">pmdbg</a></b>(1) with the <b>-l</b> option to obtain a list of the available debugging options and their meaning.</p>
<p>Debugging options specific to <b>pmrep</b> are as follows:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Option</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">appl1</td> <td>dump keywords for configurations and specifications</td> </tr> <tr> <td style="border-right-style: solid;">derive</td> <td>dump details as each derived metric is parsed</td> </tr>
</table> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-mkaf/">mkaf</a></b>(1), <b><a href="/docs/linux/man/1-pcp/">pcp</a></b>(1), <b>pcp2elasticsearch</b>(1), <b><a href="/docs/linux/man/1-pcp2graphite/">pcp2graphite</a></b>(1), <b>pcp2influxdb</b>(1), <b>pcp2json</b>(1), <b>pcp2spark</b>(1), <b>pcp2xlsx</b>(1), <b>pcp2xml</b>(1), <b>pcp2zabbix</b>(1), <b><a href="/docs/linux/man/1-pcp-atop/">pcp-atop</a></b>(1), <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b><a href="/docs/linux/man/1-pmchart/">pmchart</a></b>(1), <b><a href="/docs/linux/man/1-pmdiff/">pmdiff</a></b>(1), <b><a href="/docs/linux/man/1-pmdumptext/">pmdumptext</a></b>(1), <b><a href="/docs/linux/man/1-pminfo/">pminfo</a></b>(1), <b>pmiostat</b>(1), <b>pmlogdump</b>(1), <b><a href="/docs/linux/man/1-pmlogextract/">pmlogextract</a></b>(1), <b><a href="/docs/linux/man/1-pmlogsummary/">pmlogsummary</a></b>(1), <b><a href="/docs/linux/man/1-pmprobe/">pmprobe</a></b>(1), <b>pmstat</b>(1), <b>pmval</b>(1), <b><a href="/docs/linux/man/1-sadf/">sadf</a></b>(1), <b><a href="/docs/linux/man/1-sar/">sar</a></b>(1), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b>pmGetOptions</b>(3), <b><a href="/docs/linux/man/3-pmloadderivedconfig/">pmLoadDerivedConfig</a></b>(3), <b><a href="/docs/linux/man/3-pmparseunitsstr/">pmParseUnitsStr</a></b>(3), <b><a href="/docs/linux/man/3-pmregisterderived/">pmRegisterDerived</a></b>(3), <b>pmSpecLocalPMDA</b>(3), <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3), <b>LOGARCHIVE</b>(5), <b><a href="/docs/linux/man/5-pmns/">PMNS</a></b>(5), <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5), <b><a href="/docs/linux/man/5-pmrep-conf/">pmrep.conf</a></b>(5), <b><a href="/docs/linux/man/7-environ/">environ</a></b>(7) and <b><a href="/docs/linux/man/8-vmstat/">vmstat</a></b>(8).</p>
