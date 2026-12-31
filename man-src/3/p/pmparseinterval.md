---
title: "pmparseinterval(3)"
name: "pmparseinterval"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmparseinterval/"
description: "pmParseInterval – convert interval string to binary time structure"
---

<p><b>pmParseInterval</b> - convert interval string to binary time structure</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b></p>
<p>int pmParseInterval(const char *<i>string</i>, <br/> struct timespec *<i>rslt</i>, char **<i>errmsg</i>); <br/>
</p>
<p>cc ... -lpcp</p> <h2>DESCRIPTION</h2>
<p><b>pmParseInterval</b> parses the argument <i>string</i> specifying an interval of time and fills in the <b>tv_sec</b> and <b>tv_nsec</b> components of the <i>rslt</i> structure to represent that interval (nanosecond precision).</p>
<p>The input <i>string</i> is most commonly the argument following a <b>-t</b> command line option to a PCP application, and the syntax is fully described in <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1).</p> <h2>DIAGNOSTICS</h2>
<p><b>pmParseInterval</b> returns 0 and <i>errmsg</i> is undefined if the parsing is successful.</p>
<p>If the given <i>string</i> does not conform to the required syntax <b>pmParseInterval</b> returns -1 and a dynamically allocated error message string in <i>errmsg</i>. The error message is terminated with a newline and includes the text of the input <i>string</i> along with an indicator of the position at which the error was detected, e.g. <br/> <br/> <i>4minutes 30mumble</i> <br/> <i> ^ -- unexpected value</i> <br/>
</p>
<p>In the case of an error, the caller is responsible for calling <b><a href="/docs/linux/man/3-free/">free</a></b>(3) to release the space allocated for <i>errmsg</i>.</p> <h2>COMPATIBILITY</h2>
<p>Prior to PCP 7.0 the <i>rslt</i> argument was a struct timeval. To support PMAPI transition, the old interface and semantics can be used if applications are recompiled with <b>-DPMAPI_VERSION=2</b>.</p>
<p>For a time in PCP 6.x there was a routine with the same semantics as the current <b>pmParseInterval</b> called <b>pmParseHighResInterval</b> although this is now deprecated and compile-time support for <b>pmParseHighResInterval</b> will be removed in a future release.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/3-free/">free</a></b>(3), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3) and <b><a href="/docs/linux/man/3-pmparsetimewindow/">pmParseTimeWindow</a></b>(3).</p>
