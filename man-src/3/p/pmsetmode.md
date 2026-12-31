---
title: "pmsetmode(3)"
name: "pmsetmode"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmsetmode/"
description: "pmSetMode – set collection time and mode parameters for the current PMAPI context"
---

<p><b>pmSetMode</b> - set collection time and mode parameters for the current PMAPI context</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b></p>
<p>int pmSetMode(int <i>mode</i>, <br/> const struct timespec *<i>when</i>, const struct timespec *<i>delta</i>); <br/>
</p>
<p>cc ... -lpcp</p> <h2>DESCRIPTION</h2>
<p><b>pmSetMode</b> are used to define the collection time and/or mode for accessing performance metrics and metadata in the current Performance Metrics Application Programming Interface (PMAPI) context. This mode affects the semantics of subsequent calls to the following PMAPI routines: <b><a href="/docs/linux/man/3-pmfetch/">pmFetch</a></b>(3), <b><a href="/docs/linux/man/3-pmfetcharchive/">pmFetchArchive</a></b>(3), <b><a href="/docs/linux/man/3-pmlookupdesc/">pmLookupDesc</a></b>(3), <b><a href="/docs/linux/man/3-pmgetindom/">pmGetInDom</a></b>(3), <b><a href="/docs/linux/man/3-pmlookupindom/">pmLookupInDom</a></b>(3), <b>pmLookupLabels</b>(3) and <b><a href="/docs/linux/man/3-pmnameindom/">pmNameInDom</a></b>(3).</p>
<p>Intended mainly for retrospective analysis of performance metrics from a PCP archive, the options described below allow an application to implement seeking to an arbitrary time within the archive, playback, fast forward, reverse, etc. by alternating calls to <b>pmSetMode</b> and <b><a href="/docs/linux/man/3-pmfetch/">pmFetch</a></b>(3).</p>
<p>If <i>mode</i> is <b>PM_MODE_LIVE</b> then all information is returned from the active pool of performance metrics as of the time that the PMAPI call is made, and the other two parameters to <b>pmSetMode</b> (<i>when</i> and <i>delta</i>) are ignored. <b>PM_MODE_LIVE</b> is the default mode when a new PMAPI context is created with type <b>PM_CONTEXT_HOST</b> (i.e. fetching metrics from <b>pmcd (1))</b> or <b>PM_CONTEXT_LOCAL</b>, and this <i>mode</i> is rarely used in calls to <b>pmSetMode</b></p>
<p>The other values of <i>mode</i> are used with PCP archives where the associated PMAPI context must be of type <b>PM_CONTEXT_ARCHIVE</b> (when it was created with <b><a href="/docs/linux/man/3-pmnewcontext/">pmNewContext</a></b>(3)) and the <i>when</i> parameter defines the current time within the archive. All requests for metric values and metadata (metric descriptions and instance identifiers from the instance domains) will be processed to reflect the state in the archive as of the current time.</p>
<p>When selecting a value for <i>when</i>, the time at the start of the archive can be established from the <i>ll_start</i> field in the structure returned from a call to <b><a href="/docs/linux/man/3-pmgetarchivelabel/">pmGetArchiveLabel</a></b>(3) or the <i>start</i> field in the structure returned from a call to <b><a href="/docs/linux/man/3-pmgetarchivelabel/">pmGetArchiveLabel</a></b>(3), and the time at the end of the archive can be established by calling <b><a href="/docs/linux/man/3-pmgetarchiveend/">pmGetArchiveEnd</a></b>(3)</p>
<p>As a special case, if <i>when</i> is <b>NULL</b> then the <i>mode</i> and <i>delta</i> arguments are used as described below, but the current time in the archive is not altered.</p> <h2>TIME-DRIVEN ARCHIVE MODE</h2>
<p>If <i>mode</i> is <b>PM_MODE_INTERP</b> then as metric values are retrieved from the archive with <b><a href="/docs/linux/man/3-pmfetch/">pmFetch</a></b>(3) the current time is returned as the timestamp in the <i>pmResult</i> structure and the current time moves on; if <i>delta</i> is positive, the current time moves forwards, else the current time moves backwards. The adjustment to the current time is applied even if the <b><a href="/docs/linux/man/3-pmfetch/">pmFetch</a></b>(3) fails to return values for any metrics or returns an error, e.g. <b>PM_ERR_EOL</b> because the current time is outside the range defined by the records in the archive.</p>
<p>When metric values are being requested via <b><a href="/docs/linux/man/3-pmfetch/">pmFetch</a></b>(3) the current time may not exactly match the times at which values have been recorded in the archive, so the returned metric values are computed from the observed metric values in the archive (usually at times close to the current time).</p>
<p>For metrics with semantics of <b>PM_SEM_COUNTER</b>, the computed value is based on linear interpolation between the last observation before the current time and the first observation after the current time.</p>
<p>For metrics with semantics of <b>PM_SEM_INSTANT</b> or <b>PM_SEM_DISCRETE</b>, the computed value is based on values in the neighbourhood of the current time.</p>
<p>The algorithms used in these computations depend on the semantics of the metrics and the time series of observed values in the archive; a fuller explanation may be found in the white paper <i>Explaining Value Interpolation with PCP Archives</i> found at <b>https://pcp.io/papers/archive-interpolation.pdf</b>.</p> <h2>RECORD-DRIVEN ARCHIVE MODES</h2>
<p>If <i>mode</i> is <b>PM_MODE_FORW</b> or <b>PM_MODE_BACK</b> then when metric values are being requested via <b><a href="/docs/linux/man/3-pmfetch/">pmFetch</a></b>(3) the archive will be scanned in a forwards (<b>PM_MODE_FORW</b>) or backwards (<b>PM_MODE_BACK</b>) direction in time, until an archive record is encountered with values for <b>at least one</b> of the requested metrics. This archive record is used to provide as many of the requested metrics as possible and these are returned with the timestamp if the record in the archive, which becomes the new current time.</p>
<p>Note that any metrics requested via <b><a href="/docs/linux/man/3-pmfetch/">pmFetch</a></b>(3) that do <b>not</b> have a value in the archive record at the new current time will return no values, and so this mode is most useful for archives where all of the metrics of interest have been logged regularly at the same time in the archive. Otherwise, each <b><a href="/docs/linux/man/3-pmfetch/">pmFetch</a></b>(3) will contain only the subset of the requested metrics and any associated instances found in the qualifying archive record.</p>
<p>The <i>delta</i> parameter is ignored, because the current time is driven by the timestamp in the matching archive record. So there is no concept of stepping through the archive in regular time with this mode, although if the requested metrics appear at regular intervals in the archive the current time may advance by regular intervals, but this is serendipitous.</p>
<p>If no qualifying metrics can be found in the requested direction of searching before the end or start of the archive is encountered, then <b><a href="/docs/linux/man/3-pmfetch/">pmFetch</a></b>(3) returns the special error indicator, <b>PM_ERR_EOL</b>.</p> <h2>RECOMMENDATIONS</h2>
<p>When processing PCP archives, <b>PM_MODE_INTERP</b> is preferred because:</p>
<ul> <li>This maximizes the information that will be returned in each <b><a href="/docs/linux/man/3-pmfetch/">pmFetch</a></b>(3)</li> <li>This returns values at regular intervals of the current time, independent of the logging frequency for requested metrics in the archive.</li> <li>This works with <b>any</b> PCP archive, as opposed to the record-driven modes which may work acceptably for archives with regular logging of all requested metrics, but may fail to report complete or useful results for other archives.</li> <li>This mode provides the closest semantic match to <b>PM_MODE_LIVE</b> and leads to the least user surprise when moving between real-time monitoring and retrospective analysis.</li>
</ul> <h2>EXAMPLES</h2>
<p>To replay interpolated metrics from an archive at 10 second intervals, the following code fragment could be used:</p>

