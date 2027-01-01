---
title: "pmExtendFetchGroup_timespec(3)"
name: "pmextendfetchgroup_timespec"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmextendfetchgroup_timespec/"
description: "pmExtendFetchGroup_timespec – simplified performance metrics value fetch and conversion"
---

<p><b>pmCreateFetchGroup</b>, <b>pmExtendFetchGroup_item</b>, <b>pmExtendFetchGroup_indom</b>, <b>pmExtendFetchGroup_event</b>, <b>pmExtendFetchGroup_timespec</b>, <b>pmExtendFetchGroup_timeval</b>, <b>pmFetchGroup</b>, <b>pmGetFetchGroupContext</b>, <b>pmClearFetchGroup</b>, <b>pmDestroyFetchGroup</b> - simplified performance metrics value fetch and conversion</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b></p>
<p>int pmCreateFetchGroup(pmFG *<i>ptr</i>, <br/> int <i>type</i>, const char *<i>name</i>); <br/> <br/> int pmExtendFetchGroup_item(pmFG <i>pmfg</i>, <br/> const char *<i>metric</i>, const char *<i>instance</i>, const char *<i>scale</i>, pmAtomValue *<i>out_value</i>, int <i>out_type</i>, int <i>out_sts</i>); <br/> <br/> int pmExtendFetchGroup_indom(pmFG <i>pmfg</i>, <br/> const char *<i>metric</i>, const char *<i>scale</i>, int <i>out_inst_codes</i>[], char *<i>out_inst_names</i>[], pmAtomValue <i>out_values</i>[], int <i>out_type</i>, int <i>out_stss</i>[], unsigned int <i>out_maxnum</i>, unsigned int *<i>out_num</i>, int *<i>out_sts</i>); <br/> <br/> int pmExtendFetchGroup_event(pmFG <i>pmfg</i>, <br/> const char *<i>metric</i>, const char *<i>instance</i>, const char *<i>field</i>, const char *<i>scale</i>, struct timespec <i>out_times</i>[], pmAtomValue <i>out_values</i>[], int <i>out_type</i>, int <i>out_stss</i>[], unsigned int <i>out_maxnum</i>, unsigned int *<i>out_num</i>, int *<i>out_sts</i>); <br/> <br/> int pmExtendFetchGroup_timespec(pmFG <i>pmfg</i>, <br/> struct timespec *<i>out_value</i>); <br/> <br/> int pmExtendFetchGroup_timeval(pmFG <i>pmfg</i>, <br/> struct timeval *<i>out_value</i>); <br/> <br/> int pmGetFetchGroupContext(pmFG <i>pmfg</i>); <br/> int pmFetchGroup(pmFG <i>pmfg</i>); <br/> int pmClearFetchGroup(pmFG <i>pmfg</i>); <br/> int pmDestroyFetchGroup(pmFG <i>pmfg</i>);</p>
<p>cc ... -lpcp</p> <h2>DESCRIPTION</h2>
<p>The fetchgroup functions implement a registration-based mechanism to fetch groups of performance metrics, including automation for general unit, rate and type conversions as well as convenient instance and value encodings. They constitute a powerful and compact alternative to the classic Performance Metrics Application Programming Interface (<b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3)) sequence of separate lookup, check, fetch, iterate, extract and convert functions.</p>
<p>The general idea consists of two stages. In the setup stage, the application identifies metrics of interest by name and with desired conversions, and register a unique <b>pmAtomValue</b> output location where the fetchgroup system is to later deposit the result. It is also possible to identify a metric with an instance domain, and register a unique <i>vector</i> of pmAtomValue objects for them. In the operation stage, one simple <b>pmFetchGroup</b> function fetches, decodes, converts, and stores all metrics to their destinations, where the application can <i>read</i> them directly. This function may be called repeatedly, and each time new <b>pmAtomValue</b> values will be stored in the same destinations. Rate conversions between consecutive samples may be requested.</p>
<p>Each fetchgroup is associated with a private PMAPI context, so it can manipulate instance profiles and other such state without disrupting other contexts. The instance profile is manipulated to optimize fetches of individual items, even if some are derived metrics. This private PMAPI context belongs to the fetchgroup, is used for all of its internal operations, and will be destroyed.</p>
<p>Multiple fetchgroups may be used concurrently, independently. An opaque type <b>pmFG</b> is used to identify a fetchgroup, which is passed to all related function calls.</p> <h3>Creating a fetchgroup</h3>

