---

title: "pmlogcheck(1)"
name: "pmlogcheck"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmlogcheck/"
description: "pmlogcheck – checks for invalid data in a PCP archive"
---

<p><b>pmlogcheck</b> - checks for invalid data in a PCP archive</p> <h2>SYNOPSIS</h2>
<pre><code>pmlogcheck [-flmRrvwz?] [-D debug] [-n pmnsfile] [-S start] [-T finish] [-Z timezone] archive ...</code></pre><h2>DESCRIPTION</h2>
<p><b>pmlogcheck</b> prints information about the nature of any invalid data which it detects in the files of PCP archives. For some limited cases it also provides a ``repair'' facility.</p>
<p>Each archive has the base name <i>archive</i> and must have been previously created using <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1). Alternatively, <i>archive</i> can be the name of a physical file that forms part of a PCP archive.</p>
<p>When multiple <i>archive</i> options are present, all of the corresponding PCP archives will be checked, however if the <i>archive</i> options are file names, then each associated PCP archive will be checked at most once.</p> <h2>OPTIONS</h2>
<p>The available command line options are:</p>
<dl> 
<dt><b>-f</b>, <b>--full</b></dt> 
<dd>Under normal operation, most errors in <b>Pass 0</b> (see below) are sufficiently serious that <b>pmlogcheck</b> will exit this happens. The <i>-f</i> option forces <b>pmlogcheck</b> to keep going, even if serious errors are found.</dd> 
<dt><b>-l</b>, <b>--label</b></dt> 
<dd>Print the archive label, showing the archive format version, the time and date for the start and (current) end of the archive, and the host from which the performance metrics values were collected.</dd> 
<dt><b>-m</b>, <b>--metadataonly</b></dt> 
<dd>Skip <b>Pass 3</b> (see below) and only check the archive meta data. This can run substantially faster in cases where the volume data doesn't need to be checked, especially on archives with compressed data volume(s).</dd> 
<dt><b>-n</b> <i>pmnsfile</i>, <b>--namespace</b>=<i>pmnsfile</i></dt> 
<dd>Load an alternative Performance Metrics Name Space (<b><a href="/docs/linux/man/5-pmns/">PMNS</a></b>(5)) from the file <i>pmnsfile</i>.</dd> 
<dt><b>-R</b>, <b>--auto-repair</b></dt> 
<dd>Try to repair any structural damage and in particular when files are incomplete (usually as a result of a system crash or filesystem out of space conditions), truncate them to preserve as much complete information as possible. Truncation will only work for uncompressed files, so any <i>archive</i> with compressed file components will need to be uncompressed first with <b>pmlogdecompress</b>(1).</dd>
</dl> <p>Any repair option implies <i>-f</i>.</p>
<p>Some problems detected by <b>pmlogcheck</b> are not best resolved by file truncation (e.g. <b><a href="/docs/linux/man/1-pmlogrewrite/">pmlogrewrite</a></b>(1) may be a better option), so it is recommended that <b>pmlogcheck</b> is first run without <i>-R</i> to determine the scope of any issues, or repair interactively with <i>-r</i>.</p> <dl> 
<dt><b>-r</b>, <b>--repair</b></dt> 
<dd>Same repair functions as <i>-R</i> but the <i>-r</i> option requires <b>pmlogcheck</b> to be run interactively and it will prompt the user and demand a positive response before any file is truncated.</dd> 
<dt><b>-S</b> <i>starttime</i>, <b>--start</b>=<i>starttime</i></dt> 
<dd>Specify the <i>starttime</i> of time window over which metrics should be checked in <b>Pass 3</b> (see below). Refer to <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1) for a complete description of the syntax for <i>starttime</i>.</dd> 
<dt><b>-T</b> <i>endtime</i>, <b>--finish</b>=<i>endtime</i></dt> 
<dd>Specify the <i>endtime</i> of time window over which metrics should be checked in <b>Pass 3</b> (see below). Refer to <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1) for a complete description of the syntax for <i>endtime</i>.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Enable verbose mode.</dd> 
<dt><b>-w</b>, <b>--nowrap</b></dt> 
<dd>Suppress reporting of counter wraps.</dd> 
<dt><b>-z</b>, <b>--hostzone</b></dt> 
<dd>Use the local timezone of the host that is the source of the performance metrics archive. The default is to use the timezone of the local host.</dd> 
<dt><b>-Z</b> <i>timezone</i>, <b>--timezone</b>=<i>timezone</i></dt> 
<dd>Use <i>timezone</i> for the date and time. <i>Timezone</i> is in the format of the environment variable <b>TZ</b> as described in <b><a href="/docs/linux/man/7-environ/">environ</a></b>(7). The default is to use the timezone of the local host.</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Display usage message and exit.</dd>
</dl> <h2>OPERATION</h2>
<p>The checking proceeds in a number of passes, each designed to validate progressively more complex semantic relationships between the information in a PCP archive.</p> <h3>Pass 0</h3>
<p>Each physical file of the PCP archive is processed to ensure the label records are valid and consistent, and that each file contains an integral number of physical records with correct header and trailer fields.</p>
<p>Any errors at this stage are usually fatal. The PCP archive is probably damaged beyond repair, and no more passes of <b>pmlogcheck</b> are attempted.</p> <h3>Pass 1</h3>
<p>Validates the integrity of the temporal index, usually <i>archive</i><b>.index</b>.</p>
<p>As the temporal index is (strictly speaking) optional, errors at this stage are handled by marking the index as bad and ignoring it for the remainder of the <b>pmlogcheck</b> passes.</p>
<p>Permanent repair can be achieved by removing the temporal index file and then making a copy of the PCP archive using <b><a href="/docs/linux/man/1-pmlogrewrite/">pmlogrewrite</a></b>(1) or <b><a href="/docs/linux/man/1-pmlogextract/">pmlogextract</a></b>(1). This will create a new temporal index for the copied archive as a side-effect.</p> <h3>Pass 2</h3>
<p>Validates the integrity of the metadata file, usually <i>archive</i><b>.meta</b>.</p> <h3>Pass 3</h3>
<p>Validates the integrity of each of the volumes of the PCP archive, usually <i>archive</i><b>.0</b>, <i>archive</i><b>.1</b>, etc.</p>
<p>There is some basic integrity checks to ensure the encoding of values for each metric remains consistent and the values are well formed across all the observations in the archive.</p>
<p>Also the timestamps for the observations are expected to be monotonically increasing as the archive is traversed.</p>
<p>Additional attention is given to counter metrics (<i>type</i> from <b><a href="/docs/linux/man/3-pmlookupdesc/">pmLookupDesc</a></b>(3) is <b>PM_SEM_COUNTER</b>) which are expected to have monotonically increasing values. If the values are not monotonic increasing this may suggest a counter wrap has happened or there has been some interruption or reset to the underlying source of the performance data that is no captured in the archive.</p>
<p>For each counter metric which has been detected as having wrapped at some point in the archive, <b>pmlogcheck</b> produces output describing the metric name (with instance identifiers where appropriate), the internal storage type for the metric, the value of the metric before the counter wrap (with its associated timestamp), and the value of the metric after the wrap (also with a timestamp).</p>
<p>The <b>-w</b> option may be used to suppress reporting of counter wraps.</p>
<p><b>pmlogcheck</b> produces two different timestamp formats, depending on the interval over which it is run. For an interval greater than 24 hours, the date is displayed in addition to the time at which the counter wrap occurred. If the extent of the data being checked is less than 24 hours, a more precise format is used (time is displayed with millisecond precision, but without the date).</p> <h2>EXAMPLES</h2>
<p>The following are all equivalent: <br/>
</p>

