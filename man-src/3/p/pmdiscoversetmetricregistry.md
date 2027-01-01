---
title: "pmDiscoverSetMetricRegistry(3)"
name: "pmdiscoversetmetricregistry"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmdiscoversetmetricregistry/"
description: "pmDiscoverSetup, pmDiscoverSetSlots, pmDiscoverSetEventLoop, pmDiscoverSetConfiguration, pmDiscoverSetMetricRegistry, pmDiscoverClose – asynchronous archive location and contents discovery services"
---

<p><b>pmDiscoverSetup</b>, <b>pmDiscoverSetSlots</b>, <b>pmDiscoverSetEventLoop</b>, <b>pmDiscoverSetConfiguration</b>, <b>pmDiscoverSetMetricRegistry</b>, <b>pmDiscoverClose</b> - asynchronous archive location and contents discovery services</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmwebapi.h&gt;</b></p>
<p>int pmDiscoverSetup(pmDiscoverModule *<i>module</i>, <br/> pmDiscoverCallBacks *<i>callbacks</i>, void *<i>arg</i>); <br/>
</p>
<p>int pmDiscoverSetSlots(pmDiscoverModule *<i>module</i>, void *<i>slots</i>); <br/> int pmDiscoverSetEventLoop(pmDiscoverModule *<i>module</i>, void *<i>uvloop</i>); <br/> int pmDiscoverSetConfiguration(pmDiscoverModule *<i>module</i>, <br/> struct dict *<i>config</i>); <br/> <br/> int pmDiscoverSetMetricRegistry(pmDiscoverModule *<i>module</i>, <br/> struct mmv_registry *<i>registry</i>); <br/>
</p>
<p>int pmDiscoverClose(pmDiscoverModule *<i>module</i>);</p>
<p>cc ... -lpcp_web</p> <h2>DESCRIPTION</h2>
<p>The <b>pmDiscoverSetup</b> and related functions are an integral part of the <b>libpcp_web</b> API library, as used by and described in <b><a href="/docs/linux/man/3-pmwebapi/">pmwebapi</a></b>(3), <b><a href="/docs/linux/man/1-pmproxy/">pmproxy</a></b>(1), <b><a href="/docs/linux/man/1-pmseries/">pmseries</a></b>(1) and elsewhere. These functions provide an asynchronous event driven mechanism to automatically discover PCP archives created by <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1) and any other application capable of writing PCP archives. This includes <b><a href="/docs/linux/man/1-pmrep/">pmrep</a></b>(1) and other applications using the <b><a href="/docs/linux/man/3-logimport/">LOGIMPORT</a></b>(3) API for importing performance data into the PCP infrastructure and writing PCP archives.</p>
<p>The <b>pmDiscover</b> API services dynamically discover, monitor and manage directories of PCP archives as they are created, written to, compressed and eventually deleted. The underlying archive life-cycle is normally managed by the PCP archive management infrastructure (see <b><a href="/docs/linux/man/1-pmlogger_daily/">pmlogger_daily</a></b>(1)). Discovered archives that are active (currently being written) are &quot;log-tailed&quot; to extract near live/real-time performance data which is then passed off via registered callbacks for further processing, e.g. to add the data to a key-value server. Archives that are compressed or inactive are tracked/monitored but <b>not</b> log-tailed - this is because compressed archives never grow and so log-tailing would never discover any new data. See the <b>--load</b> option in <b><a href="/docs/linux/man/1-pmseries/">pmseries</a></b>(1) for a supported mechanism for ingesting previously collected (inctive) PCP archives, whether compressed or not, into a key-value server.</p>
<p>The <b>pmDiscover</b> routines can be configured to automatically discover and monitor PCP archives in one or more directories as specified in the <b>pmDiscoverModule</b>, which is initially set up by calling <b>pmDiscoverSetConfiguration</b> to create a <i>module</i> of type <b>pmDiscoverModule</b>, as described above. The resulting <i>module</i> is then passed to <b>pmDiscoverSetup</b> along with an initialized structure of <i>callbacks</i> of type <b>pmDiscoverCallBacks</b>.</p>
<p>Setting up a discovery module and callbacks would normally declare an instance of <b>pmDiscoverSettings</b>, e.g.</p>

<pre>#include &lt;pcp/pmwebapi.h&gt;
static pmDiscoverSettings someapp_discover = {
    .callbacks.on_source        = pmSomeappDiscoverSource,
    .callbacks.on_closed        = pmSomeappDiscoverClosed,
    .callbacks.on_labels        = pmSomeappDiscoverLabels,
    .callbacks.on_metric        = pmSomeappDiscoverMetric,
    .callbacks.on_values        = pmSomeappDiscoverValues,
    .callbacks.on_indom         = pmSomeappDiscoverInDom,
    .callbacks.on_text          = pmSomeappDiscoverText,
    .module.on_info             = someapp_logging_function,
};
</pre>
<p>And then initialize this with API calls similar to the following:</p>

<pre>pmDiscoverSetEventLoop(&amp;someapp_discover.module, myevents);
pmDiscoverSetConfiguration(&amp;someapp_discover.module, myconfig);
pmDiscoverSetMetricRegistry(&amp;someapp_discover.module, metric_registry);
pmDiscoverSetup(&amp;someapp_discover.module, &amp;someapp_discover.callbacks, &amp;privatedata);
</pre>
<p>The above code must then implement each of the declared callbacks etc. to do whatever is required with the data passed in to the callback. Prototypes for these callbacks can be found in the <b>pmwebapi.h</b> header. The callbacks will be made asynchronously, as archives are discovered or deleted and as new data is written to active archive volume and metadata files.</p>
<p>In the case of <b><a href="/docs/linux/man/1-pmproxy/">pmproxy</a></b>(1), callbacks are registered to capture performance data, which is then sent to a key-value server for fast scalable time-series queries by clients of the <b><a href="/docs/linux/man/3-pmwebapi/">PMWEBAPI</a></b>(3) REST API services. Such clients include the <b><a href="/docs/linux/man/1-pmseries/">pmseries</a></b>(1) application and <b><a href="/docs/linux/man/1-pmproxy/">pmproxy</a></b>(1), which is the back-end REST API server for <b>grafana-pcp</b>, a native <b>grafana-server</b>(1) data-source for PCP.</p> <h2>DIAGNOSTICS</h2>
<p>Generally zero on success, or on error a negative return code, see <b><a href="/docs/linux/man/1-pmerr/">pmerr</a></b>(1).</p> <h2>FILES</h2>
<p>The default archive directory is <b>$PCP_ARCHIVE_DIR</b>, which is normally <b>/var/log/pcp/pmlogger</b>. The API recursively descends all sub-directories and also dynamically discovers any new directories or archives found therein.</p> <h2>SEE ALSO</h2>
<p><b>grafana-server</b>(1), <b><a href="/docs/linux/man/1-pmerr/">pmerr</a></b>(1), <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1), <b><a href="/docs/linux/man/1-pmproxy/">pmproxy</a></b>(1), <b><a href="/docs/linux/man/1-pmseries/">pmseries</a></b>(1), <b><a href="/docs/linux/man/3-pmwebapi/">PMWEBAPI</a></b>(3), <b>mmv_stats_registry</b>(3), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmerrstr/">pmErrStr</a></b>(3), <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5) and <b><a href="/docs/linux/man/5-pcp-env/">pcp.env</a></b>(5).</p>