<p><b>int pmCreateFetchGroup(pmFG *</b><i>ptr</i><b>,</b> <br/> int <i>type</i>, const char *<i>name</i>); <br/>
</p>
<p>This function creates a new fetchgroup, associated with a new PMAPI context. The <i>type</i> and <i>name</i> parameters are relayed to <b><a href="/docs/linux/man/3-pmnewcontext/">pmNewContext</a></b>(3) for creation of the context. The fetchgroup identifier is returned upon success through the <i>ptr</i> pointer. This object is later used as a parameter to all other fetchgroup functions. The private PMAPI context may be accessed with <b>pmGetFetchGroupContext</b>, if required.</p>
<p>The normal function return code is zero, and <i>ptr</i> is set. This function may fail in case of <b>pmNewContext</b> or memory allocation errors. Those are indicated with a negative return code and a cleared <i>ptr</i> value.</p> <h3>Getting the private PMAPI context</h3>

<p><b>int pmGetFetchGroupContext(pmFG </b><i>pmfg</i><b>);</b></p>
<p>This function returns the private PMAPI context used by the given fetchgroup. It may be safely used to adjust some configuration parameters of the context, such as via <b><a href="/docs/linux/man/3-pmsetmode/">pmSetMode</a></b>(3), before fetchgroup extension and fetching begins.</p>
<p>However, <i>mutation</i> of this context by PMAPI functions after this time may disrupt fetchgroup functionality. For example, a <b>pmSetMode</b> call could invalidate one rate-conversion time-step.</p>
<p>The normal function return code is the context number.</p> <h3>Extending a fetchgroup with a metric instance of interest</h3>

<p><b>int pmExtendFetchGroup_item(pmFG </b><i>pmfg</i><b>,</b> <br/> const char *<i>metric</i>, const char *<i>instance</i>, const char *<i>scale</i>, pmAtomValue *<i>out_value</i>, int <i>out_type</i>, int *<i>out_sts</i>); <br/>
</p>
<p>This function registers interest in a single metric and optional instance. The metric name is given in the mandatory <i>metric</i> parameter, which is checked immediately via <b><a href="/docs/linux/man/3-pmlookupname/">pmLookupName</a></b>(3) and other calls. If and only if the metric has an instance domain, the specific instance of interest may be named by the <i>instance</i> parameter, which is checked immediately via <b><a href="/docs/linux/man/3-pmnameindom/">pmNameInDom</a></b>(3); otherwise pass NULL. If the fetchgroup context is a set of archives, it is possible that the metric / instance pair is not yet defined at the current time origin. Therefore, this function may attempt to seek to the <i>end</i> of the current set of archives <i>temporarily</i> to retry the metric / instance lookup.</p>
<p>The optional <i>scale</i> parameter specifies desired unit/scale/rate conversions for the metric value. It can take the following values:</p>
<dl> 
<dt>NULL</dt> 
<dd>No unit/scale conversion. If metric has <b>PM_SEM_COUNTER</b> semantics, perform rate conversion.</dd> 
<dt>rate</dt> 
<dd>Perform rate conversion regardless of semantics, and no unit/scale conversion.</dd> 
<dt>instant</dt> 
<dd>Perform no rate conversion regardless of semantics, and no unit/scale conversion.</dd> 
<dt>EXPRESSION</dt> 
<dd>Perform unit/scale/rate conversion as specified by the EXPRESSION, which is parsed by <b><a href="/docs/linux/man/3-pmparseunitsstr/">pmParseUnitsStr</a></b>(3). This may be useful to assert a canonical scaling for the resulting metric value, independent of PCP version or configuration. Dimensionality must match the metric, except if rate conversion is requested, in which case the time dimension must be one smaller than the metric's time dimension. Note that the type of rate conversion performed here matches the <b>rate(x)</b> function in derived metric expressions, in that it is calculated as the naive difference between previous and current values of a metric, divided by elapsed time. For example, if a counter wraps around, or a non-counter value decreases, a <i>negative</i> output rate may be computed.</dd>
</dl>
<p>The optional but usual <i>out_value</i> parameter specifies the <b>pmAtomValue</b> where the converted result should later be stored. If the value is NULL, fetching and conversions will be attempted, and possible errors reported, but the result tossed away. The mandatory <i>out_type</i> parameter specifes the <b>PM_TYPE_*</b> requested for the output value. It need not match the metric's native type, as the fetchgroup facility is capable of casting between all supported types (including to and from strings).</p>
<p>Any errors subsequently encountered during fetching, unit/scale/rate conversion, or casting, will result in the assignment of a sentinel value to the output <b>pmAtomValue</b> (see the ``UNUSUAL SITUATIONS'' section below). In addition, if the optional <i>out_sts</i> parameter is specified, an appropriate PMAPI error code will be stored there.</p>
<p>As a review, only the <i>pmfg</i>, <i>metric</i>, and <i>out_type</i> parameters are mandatory. Others may be NULL to indicate application disinterest.</p>
<p>The normal function return code is zero. This function may fail in case of various lookup, type- and conversion- checking errors. Those are indicated with a negative return code.</p> <h3>Extending a fetchgroup with a metric instance domain of interest</h3>

