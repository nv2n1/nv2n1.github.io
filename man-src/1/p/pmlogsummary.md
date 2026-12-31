---

title: "pmlogsummary(1)"
name: "pmlogsummary"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmlogsummary/"
description: "pmlogsummary – calculate averages of metrics stored in a set of PCP archives"
---

<p><b>pmlogsummary</b> - calculate averages of metrics stored in a set of PCP archives</p> <h2>SYNOPSIS</h2>
<pre><code>pmlogsummary [-abfFHiIlmMNsvVxyz?] [-B nbins] [-D debug] [-n pmnsfile] [-p precision] [-S starttime] [-T endtime] [-Z timezone] archive [metricname ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>pmlogsummary</b> prints statistical information about metrics of numeric type contained within the files of a set of Performance Co-Pilot (PCP) archives. The default output prints time averages for both counter and non-counter metrics. The set of archives is identified by <i>archive</i>, which is a comma-separated list of names, each of which may be the base name of an archive or the name of a directory containing one or more archives. The archives are typically created using <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1).</p>
<p>The metrics of interest are named in the <i>metricname</i> arguments. If <i>metricname</i> is a non-leaf node in the Performance Metrics Name Space (<b><a href="/docs/linux/man/5-pmns/">PMNS</a></b>(5)), then <b>pmlogsummary</b> will recursively descend the PMNS and report on all leaf nodes. If no <i>metricname</i> argument is given, the root of the namespace is used.</p>
<p>Metrics with counter semantics are converted to rates before being evaluated.</p> <h2>OPTIONS</h2>
<p>The available command line options are:</p>
<dl> 
<dt><b>-a</b>, <b>--all</b></dt> 
<dd>Print all information. This is equivalent to <b>-blmMy</b>.</dd> 
<dt><b>-b</b></dt> 
<dd>Print both forms of averaging, that is both stochastic and time averaging.</dd> 
<dt><b>-B</b> <i>nbins</i>, <b>--bins</b>=<i>nbins</i></dt> 
<dd>Print the approximate distribution of values, using histogram bins such that the value range (minimum - maximum) for each metric is divided equally into <i>nbins</i> bins, and each bin accumulates the frequency of observed values in the corresponding range. Refer to the ``OUTPUT FORMAT'' section below for a description of how the distribution of values is reported).</dd> 
<dt><b>-f</b></dt> 
<dd>Spreadsheet format - the tab character is used to delimit each field printed. This option is intended to allow <b>pmlogsummary</b> output to be imported directly into common spreadsheet applications.</dd> 
<dt><b>-F</b></dt> 
<dd>Spreadsheet format - the comma character is used to delimit each field printed. This option is intended to allow <b>pmlogsummary</b> output to be imported directly into common spreadsheet applications which support the Comma Separated Value (.csv) format.</dd> 
<dt><b>-H</b>, <b>--header</b></dt> 
<dd>Print a one-line header at the start showing what each field represents.</dd> 
<dt><b>-i</b>, <b>--mintime</b></dt> 
<dd>Also print the time at which the minimum value was logged. The format of this timestamp is described in the ``OUTPUT FORMAT'' section below.</dd> 
<dt><b>-I</b>, <b>--maxtime</b></dt> 
<dd>Also print the time at which the maximum value was logged. The format of this timestamp is described in the ``OUTPUT FORMAT'' section below.</dd> 
<dt><b>-l</b>, <b>--label</b></dt> 
<dd>Also print the archive label, showing the archive format version, the time and date for the start and end of the archive time window, and the host from which the performance metrics values were collected.</dd> 
<dt><b>-m</b>, <b>--minimum</b></dt> 
<dd>Also print the minimum logged value for each metric.</dd> 
<dt><b>-M</b>, <b>--maximum</b></dt> 
<dd>Also print the maximum logged value for each metric.</dd> 
<dt><b>-n</b> <i>pmnsfile</i>, <b>--namespace</b>=<i>pmnsfile</i></dt> 
<dd>Load an alternative Performance Metrics Name Space (<b><a href="/docs/linux/man/5-pmns/">PMNS</a></b>(5)) from the file <i>pmnsfile</i>.</dd> 
<dt><b>-N</b></dt> 
<dd>Suppress any warnings resulting from individual archive fetches (default).</dd> 
<dt><b>-p</b> <i>precision</i>, <b>--precision</b>=<i>precision</i></dt> 
<dd>Print all floating point numbers with <i>precision</i> digits after the decimal place.</dd> 
<dt><b>-s</b>, <b>--sum</b></dt> 
<dd>Print (only) the sum of all logged values for each metric.</dd> 
<dt><b>-S</b> <i>starttime</i>, <b>--start</b>=<i>starttime</i></dt> 
<dd>Set the <i>starttime</i> of the time window. Refer to <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1) for a complete description of the syntax for <i>starttime</i>.</dd> 
<dt><b>-T</b> <i>endtime</i>, <b>--finish</b>=<i>endtime</i></dt> 
<dd>Set the <i>endtime</i> of the time window. Refer to <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1) for a complete description of the syntax for <i>endtime</i>.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Report (verbosely) on warnings resulting from individual archive fetches.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Display version number and exit.</dd> 
<dt><b>-x</b></dt> 
<dd>Print stochastic averages instead of the default (time averages).</dd> 
<dt><b>-y</b>, <b>--samples</b></dt> 
<dd>Also print the number of samples encountered in the set of archives for each metric.</dd> 
<dt><b>-z</b>, <b>--hostzone</b></dt> 
<dd>Change the timezone to the local timezone at the host that is the source of the performance metrics, as specified in the label record of the archive.</dd> 
<dt><b>-Z</b> <i>timezone</i>, <b>--timezone</b>=<i>timezone</i></dt> 
<dd>By default, <b>pmlogsummary</b> reports the time of day according to the local timezone on the system where <b>pmlogsummary</b> is run. Change the timezone to <i>timezone</i> in the format of the environment variable <b>TZ</b> as described in <b><a href="/docs/linux/man/7-environ/">environ</a></b>(7).</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Display usage message and exit.</dd>
</dl> <h2>OUTPUT FORMAT</h2>
<p>The <b>pmlogsummary</b> output format is spartan as it is intended to be post-processed with standard tools. This means that there is no annotation associated with each output field which would make processing harder. The intention is that <b>pmlogsummary</b> output be massaged into a format which can be used by a spreadsheet program, is suitable for inclusion in a web page, or whatever.</p>
<p>For each metric, <b>pmlogsummary</b> produces a single output line as follows:</p>