<pre>$ pmlogcheck myarchive
$ pmlogcheck myarchive.0
$ pmlogcheck myarchive.meta
$ pmlogcheck myarchive.0 myarchive.meta</pre>

<p>If the current directory contains multiple PCP archives, then the command <br/>
</p>

<pre>$ pmlogcheck *.meta*</pre>
<p> <br/> will check them all, as there is one <b>.meta</b> file for each PCP archive, but this file may have been compressed (hence the trailing <b>*</b>).</p> <h2>FILES</h2>
<dl> 
<dt><i>$PCP_VAR_DIR/pmns/*</i></dt> 
<dd>default PMNS specification files</dd> 
<dt><i>$PCP_LOG_DIR/pmlogger/&lt;hostname&gt;</i></dt> 
<dd>default directory for PCP archives containing performance data collected from the host <i>hostname</i>.</dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p> <h2>DEBUGGING OPTIONS</h2>
<p>The <b>-D</b> or <b>--debug</b> option enables the output of additional diagnostics on <i>stderr</i> to help triage problems, although the information is sometimes cryptic and primarily intended to provide guidance for developers rather than for end-users. <i>debug</i> is a comma separated list of debugging options; use <b><a href="/docs/linux/man/1-pmdbg/">pmdbg</a></b>(1) with the <b>-l</b> option to obtain a list of the available debugging options and their meaning.</p>
<p>Debugging options specific to <b>pmlogcheck</b> are as follows:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Option</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">appl0</td> <td>dump each <b>pmResult</b> processed</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">appl1</td> <td>report each time a new metric-instance pair is seen</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">appl2</td> <td>report counter values as part of wrap detection</td> </tr> <tr> <td style="border-right-style: solid;">appl3</td> <td>report elapsed and cpu time for each pass</td> </tr>
</table> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b>pmlogdecompress</b>(1), <b>pmlogdump</b>(1), <b><a href="/docs/linux/man/1-pmlogextract/">pmlogextract</a></b>(1), <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1), <b><a href="/docs/linux/man/1-pmlogrewrite/">pmlogrewrite</a></b>(1), <b><a href="/docs/linux/man/1-pmlogsummary/">pmlogsummary</a></b>(1), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmlookupdesc/">pmLookupDesc</a></b>(3), <b><a href="/docs/linux/man/5-pmns/">PMNS</a></b>(5), <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5) and <b><a href="/docs/linux/man/5-pcp-env/">pcp.env</a></b>(5).</p>
