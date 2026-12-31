---

title: "pmdiff(1)"
name: "pmdiff"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmdiff/"
description: "pmdiff – compares archives and report significant differences"
---

<p><b>pmdiff</b> - compares archives and report significant differences</p> <h2>SYNOPSIS</h2>
<pre><code>pmdiff [-dzV?] [-B starttime] [-E endtime] [-p precision] [-q thres] [-S starttime] [--skip-excluded] [--skip-missing] [-T endtime] [-x metric] [-X file] [-Z timezone] archive1 [archive2]</code></pre><h2>DESCRIPTION</h2>
<p><b>pmdiff</b> compares the average values for every metric in either one or two sets of archives, in a given time window, for changes that are likely to be of interest when searching for performance regressions.</p>
<p>The archive specifiers <i>archive1</i> and <i>archive2</i> may be comma-separated lists of names, each of which may be the base name of an archive or the name of a directory containing one or more archives. Each archive in the resulting set of archives must have been previously created using <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1). The <b><a href="/docs/linux/man/1-pmlogsummary/">pmlogsummary</a></b>(1) utility is used to obtain the average values used for comparison.</p>
<p>There are two sorts of invocation of the tool: with either one or two sets of archives.</p>
<p>In the first case, the only sensible command line requires use of all four time window arguments. These are specified using the same time window format described in <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), and are <b>-S</b>/<b>--start</b> and <b>-T</b>/<b>--finish</b> for the start and end times of the first time window of interest in the archive set, and <b>-B</b>/<b>--before</b> and <b>-E</b>/<b>--end</b> for the start and end times of the second time window of interest.</p>
<p>In the second case, with two sets of archives, the <b>-B</b>/<b>--before</b> and <b>-E</b>/<b>--end</b> options might be unnecessary. This might be the case, for example, when comparing the same time window of two consecutive days (usually two separate sets of archives), or a time window on the same day of different weeks.</p>
<p>In either case, <b>pmdiff</b> produces a sorted summary of those metrics in the specified window whose values have deviated the most from a minimal threshold. The level of deviation is calculated by dividing the average value of each metric in both logs, and then calculating whether the ratio falls outside of a range considered normal. This ratio can be adjusted using the <b>-q</b>/<b>--threshold</b> option, and by default it is 2 (i.e. report all metrics with average values that have more than doubled in the two time windows or more than halved in the two time windows).</p>
<p>If the baseline value is zero and the comparison value is non-zero, the ratio is reported as ``|+|'' (infinitely large). If the comparison value is zero and the baseline value is non-zero, the ratio is reported as ``|-|'' (infinitely small).</p>
<p>Reported metrics are sorted in ascending ratio order.</p>
<p>Should any metrics be present in one window but missing from the other, a diagnostic will be displayed listing each missing metric and the archive set from which it was missing.</p>
<p>Metrics with counter semantics are converted to rates before being evaluated.</p> <h2>OPTIONS</h2>
<p>The available command line options are:</p>
<dl> 
<dt><b>-d</b>, <b>--keep</b></dt> 
<dd>Debug mode, keep intermediate files.</dd> 
<dt><b>-B</b> <i>time</i>, <b>--begin</b>=<i>time</i></dt> 
<dd>Start <i>time</i> for the second time window.</dd> 
<dt><b>-E</b> <i>time</i>, <b>--end</b>=<i>time</i></dt> 
<dd>End <i>time</i> for the second time window.</dd> 
<dt><b>-p</b> <i>precision</i>, <b>--precision</b>=<i>precision</i></dt> 
<dd>Print all floating point numbers with <i>precision</i> digits after the decimal place.</dd> 
<dt><b>-q</b> <i>threshold</i>, <b>--threshold</b>=<i>threshold</i></dt> 
<dd>Change the <i>threshold</i> for interesting metrics, see above for more details.</dd> 
<dt><b>-S</b> <i>time</i>, <b>--start</b>=<i>time</i></dt> 
<dd>Start <i>time</i> of the first time window.</dd> 
<dt><b>-T</b> <i>time</i>, <b>--finish</b>=<i>time</i></dt> 
<dd>End <i>time</i> of the first time window.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Display version number and exit.</dd> 
<dt><b>-x</b> <i>metric</i></dt> 
<dd>Compare each <i>metric</i> in each archive set in the time windows specified to a given <b><a href="/docs/linux/man/1-egrep/">egrep</a></b>(1) pattern, excluding those that match from the report output.</dd> 
<dt><b>-X</b> <i>file</i></dt> 
<dd>Allows a <i>file</i> to be specified which containing <b><a href="/docs/linux/man/1-egrep/">egrep</a></b>(1) patterns which are applied to the metric names to optionally exclude some from the report.</dd> 
<dt><b>-z</b>, <b>--hostzone</b></dt> 
<dd>Use the local timezone from the given archive set.</dd> 
<dt><b>-Z</b> <i>timezone</i>, <b>--timezone</b>=<i>timezone</i></dt> 
<dd>Changes the timezone in the archive labels to <i>timezone</i> in the format of the environment variable <b>TZ</b> as described in <b><a href="/docs/linux/man/7-environ/">environ</a></b>(7).</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Display usage message and exit.</dd> 
<dt><b>--skip-excluded</b></dt> 
<dd>Cull the list of names of metrics being excluded from the output.</dd> 
<dt><b>--skip-missing</b></dt> 
<dd>By default, <b>pmdiff</b> will report the names of any metrics that are in one archive set but not the other. This option suppresses that reporting.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>$PCP_LOG_DIR/pmlogger/&lt;hostname&gt;</i></dt> 
<dd>Default directory for PCP archives containing performance metric values collected from the host <i>hostname</i>.</dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1), <b><a href="/docs/linux/man/1-pmlogsummary/">pmlogsummary</a></b>(1), <b><a href="/docs/linux/man/1-egrep/">egrep</a></b>(1), <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5) and <b><a href="/docs/linux/man/5-pcp-env/">pcp.env</a></b>(5).</p>
