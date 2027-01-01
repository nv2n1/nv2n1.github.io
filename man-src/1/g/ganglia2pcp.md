---

title: "ganglia2pcp(1)"
name: "ganglia2pcp"
section: "1"
letter: "g"
url: "/docs/linux/man/1-ganglia2pcp/"
description: "ganglia2pcp – import ganglia data and create a PCP archive"
---

<p><b>ganglia2pcp</b> - import ganglia data and create a PCP archive</p> <h2>SYNOPSIS</h2>
<pre><code>ganglia2pcp [-D debug] [-d outdir] [-e end] [-f outfile] [-h hostname] [-s start] [-V version] [-Z timezone] input_dir</code></pre><h2>DESCRIPTION</h2>
<p><b>ganglia2pcp</b> is intended to read a set of ganglia files stored in the rrd format and translate them into a Performance Co-Pilot (PCP) archive with the basename <i>outfile</i>.</p>
<p>The intent of this converter is to take all of the rrd files found in the input_dir and generate a single pcp archive file. The mapping of ganglia metrics to pcp metrics is defined internally.</p>
<p>The resultant PCP achive may be used with all the PCP client tools to graph subsets of the data using <b><a href="/docs/linux/man/1-pmchart/">pmchart</a></b>(1), perform data reduction and reporting, filter with the PCP inference engine <b><a href="/docs/linux/man/1-pmie/">pmie</a></b>(1), etc.</p>
<p>A series of physical files will be created with the prefix <i>outfile</i>. These are <i>outfile</i><b>.0</b> (the performance data), <i>outfile</i><b>.meta</b> (the metadata that describes the performance data) and <i>outfile</i><b>.index</b> (a temporal index to improve efficiency of replay operations for the archive). If any of these files exists already, then <b>sar2pcp</b> will <b>not</b> overwrite them and will exit with an error message of the form</p>
<p>__pmLogNewFile: ``blah.0'' already exists, not over-written</p>
<p><b>ganglia2pcp</b> is a Perl script that uses the PCP::LogImport Perl wrapper around the PCP <i>libpcp_import</i> library, and as such could be used as an example to develop new tools to import other types of performance data and create PCP archives. The RRDs Perl wrapper is used to parse the raw rrd format files.</p> <h2>OPTIONS</h2>
<p>The available command line options are:</p>
<dl> 
<dt><b>-d</b> <i>outdir</i></dt> 
<dd>The <i>outdir</i> argument specifies a output to write to. The default is the current directory.</dd> 
<dt><b>-e</b> <i>end</i></dt> 
<dd>The <i>end</i> argument specifies a end time in a format understood by str2time. The default start time is current time.</dd> 
<dt><b>-f</b> <i>outfile</i></dt> 
<dd>The <i>outfile</i> argument specifies a output file name. The default name is in the standard pmlogger format based on the start time, e.g., 20150201.00.10.</dd> 
<dt><b>-h</b> <i>hostname</i></dt> 
<dd>The <i>hostname</i> argument specifies a hostname to write to the archive. The default is taken from the directory name that the rrd files reside in.</dd> 
<dt><b>-s</b> <i>start</i></dt> 
<dd>The <i>start</i> argument specifies a start time in a format understood by str2time. The default start time is 24 prior to current time.</dd> 
<dt><b>-V</b> <i>version</i></dt> 
<dd>The <b>-V</b> option specifies the version for the output PCP archive. By default the archive version <b>$PCP_ARCHIVE_VERSION</b> (set to 3 in current PCP releases) is used, and the only values currently supported for <i>version</i> are 2 or 3.</dd> 
<dt><b>-Z</b> <i>timezone</i></dt> 
<dd>The <i>timezone</i> argument sets the source timezone in the PCP archive (the default is to use the local timezone). The timezone must have the format +HHMM (for hours and minutes East of UTC) or -HHMM (for hours and minutes West of UTC) or UTC. Note in particular that <b>neither</b> the <b>zoneinfo</b> (aka Olson) format, e.g. Europe/Paris, nor the Posix <b>TZ</b> format, e.g. EST+5 is allowed. Example: timezone=``+1100''.</dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p> <h2>DEBUGGING OPTIONS</h2>
<p>The <b>-D</b> or <b>--debug</b> option enables the output of additional diagnostics on <i>stderr</i> to help triage problems, although the information is sometimes cryptic and primarily intended to provide guidance for developers rather than for end-users. <i>debug</i> is a comma separated list of debugging options; use <b><a href="/docs/linux/man/1-pmdbg/">pmdbg</a></b>(1) with the <b>-l</b> option to obtain a list of the available debugging options and their meaning.</p>
<p>Debugging options specific to <b>ganglia2pcp</b> are as follows:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Option</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">appl0</td> <td>setup and metrics discovery</td> </tr> <tr> <td style="border-right-style: solid;">appl1</td> <td>metric-value generation</td> </tr>
</table> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pmie/">pmie</a></b>(1), <b><a href="/docs/linux/man/1-pmchart/">pmchart</a></b>(1), <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1), <b><a href="/docs/linux/man/1-pmlogextract/">pmlogextract</a></b>(1), <b><a href="/docs/linux/man/1-pmlogsummary/">pmlogsummary</a></b>(1), <b>Date::Parse</b>(3pm), <b>Date::Format</b>(3pm), <b>PCP::LogImport</b>(3pm), <b>RRDs</b>(3pm) and <b><a href="/docs/linux/man/3-logimport/">LOGIMPORT</a></b>(3).</p>
