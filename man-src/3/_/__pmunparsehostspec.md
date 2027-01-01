---
title: "__pmUnparseHostSpec(3)"
name: "__pmunparsehostspec"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__pmunparsehostspec/"
description: "__pmParseHostSpec, __pmUnparseHostSpec, __pmFreeHostSpec – uniform host specification parser"
---

<p><b>__pmParseHostSpec</b>, <b>__pmUnparseHostSpec</b>, <b>__pmFreeHostSpec</b> - uniform host specification parser</p> <h2>C SYNOPSIS</h2>
<p><b>#include &quot;pmapi.h&quot;</b> <br/> #include &quot;libpcp.h&quot;</p>
<p>int __pmParseHostSpec(const char *<i>string</i>, <br/> __pmHostSpec **<i>hostsp</i>, int *<i>count</i>, char **<i>errmsg</i>); <br/> <br/> int __pmUnparseHostSpec(__pmHostSpec *<i>hosts</i>, <br/> int <i>count</i>, char *<i>string</i>, size_t <i>size</i>); <br/> <br/> void __pmFreeHostSpec(__pmHostSpec *<i>hosts</i>, int <i>count</i>);</p>
<p>cc ... -lpcp</p> <h2>CAVEAT</h2>
<p>This documentation is intended for internal Performance Co-Pilot (PCP) developer use.</p>
<p>These interfaces are not part of the PCP APIs that are guaranteed to remain fixed across releases, and they may not work, or may provide different semantics at some point in the future.</p> <h2>DESCRIPTION</h2>
<p><b>__pmParseHostSpec</b> accepts a <b>string</b> specifying the location of a PCP performance metric collector daemon. The syntax of the various formats of this <b>string</b> is described in <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1) where several examples are also presented.</p>
<p>The syntax allows the initial <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) hostname to be optionally followed by a list of port numbers, which will be tried in order when connecting to <b>pmcd</b> on that host. The list of port numbers is separated from the hostname using a colon, and each port in the list is comma-separated.</p>
<p>In addition, one or more optional <b><a href="/docs/linux/man/1-pmproxy/">pmproxy</a></b>(1) hosts can be specified (currently, only one proxy host is supported by the PCP protocols). These are separated from each other and from the <b>pmcd</b> component using the @ character. These may also be followed by an optional port list, using the same comma-separated syntax as before.</p>
<p><b>__pmParseHostSpec</b> takes a null-terminated host specification <b>string</b> and returns an array of <b>__pmHostSpec</b> structures, where the array has <b>count</b> entries.</p>
<p>These <b>__pmHostSpec</b> structures that are returned via <b>hostsp</b> represent each individual host in the specification <b>string</b> and has the following declaration:</p>

<pre>    typedef struct {
        char    *name;       /* hostname (always valid) */
        int     *ports;      /* array of host port numbers */
        int     nports;      /* number of ports in host port array */
    } __pmHostSpec;</pre>
<p><b>__pmUnparseHostSpec</b> performs the inverse operation, creating a <b>string</b> representation from a number of <b>hosts</b> structures. Where the <b>count</b> of structures indicated by <b>hosts</b> is greater than one, the proxy syntax is used to indicate a chain of proxied hosts. The size of the supplied <b>string</b> buffer must be provided by the caller using the <b>size</b> parameter.</p> <h2>RETURN VALUE</h2>
<p>If the given <b>string</b> is successfully parsed <b>__pmParseHostSpec</b> returns zero. In this case the dynamic storage allocated by <b>__pmParseHostSpec</b> can be released by calling <b>__pmFreeHostSpec</b> using the address returned from <b>__pmParseHostSpec</b> via <b>hosts</b>.</p>
<p><b>__pmParseHostSpec</b> returns <b>PM_ERR_GENERIC</b> and a dynamically allocated error message string in <b>errmsg</b>, if the given <b>string</b> does not parse, and the user-supplied <b>errmsg</b> pointer is non-null. Be sure to <b><a href="/docs/linux/man/3-free/">free</a></b>(3) the error message string in this situation.</p>
<p>In the case of an error, <b>hosts</b> is undefined. In the case of success, <b>errmsg</b> is undefined.</p>
<p>On success <b>__pmUnparseHostSpec</b> returns a positive value indicating the number of characters written into the supplied buffer. However, if the supplied buffer was too small, a negative status code of <b>-E2BIG</b> is returned.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b><a href="/docs/linux/man/1-pmproxy/">pmproxy</a></b>(1), <b><a href="/docs/linux/man/1-pmchart/">pmchart</a></b>(1), <b>__pmParseHostAttrsSpec</b>(3), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3) and <b><a href="/docs/linux/man/3-pmnewcontext/">pmNewContext</a></b>(3).</p>
