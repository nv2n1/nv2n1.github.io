---
title: "pmSeriesValues(3)"
name: "pmseriesvalues"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmseriesvalues/"
description: "pmSeriesQuery, pmSeriesWindow, pmSeriesValues, pmSeriesLoad – fast, scalable time series querying"
---

<p><b>pmSeriesQuery</b>, <b>pmSeriesWindow</b>, <b>pmSeriesValues</b>, <b>pmSeriesLoad</b> - fast, scalable time series querying</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmwebapi.h&gt;</b></p>
<p>int pmSeriesQuery(pmSeriesSettings *<i>sp</i>, <br/> sds *<i>query</i>, pmSeriesFlags <i>flags</i>, void *<i>arg</i>); <br/> <br/> int pmSeriesWindow(pmSeriesSettings *<i>sp</i>, <br/> sds *<i>window</i>, pmSeriesTimeWindow *<i>window</i>, void *<i>arg</i>); <br/> <br/> int pmSeriesValues(pmSeriesSettings *<i>sp</i>, <br/> pmSeriesTimeWindow *<i>window</i>, int <i>count</i>, sds *<i>series</i>, void *<i>arg</i>); <br/> <br/> int pmSeriesLoad(pmSeriesSettings *<i>sp</i>, <br/> sds *<i>query</i>, pmSeriesFlags <i>flags</i>, void *<i>arg</i>); <br/>
</p>
<p>cc ... -lpcp_web</p> <h2>DESCRIPTION</h2>
<p>Searching for time series identifiers and values using the Performance Co-Pilot (PCP) fast, scalable time series services is achieved using the <b><a href="/docs/linux/man/1-pmseries/">pmseries</a></b>(1) utility, and associated <b><a href="/docs/linux/man/1-pmproxy/">pmproxy</a></b>(1) REST API service.</p>
<p>The implementation of these facilities is shared and available for other programs to use as well. The functionality is provided through asynchronous APIs, which function in an event-driven fashion where callbacks are invoked for each set of series identifiers or values structure being returned. These callbacks must be registered using <b>pmSeriesSetup</b>(3) before any query API calls are made.</p>
<p>As a general pattern, these interfaces take an opaque (void * pointer) parameter, <i>arg</i>. This pointer will be passed through unchanged and is typically used to access a data structure maintaining state within the calling program.</p>
<p>Depending on the <b>pmseries</b> <i>query</i> string provided, <b>pmSeriesQuery</b> operates in one of two modes.</p>
<p>Firstly, if no time window specification is provided (square brackets), then the interface will return only matching series identifiers and no values. These identifiers are returned via the <i>on_match</i> callback registered using <b>pmSeriesSetup</b>. If the <i>query</i> expression includes function calls or arithmetic operators (rather than simple metric names), then the returned identifier is dynamically created and persistently associated with the expression. The <b>query</b> expression may be retrieved with the <b>pmSeriesExprs</b>(3) API call. See also <b><a href="/docs/linux/man/3-pmwebapi/">PMWEBAPI</a></b>(3) and the <b>-e</b> option to <b><a href="/docs/linux/man/1-pmseries/">pmseries</a></b>(1).</p>
<p>The second mode is where a time window specification is used in the <i>query</i> string, or when the <b>pmSeriesValues</b> interface is used. This mode provides values and time stamps for all matching time series identifiers having data points within the provided time <i>window</i>. In this case, the results are returned via the <i>on_value</i> callback registered using <b>pmSeriesSetup</b>. A helper routine to create a time <i>window</i> structure from a square-bracket enclosed time specification is provided in the form of <b>pmSeriesWindow</b>.</p>
<p>Further metadata (metric names, labels, units, semantics, type, etc) about matched time series and their values can be obtained using the interfaces described on the <b>pmSeriesDescs</b>(3) manual page.</p>
<p>Typically, loading of time series is handled automatically by the <b>pmproxy</b> daemon, which uses the <b>pmDiscoverSetup</b>(3) series of interfaces to automatically detect and load logged time series from <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1). However, it is also possible to manually load time series from a PCP archive using the <b>pmSeriesLoad</b> interface. The provided <i>query</i> string must provide an archive or directory to load data from using the <i>source.path</i> keyword.</p> <h2>DIAGNOSTICS</h2>
<p>Where these functions return a status code, this is always zero on success. On failure a negative PMAPI error code is returned.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pmproxy/">pmproxy</a></b>(1), <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1), <b>pmSeriesSetup</b>(3), <b>pmSeriesDescs</b>(3), <b>pmDiscoverSetup</b>(3), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3) and <b><a href="/docs/linux/man/3-pmwebapi/">PMWEBAPI</a></b>(3).</p>
