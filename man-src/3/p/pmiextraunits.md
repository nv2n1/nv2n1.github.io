---
title: "pmiExtraUnits(3)"
name: "pmiextraunits"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmiextraunits/"
description: "pmiUnits, pmiExtraUnits, pmiID, pmiInDom – construct core metric data structures"
---

<p><b>pmiUnits</b>, <b>pmiExtraUnits</b>, <b>pmiID</b>, <b>pmiInDom</b> - construct core metric data structures</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b> <br/> #include &lt;pcp/import.h&gt;</p>
<p>pmID pmiID(int <i>domain</i>, int <i>cluster</i>, int <i>item</i>); <br/> pmInDom pmiInDom(int <i>domain</i>, int <i>serial</i>); <br/> pmUnits pmiUnits(int <i>dimSpace</i>, <br/> int <i>dimTime</i>, int <i>dimCount</i>, unsigned int <i>scaleSpace</i>, unsigned int <i>scaleTime</i>, unsigned int <i>scaleCount</i>); <br/> <br/> pmUnits pmiExtraUnits(int <i>dimSpace</i>, <br/> int <i>dimTime</i>, int <i>dimCount</i>, unsigned int <i>scaleSpace</i>, unsigned int <i>scaleTime</i>, unsigned int <i>scaleCount</i>, int <i>extraUnit</i>, unsigned int <i>extraScale</i>); <br/>
</p>
<p>cc ... -lpcp_import -lpcp</p> <h2>Perl SYNOPSIS</h2>
<p><b>use PCP::LogImport;</b></p>
<p>$pmid = pmiID($<i>domain</i>, $<i>cluster</i>, $<i>item</i>); <br/> $indom = pmiInDom($<i>domain</i>, $<i>serial</i>); <br/> $units = pmiUnits($<i>dimSpace</i>, <br/> $<i>dimTime</i>, $<i>dimCount</i>, $<i>scaleSpace</i>, $<i>scaleTime</i>, $<i>scaleCount</i>); <br/> <br/> $units = pmiExtraUnits($<i>dimSpace</i>, <br/> $<i>dimTime</i>, $<i>dimCount</i>, $<i>scaleSpace</i>, $<i>scaleTime</i>, $<i>scaleCount</i>, $<i>extraUnit</i>, $<i>extraScale</i>); <br/>
</p> <h2>Python SYNOPSIS</h2>
<p><b>from pcp import pmi</b></p>
<p><i>pmid</i> = pmi.pmiLogImport.pmiID(<i>domain</i>, <i>cluster</i>, <i>item</i>) <br/> <i>indom</i> = pmi.pmiLogImport.pmiInDom(<i>domain</i>, <i>serial</i>) <br/> <i>units</i> = pmi.pmiLogImport.pmiUnits(<i>dim_space</i>, <i>dim_time</i>, <i>dim_count</i>, <br/> <i>scale_space</i>, <i>scale_time</i>, <i>scale_count</i>) <br/>
</p> <h2>DESCRIPTION</h2>
<p>As part of the Performance Co-Pilot Log Import API (see <b><a href="/docs/linux/man/3-logimport/">LOGIMPORT</a></b>(3)), these routines provide convenience methods (especially for script use) for constructing <b>pmID</b>, <b>pmInDom</b> and <b>pmUnits</b> structures respectively, to be used in subsequent calls to <b><a href="/docs/linux/man/3-pmiaddmetric/">pmiAddMetric</a></b>(3) and <b><a href="/docs/linux/man/3-pmiaddinstance/">pmiAddInstance</a></b>(3).</p>
<p>Refer to <b><a href="/docs/linux/man/3-pmlookupdesc/">pmLookupDesc</a></b>(3) for a complete description of the values and semantics of the components of a <b>pmUnits</b> structure, and hence the valid argument values for <b>pmiUnits</b> and <b>pmiExtraUnits</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-logimport/">LOGIMPORT</a></b>(3), <b><a href="/docs/linux/man/3-pmiaddmetric/">pmiAddMetric</a></b>(3), <b><a href="/docs/linux/man/3-pmiaddinstance/">pmiAddInstance</a></b>(3) and <b><a href="/docs/linux/man/3-pmlookupdesc/">pmLookupDesc</a></b>(3).</p>
