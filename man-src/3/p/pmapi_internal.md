---
title: "PMAPI_INTERNAL(3)"
name: "pmapi_internal"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmapi_internal/"
description: "PMAPI_INTERNAL – internal details for the Performance Metrics Application Programming Interface"
---

<p><b>PMAPI_INTERNAL</b> - internal details for the Performance Metrics Application Programming Interface</p> <h2>C SYNOPSIS</h2>
<p><b>#include &quot;pmapi.h&quot;</b> <br/> #include &quot;libpcp.h&quot;</p>
<p> ... assorted routines ...</p>
<p>cc ... -lpcp</p> <h2>CAVEAT</h2>
<p>This documentation is intended for internal Performance Co-Pilot (PCP) developer use.</p>
<p>These interfaces are not part of the PCP APIs that are guaranteed to remain fixed across releases, and they may not work, or may provide different semantics at some point in the future.</p> <h2>DESCRIPTION</h2>
<p>Refer to <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3) for general information about the external interfaces defined in &lt;pcp/pmapi.h&gt;. The interfaces described here assume that context.</p> <h2>MULTI-THREADED APPLICATIONS</h2>
<p>The following groups of internal functions and services in <b>libpcp</b> are restricted to being called from a single-thread, and this is enforced by returning <b>PM_ERR_THREAD</b> when an attempt to call the routines in each group from more than one thread is detected.</p>
<dl> 
<dt>1.</dt> 
<dd>The interval timer services use global state with semantics that demand it is only used in the context of a single thread, so <b>__pmAFregister</b>(3), <b>__pmAFunregister</b>(3), <b>__pmAFblock</b>(3), <b>__pmAFunblock</b>(3) and <b>__pmAFisempty</b>(3).</dd> 
<dt>2.</dt> 
<dd>The following access control manipulation routines that are principally intended for single-threaded applications: <b>__pmAccAddOp</b>, <b>__pmAccSaveHosts</b>, <b>__pmAccRestoreHosts</b>, <b>__pmAccFreeSavedHosts</b>, <b>__pmAccAddHost</b>, <b>__pmAccAddClient</b>, <b>__pmAccDelClient</b> and <b>__pmAccDumpHosts</b>.</dd> 
<dt>3.</dt> 
<dd>The following routines that identify <i>pmlogger</i> control ports and are principally intended for single-threaded applications: <b>__pmLogFindPort</b> and <b>__pmLogFindLocalPorts</b>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3).</p>
