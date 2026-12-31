---

title: "pmlogreduce(1)"
name: "pmlogreduce"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmlogreduce/"
description: "pmlogreduce – temporal reduction of Performance Co-Pilot archives"
---

<p><b>pmlogreduce</b> - temporal reduction of Performance Co-Pilot archives</p> <h2>SYNOPSIS</h2>
<pre><code>pmlogreduce [-z?] [-A align] [-D debug] [-s samples] [-S starttime] [-t interval] [-T endtime] [-v volsamples] [-Z timezone] input output</code></pre><h2>DESCRIPTION</h2>
<p><b>pmlogreduce</b> reads one set of Performance Co-Pilot (PCP) archives identified by <i>input</i> and creates a temporally reduced PCP archive in <i>output</i>. <i>input</i> is a comma-separated list of names, each of which may be the base name of an archive or the name of a directory containing one or more archives. The data reduction involves statistical and temporal reduction of samples with an output sampling interval defined by the <b>-t</b> option in the <i>output</i> archive (independent of the sampling intervals in the <i>input</i> archives), and is further controlled by other command line arguments.</p>
<p>For some metrics, temporal data reduction is not going to be helpful, so for metrics with types <b>PM_TYPE_AGGREGATE</b> or <b>PM_TYPE_EVENT</b>, a warning is issued if these metrics are found in <i>input</i> and they will be skipped and not appear in the <i>output</i> archive.</p> <h2>OPTIONS</h2>
<p>The available command line options are:</p>
<dl> 
<dt><b>-A</b> <i>align</i>, <b>--align</b>=<i>align</i></dt> 
<dd>Specify a ``natural'' alignment of the output sample times; refer to <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1).</dd> 
<dt><b>-s</b> <i>samples</i>, <b>--samples</b>=<i>samples</i></dt> 
<dd>The argument <i>samples</i> defines the number of samples to be written to <i>output</i>. If <i>samples</i> is 0 or <b>-s</b> is not specified, <b>pmlogreduce</b> will sample until the end of the set of PCP archives, or the end of the time window as specified by <b>-T</b>, whichever comes first. The <b>-s</b> option will override the <b>-T</b> option if it occurs sooner.</dd> 
<dt><b>-S</b> <i>starttime</i>, <b>--start</b>=<i>starttime</i></dt> 
<dd>Define the start of a time window to restrict the samples retrieved from the <i>input</i> archives; refer to <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1).</dd> 
<dt><b>-t</b> <i>interval</i>, <b>--interval</b>=<i>interval</i></dt> 
<dd>Consecutive samples in the <i>output</i> archive will appear with a time delta defined by <i>interval</i>; refer to <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1). Note the default value is 600 (seconds, i.e. 10 minutes).</dd> 
<dt><b>-T</b> <i>endtime</i>, <b>--finish</b>=<i>endtime</i></dt> 
<dd>Define the termination of a time window to restrict the samples retrieved from the <i>input</i> archives; refer to <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1).</dd> 
<dt><b>-v</b> <i>volsamples</i></dt> 
<dd>The <i>output</i> archive is potentially a multi-volume data set, and the <b>-v</b> option causes <b>pmlogreduce</b> to start a new volume after <i>volsamples</i> records have been written to the <i>output</i> archive.</dd>
</dl> <p>Independent of any <b>-v</b> option, each volume of an archive is limited to no more than 2^31 bytes, so <i>pmlogreduce</i> will automatically create a new volume for the archive before this limit is reached.</p> <dl> 
<dt><b>-z</b>, <b>--hostzone</b></dt> 
<dd>Use the local timezone of the host from the <i>input</i> archives when displaying the date and time, or interpreting the <b>-S</b> and <b>-T</b> options. The default is to initially use the timezone of the local host.</dd> 
<dt><b>-Z</b> <i>timezone</i>, <b>--timezone</b>=<i>timezone</i></dt> 
<dd>Use <i>timezone</i> when displaying the date and time, or interpreting the <b>-S</b> and <b>-T</b> options. <i>Timezone</i> is in the format of the environment variable <b>TZ</b> as described in <b><a href="/docs/linux/man/7-environ/">environ</a></b>(7).</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Display usage message and exit.</dd>
</dl> <h2>DATA REDUCTION</h2>
<p>The statistical and temporal reduction follows the following rules:</p>
<dl> 
<dt>1.</dt> 
<dd>Consecutive records from <i>input</i> are read without interpolation, and at most one output record is written for each <i>interval</i>, summarizing the performance data over that period.</dd> 
<dt>2.</dt> 
<dd>If the semantics of a metric indicates it is <b>instantaneous</b> or <b>discrete</b> then <i>output</i> value is computed as the arithmetic mean of the observations (if any) over each <i>interval</i>.</dd> 
<dt>3.</dt> 
<dd>If the semantics of a metric indicates it is a <b>counter</b> then the following transformations are applied:</dd>
</dl> <dl> 
<dt>a)</dt> 
<dd>Metrics with 32-bit precision are promoted to 64-bit precision.</dd> 
<dt>b)</dt> 
<dd>Any counter wrap (overflow) is noted, and appropriate adjustment made in the value of the metric over each <i>interval</i>. This will be correct in the case of a single counter wrap, but will silently <b>underestimate</b> in the case where more than one counter wrap occurs between consecutive observations in the <i>input</i> archives, and silently <b>overestimate</b> in the case where a counter reset occurs between consecutive observations in the <i>input</i> archives; unfortunately these situations cannot be detected, but are believed to be rare events for the sort of production monitoring environments where <b>pmlogreduce</b> is most likely to be deployed.</dd>
</dl> <dl> 
<dt>4.</dt> 
<dd>Any changes in instance domains, and indeed all metadata, is preserved.</dd> 
<dt>5.</dt> 
<dd>Any ``mark'' records in the <i>input</i> archives (as created by <b><a href="/docs/linux/man/1-pmlogextract/">pmlogextract</a></b>(1)) will be preserved in the <i>output</i> archive, so periods where no data is available are maintained, and data interpolation will <b>not</b> occur across these periods when the <i>output</i> archive is subsequently processed with PCP applications.</dd>
</dl> <h2>CAVEATS</h2>
<p>The preamble metrics (pmcd.pmlogger.archive, pmcd.pmlogger.host, and pmcd.pmlogger.port), which are automatically recorded by <b>pmlogger</b> at the start of the archive, may not be present in the archive output by <b>pmlogreduce</b>. These metrics are only relevant while the archive is being created, and have no significance once recording has finished.</p> <h2>DIAGNOSTICS</h2>
<p>All error conditions detected by <b>pmlogreduce</b> are reported on <i>stderr</i> with textual (if sometimes terse) explanation.</p>
<p>Should the <i>input</i> archives be corrupted (this can happen if the <b>pmlogger</b> instance writing the archive suddenly dies), then <b>pmlogreduce</b> will detect and report the position of the corruption in the file, and any subsequent information from the <i>input</i> archives will not be processed.</p>
<p>If any error is detected, <b>pmlogreduce</b> will exit with a non-zero status.</p> <h2>FILES</h2>
<p>For each of the <i>input</i> and <i>output</i> archives, several physical files are used.</p>
<dl> 
<dt><i>archive</i><b>.meta</b></dt> 
<dd>metadata (metric descriptions, instance domains, etc.) for the archive</dd> 
<dt><i>archive</i><b>.0</b></dt> 
<dd>initial volume of metrics values (subsequent volumes have suffixes <b>1</b>, <b>2</b>, ...) - for <i>input</i> these files may have been previously compressed with <b><a href="/docs/linux/man/1-bzip2/">bzip2</a></b>(1) or <b><a href="/docs/linux/man/1-gzip/">gzip</a></b>(1) and thus may have an additional <b>.bz2</b> or <b>.gz</b> suffix.</dd> 
<dt><i>archive</i><b>.index</b></dt> 
<dd>temporal index to support rapid random access to the other files in the archive.</dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p> <h2>DEBUGGING OPTIONS</h2>
<p>The <b>-D</b> or <b>--debug</b> option enables the output of additional diagnostics on <i>stderr</i> to help triage problems, although the information is sometimes cryptic and primarily intended to provide guidance for developers rather than for end-users. <i>debug</i> is a comma separated list of debugging options; use <b><a href="/docs/linux/man/1-pmdbg/">pmdbg</a></b>(1) with the <b>-l</b> option to obtain a list of the available debugging options and their meaning.</p>
<p>Debugging options specific to <b>pmlogger</b> are as follows:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Option</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">appl0</td> <td>initialization and time window</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">appl1</td> <td>report new metric-instance observations</td> </tr> <tr> <td style="border-right-style: solid;">appl2</td> <td>report scan start and end times, dump input and output records</td> </tr>
</table> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pmlc/">pmlc</a></b>(1), <b>pmlogdump</b>(1), <b><a href="/docs/linux/man/1-pmlogextract/">pmlogextract</a></b>(1), <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1), <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5) and <b><a href="/docs/linux/man/5-pcp-env/">pcp.env</a></b>(5).</p>
