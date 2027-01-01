---
title: "pmSeriesLabelValues(3)"
name: "pmserieslabelvalues"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmserieslabelvalues/"
description: "pmSeriesDescs, pmSeriesLabels, pmSeriesLabelValues, pmSeriesInstances, pmSeriesMetrics, pmSeriesSources – fast, scalable time series metadata"
---

<p><b>pmSeriesDescs</b>, <b>pmSeriesLabels</b>, <b>pmSeriesLabelValues</b>, <b>pmSeriesInstances</b>, <b>pmSeriesMetrics</b>, <b>pmSeriesSources</b> - fast, scalable time series metadata</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmwebapi.h&gt;</b></p>
<p>int pmSeriesDescs(pmSeriesSettings *<i>sp</i>, <br/> int <i>count</i>, sds *<i>series</i>, void *<i>arg</i>); <br/> <br/> int pmSeriesLabels(pmSeriesSettings *<i>sp</i>, <br/> int <i>count</i>, sds *<i>series</i>, void *<i>arg</i>); <br/> <br/> int pmSeriesLabelValues(pmSeriesSettings *<i>sp</i>, <br/> int <i>count</i>, sds *<i>labels</i>, void *<i>arg</i>); <br/> <br/> int pmSeriesInstances(pmSeriesSettings *<i>sp</i>, <br/> int <i>count</i>, sds *<i>series</i>, void *<i>arg</i>); <br/> <br/> int pmSeriesMetrics(pmSeriesSettings *<i>sp</i>, <br/> int <i>count</i>, sds *<i>series</i>, void *<i>arg</i>); <br/> <br/> int pmSeriesSources(pmSeriesSettings *<i>sp</i>, <br/> int <i>count</i>, sds *<i>series</i>, void *<i>arg</i>); <br/>
</p>
<p>cc ... -lpcp_web</p> <h2>DESCRIPTION</h2>
<p>Each performance metric and data source forming part of the Performance Co-Pilot (PCP) fast, scalable time series service has certain properties (metadata) associated with it. These properties can be queried using the interfaces described here.</p>
<p>This functionality is provided through asynchronous APIs, which function in an event-driven fashion where callbacks are invoked for each metadata structure being returned.</p>
<p>As a general pattern, all interfaces in these APIs that need to invoke callbacks provided by the calling program (see <b>pmSeriesSetup</b>(3)) will take an opaque (void * pointer) parameter, <i>arg</i>. This pointer will be passed through unchanged and is typically used to access a data structure maintaining state within the calling program.</p>
<p>With a couple of exceptions, these interfaces tend to operate in one of two modes. Firstly, one invocation is available to query metadata for a specific (non-zero) <i>count</i> of time <i>series</i>. A second, (zero) <i>count</i>, mode returns all available metadata of that type, across all time series.</p>
<p>In order to retrieve metric descriptor information for one or more time series, the <b>pmSeriesDescs</b> interface is used. For each valid <i>series</i> identifier provided, a callback will be invoked providing the metric units, semantics, and type as well as other identifiers associated with it (pmID, InDom and source identifier). When this call is issued with a zero value for <i>count</i>, It is an error to pass a zero or negative value of <i>count</i> into this interface.</p>
<p>To extract label names and values, the <b>pmSeriesLabels</b> interface is used. With a non-zero value for <i>count</i> valid <i>series</i> identifiers, this routine will invoke a callback once for each label name and once for each label name:value pair, for labels associated with those time series. If called with a <i>count</i> of zero, this interface will return (via the label name callback) all label names that have observed to date - not associated with specific time series. The <b>pmSeriesLabelValues</b> interface is comparable to this latter mode, except will return all label values that have been observed to date for the given array of <i>labels</i> names (not associated with any specific time series identifiers).</p>
<p><b>pmSeriesInstances</b> can be used to find metadata about instance domains and instance identifiers associated with a given (non-zero) <i>count</i> of time <i>series</i> identifiers. If a zero value is passed for <i>count</i> then all instance names observed to date will be returned.</p>
<p><b>pmSeriesMetrics</b> can be used to find metric names associated with a given (non-zero) <i>count</i> of time <i>series</i> identifiers. If a zero value is passed for <i>count</i> then all metric names observed to date will be returned.</p>
<p><b>pmSeriesSources</b> can be used to find metadata about the source of metrics - that is, host names and archive file paths. If a zero value is passed for <i>count</i> then all metric sources observed to date will be returned.</p> <h2>DIAGNOSTICS</h2>
<p>Where these functions return a status code, this is always zero on success. On failure a negative PMAPI error code is returned.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pmproxy/">pmproxy</a></b>(1), <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1), <b><a href="/docs/linux/man/1-pmseries/">pmseries</a></b>(1), <b>pmSeriesQuery</b>(3), <b>pmSeriesSetup</b>(3), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3) and <b><a href="/docs/linux/man/3-pmwebapi/">PMWEBAPI</a></b>(3).</p>