<pre><i>metricname</i>  <i>value(s)</i> <i>units</i></pre><p>For metrics with multiple instances, <b>pmlogsummary</b> produces multiple lines of output as follows:</p>

<pre><i>metricname</i> [&quot;<i>instance 1</i>&quot;] <i>value(s)</i> <i>units</i>
<i>metricname</i> [&quot;<i>instance 2</i>&quot;] <i>value(s)</i> <i>units</i>
<i>metricname</i> [&quot;<i>instance N</i>&quot;] <i>value(s)</i> <i>units</i></pre><p>The printed <i>value(s)</i> for each metric always follow this order: stochastic average, time average, minimum, minimum timestamp, maximum, maximum timestamp, count, [bin 1 range], bin 1 count, ... [bin <i>nbins</i> range], bin <i>nbins</i> count. The individual values for each metric are space-separated (unless the <b>-f</b> option is used).</p>
<p>All counter metrics which are measured in units of time will be converted to seconds before being rate converted and used in the <b>pmlogsummary</b> calculations. The values calculated for these metrics are also printed in seconds.</p>
<p>The units will be displayed in the format described by <b><a href="/docs/linux/man/3-pmunitsstr/">pmUnitsStr</a></b>(3).</p>
<p>Given either of the <b>-i</b> or <b>-I</b> options, <b>pmlogsummary</b> produces two different timestamp formats, depending on the interval over which it is run. For an interval greater than 24 hours, the date is displayed in addition to the time at which the maxima and/or minima occurred. If the extent of the data being checked is less than 24 hours, a more precise format is used (time is displayed with millisecond precision, but without the date).</p> <h2>NOTES</h2>
<p>The average for an individual metric is calculated as follows:</p>
<p>Non-counter metrics are averaged using stochastic averaging - each observation has an equal weighting towards the calculation of the average (the sum of all values divided by the total number of values, for each metric).</p>
<p>Counter metrics are averaged using time averaging (by default), but the <b>-x</b> option can be used to specify that counters be averaged using the stochastic method instead. When calculating a time average, the sum of the product of each sample value multiplied by the time difference between each sample, is divided by the total time over which that metric was logged.</p>
<p>Counter metrics whose measurements do not span 90% of the set of archives will be printed with the metric name prefixed by an asterisk (*).</p> <h2>EXAMPLES</h2>
<pre>$ pmlogsummary -aN -p 1 -B 3 surf network.interface.out.bytes
Log Label (Log Format Version 1)
Performance metrics from host www.sgi.com
  commencing Tue Jan 14 20:50:50.317 1997
  ending     Wed Jan 29 10:13:07.387 1997
