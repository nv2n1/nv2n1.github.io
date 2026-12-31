---

title: "newhelp(1)"
name: "newhelp"
section: "1"
letter: "n"
url: "/docs/linux/man/1-newhelp/"
description: "newhelp – generate a performance metrics help database"
---

<p><b>newhelp</b> - generate a performance metrics help database</p> <h2>SYNOPSIS</h2>
<pre><code>$PCP_BINADM_DIR/newhelp [-vV?] [-D debug] [-n pmnsfile] [-o outputfile] [file ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>newhelp</b> generates the Performance Co-Pilot help text files used by Performance Metric Domain Agents (PMDAs).</p>
<p>Normally <b>newhelp</b> operates on the default Performance Metrics Name Space (PMNS), however if the <b>-n</b> option is specified an alternative namespace is loaded from the file <i>pmnsfile</i>.</p>
<p>When there is only one input file, the base name of the new database is derived from the name of the input <i>file</i>, otherwise the <b>-o</b> flag must be given to explicitly name the database. If no input files are supplied, <b>newhelp</b> reads from the standard input stream, in which case the <b>-o</b> flag must be given.</p>
<p>If the output file name is determined to be <b>foo</b>, <b>newhelp</b> will create <b>foo.dir</b> and <b>foo.pag</b>.</p>
<p>The <b>-V</b> flag causes verbose messages to be printed while <b>newhelp</b> is parsing its input.</p>
<p>The first line of each entry in a help source file consists of an ``@'' character beginning the line followed by a space and then the performance metric name and a one line description of the metric. Following lines (up to the next line beginning with ``@'' or end of file) may contain a verbose help description. E.g.</p>

<pre>#
# This is an example of newhelp's input syntax
#
@ kernel.all.cpu.idle CPU idle time
A cumulative count of the number of milliseconds
of CPU idle time, summed over all processors.
</pre>
<p>Three-part numeric metric identifiers (PMIDs) may be used in place of metric names, e.g. 60.0.23 rather than kernel.all.cpu.idle in the example above. Other than for dynamic metrics (where the existence of a metric is known to a PMDA, but not visible in the PMNS and hence has no name that could be known to <i>newhelp</i>) use of this syntactic variant is not encouraged.</p>
<p>Lines beginning with ``#'' are ignored, as are blank lines in the file before the first ``@''. The verbose help text is optional.</p>
<p>As a special case, a ``metric'' name of the form <i>NNN.MM</i> (for numeric <i>NNN</i> and <i>MM</i>) is interpreted as an instance domain identification, and the text describes the instance domain.</p> <h2>OPTIONS</h2>
<p>The available command line options are:</p>
<dl> 
<dt><b>-o</b> <i>output</i>, <b>--output</b>=<i>outout</i></dt> 
<dd>Specify base name for <i>output</i> files.</dd> 
<dt><b>-n</b> <i>pmnsfile</i>, <b>--namespace</b>=<i>pmnsfile</i></dt> 
<dd>Load an alternative Performance Metrics Name Space (<b><a href="/docs/linux/man/5-pmns/">PMNS</a></b>(5)) from the file <i>pmnsfile</i>.</dd> 
<dt><b>-v</b> <i>version</i>, <b>--version</b>=<i>version</i></dt> 
<dd>Set output version. This options is deprecated, the only supported value is <b>2</b>.</dd> 
<dt><b>-V</b>, <b>--verbose</b></dt> 
<dd>Print verbose output.</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Display usage message and exit.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>$PCP_VAR_DIR/pmns/*</i></dt> 
<dd>default PMNS specification files</dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p>
<p>For environment variables affecting PCP tools, see <b>pmGetOptions</b>(3).</p> <h2>DEBUGGING OPTIONS</h2>
<p>The <b>-D</b> or <b>--debug</b> option enables the output of additional diagnostics on <i>stderr</i> to help triage problems, although the information is sometimes cryptic and primarily intended to provide guidance for developers rather than for end-users. <i>debug</i> is a comma separated list of debugging options; use <b><a href="/docs/linux/man/1-pmdbg/">pmdbg</a></b>(1) with the <b>-l</b> option to obtain a list of the available debugging options and their meaning.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-chkhelp/">chkhelp</a></b>(1), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmlookupindomtext/">pmLookupInDomText</a></b>(3), <b><a href="/docs/linux/man/3-pmlookuptext/">pmLookupText</a></b>(3), <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5), <b><a href="/docs/linux/man/5-pcp-env/">pcp.env</a></b>(5) and <b><a href="/docs/linux/man/5-pmns/">PMNS</a></b>(5).</p>