<p><b>int pmExtendFetchGroup_indom(pmFG </b><i>pmfg</i><b>,</b> <br/> const char* <i>metric</i>, const char *<i>scale</i>, int <i>out_inst_codes</i>[], char *<i>out_inst_names</i>[], pmAtomValue <i>out_values</i>[], int <i>out_type</i>, int <i>out_stss</i>[], unsigned int <i>out_maxnum</i>, unsigned int *<i>out_num</i>, int *<i>out_sts</i>); <br/>
</p>
<p>This function generalizes the <b>pmExtendFetchGroup_item</b> function by registering interest in a whole instance domain. Therefore, the function registers preallocated <i>vectors</i> for output variables (instead of a singleton). Instances will be stored in sorted order in elements of those vectors. The concepts are otherwise the same.</p>
<p>The metric name is specified by the mandatory <i>metric</i> parameter. Note that it <i>may</i> refer to a metric without an instance domain, in which case the single output value will appear as one unnamed instance.</p>
<p>The optional <i>scale</i> parameter specifies desired unit/scale/rate conversions for the metric value, same as above.</p>
<p>The optional <i>out_inst_codes</i> parameter specifies a vector of integers, where the raw instance number of the fetched metrics should later be stored.</p>
<p>The optional <i>out_inst_names</i> parameter specifies a vector of strings, where the instance names of the fetched metrics should later be stored. If an instance does not have a corresponding name, a NULL pointer is stored instead. The application must not modify or <b><a href="/docs/linux/man/3-free/">free</a></b>(3) strings in that vector.</p>
<p>The optional <i>out_values</i> parameter specifies a vector of <b>pmAtomValue</b> objects where the converted result should later be stored. The mandatory <i>out_type</i> parameter specifies the <b>PM_TYPE_*</b> requested for the all output values, same as above.</p>
<p>The optional <i>out_stss</i> parameter specifies a vector of integers where per-instance error codes should be stored.</p>
<p>The mandatory <i>out_maxnum</i> parameter specifies the number of elements of the vectors above. In other words, it tells the fetchgroup the maximum number of instances which are expected. The optional <i>out_num</i> parameter specifies an integer where the actual number of instances should later be stored. It will range between 0 and <i>out_maxnum</i>. It is initialized to 0 by this function.</p>
<p>Finally, the optional <i>out_sts</i> parameter specifies a single location where an integer status code for the overall fetch for this metric should be stored. Normally, this will be zero. Other than a severe fetch error, one may see a <b>PM_ERR_TOOBIG</b> here if the number of instances actually encountered was larger than <i>out_maxnum</i>.</p>
<p>Any errors subsequently encountered during fetching, unit/scale/rate conversion, or casting, will result in the assignment of a sentinel value to the appropriate output <b>pmAtomValue</b> (see the ``UNUSUAL SITUATIONS'' section below). In addition, if the optional <i>out_stss</i> parameter was specified, a PMAPI error code will be stored in the appropriate position.</p>
<p>As a review, only the <i>pmfg</i>, <i>metric</i>, <i>out_type</i>, and <i>out_maxnum</i> parameters are mandatory. Others may be NULL to indicate application disinterest.</p>
<p>The normal function return code is zero. This function may fail in case of various lookup, type- and conversion- checking errors. Those are indicated with a negative return code.</p> <h3>Extending a fetchgroup with an event field</h3>

