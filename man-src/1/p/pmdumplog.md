---

title: "pmdumplog(1)"
name: "pmdumplog"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmdumplog/"
description: "pmlogdump, pmdumplog – dump internal details of a performance metrics archive"
---

<p><b>pmlogdump</b>, <b>pmdumplog</b> - dump internal details of a performance metrics archive</p> <h2>SYNOPSIS</h2>
<pre><code>pmlogdump [-adehIilLmMrstxzV?] [-D debug] [-n pmnsfile] [-S starttime] [-T endtime] [-Z timezone] archive [metricname ...]
pmlogdump [-v file]</code></pre><h2>DESCRIPTION</h2>
<p><b>pmlogdump</b> dumps assorted control, metadata, index and state information from the files of a Performance Co-Pilot (PCP) archive. The archive has the base name <i>archive</i> and must have been previously created using <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1). Alternatively <i>archive</i> is the name of a directory that contains a set of PCP archives than could be opened with <b><a href="/docs/linux/man/3-pmnewcontext/">pmNewContext</a></b>(3).</p>
<p>Historically, <b>pmlogdump</b> was known as <b>pmdumplog</b> but the latter name is not consistent with the other PCP commands that operate on PCP archives, so <b>pmlogdump</b> is preferred, however <b>pmdumplog</b> is maintained for backwards compatibility.</p>
<p>Normally <b>pmlogdump</b> operates on the distributed Performance Metrics Name Space (PMNS), however if the <b>-n</b> option is specified an alternative local PMNS is loaded from the file <i>pmnsfile</i>.</p>
<p>If any <i>metricname</i> arguments appear, the report will be restricted to information relevant to the named performance metrics. If <i>metricname</i> is a non-leaf node in the namespace (see <b><a href="/docs/linux/man/5-pmns/">PMNS</a></b>(5)), then <b>pmlogdump</b> will recursively descend the archive's namespace and report on all leaf nodes.</p>
<p>Command line options control the specific information to be reported.</p> <h2>OPTIONS</h2>
<p>The available command line options are:</p>
<dl> 
<dt><b>-a</b>, <b>--all</b></dt> 
<dd>Report almost everything, i.e. the flags <b>-d</b>, <b>-i</b>, <b>-L</b>, <b>-m</b>, <b>-s</b> and <b>-t</b>. The optional help text (-<b>h</b>) and label metadata strings (-<b>e</b>) are not reported by default.</dd> 
<dt><b>-d</b>, <b>--descs</b></dt> 
<dd>Display the metadata and descriptions for those performance metrics that appear at least once in the archive: see <b><a href="/docs/linux/man/3-pmlookupdesc/">pmLookupDesc</a></b>(3) for more details on the metadata describing metrics. Metrics are reported in ascending Performance Metric Identifier (PMID) sequence.</dd> 
<dt><b>-e</b>, <b>--labelsets</b></dt> 
<dd>Display the label metadata if it is present in the archive. See <b>pmLookupLabels</b>(3) for more details on the label metadata hierarchy associated with metrics.</dd> 
<dt><b>-h</b>, <b>--helptext</b></dt> 
<dd>Display metric and instance domain help text if present in the archive. See <b><a href="/docs/linux/man/3-pmlookuptext/">pmLookupText</a></b>(3) for more details on the help text associated with metrics.</dd> 
<dt><b>-i</b>, <b>--insts</b></dt> 
<dd>Display the instance domains, and any variations in their instance members over the duration of the archive: see <b><a href="/docs/linux/man/3-pmgetindom/">pmGetInDom</a></b>(3) for more details on instance domains. Instance domains are reported in ascending Instance Domain Identifier sequence and then ascending time for each set of observed instance members within an instance domain.</dd> 
<dt><b>-I</b>, <b>--on-disk-insts</b></dt> 
<dd>Display the on-disk instance domains, which may use a different format and encoding than the one visible above the Performance Metrics Programming Interface (PMAPI) when using <b><a href="/docs/linux/man/3-pmgetindom/">pmGetInDom</a></b>(3) and related routines. The on-disk format is only of interest when investigating the internal structure of PCP archives.</dd> 
<dt><b>-l</b>, <b>--label</b></dt> 
<dd>Dump the archive label, showing the archive format version, the time and date for the start and (current) end of the archive, and the host from which the performance metrics values were collected.</dd> 
<dt><b>-L</b></dt> 
<dd>Like <b>-l</b>, just a little more verbose.</dd> 
<dt><b>-m</b>, <b>--metrics</b></dt> 
<dd>Print the values for the performance metrics from the archive. This is the default display option.</dd>
</dl> <p>Metrics without an instance domain are reported as: <br/> [<i>timestamp</i>] <i>metric-id</i> (<i>metric-name</i>): <b>value1</b> <i>value2</i></p>
<p>Metrics with an instance domain are reported as: <br/> [<i>timestamp</i>] <i>metric-id</i> (<i>metric-name</i>): <br/> <b>inst</b> [<i>internal-id</i> <b>or</b> &quot;<i>external-id</i>&quot;] <b>value1</b> <i>value2</i></p>
<p>The <i>timestamp</i> is only reported for the first metric in a group of metrics sharing the same timestamp.</p> <dl> 
<dt><b>-M</b>, <b>--markrecs</b></dt> 
<dd>If no <i>metricname</i> is specified then <i>&lt;mark&gt;</i> records are reported when they are found in the <i>archive</i>. If <i>metricname</i> arguments are specified, then <i>&lt;mark&gt;</i> records are not reported by default. The <b>-M</b> option forces <i>&lt;mark&gt;</i> records to be reported, even when <i>metricname</i> arguments are specified.</dd>
</dl> <p><i>&lt;mark&gt;</i> records are inserted into a PCP archive by <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1), <b><a href="/docs/linux/man/1-pmlogextract/">pmlogextract</a></b>(1), and similar tools to indicate a temporal discontinuity in the time-series of metric values.</p> <dl> 
<dt><b>-n</b> <i>pmnsfile</i>, <b>--namespace</b>=<i>pmnsfile</i></dt> 
<dd>Load an alternative Performance Metrics Name Space (<b><a href="/docs/linux/man/5-pmns/">PMNS</a></b>(5)) from the file <i>pmnsfile</i>.</dd> 
<dt><b>-r</b>, <b>--reverse</b></dt> 
<dd>Process the archive in reverse order, from most recent to oldest recorded metric values.</dd> 
<dt><b>-s</b>, <b>--sizes</b></dt> 
<dd>Report the size in bytes of each physical record in the archive.</dd> 
<dt><b>-S</b> <i>starttime</i>, <b>--start</b>=<i>starttime</i></dt> 
<dd>When using the <b>-m</b> option, the report will be restricted to those records logged at or after <i>starttime</i>. Refer to <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1) for a complete description of the syntax for <i>starttime</i>.</dd> 
<dt><b>-t</b></dt> 
<dd>Dump the temporal index that is used to provide accelerated access to large archive files.</dd>
</dl> <p>The integrity of the index will also be checked. If the index is found to be corrupted, the ``*.index'' file can be renamed or removed and the archive will still be accessible, however retrievals may take longer without the index. Note however that a corrupted temporal index is usually indicative of a deeper malaise that may infect all files in a PCP archive.</p> <dl> 
<dt><b>-T</b> <i>endtime</i>, <b>--finish</b>=<i>endtime</i></dt> 
<dd>When using the <b>-m</b> option, the report will be restricted to those records logged before or at <i>endtime</i>. Refer to <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1) for a complete description of the syntax for <i>endtime</i>.</dd> 
<dt><b>-v</b> <i>file</i></dt> 
<dd>Verbose mode. Dump the records from a physical archive file in hexadecimal format. In this case <i>file</i> is the name of a single file, usually a basename (as would otherwise appear as the <i>archive</i> command line argument), concatenated with ``.'' followed by one of <b>meta</b> (the metadata), <b>index</b> (the temporal index), or a digit (one of the volumes of metric values). <p>Use of <b>-v</b> precludes the use of all other options and arguments.</p> </dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Display version number and exit.</dd> 
<dt><b>-x</b></dt> 
<dd>Extended timestamp reporting format that includes the day of the week, day of the month, month and year in addition to the (default) hours, minutes and seconds time. This is useful for archives that span multiple days.</dd>
</dl> <p>A second <b>-x</b> option will also report the timestamp as an offset from the start of the archive in units of seconds. This is useful in conjunction with debug diagnostics from the archive handling routines in <i>libpcp</i>.</p>
<p>A third <b>-x</b> option will also report the timestamp in ``Epoch'' format (seconds since 1970-01-01 00:00:00 UTC).</p> <dl> 
<dt><b>-z</b>, <b>--hostzone</b></dt> 
<dd>Change the timezone to the local timezone at the host that is the source of the performance metrics, as specified in the label record of the archive.</dd> 
<dt><b>-Z</b> <i>timezone</i>, <b>--timezone</b>=<i>timezone</i></dt> 
<dd>By default, <b>pmlogdump</b> reports the time of day according to the local timezone on the system where <b>pmlogdump</b> is run. The <b>-Z</b> option changes the timezone to <i>timezone</i> in the format of the environment variable <b>TZ</b> as described in <b><a href="/docs/linux/man/7-environ/">environ</a></b>(7).</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Display usage message and exit.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>$PCP_LOG_DIR/pmlogger/&lt;hostname&gt;</i></dt> 
<dd>Default directory for PCP archives containing performance metric values collected from the host <i>hostname</i>.</dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p> <h2>DEBUGGING OPTIONS</h2>
<p>The <b>-D</b> or <b>--debug</b> option enables the output of additional diagnostics on <i>stderr</i> to help triage problems, although the information is sometimes cryptic and primarily intended to provide guidance for developers rather than for end-users. <i>debug</i> is a comma separated list of debugging options; use <b><a href="/docs/linux/man/1-pmdbg/">pmdbg</a></b>(1) with the <b>-l</b> option to obtain a list of the available debugging options and their meaning.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pmlogcheck/">pmlogcheck</a></b>(1), <b><a href="/docs/linux/man/1-pmlogextract/">pmlogextract</a></b>(1), <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1), <b><a href="/docs/linux/man/1-pmlogger_check/">pmlogger_check</a></b>(1), <b>pmlogger_daily</b>(1), <b><a href="/docs/linux/man/1-pmloglabel/">pmloglabel</a></b>(1), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmgetindom/">pmGetInDom</a></b>(3), <b><a href="/docs/linux/man/3-pmlookupdesc/">pmLookupDesc</a></b>(3), <b><a href="/docs/linux/man/3-pmnewcontext/">pmNewContext</a></b>(3), <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5), <b><a href="/docs/linux/man/5-pcp-env/">pcp.env</a></b>(5) and <b><a href="/docs/linux/man/5-pmns/">PMNS</a></b>(5).</p>
