---
title: "__pmUnparseHostAttrsSpec(3)"
name: "__pmunparsehostattrsspec"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__pmunparsehostattrsspec/"
description: "__pmParseHostAttrsSpec, __pmUnparseHostAttrsSpec, __pmFreeHostAttrsSpec, __pmFreeAttrsSpec – host and attributes specification parser"
---

<p><b>__pmParseHostAttrsSpec</b>, <b>__pmUnparseHostAttrsSpec</b>, <b>__pmFreeHostAttrsSpec</b>, <b>__pmFreeAttrsSpec</b> - host and attributes specification parser</p> <h2>C SYNOPSIS</h2>
<p><b>#include &quot;pmapi.h&quot;</b> <br/> #include &quot;libpcp.h&quot;</p>
<p>int __pmParseHostAttrsSpec(const char *<i>string</i>, <br/> __pmHostSpec **<i>hostsp</i>, int *<i>count</i>, __pmHashCtl *<i>attrs</i>, char **<i>errmsg</i>); <br/> <br/> int __pmUnparseHostAttrsSpec(__pmHostSpec *<i>hostsp</i>, <br/> int *<i>count</i>, __pmHashCtl *<i>attrs</i>, char *<i>string</i>, size_t <i>size</i>); <br/> <br/> void __pmFreeHostAttrsSpec(__pmHostSpec *<i>hosts</i>, <br/> int <i>count</i>, __pmHashCtl *<i>attrs</i>); <br/> <br/> void __pmFreeAttrsSpec(__pmHashCtl *<i>attrs</i>);</p>
<p>cc ... -lpcp</p> <h2>CAVEAT</h2>
<p>This documentation is intended for internal Performance Co-Pilot (PCP) developer use.</p>
<p>These interfaces are not part of the PCP APIs that are guaranteed to remain fixed across releases, and they may not work, or may provide different semantics at some point in the future.</p> <h2>DESCRIPTION</h2>
<p><b>__pmParseHostAttrsSpec</b> accepts a <b>string</b> specifying the location of a PCP performance metric collector daemon, and any attributes that should be associated with the connection to that daemon.</p>
<p>The syntax allows the optional specification of a protocol (native PCP protocol, encrypted PCP protocol or unix domain socket protocol).</p>
<p>If the specified protocol is native PCP protocol, or encrypted PCP protocol, an initial <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) hostname with optional port numbers and optional proxy host, and optional attributes which are to be associated with the connection may be specified. Some examples follow:</p>

<pre>pcp://nas1.servers.com:44321@firewalls.r.us?compress
pcps://nas1.servers.com?user=otto&amp;pass=blotto&amp;compress
</pre><p>If the specified protocol is a unix domain socket protocol, the path to the socket in the local file system may be specified along with optional attributes which are to be associated with the connection. For example:</p>

<pre>unix://$PCP_RUN_DIR/pmcd.socket:?compress
local://my/local/pmcd.socket:?user=otto&amp;pass=blotto&amp;compress
</pre><p>If the optional protocol component is not specified, then the default setting will be used - which is the native PCP binary protocol. However, this can still be overwritten via the environment as described in <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1). If the protocol prefix is specified, it must be one of either &quot;pcp://&quot; (clear), &quot;pcps://&quot; (secure, encrypted), &quot;unix://&quot; (authenticated local) or &quot;local://&quot; (&quot;unix://&quot; then &quot;pcp://&quot;).</p>
<p>The path specified for the &quot;unix://&quot; and &quot;local://&quot; protocols will always be interpreted as an absolute path name. For example, the following are all interpreted identically as <i>$PCP_RUN_DIR/pmcd.socket</i>.</p>

<pre>unix://$PCP_RUN_DIR/pmcd.socket
unix:/$PCP_RUN_DIR/pmcd.socket
unix:$PCP_RUN_DIR/pmcd.socket
</pre><p>Refer to <b>__pmParseHostSpec</b>(3) for further details of the host and proxy host components.</p>
<p>If any optional connection attributes are to be specified, these are separated from the hostname component via the '?' character. Each attribute is separated by the '&amp;' character, and each can be either a simple attribute flag (such as &quot;compress&quot;) or a name=value pair (such as &quot;username=fred&quot;).</p>
<p><b>__pmParseHostAttrsSpec</b> takes a null-terminated host-and-attributes specification <b>string</b> and returns an array of <b>__pmHostSpec</b> structures, where the array has <b>count</b> entries, and an <b>attrs</b> hash table containing any attributes (including the optional protocol, if it was specified).</p>
<p>Full details of the <b>__pmHostSpec</b> structures are provided in <b>__pmParseHostSpec</b>(3).</p>
<p>The <b>__pmHashCtl</b> structure that is filled out on return via <b>attributes</b>, represents each individual attribute in the specification <b>string</b> with any associated value. It should be considered an opaque structure and should be zeroed beforehand.</p>
<p>The returned hash table control structure can be iterated using one of the supplied iteration mechanisms - <b>__pmHashWalkCB</b> (a callback-based mechanism) or <b>__pmHashWalk</b> (a simple procedural mechanism). These provide access to the individual hash nodes, as <b>__pmHashNode</b> entries, which provide access to decoded attributes and their (optional) values.</p>

<pre>    typedef struct __pmHashNode {
        __pmHashNode    *next;    /* next node in hash bucket (internal) */
        unsigned int    key;      /* key identifying particular attribute */
        void            *data;    /* attributes value (optional, string) */
    } __pmHashNode;</pre>
<p>There are a set number of valid attributes, however these may be extended in future releases as new connection parameters become needed. These can be identified via the PCP_ATTR_* macros in the PCP header files.</p>
<p><b>__pmUnparseHostSpec</b> performs the inverse operation, creating a <b>string</b> representation from <b>hosts</b> and <b>attributes</b> structures. The size of the supplied <b>string</b> buffer must be provided by the caller using the <b>size</b> parameter.</p> <h2>RETURN VALUE</h2>
<p>If the given <b>string</b> is successfully parsed <b>__pmParseHostAttrsSpec</b> returns zero. In this case the dynamic storage allocated by <b>__pmParseHostAttrsSpec</b> can be released by calling <b>__pmFreeHostAttrsSpec</b> using the addresses returned from <b>__pmParseHostAttrsSpec</b></p>
<p>Alternatively, the <b>hosts</b> and <b>attributes</b> memory can be freed separately, using <b>__pmFreeHostSpec</b>(3) and <b>__pmFreeAttrsSpec</b>.</p>
<p><b>__pmParseHostAttrsSpec</b> returns <b>PM_ERR_GENERIC</b> and a dynamically allocated error message string in <b>errmsg</b>, if the given <b>string</b> does not parse, and the user-supplied <b>errmsg</b> pointer is non-null. Be sure to <b><a href="/docs/linux/man/3-free/">free</a></b>(3) the error message string in this situation.</p>
<p>In the case of an error, both <b>hosts</b> and <b>attributes</b> are undefined. In the case of success, <b>errmsg</b> is undefined.</p>
<p>On success <b>__pmUnparseHostAttrsSpec</b> returns a positive value indicating the number of characters written into the supplied buffer. However, if the supplied buffer was too small, a negative status code of <b>-E2BIG</b> will be returned.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b><a href="/docs/linux/man/1-pmproxy/">pmproxy</a></b>(1), <b><a href="/docs/linux/man/1-pmchart/">pmchart</a></b>(1), <b>__pmParseHostSpec</b>(3), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3) and <b><a href="/docs/linux/man/3-pmnewcontext/">pmNewContext</a></b>(3).</p>