<p><b>int pmExtendFetchGroup_event(pmFG </b><i>pmfg</i><b>,</b> <br/> const char *<i>metric</i>, const char *<i>instance</i>, const char *<i>field</i>, const char *<i>scale</i>, struct timespec <i>out_times</i>[], pmAtomValue <i>out_values</i>[], int <i>out_type</i>, int <i>out_stss</i>[], unsigned int <i>out_maxnum</i>, unsigned int *<i>out_num</i>, int *<i>out_sts</i>); <br/>
</p>
<p>This function registers interest in all instances of one field of all records of an event metric. Since event metrics may return multiple records per fetch, and each record may have multiple fields of a given field metric type, this function registers preallocated <i>vectors</i> for output variables, similarly to <b>pmExtendFetchGroup_indom</b>. They are filled in temporal/sequential order.</p>
<p>The metric name is specified by the mandatory <i>metric</i> parameter. It must be of <b>PM_TYPE_EVENT</b>. If the metric has an instance domain, the <i>instance</i> parameter is mandatory to identify the instance of interest.</p>
<p>The field to extract from event records is specified by the mandatory <i>field</i> parameter, which is a metric name of normal scalar type. As is typical for event field metrics, it should not have an instance domain. The optional <i>scale</i> parameter specifies desired unit/scale conversions on this metric value. Rate conversions are <b>not available</b>, because of ambiguity about which previous value to compute rates from.</p>
<p>The optional <i>out_times</i> parameter specifies a vector of <b>timespec</b> structs, which will receive a copy of the timestamp of the event record where each particular field was found.</p>
<p>The optional <i>out_values</i> parameter specifies a vector of <b>pmAtomValue</b> objects where the converted result should later be stored. The mandatory <i>out_type</i> parameter specifies the <b>PM_TYPE_*</b> requested for the output values.</p>
<p>The optional <i>out_stss</i> parameter specifies a vector of integers where per-field error codes should be stored.</p>
<p>The mandatory <i>out_maxnum</i> parameter specifies the number of elements of the vectors above. In other words, it tells the fetchgroup the maximum number of instances which are expected. The optional <i>out_num</i> parameter specifies an integer where the the actual number of instances should later be stored. It will range between zero and <i>out_maxnum</i>. It is initialized to zero by this function.</p>
<p>Finally, the optional <i>out_sts</i> parameter specifies a single location where an integer status code for the overall fetch for this metric should be stored. Normally, this will be zero, even if no event field values were found (<i>out_num</i> would then be zero). Other than a severe fetch error, one may see a <b>PM_ERR_TOOBIG</b> here if the number of fields actually encountered was larger than <i>out_maxnum</i>.</p>
<p>Any errors subsequently encountered during fetching, unit/scale conversion, or casting, will result in the assignment of a sentinel value to the appropriate output <b>pmAtomValue</b> (see the ``UNUSUAL SITUATIONS'' section below). In addition, if the optional <i>out_stss</i> parameter was specified, a PMAPI error code will be stored in the appropriate position.</p>
<p>As a review, only the <i>pmfg</i>, <i>metric</i>, <i>field</i>, <i>out_type</i>, and <i>out_maxnum</i> parameters are mandatory. Others may be NULL to indicate application disinterest.</p>
<p>The normal function return code is zero. This function may fail in case of various lookup, type- and conversion- checking errors. Those are indicated with a negative return code.</p> <h3>Extending a fetchgroup with the fetch timestamp</h3>

<p><b>int pmExtendFetchGroup_timespec(pmFG </b><i>pmfg</i><b>,</b> <br/> struct timespec *<i>out_value</i>); <br/> <br/> int pmExtendFetchGroup_timeval(pmFG <i>pmfg</i>, <br/> struct timeval *<i>out_value</i>); <br/>
</p>
<p>These functions register interest in the <b>pmHighResResult</b> timestamp. If the <i>out_value</i> pointer is non-NULL, at every future <b>pmFetchGroup</b> call, the corresponding result timestamp will be copied there.</p> <h3>Fetching all metrics in a fetchgroup</h3>

