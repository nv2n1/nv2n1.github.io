---
title: "__pmLogMetaTypeStr_r(3)"
name: "__pmlogmetatypestr_r"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__pmlogmetatypestr_r/"
description: "__pmLogMetaTypeStr, __pmLogMetaTypeStr_r – convert an archive metadata record type into a string"
---

<p><b>__pmLogMetaTypeStr</b>, <b>__pmLogMetaTypeStr_r</b> - convert an archive metadata record type into a string</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b> <br/> #include &lt;pcp/libpcp.h&gt;</p>
<p>const char *__pmLogMetaTypeStr(int <i>type</i>); <br/> char *__pmLogMetaTypeStr_r(int <i>type</i>, char *<i>buf</i>, int <i>buflen</i>);</p>
<p>cc ... -lpcp</p> <h2>CAVEAT</h2>
<p>This documentation is intended for internal Performance Co-Pilot (PCP) developer use.</p>
<p>These interfaces are not part of the PCP APIs that are guaranteed to remain fixed across releases, and they may not work, or may provide different semantics at some point in the future.</p> <h2>DESCRIPTION</h2>
<p>Given a numeric archive metadata record type (<i>type</i>), <b>__pmLogMetaTypeStr</b> produces the ASCII name of that record type, else <b>UNKNOWN</b> if <i>type</i> is not a valid record type. <b>__pmLogMetaTypeStr_r</b> function does the same, but stores the result in a user-supplied buffer <i>buf</i> of length <i>buflen</i>, which should have room for at least 17 bytes.</p>
<p>Examples are <b>DESC</b> (for <i>type</i> equals <b>1</b>), <b>INDOM_V2</b> (for <i>type</i> equals <b>2</b>), etc.</p> <h2>NOTES</h2>
<p>Both of these functions are safe to call from threaded contexts.</p>
