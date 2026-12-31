---

title: "pmstore(1)"
name: "pmstore"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmstore/"
description: "pmstore – modify performance metric values"
---

<p><b>pmstore</b> - modify performance metric values</p> <h2>SYNOPSIS</h2>
<pre><code>pmstore [-fFLV?] [-D debug] [-h host] [-i instances] [-K spec] [-n pmnsfile] metricname value</code></pre><h2>DESCRIPTION</h2>
<p>Under certain circumstances, it is useful to be able to modify the values of performance metrics, for example to re-initialize counters or to assign new values to metrics that act as control variables.</p>
<p><b>pmstore</b> changes the current values for the nominated instances of a single performance metric, as identified by <i>metricname</i> and the list of instance identifiers following the <b>-i</b> argument. <i>instances</i> must be a single argument, with elements of the list separated by commas and/or white space. By default all instances of <i>metricname</i> will be updated.</p>
<p>Normally <b>pmstore</b> operates on the default Performance Metrics Name Space (PMNS), see <b><a href="/docs/linux/man/5-pmns/">PMNS</a></b>(5), however if the <b>-n</b> option is specified an alternative namespace is loaded from the file <i>pmnsfile</i>.</p>
<p>Unless directed to another host by the <b>-h</b> option, <b>pmstore</b> will interact with the Performance Metric Collector Daemon (PMCD) on the local host.</p>
<p>The <b>-L</b> option causes <b>pmstore</b> to use a local context to store to metrics from PMDAs on the local host without PMCD. Only some metrics are available in this mode. The <b>-h</b> and <b>-L</b> options are mutually exclusive.</p>
<p>The <b>-f</b> option forces the given value to be stored, even if there is no current value set.</p>
<p>The interpretation of <i>value</i> is dependent on the syntax used in its specification and the underlying data type of <i>metricname</i>, as follows.</p>
<dl> 
<dt>1.</dt> 
<dd>If the metric has an <b>integer</b> type, then <i>value</i> should be an optional leading hyphen, followed either by decimal digits or ``0x'' and some hexadecimal digits. ``0X'' is also acceptable in lieu of ``0x''. See <b><a href="/docs/linux/man/3-strtol/">strtol</a></b>(3) and the related routines.</dd> 
<dt>2.</dt> 
<dd>If the metric has a <b>floating point</b> type, then <i>value</i> should be either in the form of an integer described above, or a fixed point number, or a number in scientific notation. See <b><a href="/docs/linux/man/3-strtod/">strtod</a></b>(3).</dd> 
<dt>3.</dt> 
<dd>If the metric has a <b>string</b> type, then <i>value</i> is interpreted as a literal string of ASCII characters.</dd> 
<dt>4.</dt> 
<dd>If the metric has any other type (i.e. <b>PM_TYPE_EVENT</b> or <b>PM_TYPE_AGGREGATE</b>) then no encoding of <i>value</i> from the command line makes sense, and the values of these metrics cannot be modified with <b>pmstore</b>.</dd>
</dl>
<p>The output reports the old value and the new value for each updated instance of the requested metric.</p>
<p>When using the <b>-L</b> option to fetch metrics from a local context, the <b>-K</b> option may be used to control the DSO PMDAs that should be made accessible. The <i>spec</i> argument conforms to the syntax described in <b>pmSpecLocalPMDA</b>(3). More than one <b>-K</b> option may be used.</p>
<p>Normally <b>pmstore</b> will report the old value (as initially retrieved using <b><a href="/docs/linux/man/3-pmfetch/">pmFetch</a></b>(3)) and the new value from the command line. The <b>-F</b> option forces another <b><a href="/docs/linux/man/3-pmfetch/">pmFetch</a></b>(3) after the <b><a href="/docs/linux/man/3-pmstore/">pmStore</a></b>(3) and the returned value is reported as the new value. This is useful in cases where <i>metricname</i> is a metric that provides different semantics for the store operation, e.g. to increment the current value or reset a counter (independent of the <i>value</i> from the command line).</p> <h2>OPTIONS</h2>
<p>The available command line options are:</p>
<dl> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>Store the value even if no current value set.</dd> 
<dt><b>-F</b>, <b>--fetch</b></dt> 
<dd>Report the metric value after setting it.</dd> 
<dt><b>-i</b> <i>insts</i>, <b>--insts</b>=<i>insts</i></dt> 
<dd>Restrict store to the comma-separated list of instances.</dd> 
<dt><b>-h</b> <i>host</i>, <b>--host</b>=<i>host</i></dt> 
<dd>Connect to <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) on <i>host</i>, rather than on the default localhost.</dd> 
<dt><b>-K</b> <i>spec</i>, <b>--spec-local</b>=<i>spec</i></dt> 
<dd>When fetching metrics from a local context (see <b>-L</b>), the <b>-K</b> option may be used to control the DSO PMDAs that should be made accessible. The <i>spec</i> argument conforms to the syntax described in <b>pmSpecLocalPMDA</b>(3). More than one <b>-K</b> option may be used.</dd> 
<dt><b>-L</b>, <b>--local-PMDA</b></dt> 
<dd>Use a local context to collect metrics from DSO PMDAs on the local host without PMCD. See also <b>-K</b>.</dd> 
<dt><b>-n</b> <i>pmnsfile</i>, <b>--namespace</b>=<i>pmnsfile</i></dt> 
<dd>Normally <b>pmcd</b> loads the default Performance Metrics Name Space (PMNS) from <b>$PCP_VAR_DIR/pmns/root</b>, however if the <b>-n</b> option is specified an alternative namespace is loaded from the file <i>pmnsfile</i>.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Display version number and exit.</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Display usage message and exit.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>Two messages indicate a mismatch between the internal data type for <i>metricname</i> and the <i>value</i> provided.</p>
<p>The value &quot;???&quot; is out of range for the data type (PM_TYPE_...)</p>
<p>The value &quot;???&quot; is incompatible with the data type (PM_TYPE_...)</p> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p> <h2>DEBUGGING OPTIONS</h2>
<p>The <b>-D</b> or <b>--debug</b> option enables the output of additional diagnostics on <i>stderr</i> to help triage problems, although the information is sometimes cryptic and primarily intended to provide guidance for developers rather than for end-users. <i>debug</i> is a comma separated list of debugging options; use <b><a href="/docs/linux/man/1-pmdbg/">pmdbg</a></b>(1) with the <b>-l</b> option to obtain a list of the available debugging options and their meaning.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b><a href="/docs/linux/man/1-pminfo/">pminfo</a></b>(1), <b>pmval</b>(1), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmfetch/">pmFetch</a></b>(3), <b>pmSpecLocalPMDA</b>(3), <b><a href="/docs/linux/man/3-pmstore/">pmStore</a></b>(3), <b><a href="/docs/linux/man/3-strtod/">strtod</a></b>(3), <b><a href="/docs/linux/man/3-strtol/">strtol</a></b>(3) and <b><a href="/docs/linux/man/5-pmns/">PMNS</a></b>(5).</p>
