---
title: "pmID_cluster(3)"
name: "pmid_cluster"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmid_cluster/"
description: "pmID_build, pmID_domain, pmID_cluster, pmID_item – helper methods for manipulating PMIDs"
---

<p><b>pmID_build</b>, <b>pmID_domain</b>, <b>pmID_cluster</b>, <b>pmID_item</b> - helper methods for manipulating PMIDs</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b></p>
<p>pmID pmID_build(unsigned int <i>domain</i>, <br/> unsigned int <i>cluster</i>, unsigned int <i>item</i>); <br/> <br/> unsigned int pmID_domain(pmID <i>pmid</i>); <br/> unsigned int pmID_cluster(pmID <i>pmid</i>); <br/> unsigned int pmID_item(pmID <i>pmid</i>);</p>
<p>cc ... -lpcp</p> <h2>DESCRIPTION</h2>
<p>Within the Performance Co-Pilot (PCP) each metric is assigned a unique Performance Metric Identifier (pmID). Internally a pmID is constructed from 3 fields: the domain number (of the associated Performance Metrics Domain Agent, or PMDA), the cluster number and the item number (the last two are assigned by the PMDA).</p>
<p><b>pmID_build</b> constructs a pmID from <i>domain</i>, <i>cluster</i> and <i>item</i>.</p>
<p><b>pmID_domain</b>, <b>pmID_cluster</b> and <b>pmID_item</b> return the respective fields from <i>pmid</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3) and <b><a href="/docs/linux/man/3-pmidstr/">pmIDStr</a></b>(3).</p>