<p><b>int pmFetchGroup(pmFG </b><i>pmfg</i><b>);</b></p>
<p>This function performs one <b>pmFetch</b> on its private PMAPI context, including all the metrics that were registered via prior <b>pmExtendFetchGroup_*</b> calls. It runs all the data extraction and conversion operations necessary to populate all the requested output variables.</p>
<p>The normal function return code is zero or positive, as per the underlying <b>pmFetch</b> function. This function may fail in case of severe fetch errors, which are indicated with a negative return code.</p>
<p>In the case of per-metric availability or conversion errors, or severe fetch errors, output variables are reset to sentinel values and individual error codes are set. <i>PM_ERR_AGAIN</i> signals rate-conversion failure due to lack of a previous value.</p>
<p>However, temporarily absent metrics with discrete semantics are exempt from some sentinel/error processing: if a <b>pmFetchGroup</b> fails to collect a result for a discrete metric (pmHighResResult pmValueSet.numval==0), then the last seen valid value (if any) is retained. This is intended to ease the processing of sets of archives with a mixture of once- and repeatedly-sampled metrics. The environment variable <b>PCP_DISCRETE_ONCE</b> may be set to disable this feature.</p> <h3>Clearing a fetchgroup</h3>

<p><b>int pmClearFetchGroup(pmFG </b><i>pmfg</i><b>);</b></p>
<p>When the current fetch state of a fetchgroup is no longer needed, it may be explicitly reset with this function. It releases any dynamically stored state but keeps the private PMAPI context intact for subsequent use (i.e. no change to the context is made at all and the context remains at the current fetch offset). It frees any pointers such as indom instance names or strings that may have been stored in output variables.</p> <h3>Destroying a fetchgroup</h3>

<p><b>int pmDestroyFetchGroup(pmFG </b><i>pmfg</i><b>);</b></p>
<p>When the fetchgroup is no longer needed, it may be explicitly freed with this function. It releases any dynamically stored state, as well as the private PMAPI context. It clears frees any pointers such as indom instance names or strings that may have been stored in output variables.</p> <h2>EXAMPLE</h2>
<p>The following program demonstrates fetchgroup usage. Run it with different $PCP_DISK_UNITS environment variables to see different unit/rate conversion in effect.</p>

<pre>#include &lt;pcp/pmapi.h&gt;
#include &lt;stdio.h&gt;
#define pcpassert(sts) \
    while (sts&lt;0) { fprintf(stderr, &quot;%s\n&quot;, pmErrStr(sts)); exit(42); }
