---
title: "pmdaattribute(3)"
name: "pmdaattribute"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmdaattribute/"
description: "pmdaAttribute – informs a PMDA about client connection attributes"
---

<p><b>pmdaAttribute</b> - informs a PMDA about client connection attributes</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b> <br/> #include &lt;pcp/pmda.h&gt;</p>
<p>int pmdaAttribute(int <i>context</i>, <br/> int <i>key</i>, char *<i>value</i>, int <i>length</i>, pmdaExt *<i>pmda</i>); <br/>
</p>
<p>cc ... -lpcp_pmda -lpcp</p> <h2>DESCRIPTION</h2>
<p>As part of the Performance Metrics Domain Agent (PMDA) API (see <b><a href="/docs/linux/man/3-pmda/">PMDA</a></b>(3)), <b>pmdaAttribute</b> is the generic callback for responding to client connection attributes. These attributes include client credential information, such as user ID and group ID.</p>
<p>A PMDA that supports connection attributes will provide a private <b>pmdaAttribute</b> callback by assignment to <i>version.six.attribute</i> of the <i>pmdaInterface</i> structure, and implement custom logic for any of the attribute <i>key</i>-<i>value</i> pairs of interest to it.</p>
<p>All attributes are associated with a specific client context, and these can be uniquely identified using the <i>ctx</i> first argument. The PMDA should track client connections, and disconnections using the <b>pmdaSetEndContextCallBack</b>(3) interface, as a result. The <b><a href="/docs/linux/man/3-pmdagetcontext/">pmdaGetContext</a></b>(3) interface may be particularly helpful also.</p>
<p>All attributes are passed as <i>key</i>-<i>value</i> pairs and the <i>value</i> is always passed as a null-terminated string of given <i>length</i>. This includes numeric attributes like the user ID.</p>
<p>The most commonly used attributes would be PCP_ATTR_USERID and PCP_ATTR_GROUPID but others may also be optionally passed (such as PCP_ATTR_USERNAME) if they are available. Some attributes will be consumed by <b>pmcd</b> and never through passed to PMDAs, such as PCP_ATTR_PASSWORD. A complete list of all possible attributes can be found in the headers listed above, all are prefixed by PCP_ATTR.</p> <h2>CAVEAT</h2>
<p>The PMDA must be using <b>PMDA_INTERFACE_6</b> or later, as specified in the call to <b><a href="/docs/linux/man/3-pmdadso/">pmdaDSO</a></b>(3) or <b><a href="/docs/linux/man/3-pmdadaemon/">pmdaDaemon</a></b>(3).</p> <h2>DIAGNOSTICS</h2>
<p><b>pmdaAttribute</b> should return either zero on success, or a negative return code to indicate an error in handling the attribute. This return code cannot be used to indicate a client should be disallowed access - such functionality must be performed by the agent in response to callbacks for the client in question (using PM_ERR_PERMISSION for those specific callbacks, for that specific client. In other words, errors will be be passed to PMCD but there is no guarantee made that the error will be return to the client and result in termination of the client, for example.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmda/">PMDA</a></b>(3), <b><a href="/docs/linux/man/3-pmdadaemon/">pmdaDaemon</a></b>(3), <b><a href="/docs/linux/man/3-pmdadso/">pmdaDSO</a></b>(3), <b>pmdaMain</b>(3) and <b><a href="/docs/linux/man/3-pmdagetcontext/">pmdaGetContext</a></b>(3).</p>
