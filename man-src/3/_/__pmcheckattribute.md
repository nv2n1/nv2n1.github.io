---
title: "__pmCheckAttribute(3)"
name: "__pmcheckattribute"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__pmcheckattribute/"
description: "__pmCheckAttribute – check value for a client connection attribute"
---

<p><b>__pmCheckAttribute</b> - check value for a client connection attribute</p> <h2>C SYNOPSIS</h2>
<p><b>#include &quot;pmapi.h&quot;</b> <br/> #include &quot;libpcp.h&quot;</p>
<p>int __pmCheckAttribute(__pmAttrKey <i>attr</i>, <br/> const char *<i>value</i>); <br/>
</p>
<p>cc ... -lpcp</p> <h2>CAVEAT</h2>
<p>This documentation is intended for internal Performance Co-Pilot (PCP) developer use.</p>
<p>These interfaces are not part of the PCP APIs that are guaranteed to remain fixed across releases, and they may not work, or may provide different semantics at some point in the future.</p> <h2>DESCRIPTION</h2>
<p>Connection attributes are exchanged between <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) and PCP client tools at the start of the protocol exchange. They provide optional information relating to an individual connection, such as the name of a specific container that is under analysis by the client.</p>
<p><b>__pmCheckAttribute</b> verifies that the given attribute <i>attr</i> follows the expected syntax for that type of attribute. This assists with the prevention of malicious content being accepted by <b>pmcd</b> as these attributes may subsequently be used in parsers or carried into structured output such as JSON format.</p> <h2>RETURN VALUES</h2>
<p>When presented with an unrecognised attribute or an invalid <i>value</i> for the specified attribute, <b>__pmCheckAttribute</b> returns a negative value suitable for reporting with <b><a href="/docs/linux/man/3-pmerrstr/">pmErrStr</a></b>(3). Otherwise the return value is zero indicating success.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pmdbg/">pmdbg</a></b>(1), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3) and <b><a href="/docs/linux/man/3-pmerrstr/">pmErrStr</a></b>(3).</p>
