---
title: "pmgetarchivelabel(3)"
name: "pmgetarchivelabel"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmgetarchivelabel/"
description: "pmGetArchiveLabel – fetch the label record from a set of performance metrics archives"
---

<p><b>pmGetArchiveLabel</b> - fetch the label record from a set of performance metrics archives</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b></p>
<p>int pmGetArchiveLabel(pmLogLabel *<i>lp</i>);</p>
<p>cc ... -lpcp</p> <h2>DESCRIPTION</h2>
<p>Within the framework of the Performance Co-Pilot (PCP), archives of performance metrics values may be accumulated and saved using the program <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1) and the <b><a href="/docs/linux/man/3-logimport/">LOGIMPORT</a></b>(3) programming interface.</p>
<p>The routines <b>pmGetArchiveLabel</b> may be used to fetch the label record from a set of archives that has already been opened using <b><a href="/docs/linux/man/3-pmnewcontext/">pmNewContext</a></b>(3), or <b><a href="/docs/linux/man/3-pmdupcontext/">pmDupContext</a></b>(3), and thereby associated with the current Performance Metrics Application Programming Interface (PMAPI) context.</p>
<p>The result returned via the pointer <i>lp</i> is a structure that must be pre-allocated by the caller and has the following format (defined in <b>pmapi.h</b>).</p>

<pre>typedef struct {
  int        magic;       /* PM_LOG_MAGIC | archive format version no. */
  pid_t      pid;         /* PID of logger */
  struct timespec start;  /* start of this archive */
  char       hostname[PM_MAX_HOSTNAMELEN];   /* collection host full name */
  char       timezone[PM_MAX_TIMEZONELEN];   /* generic, squashed $TZ */
  char       zoneinfo[PM_MAX_ZONEINFOLEN];   /* local platform $TZ */
} pmLogLabel;</pre><p><b>pmGetArchiveLabel</b> can be used with either version 2 or version 3 archives, however some mapping may be required with the older version 2 archives, e.g. the <i>start</i> time only has microsecond resolution and the <i>zoneinfo</i> field is not present. For detailed information about the archive on-disk format, refer to <b>LOGARCHIVE</b>(5).</p>
<p>For an application using <b>pmGetArchiveLabel</b>, the most useful information from the archive label is likely to be in the fields <i>start</i>, <i>hostname</i>, <i>timezone</i>, and <i>zoneinfo</i>.</p>
<p>The <i>zoneinfo</i> field contains the most detailed timezone information available, and should be used if present (non-zero length string). It will only not be present in the case of version 2 archives - this is a new field added as part of the version 3 format. The <i>timezone</i> field will always be present, however it is the 'squashed' timezone value and in certain situations is not the most accurate timezone.</p>
<p>For older applications using <b>pmGetArchiveLabel</b>, the most useful information from the archive label is likely to be in the fields <i>ll_start</i>, <i>ll_hostname</i> or <i>ll_tz</i>. Note that the size of the <i>ll_hostname</i> field is <i>PM_LOG_MAXHOSTLEN</i> (64 bytes) which is less than <b>MAXHOSTNAMELEN</b> (see <b><a href="/docs/linux/man/3-gethostbyname/">gethostbyname</a></b>(3)) on some platforms. These semantics are necessary to retain backwards compatibility with the PCP archive file format.</p>
<p><b>pmGetArchiveLabel</b> return zero for success.</p> <h2>COMPATIBILITY</h2>
<p>Prior to PCP 7.0 and <i>libpcp.so.4</i> the <i>pmLogLabel</i> structure was somewhat different. To support PMAPI transition, the old interface and semantics can be used if applications are linked with <i>libpcp.so.3</i> or recompiled with <b>-DPMAPI_VERSION=2</b>.</p>
<p>For a time in PCP 6.x there was a routine with the same semantics as the current <b>pmGetArchiveLabel</b> called <b>pmGetHighResArchiveLabel</b> and a structure with same definition as <i>pmLogLabel</i> called <i>pmHighResLogLabel</i> although these are now deprecated and compile-time support for <b>pmGetHighResArchiveLabel</b> and <i>pmHighResLogLabel</i> will be removed in a future release.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>PM_ERR_NOCONTEXT</b></dt> 
<dd>the current PMAPI context is either invalid, or not associated with a set of archives</dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5). Values for these variables may be obtained programmatically using the <b><a href="/docs/linux/man/3-pmgetconfig/">pmGetConfig</a></b>(3) function.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1), <b><a href="/docs/linux/man/3-logimport/">LOGIMPORT</a></b>(3), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmdupcontext/">pmDupContext</a></b>(3), <b><a href="/docs/linux/man/3-pmgetconfig/">pmGetConfig</a></b>(3), <b><a href="/docs/linux/man/3-pmnewcontext/">pmNewContext</a></b>(3), <b>LOGARCHIVE</b>(5), <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5) and <b><a href="/docs/linux/man/5-pcp-env/">pcp.env</a></b>(5).</p>
