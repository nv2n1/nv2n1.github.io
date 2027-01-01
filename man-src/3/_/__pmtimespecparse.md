---
title: "__pmtimespecParse(3)"
name: "__pmtimespecparse"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__pmtimespecparse/"
description: "__pmtimevalParse, __pmtimespecParse – parse time point specification"
---

<p><b>__pmtimevalParse</b>, <b>__pmtimespecParse</b> - parse time point specification</p> <h2>C SYNOPSIS</h2>
<p><b>#include &quot;pmapi.h&quot;</b> <br/> #include &quot;libpcp.h&quot;</p>
<p>int __pmtimevalParse(const char *<i>string</i>, <br/> struct timeval *<i>logStart</i>, struct timeval *<i>logEnd</i>, struct timeval *<i>rslt</i>, char **<i>errMsg</i>); <br/> <br/> int __pmtimespecParse(const char *<i>string</i>, <br/> struct timespec *<i>logStart</i>, struct timespec *<i>logEnd</i>, struct timespec *<i>rslt</i>, char **<i>errMsg</i>); <br/>
</p>
<p>cc ... -lpcp</p> <h2>CAVEAT</h2>
<p>This documentation is intended for internal Performance Co-Pilot (PCP) developer use.</p>
<p>These interfaces are not part of the PCP APIs that are guaranteed to remain fixed across releases, and they may not work, or may provide different semantics at some point in the future.</p> <h2>DESCRIPTION</h2>
<p><b>__pmtimevalParse</b> and <b>__pmtimespecParse</b> are designed to encapsulate the interpretation of a time point specification in command line switches for use by the PCP client tools.</p>
<p>These functions expects to be called with the time point specification as <b>string</b>. If the tool is running against PCP archive(s), you also need to supply the start time of the first (only) archive as <b>logStart</b>, and the end of the last (only) archive as <b>logEnd</b>. See <b><a href="/docs/linux/man/3-pmgetarchivelabel/">pmGetArchiveLabel</a></b>(3) and <b><a href="/docs/linux/man/3-pmgetarchiveend/">pmGetArchiveEnd</a></b>(3) for how to obtain values for these parameters. If the tool is running against a live feed of performance data, <b>logStart</b> should be the current time (but could be aligned on the next second for example), while <b>logEnd</b> should have its tv_sec component set to PM_MAX_TIME_T.</p>
<p>The <b>rslt</b> structure must be allocated before either calling <b>__pmtimevalParse</b> or <b>__pmtimespecParse</b>.</p>
<p>You also need to set the current PCP reporting time zone to correctly reflect the -z and -Z command line parameters before calling <b>__pmtimevalParse</b> or <b>__pmtimespecParse</b>. See <b><a href="/docs/linux/man/3-pmusezone/">pmUseZone</a></b>(3) and friends for information on how this is done.</p>
<p>If the conversion is successful, both <b>__pmtimevalParse</b> and <b>__pmtimespecParse</b> return 0, and fill in <b>rslt</b> with the time value defined by the input parameters. If the argument strings could not be parsed, it returns -1 and a dynamically allocated error message string in <b>errMsg</b>. Be sure to <b><a href="/docs/linux/man/3-free/">free</a></b>(3) this error message string.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b>__pmParseCtime</b>(3), <b>__pmtimespecConvert</b>(3), <b>__pmtimevalConvert</b>(3), <b><a href="/docs/linux/man/3-pmgetarchiveend/">pmGetArchiveEnd</a></b>(3), <b><a href="/docs/linux/man/3-pmgetarchivelabel/">pmGetArchiveLabel</a></b>(3), <b><a href="/docs/linux/man/3-pmnewcontextzone/">pmNewContextZone</a></b>(3), <b><a href="/docs/linux/man/3-pmnewzone/">pmNewZone</a></b>(3), <b><a href="/docs/linux/man/3-pmparseinterval/">pmParseInterval</a></b>(3), <b><a href="/docs/linux/man/3-pmparsetimewindow/">pmParseTimeWindow</a></b>(3) and <b><a href="/docs/linux/man/3-pmusezone/">pmUseZone</a></b>(3).</p>
