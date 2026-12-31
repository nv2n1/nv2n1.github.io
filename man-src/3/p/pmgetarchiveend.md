---
title: "pmgetarchiveend(3)"
name: "pmgetarchiveend"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmgetarchiveend/"
description: "pmGetArchiveEnd – locate logical end of file for a set of archives"
---

<p><b>pmGetArchiveEnd</b> - locate logical end of file for a set of archives</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b></p>
<p>int pmGetArchiveEnd(struct timespec *<i>tp</i>);</p>
<p>cc ... -lpcp</p> <h2>DESCRIPTION</h2>
<p>Assuming the current PMAPI context is associated with a set of archives, <b>pmGetArchiveEnd</b> will attempt to find the logical end of file (after the last complete record in the set of archives), and return the last recorded timestamp via <i>tp</i>. This timestamp may be passed to <b><a href="/docs/linux/man/3-pmsetmode/">pmSetMode</a></b>(3) to reliably position the context at the last valid archive record, e.g. in preparation for subsequent reading in reverse chronological order.</p>
<p>For archives that are not concurrently being written, the physical end of file and the logical end of file are co-incident. However if an archive is being written by <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1) at the same time an application is trying to read the archive, the logical end of file may be before the physical end of file due to write buffering that is not aligned with the logical record boundaries.</p>
<p><b>pmGetArchiveEnd</b> return an error less than zero if the context is neither valid, nor associated with a set of archives, or the set of archives is seriously corrupted. Otherwise, the return value is 0 if there has been no change of state since the last call, or 1 if the logical end of file has advanced since the last call.</p>
<p>In the absence of an error, the result returned via <i>tp</i> is well-defined.</p>
<p>Both <b>pmGetArchiveEnd</b> preserve the positioning state of the archive file prior to this function call.</p> <h2>COMPATIBILITY</h2>
<p>Prior to PCP 7.0 and <i>libpcp.so.4</i> the <i>tp</i> argument was a struct timeval. To support PMAPI transition, the old interface and semantics can be used if applications are linked with <i>libpcp.so.3</i> or recompiled with <b>-DPMAPI_VERSION=2</b>.</p>
<p>For a time in PCP 6.x there was a routine with the same semantics as the current <b>pmGetArchiveEnd</b> called <b>pmGetHighResArchiveEnd</b>, although this is now deprecated and compile-time support for <b>pmGetHighResArchiveEnd</b> will be removed in a future release.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>PM_ERR_NOCONTEXT</b></dt> 
<dd>the current PMAPI context is either invalid, or not associated with a set of archives</dd> 
<dt><b>PM_ERR_LOGREC</b></dt> 
<dd>the set of archives is sufficiently damaged, that not a single valid record can be found</dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5). Values for these variables may be obtained programmatically using the <b><a href="/docs/linux/man/3-pmgetconfig/">pmGetConfig</a></b>(3) function.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmfetch/">pmFetch</a></b>(3), <b><a href="/docs/linux/man/3-pmfetcharchive/">pmFetchArchive</a></b>(3), <b><a href="/docs/linux/man/3-pmgetarchivelabel/">pmGetArchiveLabel</a></b>(3), <b><a href="/docs/linux/man/3-pmgetconfig/">pmGetConfig</a></b>(3), <b><a href="/docs/linux/man/3-pmsetmode/">pmSetMode</a></b>(3), <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5) and <b><a href="/docs/linux/man/5-pcp-env/">pcp.env</a></b>(5).</p>