int main()
{
    pmFG fg;
    pmAtomValue v, v2;
    enum { v3_maxnum = 100 };
    pmAtomValue v3_values[v3_maxnum];
    char *v3_names[v3_maxnum];
    int v3_stss[v3_maxnum];
    unsigned int v3_num;
    int sts, i;
    char *diskunits = getenv(&quot;PCP_DISK_UNITS&quot;);
    struct timeval t;
    sts = pmCreateFetchGroup(&amp;fg, PM_CONTEXT_HOST, &quot;local:&quot;);
    pcpassert(sts);
    sts = pmExtendFetchGroup_item(fg, &quot;kernel.all.load&quot;, &quot;1 minute&quot;,
                                  NULL, &amp;v, PM_TYPE_FLOAT, NULL);
    pcpassert(sts);
    sts = pmExtendFetchGroup_item(fg, &quot;kernel.all.idletime&quot;, NULL,
                                  &quot;hour&quot;, &amp;v2, PM_TYPE_DOUBLE, NULL);
    pcpassert(sts);
    sts = pmExtendFetchGroup_indom(fg, &quot;disk.dev.total&quot;, diskunits,
                                   NULL, v3_names,
                                   v3_values, PM_TYPE_STRING,
                                   v3_stss, v3_maxnum, &amp;v3_num, NULL);
    pcpassert(sts);
    sts = pmExtendFetchGroup_timeval(fg, &amp;t);
    pcpassert(sts);
    for (i=0; i &lt; 10; i++) {
        unsigned int j;
        char stamp[28];
        sts = pmFetchGroup(fg);
        pcpassert(sts);
        printf(&quot;%s&quot;, pmCtime(&amp;t.tv_sec, stamp));
        printf(&quot;1-minute load: %f; idletime: %f h\n&quot;, v.f, v2.d);
        for (j=0; j &lt; v3_num; j++) {
            if (v3_stss[j] == 0)
                 printf(&quot;disk %s i/o operations (%s): %s\n&quot;,
                        v3_names[j] ? v3_names[j] : &quot;?&quot;,
                        diskunits ? diskunits : &quot;-&quot;,
                        v3_values[j].cp);
        }
        sleep(1);
    }
    sts = pmDestroyFetchGroup(fg);
    pcpassert(sts);
    return 0;
}</pre> <h2>UNUSUAL SITUATIONS</h2>
<p>The fetchgroup API supports only the numeric, string and event metric types. Aggregates are rejected during <b>pmExtendFetchGroup_*</b>.</p>
<p>Any strings supplied by the fetchgroup API to the application are &quot;owned&quot; by the API. The application should consider them read-only, so it should not modify them nor <b>free</b> them.</p>
<p>Error codes are always negative integers, whether returned from fetchgroup functions as return value, or stored in <i>out_sts</i> type variables. Normal result codes are always zero.</p>
<p>Because of the unique ways in which extracted data is shared between the application and a fetchgroup, the functions in this API are <i>not</i> <i>protected</i> by the multi-threading mutexes conventional in other parts of PMAPI. Specifically, for any given <b>pmFG</b>, it is <i>not</i> <i>safe</i> to concurrently call two or more fetchgroup API functions, nor to traverse the registered output variables while calling one of the functions. Instead, the calling application must ensure that only one thread at a time uses these calls <i>and</i> the registered output variables. On the other hand, concurrency between different <b>pmFG</b> instances is unrestricted, because they share no global data.</p>
<p>Any pointers passed to a successful <b>pmFetchGroupExtent_*</b> call must stay valid throughout the lifetime of the fetchgroup, since future <b>pmFetchGroup</b> calls may write into them.</p> <h2>DIAGNOSTICS</h2>
<p>The fetchgroup API offers several options for collecting diagnostics. Negative integer error codes may be returned from each function for serious conditions.</p>
<p>In addition, each output pmAtomValue may have a corresponding integer variable, where <b>pmFetchGroup</b> can store per-metric per-instance error codes.</p>
<p>As an alternative, per-metric per-instance error conditions are also signalled by setting the corresponding pmAtomValue to a sentinel value. If unambiguous and precise error detection is not required, this may be sufficient. The sentinel value is negative one for all integers (including unsigned integers - i.e. all bits are set), <b>NaN</b> for floating point types, a NULL pointer for strings, and 0.0s for the timestamp. The fetchgroup API guarantees that once an output pmAtomValue is registered (during a successful <b>pmExtendFetchGroup_*</b> call), it will be cleared to the sentinel value or to a valid converted metric value, from the time of registration until the <b>pmDestroyFetchGroup</b> call.</p> <h2>COMPATIBILITY</h2>
<p>Prior to PCP 7.0 the <b>pmExtendFetchGroup_timestamp</b> was an alias for <b>pmExtendFetchGroup_timeval</b>. To support PMAPI transition, the old interface and semantics can be used if applications are recompiled with <b>-DPMAPI_VERSION=2</b>.</p>
<p><b>pmExtendFetchGroup_timestamp</b> although this is now deprecated and compile-time support will be removed in a future release.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmlookupname/">pmLookupName</a></b>(3), <b><a href="/docs/linux/man/3-pmparseunitsstr/">pmParseUnitsStr</a></b>(3), <b><a href="/docs/linux/man/3-pmusecontext/">pmUseContext</a></b>(3), <b><a href="/docs/linux/man/3-pmregisterderived/">pmRegisterDerived</a></b>(3) and <b><a href="/docs/linux/man/3-pmextractvalue/">pmExtractValue</a></b>(3).</p>
