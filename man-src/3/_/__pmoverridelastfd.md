---
title: "__pmOverrideLastFd(3)"
name: "__pmoverridelastfd"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__pmoverridelastfd/"
description: "__pmOverrideLastFd, __pmPrintIPC, __pmResetIPC – IPC version infrastructure support"
---

<p><b>__pmOverrideLastFd</b>, <b>__pmPrintIPC</b>, <b>__pmResetIPC</b> - IPC version infrastructure support</p> <h2>C SYNOPSIS</h2>
<p><b>#include &quot;pmapi.h&quot;</b> <br/> #include &quot;libpcp.h&quot;</p>
<p>void __pmOverrideLastFd(int <i>fd</i>); <br/> void __pmPrintIPC(void); <br/> void __pmResetIPC(int <i>fd</i>);</p>
<p>cc ... -lpcp</p> <h2>CAVEAT</h2>
<p>This documentation is intended for internal Performance Co-Pilot (PCP) developer use.</p>
<p>These interfaces are not part of the PCP APIs that are guaranteed to remain fixed across releases, and they may not work, or may provide different semantics at some point in the future.</p> <h2>DESCRIPTION</h2>
<p>IPC channels throughout the distributed PCP framework are affected by the PCP 2.0 (and later) PDU changes. These functions are the interface to the libpcp IPC connection management global data. This data consists of a hash table of __pmIPC structures (indexed by file descriptor) and a cached, most-recently-used file descriptor.</p>
<p>The <b>__pmOverrideLastFd</b> is an escape mechanism for use in those situations where the last PDU fetch did not go through the usual channels (i.e. __pmGetPDU), so as to ensure that the cached file descriptor is the correct file descriptor for the PDU which is currently being processed. This will typically be used for archive PDU processing or where version information is not available for a given file descriptor (e.g. immediately prior to a PDU version exchange).</p>
<p><b>__pmPrintIPC</b> is a useful debugging routine for displaying a table mapping all currently registered file descriptors to their associated PDU version numbers. Unused entries in this table should display the value zero in the version column.</p>
<p><b>__pmResetIPC</b> resets the version information associated with the given file descriptor to some known (invalid) number. Subsequent lookups on this file descriptor will return an UNKNOWN_VERSION embedded within the __pmIPC structure.</p> <h2>DIAGNOSTICS</h2>
<p>A negative return value from <b>__pmOverrideLastFd</b> indicates that the file descriptor argument is not registered in the hash table. This typically indicates closure of an IPC channel, so PM_ERR_IPC is returned if this is the case.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3)</p>
