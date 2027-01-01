---
title: "pmErrStr_r(3)"
name: "pmerrstr_r"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmerrstr_r/"
description: "pmErrStr, pmErrStr_r – convert a PMAPI error code into a string"
---

<p><b>pmErrStr</b>, <b>pmErrStr_r</b> - convert a PMAPI error code into a string</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b></p>
<p>const char *pmErrStr(int <i>code</i>); <br/> char *pmErrStr_r(int <i>code</i>, char *<i>buf</i>, int <i>buflen</i>);</p>
<p>cc ... -lpcp</p> <h2>DESCRIPTION</h2>
<p>Translate an error code into a text string, suitable for generating a diagnostic message. The <b>pmErrStr_r</b> function does the same, but stores the result in a user-supplied buffer <i>buf</i> of length <i>buflen</i>, which should have room for at least <b>PM_MAXERRMSGLEN</b> bytes.</p>
<p>By convention, all error codes are negative. The small values are assumed to be negated versions of the Unix error codes as defined in <b>&lt;errno.h&gt;</b> and the strings returned are as per <b><a href="/docs/linux/man/3-strerror/">strerror</a></b>(3). The larger, negative error codes are Performance Metrics Application Programming Interface (PMAPI) error conditions and <b><a href="/docs/linux/man/3-pmerrstr/">pmErrStr</a></b>(3) returns an appropriate PMAPI error string, as determined by <i>code</i>.</p> <h2>NOTES</h2>
<p><b>pmErrStr</b> returns a pointer to a static buffer, so the returned value is only valid until the next call to <b>pmErrStr</b> and hence is not thread-safe. Multi-threaded applications should use <b>pmErrStr_r</b> instead.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pmerr/">pmerr</a></b>(1), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3) and <b><a href="/docs/linux/man/3-perror/">perror</a></b>(3).</p>
