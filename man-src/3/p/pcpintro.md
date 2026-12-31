---
title: "pcpintro(3)"
name: "pcpintro"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pcpintro/"
description: "PCPIntro – introduction to the Performance Co-Pilot (PCP) libraries"
---

<p><b>PCPIntro</b> - introduction to the Performance Co-Pilot (PCP) libraries</p> <h2>INTRODUCTION</h2>
<p>Performance Co-Pilot (PCP) is a toolkit designed for monitoring and managing system-level performance.</p>
<p>The PCP libraries support the APIs required to create new performance monitoring tools and new agents (or PMDAs) to export performance data. The <b>libpcp</b> library is used in both cases. The <b>libpcp_pmda</b> library is used only for PMDAs.</p>
<p>Individual library routines are documented in their own manual page entries.</p>
<p>Most routines return an integer value; greater than equal to zero for success and less than zero for an error. The error codes have symbolic names defined in <b>&lt;pcp/pmapi.h&gt;</b>. Other negative values are used to encode errors that can be mapped to the traditional <i>errno</i> values defined in <b>&lt;errno.h&gt;</b>, with the value negated. To translate all PCP error codes into useful messages use either <b><a href="/docs/linux/man/1-pmerr/">pmerr</a></b>(1) or <b><a href="/docs/linux/man/3-pmerrstr/">pmErrStr</a></b>(3); the latter may also be used to decode the <i>-errno</i> cases.</p> <h2>GENERAL ERRORS</h2>
<p>These common errors may occur in various PCP interactions.</p>
<dl> 
<dt><b>PM_ERR_TIMEOUT</b></dt> 
<dd><i>Timeout waiting for a response from PMCD</i> <br/> Many interactions between PCP applications involve synchronous message passing, and these are subject to timeout constraints. These errors are most frequently encountered when using network connections with slow data rates or long latencies.</dd>
</dl> <p>For client-<b>pmcd</b> timeouts, refer to <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1) for environment variables that may be used to modify the timeout thresholds. For <b>pmcd</b>-PMDA timeouts refer to the <b>-t</b> and <b>-q</b> options of <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) and the PCP metric <b>pmcd.control.timeout</b> that can be dynamically changed with <b><a href="/docs/linux/man/1-pmstore/">pmstore</a></b>(1).</p> <dl> 
<dt><b>PM_ERR_APPVERSION</b></dt> 
<dd><i>Metric not supported by this version of monitored application</i> <br/> Some performance metrics are unavailable from specific versions of the associated PMDA, or may be unavailable because the underlying instrumentation has changed or is not installed or is not enabled. This error is used in results from <b><a href="/docs/linux/man/3-pmfetch/">pmFetch</a></b>(3) to indicate these situations.</dd> 
<dt><b>PM_ERR_IPC</b></dt> 
<dd><i>IPC protocol failure</i> <br/> Generic protocol failure on a pipe or socket connecting two PCP applications, e.g. client-<b>pmcd</b>, or client-<b>pmtime</b>, or PMDA-<b>pmcd</b> or <b>pmlc</b>-<b>pmlogger</b>.</dd> 
<dt><b>PM_ERR_TEXT</b></dt> 
<dd><i>One-line or help text is not available</i> <br/> Set by a PMDA, and passed back to a PCP client, to indicate that the PMDA is unable to supply the requested metric or instance domain help text.</dd> 
<dt><b>PM_ERR_VALUE</b></dt> 
<dd><i>Missing metric value(s)</i> <br/> This error is used for a number of conditions in which the value of a performance metric is inappropriate for the context in which it is being used, e.g.</dd>
</dl> <dl> 
<dt>(a)</dt> 
<dd>Bad value for the metric <b>pmcd.timezone</b> when trying to set the timezone via <b><a href="/docs/linux/man/3-pmnewcontextzone/">pmNewContextZone</a></b>(3) for a remote or archive context.</dd> 
<dt>(b)</dt> 
<dd>Attempting to interpolate values for a metric with non-numeric data type from a set of PCP archives.</dd> 
<dt>(c)</dt> 
<dd>A bad <i>result</i> data structure passed to <b><a href="/docs/linux/man/3-pmstore/">pmStore</a></b>(3).</dd>
</dl> <dl> 
<dt><b>PM_ERR_NAME</b></dt> 
<dd><i>Unknown metric name</i> <br/> Just what the message says.</dd> 
<dt><b>PM_ERR_PMID</b></dt> 
<dd><i>Unknown or illegal metric identifier</i> <br/> Just what the message says.</dd> 
<dt><b>PM_ERR_INDOM</b></dt> 
<dd><i>Unknown or illegal instance domain identifier</i> <br/> A request nominates an instance domain that is unknown or <b>PM_INDOM_NULL</b>. May occur as a consequence of the instance domain identifier passed by a PCP client to <b><a href="/docs/linux/man/3-pmgetindom/">pmGetInDom</a></b>(3), <b><a href="/docs/linux/man/3-pmlookupindom/">pmLookupInDom</a></b>(3), <b><a href="/docs/linux/man/3-pmnameindom/">pmNameInDom</a></b>(3), <b><a href="/docs/linux/man/3-pmgetindomarchive/">pmGetInDomArchive</a></b>(3), <b><a href="/docs/linux/man/3-pmlookupindomarchive/">pmLookupInDomArchive</a></b>(3), <b><a href="/docs/linux/man/3-pmnameindomarchive/">pmNameInDomArchive</a></b>(3) or a request passed from <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) to a PMDA.</dd> 
<dt><b>PM_ERR_EOF</b></dt> 
<dd><i>IPC channel closed</i> <br/> End of file on a pipe or socket connecting two PCP applications, e.g. client-<b>pmcd</b>, or client-<b>pmtime</b> or PMDA-<b>pmcd.</b></dd> 
<dt><b>PM_ERR_NOCONTEXT</b></dt> 
<dd><i>Attempt to use an illegal context</i> <br/> Typically caused by a PCP client that tries to make calls before calling <b><a href="/docs/linux/man/3-pmnewcontext/">pmNewContext</a></b>(3) or after calling <b><a href="/docs/linux/man/3-pmdestroycontext/">pmDestroyContext</a></b>(3).</dd> 
<dt><b>PM_ERR_PERMISSION</b></dt> 
<dd><i>No permission to perform requested operation</i> <br/> PCP-specific access controls apply to <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) and <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1). Platform-specific permission errors are returned as <b>-EPERM</b>.</dd> 
<dt><b>PM_ERR_CONV</b></dt> 
<dd><i>Impossible value or scale conversion</i> <br/> Some value conversion requests are illegal, e.g. bad debug flag symbolic name for <b>-D/--debug</b> option, or asking <b><a href="/docs/linux/man/3-pmextractvalue/">pmExtractValue</a></b>(3) to translate non-numeric data types to numbers and <i>vice</i> <i>versa</i>.</dd> 
<dt><b>PM_ERR_TRUNC</b></dt> 
<dd><i>Truncation in value conversion</i> <br/> Some conversion requests to <b><a href="/docs/linux/man/3-pmextractvalue/">pmExtractValue</a></b>(3) cannot be performed based on the metric types and values involved, in this case conversion would result in loss of precision.</dd> 
<dt><b>PM_ERR_SIGN</b></dt> 
<dd><i>Negative value in conversion to unsigned</i> <br/> Some conversion requests to <b><a href="/docs/linux/man/3-pmextractvalue/">pmExtractValue</a></b>(3) cannot be performed based on the metric types and values involved, in this case converting a negative value to an unsigned value.</dd> 
<dt><b>PM_ERR_TYPE</b></dt> 
<dd><i>Unknown or illegal metric type</i> <br/> The metric type is held in the metric descriptor and sometimes encoded in the metric values returned from a call to <b><a href="/docs/linux/man/3-pmfetch/">pmFetch</a></b>(3). Legal values for the metric type are defined by the <b>PM_TYPE_*</b> macros in <b>&lt;pcp/pmapi.h&gt;</b>.</dd> 
<dt><b>PM_ERR_UNIT</b></dt> 
<dd><i>Illegal pmUnits specification</i> <br/> Some conversion requests to <b><a href="/docs/linux/man/3-pmconvscale/">pmConvScale</a></b>(3) cannot be performed due to illegal or incompatible specifications of the source and destination units.</dd> 
<dt><b>PM_ERR_PROFILE</b></dt> 
<dd><i>Explicit instance identifier(s) required</i> <br/> Some PMDAs, especially the <b>proc</b> PMDA, will not return ``all instances'' for a <b><a href="/docs/linux/man/3-pmfetch/">pmFetch</a></b>(3) request due to the cost. The client must explicitly built an instance profile using <b><a href="/docs/linux/man/3-pmaddprofile/">pmAddProfile</a></b>(3) and/or <b><a href="/docs/linux/man/3-pmdelprofile/">pmDelProfile</a></b>(3) before calling <b><a href="/docs/linux/man/3-pmfetch/">pmFetch</a></b>(3). See also the <b>-F/--fetchall</b> option to <b><a href="/docs/linux/man/1-pminfo/">pminfo</a></b>(1).</dd> 
<dt><b>PM_ERR_INST</b></dt> 
<dd><i>Unknown or illegal instance identifier</i> <br/> A request to a PMDA nominates an instance that is unknown. May occur as a consequence of the profile established prior to a <b><a href="/docs/linux/man/3-pmfetch/">pmFetch</a></b>(3) call, or an explicit instance name or identifier to <b><a href="/docs/linux/man/3-pmlookupindom/">pmLookupInDom</a></b>(3) or <b><a href="/docs/linux/man/3-pmnameindom/">pmNameInDom</a></b>(3).</dd> 
<dt><b>PM_ERR_MODE</b></dt> 
<dd><i>Illegal mode specification</i> <br/> Illegal <i>mode</i> argument to <b><a href="/docs/linux/man/3-pmsetmode/">pmSetMode</a></b>(3).</dd> 
<dt><b>PM_ERR_PROFILESPEC</b></dt> 
<dd><i>NULL pmInDom with non-NULL instlist</i> <br/> Bad arguments passed from a PCP client to <b><a href="/docs/linux/man/3-pmaddprofile/">pmAddProfile</a></b>(3).</dd> 
<dt><b>PM_ERR_TOOSMALL</b></dt> 
<dd><i>Insufficient elements in list</i> <br/> Parameter passing error by caller specifying a list with less than one element to <b><a href="/docs/linux/man/3-pmfetch/">pmFetch</a></b>(3), <b><a href="/docs/linux/man/3-pmlookupname/">pmLookupName</a></b>(3) or <b><a href="/docs/linux/man/3-pmstore/">pmStore</a></b>(3).</dd> 
<dt><b>PM_ERR_FAULT</b></dt> 
<dd><i>QA fault injected</i> <br/> For testing, there is a ``fault injection'' version of <b>libpcp</b> and this error indicates a misuse of the fault injection infrastructure.</dd> 
<dt><b>PM_ERR_THREAD</b></dt> 
<dd><i>Operation not supported for multi-threaded applications</i> <br/> As documented in <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3) and elsewhere, some <b>libpcp</b> routines are intended solely for use from single-threaded applications.</dd> 
<dt><b>PM_ERR_NOCONTAINER</b></dt> 
<dd><i>Container not found</i> The user supplied container name does not match any known container.</dd> 
<dt><b>PM_ERR_BADSTORE</b></dt> 
<dd><i>Bad input to pmstore</i> <br/> The metric value provided for a <b><a href="/docs/linux/man/3-pmstore/">pmStore</a></b>(3) operation is in the wrong format, or of the wrong type or has the wrong number of values.</dd> 
<dt><b>PM_ERR_TOOBIG</b></dt> 
<dd><i>Result size exceeded</i> <br/> Indicates a fatal error in the message (or PDU) passing protocol between two PCP applications. This is an internal error, and other than an exotic networking failure, should not occur.</dd> 
<dt><b>PM_ERR_RESET</b></dt> 
<dd><i>PMCD reset or configuration change</i> <br/> Not used.</dd>
</dl> <p>Refer to <b><a href="/docs/linux/man/3-pmfetch/">pmFetch</a></b>(3) for an alternative mechanism that may be used to notify a PCP client when <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) has experienced one or more configuration changes since the last request from the client. Usually these changes involve a change to the namespace exported via <b>pmcd</b> and/or changes to the PMDAs under <b>pmcd</b>'s control.</p> <dl> 
<dt><b>PM_ERR_FAULT</b></dt> 
<dd><i>QA fault injected</i> <br/> Used only for PCP Quality Assurance (QA) testing.</dd> 
<dt><b>PM_ERR_NYI</b></dt> 
<dd><i>Functionality not yet implemented</i> <br/> Self explanatory and rarely used.</dd> 
<dt><b>PM_ERR_GENERIC</b></dt> 
<dd><i>Generic error, already reported above</i> <br/> Rarely used, this error may be returned when the error condition is a consequent of some earlier returned error and a more precise characterization is not possible.</dd> 
<dt><b>PM_ERR_BADDERIVE</b></dt> 
<dd><i>Derived metric definition failed</i> <br/> When registering a derived metric, the metric expression is either syntactically or semantically incorrect.</dd> 
<dt><b>PM_ERR_NOLABELS</b></dt> 
<dd><i>No support for metric label metadata</i> <br/> Operation requires metric labels, but none are available.</dd>
</dl> <h2>CLIENT-PMCD ERRORS</h2>
<p>These errors may occur in the interactions between a PCP client and <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) providing real-time performance data.</p>
<dl> 
<dt><b>PM_ERR_NOAGENT</b></dt> 
<dd><i>No PMCD agent for domain of request</i> <br/> A request sent to <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) requires information from an agent or PMDA that does not exist. Usually this means the namespace being used by the client application contains metric names from a previously installed PMDA.</dd> 
<dt><b>PM_ERR_CONNLIMIT</b></dt> 
<dd><i>PMCD connection limit for this host exceeded</i> <br/> The client connection limit for <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) is controlled by the optional <b>access</b> controls in <i>$PCP_PMCDCONF_PATH</i>. By default there is no limit imposed by the PCP code, and this error would not be seen.</dd> 
<dt><b>PM_ERR_AGAIN</b></dt> 
<dd><i>Try again. Information not currently available</i> <br/> Used to notify a PCP client that the PMDA responsible for delivering the information is temporarily unavailable. See also <b>PM_ERR_PMDANOTREADY</b>.</dd> 
<dt><b>PM_ERR_NOPROFILE</b></dt> 
<dd><i>Missing profile - protocol botch</i> <br/> Internal error in the communication between a client application and <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) - should not occur.</dd> 
<dt><b>PM_ERR_NEEDCLIENTCERT</b></dt> 
<dd><i>PMCD requires a client certificate</i> Authentication failure.</dd> 
<dt><b>PM_ERR_PMDAFENCED</b></dt> 
<dd><i>PMDA is currently fenced and unable to respond to requests</i> <br/> A privileged user has decided to isolate a PMDA from <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) using a <b><a href="/docs/linux/man/1-pmstore/">pmStore</a></b>(1) operation on the <b>pmcd.agent.fenced</b> metric, which means all fetch-level requests to that PMDA are being blocked.</dd>
</dl> <h2>CLIENT-ARCHIVE ERRORS</h2>
<p>These errors may occur in the interactions between a PCP client and the library routines that provide historical performance data from PCP archives created by <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1).</p>
<dl> 
<dt><b>PM_ERR_LOGFILE</b></dt> 
<dd><i>Missing archive file</i> <br/> Each PCP archive consists of multiple physical files as described in <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1). This error occurs when one of the physical files is missing or cannot be opened for reading.</dd> 
<dt><b>PM_ERR_EOL</b></dt> 
<dd><i>End of PCP archive</i> <br/> An attempt is made to read past the end file of the last volume of a set of PCP archives, or past the end of the time window (as specified with a <b>-T/--finish</b> option) for a set of PCP archives.</dd> 
<dt><b>PM_ERR_NOTHOST</b></dt> 
<dd><i>Operation requires context with host source of metrics</i> <br/> Calls to <b><a href="/docs/linux/man/3-pmstore/">pmStore</a></b>(3) require a host context and are not supported for PCP archives.</dd>
</dl> <p>For archives created with versions of PCP prior to 4.0, the <b><a href="/docs/linux/man/3-pmlookuptext/">pmLookupText</a></b>(3) and <b><a href="/docs/linux/man/3-pmlookupindomtext/">pmLookupInDomText</a></b>(3) calls will return this code for archive PMAPI contexts (help and one-line text was not previously recorded in archives).</p> <dl> 
<dt><b>PM_ERR_LOGREC</b></dt> 
<dd><i>Corrupted record in a PCP archive</i> <br/> PCP archives can become corrupted for a variety of reasons, but the most common is premature termination of <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1) without flushing its output buffers.</dd> 
<dt><b>PM_ERR_LABEL</b></dt> 
<dd><i>Illegal label record at start of a PCP archive file</i> <br/> Each physical file in a PCP archive should begin with a common label record. This is a special case of <b>PM_ERR_LOGREC</b> errors.</dd> 
<dt><b>PM_ERR_NODATA</b></dt> 
<dd><i>Empty archive file</i> <br/> An empty physical file can never be part of a valid PCP archive (at least the label record should be present). This is a special case of <b>PM_ERR_LOGREC</b> errors.</dd> 
<dt><b>PM_ERR_NOTARCHIVE</b></dt> 
<dd><i>Operation requires context with archive source of metrics</i> <br/> A call to one of the archive variant routines, i.e. <b><a href="/docs/linux/man/3-pmfetcharchive/">pmFetchArchive</a></b>(3), <b><a href="/docs/linux/man/3-pmgetindomarchive/">pmGetInDomArchive</a></b>(3), <b><a href="/docs/linux/man/3-pmlookupindomarchive/">pmLookupInDomArchive</a></b>(3) or <b><a href="/docs/linux/man/3-pmnameindomarchive/">pmNameInDomArchive</a></b>(3), when the current context is not associated with a set of PCP archives.</dd> 
<dt><b>PM_ERR_PMID_LOG</b></dt> 
<dd><i>Metric not defined in the PCP archive</i> <br/> A PCP client has requested information about a metric, and there is no corresponding information in the set of PCP archives. This should not happen for well-behaved PCP clients.</dd> 
<dt><b>PM_ERR_INDOM_LOG</b></dt> 
<dd><i>Instance domain identifier not defined in the PCP archive</i> <br/> A PCP client has requested information about an instance domain for one or more performance metrics, and there is no corresponding information in the set of PCP archives. If the client is using metric descriptors from the set of archives to identify the instance domain, this is less likely to happen.</dd>
</dl> <p>Because instance domains may vary over time, clients may need to use the variant routines <b><a href="/docs/linux/man/3-pmgetindomarchive/">pmGetInDomArchive</a></b>(3) or <b><a href="/docs/linux/man/3-pmlookupindomarchive/">pmLookupInDomArchive</a></b>(3) or <b><a href="/docs/linux/man/3-pmnameindomarchive/">pmNameInDomArchive</a></b>(3) to manipulate the union of the instances in an instance domain over the life of an archive.</p> <dl> 
<dt><b>PM_ERR_INST_LOG</b></dt> 
<dd><i>Instance identifier not defined in the PCP archive</i> <br/> A PCP client has requested information about a specific instance of a performance metric, and there is no corresponding information in the set of PCP archives. If the client is using instance names from the instance domain in the set of archives (rather than hard-coded instance names) and instance identifiers from the results returned by <b><a href="/docs/linux/man/3-pmfetch/">pmFetch</a></b>(3) or <b><a href="/docs/linux/man/3-pmfetcharchive/">pmFetchArchive</a></b>(3) this is less likely to happen.</dd>
</dl> <p>Because instance domains may vary over time, clients may need to use the variant routines <b><a href="/docs/linux/man/3-pmlookupindomarchive/">pmLookupInDomArchive</a></b>(3) or <b><a href="/docs/linux/man/3-pmnameindomarchive/">pmNameInDomArchive</a></b>(3) to manipulate the union of the instances in an instance domain over the life of an archive.</p> <dl> 
<dt><b>PM_ERR_LOGOVERLAP</b></dt> 
<dd><i>Archives overlap in time</i> <br/> When using a context associated with a set of archives, the archives in the set may not overlap in time.</dd> 
<dt><b>PM_ERR_LOGHOST</b></dt> 
<dd><i>Archives differ by host</i> <br/> When using a context associated with a set of archives, the archives in the set must all have been generated on the same host.</dd> 
<dt><b>PM_ERR_LOGCHANGETYPE</b></dt> 
<dd><i>The type of a metric differs among archives</i> <br/> When using a context associated with a set of archives, the type of each metric must be same in all of the archives.</dd> 
<dt><b>PM_ERR_LOGCHANGESEM</b></dt> 
<dd><i>The semantics of a metric differs among archives</i> <br/> When using a context associated with a set of archives, the semantics of each metric must be same in all of the archives.</dd> 
<dt><b>PM_ERR_LOGCHANGEINDOM</b></dt> 
<dd><i>The instance domain of a metric differs among archives</i> <br/> When using a context associated with a set of archives, the instance domain of each metric must be same in all of the archives.</dd> 
<dt><b>PM_ERR_LOGCHANGEUNITS</b></dt> 
<dd><i>The units of a metric differs among archives</i> <br/> When using a context associated with a set of archives, the units of each metric must be same in all of the archives.</dd>
</dl> <h2>TIME CONTROL ERRORS</h2>
<p>These errors may occur in the interactions between a GUI PCP client and the time control services provided by <b><a href="/docs/linux/man/1-pmtime/">pmtime</a></b>(1).</p>
<dl> 
<dt><b>PM_ERR_ISCONN</b></dt> 
<dd><i>Already Connected</i> <br/> A PCP client application called <b><a href="/docs/linux/man/3-pmtimeconnect/">pmTimeConnect</a></b>(3) when already connected to a <b><a href="/docs/linux/man/1-pmtime/">pmtime</a></b>(1) instance.</dd> 
<dt><b>PM_ERR_NOTCONN</b></dt> 
<dd><i>Not Connected</i> <br/> A PCP client application called one of the time control routines <b>pmTime*</b>(3) when not currently connected to any <b><a href="/docs/linux/man/1-pmtime/">pmtime</a></b>(1) instance.</dd> 
<dt><b>PM_ERR_NEEDPORT</b></dt> 
<dd><i>A non-null port name is required</i> <br/> If a shared <b><a href="/docs/linux/man/1-pmtime/">pmtime</a></b>(1) instance is being created the <i>port</i> argument to <b><a href="/docs/linux/man/3-pmtimeconnect/">pmTimeConnect</a></b>(3) must not be invalid.</dd>
</dl> <h2>NAMESPACE ERRORS</h2>
<p>These errors may occur in the processing of PCP namespace operations. A PCP namespace, see <b><a href="/docs/linux/man/5-pmns/">PMNS</a></b>(5), provides the external names and the internal identifiers for the available performance metrics.</p>
<dl> 
<dt><b>PM_ERR_NONLEAF</b></dt> 
<dd><i>Metric name is not a leaf in PMNS</i> <br/> The metric name passed to <b><a href="/docs/linux/man/3-pmlookupname/">pmLookupName</a></b>(3) names a non-terminal path in the namespace, i.e. a group of metrics rather than a single metric.</dd> 
<dt><b>PM_ERR_DUPPMNS</b></dt> 
<dd><i>Attempt to reload the PMNS</i> <br/> When using an explicit local namespace, it is illegal to call either of <b><a href="/docs/linux/man/3-pmloadnamespace/">pmLoadNameSpace</a></b>(3) or <b><a href="/docs/linux/man/3-pmloadasciinamespace/">pmLoadASCIINameSpace</a></b>(3) more than once.</dd> 
<dt><b>PM_ERR_PMNS</b></dt> 
<dd><i>Problems parsing PMNS definitions</i> <br/> Only occurs when an ASCII namespace is explicitly loaded.</dd> 
<dt><b>PM_ERR_NOPMNS</b></dt> 
<dd><i>PMNS not accessible</i> <br/> Only occurs when an ASCII namespace is explicitly loaded.</dd>
</dl> <h2>PMCD-PMDA ERRORS</h2>
<p>These error codes are used in the interactions between <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) and the PMDAs that provide the performance data.</p>
<dl> 
<dt><b>PM_ERR_PMDANOTREADY</b></dt> 
<dd><i>PMDA is not yet ready to respond to requests</i> <br/> Some PMDAs have long initialization or reset times, and will respond to <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) with this error if they are busy at the moment. This error translates to <b>PM_ERR_AGAIN</b> for the PCP client who made the request to <b>pmcd</b> which caused the initial request to the PMDA. At some later time the PMDA will inform <b>pmcd</b> (see <b>PM_ERR_PMDAREADY</b>) that it is now ready to process requests, and client requests will begin to succeed.</dd> 
<dt><b>PM_ERR_PMDAREADY</b></dt> 
<dd><i>PMDA is now responsive to requests</i> <br/> Used by PMDAs to asynchronously inform <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) that they are now willing to resume processing requests. See also <b>PM_ERR_PMDANOTREADY</b>.</dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5). Values for these variables may be obtained programmatically using the <b><a href="/docs/linux/man/3-pmgetconfig/">pmGetConfig</a></b>(3) function.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b><a href="/docs/linux/man/1-pmerr/">pmerr</a></b>(1), <b><a href="/docs/linux/man/1-pminfo/">pminfo</a></b>(1), <b><a href="/docs/linux/man/1-pmtime/">pmtime</a></b>(1), <b><a href="/docs/linux/man/1-pmstore/">pmstore</a></b>(1), <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmaddprofile/">pmAddProfile</a></b>(3), <b><a href="/docs/linux/man/3-pmdelprofile/">pmDelProfile</a></b>(3), <b><a href="/docs/linux/man/3-pmconvscale/">pmConvScale</a></b>(3), <b><a href="/docs/linux/man/3-pmnewcontext/">pmNewContext</a></b>(3), <b><a href="/docs/linux/man/3-pmdestroycontext/">pmDestroyContext</a></b>(3), <b><a href="/docs/linux/man/3-pmerrstr/">pmErrStr</a></b>(3), <b><a href="/docs/linux/man/3-pmextractvalue/">pmExtractValue</a></b>(3), <b><a href="/docs/linux/man/3-pmfetch/">pmFetch</a></b>(3), <b><a href="/docs/linux/man/3-pmfetcharchive/">pmFetchArchive</a></b>(3), <b><a href="/docs/linux/man/3-pmgetconfig/">pmGetConfig</a></b>(3), <b><a href="/docs/linux/man/3-pmgetindom/">pmGetInDom</a></b>(3), <b><a href="/docs/linux/man/3-pmgetindomarchive/">pmGetInDomArchive</a></b>(3), <b><a href="/docs/linux/man/3-pmloadnamespace/">pmLoadNameSpace</a></b>(3), <b><a href="/docs/linux/man/3-pmlookupindom/">pmLookupInDom</a></b>(3), <b><a href="/docs/linux/man/3-pmlookupindomtext/">pmLookupInDomText</a></b>(3), <b><a href="/docs/linux/man/3-pmlookupname/">pmLookupName</a></b>(3), <b><a href="/docs/linux/man/3-pmlookuptext/">pmLookupText</a></b>(3), <b><a href="/docs/linux/man/3-pmnameindom/">pmNameInDom</a></b>(3), <b><a href="/docs/linux/man/3-pmnameindomarchive/">pmNameInDomArchive</a></b>(3), <b><a href="/docs/linux/man/3-pmsetmode/">pmSetMode</a></b>(3), <b><a href="/docs/linux/man/3-pmstore/">pmStore</a></b>(3), <b><a href="/docs/linux/man/3-pmtimeconnect/">pmTimeConnect</a></b>(3), <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5), <b><a href="/docs/linux/man/5-pcp-env/">pcp.env</a></b>(5) and <b><a href="/docs/linux/man/5-pmns/">PMNS</a></b>(5).</p>
