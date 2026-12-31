---
title: "pmiaddinstance(3)"
name: "pmiaddinstance"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmiaddinstance/"
description: "pmiAddInstance – add an element to an instance domain in a LOGIMPORT context"
---

<p><b>pmiAddInstance</b> - add an element to an instance domain in a LOGIMPORT context</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b> <br/> #include &lt;pcp/import.h&gt;</p>
<p>int pmiAddInstance(pmInDom <i>indom</i>, <br/> const char *<i>instance</i>, int <i>inst</i>); <br/>
</p>
<p>cc ... -lpcp_import -lpcp</p> <h2>Perl SYNOPSIS</h2>
<p><b>use PCP::LogImport;</b></p>
<p>pmiAddInstance($<i>indom</i>, $<i>instance</i>, $<i>inst</i>);</p> <h2>Python SYNOPSIS</h2>
<p><b>from pcp import pmi</b></p>
<p>log.pmiAddInstance(<i>indom</i>, <i>instance</i>, <i>instid</i>)</p> <h2>DESCRIPTION</h2>
<p>As part of the Performance Co-Pilot Log Import API (see <b><a href="/docs/linux/man/3-logimport/">LOGIMPORT</a></b>(3)), <b>pmiAddInstance</b> adds a new element to the instance domain identified by <i>indom</i>.</p>
<p><i>indom</i> would normally be constructed using the <b>pmInDom_build</b> macro, e.g. pmInDom_build(PMI_DOMAIN,0) for the first instance domain in the Performance Metrics Domain PMI_DOMAIN (which is the default for all meta data created by the LOGIMPORT library).</p>
<p>The new instance must have both an external name (<i>instance</i>) and an internal instance identifier (<i>inst</i>) that is unique across all instances in the <i>indom</i> instance domain. There is a special ``uniqueness rule'' for <i>instance</i> that is imposed by <b><a href="/docs/linux/man/3-pmlookupindom/">pmLookupInDom</a></b>(3), namely that the external instance name must be unique in the leading non-space characters, e.g. the instance names ``foo'' and ``foo bar'' are considered the same by this rule and not allowed in the same instance domain, but ``foo'' and ``foobar'' would be allowed.</p>
<p>Once defined, the external instance name can be used in calls to <b><a href="/docs/linux/man/3-pmigethandle/">pmiGetHandle</a></b>(3) and/or <b><a href="/docs/linux/man/3-pmiputvalue/">pmiPutValue</a></b>(3) with the name of a metric defined over the same instance domain.</p> <h2>DIAGNOSTICS</h2>
<p><b>pmiAddInstance</b> returns zero on success else a negative value that can be turned into an error message by calling <b><a href="/docs/linux/man/3-pmierrstr/">pmiErrStr</a></b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-logimport/">LOGIMPORT</a></b>(3), <b><a href="/docs/linux/man/3-pmiaddmetric/">pmiAddMetric</a></b>(3), <b><a href="/docs/linux/man/3-pmierrstr/">pmiErrStr</a></b>(3), <b><a href="/docs/linux/man/3-pmigethandle/">pmiGetHandle</a></b>(3), <b><a href="/docs/linux/man/3-pmiputvalue/">pmiPutValue</a></b>(3), <b>pmiPutText</b>(3), <b>pmiPutLabel</b>(3) and <b><a href="/docs/linux/man/3-pmlookupindom/">pmLookupInDom</a></b>(3).</p>
