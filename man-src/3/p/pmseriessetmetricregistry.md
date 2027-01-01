---
title: "pmSeriesSetMetricRegistry(3)"
name: "pmseriessetmetricregistry"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmseriessetmetricregistry/"
description: "pmSeriesSetup, pmSeriesSetSlots, pmSeriesSetEventLoop, pmSeriesSetConfiguration, pmSeriesSetMetricRegistry, pmSeriesClose – fast, scalable time series services"
---

<p><b>pmSeriesSetup</b>, <b>pmSeriesSetSlots</b>, <b>pmSeriesSetEventLoop</b>, <b>pmSeriesSetConfiguration</b>, <b>pmSeriesSetMetricRegistry</b>, <b>pmSeriesClose</b> - fast, scalable time series services</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmwebapi.h&gt;</b></p>
<p>int pmSeriesSetup(pmSeriesModule *<i>module</i>, <br/> pmSeriesCallBacks *<i>callbacks</i>, void *<i>arg</i>); <br/>
</p>
<p>int pmSeriesSetSlots(pmSeriesModule *<i>module</i>, <br/> void *<i>slots</i>); <br/> <br/> int pmSeriesSetEventLoop(pmSeriesModule *<i>module</i>, <br/> void *<i>uvloop</i>); <br/> <br/> int pmSeriesSetConfiguration(pmSeriesModule *<i>module</i>, <br/> struct dict *<i>config</i>); <br/> <br/> int pmSeriesSetMetricRegistry(pmSeriesModule *<i>module</i>, <br/> struct mmv_registry *<i>registry</i>); <br/>
</p>
<p>int pmSeriesClose(pmSeriesModule *<i>module</i>);</p>
<p>cc ... -lpcp_web</p> <h2>DESCRIPTION</h2>
<p>The <b>pmSeriesSetup</b> and related API functions prepare an application for accessing the fast, scalable time series querying functionality of the Performance Co-Pilot (PCP).</p>
<p>This functionality is provided through asynchronous APIs, which function in an event-driven fashion. The interfaces described here prepare a given time series <i>module</i> which associates callback routines with certain asynchronous events that occur as part of servicing time series requests.</p>
<p>As a general pattern, all interfaces in these APIs that need to invoke <i>callbacks</i> provided by the calling program will take an opaque (void * pointer) parameter, <i>arg</i>. This pointer will be passed through unchanged and is typically used to access a data structure maintaining state within the calling program.</p>
<p>Where asynchronous setup is required by <b>pmSeriesSetup</b> its completion will be indicated through use of the <i>on_setup</i> callback, which is part of the passed in <b>pmSeriesModule</b> structure. This structure also provides for custom diagnostics handling, through the <i>on_info</i> callback. These are self-explanatory, see <i>&lt;pcp/pmwebapi.h&gt;</i> for exact calling conventions.</p>
<p>The <i>callbacks</i> registered by <b>pmSeriesSetup</b> to handle events are as follows:</p>
<dl> 
<dt><b>pmSeriesMatchCallBack</b> <i>on_match</i></dt> 
<dd>When a time series query discovers time series identifiers that match the query, the <i>on_match</i> callback will be called once for every series identifier (SID). The SID is a unique 40-byte ASCII representation of a SHA hash.</dd> 
<dt><b>pmSeriesDescCallBack</b> <i>on_desc</i></dt> 
<dd>Metric descriptor requests from <b>pmSeriesDescs</b>(1) will invoke this callback once for each series identifier.</dd> 
<dt><b>pmSeriesInstCallBack</b> <i>on_inst</i></dt> 
<dd>Instance identification callback - internal (numeric) and external (string) instance identifiers, as well as time series and source (host) SHA1 identifiers. Called once for each instance. The associated series identifier is also provided to the callback.</dd> 
<dt><b>pmSeriesLabelCallBack</b> <i>on_labelmap</i></dt> 
<dd>Provides metric labels (name and value mappings) for each series identifier passed to <b>pmSeriesLabels</b>(1).</dd> 
<dt><b>pmSeriesStringCallBack</b> <i>on_instance</i></dt> 
<dd>Provides an instance name for a call to <b>pmSeriesInstances</b>(1)<b>-</b> the callback is called once for each instance name. The associated series identifier is also provided to the callback.</dd> 
<dt><b>pmSeriesStringCallBack</b> <i>on_context</i></dt> 
<dd>Provides a context name for a call to <b>pmSeriesSources</b>(1)<b>-</b> the callback is called once for each source (hostname or archive). The associated source identifier is also provided to the callback.</dd> 
<dt><b>pmSeriesStringCallBack</b> <i>on_metric</i></dt> 
<dd>Provides a metric name for a call to <b>pmSeriesMetrics</b>(1)<b>-</b> the callback is called once for each metric name. The associated series identifier is also provided to the callback.</dd> 
<dt><b>pmSeriesStringCallBack</b> <i>on_label</i></dt> 
<dd>Provides a label name for a call to <b>pmSeriesLabels</b>(1)<b>-</b> the callback is called once for each label name. The associated series identifier is also provided to the callback.</dd> 
<dt><b>pmSeriesValueCallBack</b> <i>on_value</i></dt> 
<dd>Calls to the <b>pmSeriesQuery</b> interface that provide a time window may result in values being found for matching time series. The <i>on_value</i> callback will be invoked once for each time series value, also providing the sample timestamp (in both string and binary form, as a time in nanoseconds since the epoch). The associated series identifier is also provided to the callback.</dd> 
<dt><b>pmSeriesDoneCallBack</b> <i>on_done</i></dt> 
<dd>On completion of all asynchronous interfaces that return success (zero return code), this callback will be called. It provides a status code indicating overall success (zero) or failure (negative PMAPI code) of the operation.</dd>
</dl>
<p>The helper functions <b>pmSeriesSetSlots</b> (key-value server), <b>pmSeriesSetEventLoop</b> (libuv), <b>pmSeriesSetConfiguration</b> (configuration file) and <b>pmSeriesSetMetricRegistry</b> (MMV instrumentation) interfaces provide a mechanism for passing in state for each of the associated subsystems.</p>
<p>Finally, a call to <b>pmSeriesClose</b> is used to end services available from a series <i>module</i> previously established through <b>pmSeriesSetup</b>.</p>
<p>Within PCP, the <b><a href="/docs/linux/man/1-pmproxy/">pmproxy</a></b>(1) and <b><a href="/docs/linux/man/1-pmseries/">pmseries</a></b>(1) utilities are the primary users of these interfaces, providing REST API and command line time series query services respectively.</p> <h2>DIAGNOSTICS</h2>
<p>Where these functions return a status code, this is always zero on success. On failure a negative PMAPI error code is returned.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pmproxy/">pmproxy</a></b>(1), <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1), <b><a href="/docs/linux/man/1-pmseries/">pmseries</a></b>(1), <b>mmv_stats_registry</b>(3), <b>pmSeriesDescs</b>(3), <b>pmSeriesQuery</b>(3), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3) and <b><a href="/docs/linux/man/3-pmwebapi/">PMWEBAPI</a></b>(3).</p>
