---
title: "pmInDom_domain(3)"
name: "pmindom_domain"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmindom_domain/"
description: "pmInDom_build, pmInDom_domain, pmInDom_serial – helper methods for manipulating instance domain identifiers"
---

<p><b>pmInDom_build</b>, <b>pmInDom_domain</b>, <b>pmInDom_serial</b> - helper methods for manipulating instance domain identifiers</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b></p>
<p>pmInDom pmInDom_build(unsigned int <i>domain</i>, unsigned int <i>serial</i>); <br/> unsigned int pmInDom_domain(pmInDom <i>indom</i>); <br/> unsigned int pmInDom_serial(pmInDom <i>indom</i>);</p>
<p>cc ... -lpcp</p> <h2>DESCRIPTION</h2>
<p>Within the Performance Co-Pilot (PCP) each instance domain is assigned a unique Instance Domain Identifier (pmInDom). Internally a pmInDom is constructed from 2 fields: the domain number (of the associated Performance Metrics Domain Agent, or PMDA) and the serial number (assigned by the PMDA).</p>
<p><b>pmInDom_build</b> constructs a pmInDom from <i>domain</i> and <i>serial</i>.</p>
<p><b>pmInDom_domain</b> and <b>pmInDom_serial</b> return the respective fields from <i>indom</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3) and <b><a href="/docs/linux/man/3-pmindomstr/">pmInDomStr</a></b>(3).</p>