<pre>struct timeval mytime;
int mydelta = 10 * 1000;      /* msec */
pmLogLabel label;
pmResult result;
pmNewContext(PM_CONTEXT_ARCHIVE, &quot;myarchive&quot;);
pmGetArchiveLabel(&amp;label);
mytime = label.ll_start;
pmSetMode(PM_MODE_INTERP, &amp;mytime, mydelta)
while (pmFetch(numpmid, pmidlist, &amp;result) != PM_ERR_EOL) {
    /*
     * process interpolated metric values as of
     * result-&gt;timestamp
     */
    . . .
    pmFreeResult(result);
}
</pre>
<p>The following code fragment may be used to dump values for selected metrics in an archive in reverse temporal sequence.</p>

<pre>struct timespec mytime;
pmResult result;
pmNewContext(PM_CONTEXT_ARCHIVE, &quot;myarchive&quot;);
pmGetArchiveEnd(&amp;mytime);
pmSetMode(PM_MODE_BACK, &amp;mytime, NULL);
while (pmFetch(npmid, pmidlist, &amp;result) != PM_ERR_EOL) {
    /*
     * process logged metric values as of result-&gt;timestamp
     */
    . . .
    pmFreeResult(result);
}
</pre> <h2>COMPATIBILITY</h2>
<p>Prior to PCP 7.0 the <i>when</i> argument was a struct timeval and the <i>delta</i> argument was an int (in units of milliseconds). To support PMAPI transition, the old interface and semantics can be used if applications are recompiled with <b>-DPMAPI_VERSION=2</b>.</p>
<p>For a time in PCP 6.x there was a routine with the same semantics as the current <b>pmSetMode</b> called <b>pmSetModeHighRes</b> although this is now deprecated and compile-time support for <b>pmSetModeHighRes</b> will be removed in a future release.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>PM_ERR_MODE</b></dt> 
<dd>The <i>mode</i> parameter is invalid</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmfetch/">pmFetch</a></b>(3), <b><a href="/docs/linux/man/3-pmfetcharchive/">pmFetchArchive</a></b>(3), <b><a href="/docs/linux/man/3-pmgetarchiveend/">pmGetArchiveEnd</a></b>(3), <b><a href="/docs/linux/man/3-pmgetarchivelabel/">pmGetArchiveLabel</a></b>(3), <b><a href="/docs/linux/man/3-pmgetindom/">pmGetInDom</a></b>(3), <b><a href="/docs/linux/man/3-pmlookupdesc/">pmLookupDesc</a></b>(3), <b><a href="/docs/linux/man/3-pmlookupindom/">pmLookupInDom</a></b>(3), <b>pmLookupLabels</b>(3), <b><a href="/docs/linux/man/3-pmnameindom/">pmNameInDom</a></b>(3) and <b><a href="/docs/linux/man/3-pmnewcontext/">pmNewContext</a></b>(3).</p>
