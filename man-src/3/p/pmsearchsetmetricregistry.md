---
title: "pmSearchSetMetricRegistry(3)"
name: "pmsearchsetmetricregistry"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmsearchsetmetricregistry/"
description: "pmSearchSetup, pmSearchSetSlots, pmSearchSetEventLoop, pmSearchSetConfiguration, pmSearchSetMetricRegistry, pmSearchClose – fast, scalable and full-text capable search services"
---

<p><b>pmSearchSetup</b>, <b>pmSearchSetSlots</b>, <b>pmSearchSetEventLoop</b>, <b>pmSearchSetConfiguration</b>, <b>pmSearchSetMetricRegistry</b>, <b>pmSearchClose</b> - fast, scalable and full-text capable search services</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmwebapi.h&gt;</b></p>
<p>int pmSearchSetup(pmSearchModule *<i>module</i>, void *<i>arg</i>);</p>
<p>int pmSearchSetSlots(pmSearchModule *<i>module</i>, void *<i>slots</i>); <br/> int pmSearchSetEventLoop(pmSearchModule *<i>module</i>, void *<i>events</i>); <br/> int pmSearchSetConfiguration(pmSearchModule *<i>module</i>, <br/> struct dict *<i>config</i>); <br/> <br/> int pmSearchSetMetricRegistry(pmSearchModule *<i>module</i>, <br/> struct mmv_registry *<i>registry</i>); <br/>
</p>
<p>int pmSearchClose(pmSearchModule *<i>module</i>);</p>
<p>cc ... -lpcp_web</p> <h2>DESCRIPTION</h2>
<p>The <b>pmSearchSetup</b> and related API functions prepare an application for accessing the fast and scalable metric, instance and instance domain, full-text capable, searching functionality of the Performance Co-Pilot (PCP).</p>
<p>This functionality is provided trough asynchronous APIs, which function in event-driven fashion. The interface described here prepare a given search <i>module</i> which associates callback routines with certain asynchronous events that occur as part of servicing search requests.</p>
<p>As a general pattern, all interfaces in these APIs that need to invoke <i>callbacks</i> provided by the calling program will take an opaque (void * pointer) <i>arg</i> parameter. This pointer will be passed through unchanged and is typically used to access a data structure maintaining state within the calling program.</p>
<p>Where asynchronous setup is required by <b>pmSearchSetup</b> its completion will be indicated through use of the <i>on_setup</i> callback, which is part of the passed in <i>pmSearchModule</i> structure. This structure also provides for custom diagnostics handling, through the <i>on_info</i> callback. These are self-explanatory, see <i>&lt;pcp/pmwebapi.h&gt;</i> for exact calling conventions.</p>
<p>The <i>callbacks</i> registered by <b>pmSearchSetup</b> to handle events are as follows:</p>
<dl> 
<dt><b>pmSearchTextResultCallBack</b> <i>on_text_result</i></dt> 
<dd>Callback is called once for each item of search result that matches a given <b>query</b> passed by <b>pmSearchTextInDom</b>(3), <b>pmSearchTextQuery</b>(3), <b>pmSearchTextSuggest</b>(3).</dd> 
<dt><b>pmSearchMetricsCallBack</b> <i>on_metrics</i></dt> 
<dd>Callback is called for results of a call to <b>pmSearchInfo</b>(3).</dd> 
<dt><b>pmSearchDoneCallBack</b> <i>on_done</i></dt> 
<dd>On completion of all asynchronous interfaces that return success (zero return code), this callback will be called. It provides a status code indicating overall success (zero) or failure (negative PMAPI code) of the operation.</dd>
</dl>
<p>The helper functions <b>pmSearchSetSlots</b> (key-value server), <b>pmSearchSetEventLoop</b> (libuv), <b>pmSearchSetConfiguration</b> (configuration file) and <b>pmSearchSetMetricRegistry</b> (MMV instrumentation) interfaces provide a mechanism for passing in state for each of the associated subsystems.</p>
<p>Finally, a call to <b>pmSearchClose</b> is used to end services available from a search <i>module</i> previously established through <b>pmSearchSetup</b>.</p>
<p>Within PCP, the <b><a href="/docs/linux/man/1-pmproxy/">pmproxy</a></b>(1) and <b><a href="/docs/linux/man/1-pmsearch/">pmsearch</a></b>(1) utilities are the primary users of the interfaces, providing REST API and command line search services respectively.</p> <h2>DIAGNOSTICS</h2>
<p>Where these functions return a status code, this is always zero on success. On failure a negative PMAPI error code is returned.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pmproxy/">pmproxy</a></b>(1), <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1), <b><a href="/docs/linux/man/1-pmsearch/">pmsearch</a></b>(1), <b>mmv_stats_registry</b>(3), <b>pmSearchInfo</b>(3), <b>pmSearchTextInDom</b>(3), <b>pmSearchTextQuery</b>(3), <b>pmSearchTextSuggest</b>(3), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3) and <b><a href="/docs/linux/man/3-pmwebapi/">PMWEBAPI</a></b>(3).</p>