network.interface.out.bytes [&quot;xpi0&quot;] 202831.3 202062.5 20618.7 \
	1235067.7 971 [&lt;=425435.0] 912 [&lt;=830251.4] 42 [&lt;=1235067.7] \
	17 byte / sec
network.interface.out.bytes [&quot;xpi1&quot;] 0.0 0.0 0.0 0.0 1033 [&lt;=0.0] \
	1033 [] 0 [] 0 byte / sec
network.interface.out.bytes [&quot;et0&quot;] 0.0 0.0 0.0 0.0 1033 [&lt;=0.0] \
	1033 [] 0 [] 0 byte / sec
network.interface.out.bytes [&quot;lo0&quot;] 899.0 895.2 142.6 9583.1 1031 \
	[&lt;=3289.4] 1027 [&lt;=6436.2] 3 [&lt;=9583.1] 1 byte / sec</pre>
<p>A description of each field in the first line of statistical output, which describes one instance of the network.interface.out.bytes metric, follows:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="text-align: center; border-right-style: solid;">Field</td> <td style="text-align: center;">Meaning</td> </tr> <tr> <td style="border-right-style: solid;">[&quot;xpi0&quot;]</td> <td>instance name</td> </tr> <tr> <td style="border-right-style: solid;">202831.3</td> <td>stochastic average</td> </tr> <tr> <td style="border-right-style: solid;">202062.5</td> <td>time average</td> </tr> <tr> <td style="border-right-style: solid;">20618.7</td> <td>minimum value</td> </tr> <tr> <td style="border-right-style: solid;">1235067.7</td> <td>maximum value</td> </tr> <tr> <td style="border-right-style: solid;">971</td> <td>total number of values for this instance</td> </tr> <tr> <td style="border-right-style: solid;">[&lt;=425435.0]</td> <td>range for first bin (20618.7-425435.0)</td> </tr> <tr> <td style="border-right-style: solid;">912</td> <td>number of values in first bin</td> </tr> <tr> <td style="border-right-style: solid;">[&lt;=830251.4]</td> <td>range for second bin (425435.0-830251.4)</td> </tr> <tr> <td style="border-right-style: solid;">42</td> <td>number of values in second bin</td> </tr> <tr> <td style="border-right-style: solid;">[&lt;=1235067.7]</td> <td>range for third bin (830251.4-1235067.7)</td> </tr> <tr> <td style="border-right-style: solid;">17</td> <td>number of values in third bin</td> </tr> <tr> <td style="border-right-style: solid;">byte / sec</td> <td>base units for this metric</td> </tr>
</table> <h2>FILES</h2>
<dl> 
<dt><i>$PCP_VAR_DIR/pmns/*</i></dt> 
<dd>default PMNS specification files</dd> 
<dt><i>$PCP_LOG_DIR/pmlogger/&lt;hostname&gt;</i></dt> 
<dd>Default directory for PCP archives containing performance metric values collected from the host <i>&lt;hostname&gt;</i>.</dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p> <h2>DEBUGGING OPTIONS</h2>
<p>The <b>-D</b> or <b>--debug</b> option enables the output of additional diagnostics on <i>stderr</i> to help triage problems, although the information is sometimes cryptic and primarily intended to provide guidance for developers rather than for end-users. <i>debug</i> is a comma separated list of debugging options; use <b><a href="/docs/linux/man/1-pmdbg/">pmdbg</a></b>(1) with the <b>-l</b> option to obtain a list of the available debugging options and their meaning.</p>
<p>Debugging options specific to <b>pmlogsummary</b> are as follows:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Option</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">appl0</td> <td>report metrics in archive, metrics selected, metric-instance values, mark records, start of second iteration</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">appl1</td> <td>counter wrap details, raw data for extrema and averages</td> </tr> <tr> <td style="border-right-style: solid;">appl2</td> <td>tracking maximum and minimum values</td> </tr>
</table> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pmchart/">pmchart</a></b>(1), <b><a href="/docs/linux/man/1-pmdumptext/">pmdumptext</a></b>(1), <b><a href="/docs/linux/man/1-pmlogextract/">pmlogextract</a></b>(1), <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1), <b><a href="/docs/linux/man/1-pmrep/">pmrep</a></b>(1), <b>pmval</b>(1), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmunitsstr/">pmUnitsStr</a></b>(3) and <b><a href="/docs/linux/man/5-pmns/">PMNS</a></b>(5).</p>
