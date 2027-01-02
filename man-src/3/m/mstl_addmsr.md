---
title: "mstl_addmsr(3)"
name: "mstl_addmsr"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mstl_addmsr/"
description: "mstl_init – Adding MSRecord data coverage to and MSTraceList structure"
---

<p>mstl_init – Adding MSRecord data coverage to and MSTraceList structure</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libmseed.h&gt;
MSTraceSeg *mstl_addmsr ( MSTraceList *mstl, MSRecord *msr,
                          flag dataquality, flag autoheal,
                          double timetol, double sampratetol );</code></pre><h2>DESCRIPTION</h2>
<p><b>mstl_addmsr</b> adds the data coverage in a MSRecord structure to the specified MSTraceList structure. If data samples are associated with the MSRecord they will also be added to the MSTraceList. New MSTraceID and MSTraceSeg sub-structures will be created and added to the MSTraceList as needed.</p>
<p>Each MSTraceList contains a list of trace IDs as MSTraceID structures each of which contain a list of time segments as MSTraceSeg structures. This routine will maintain the list of trace IDs in alphanumeric sort order and the subsequent time segments in time order.</p>
<p>If the <i>dataquality</i> flag is true traces will be grouped by quality in addition to the source name identifiers, in short differentiate using quality or not.</p>
<p>If the <i>autoheal</i> flag is true any two trace segments which would fit together due to the addition of the new MSRecord coverage will be merged. The only reason to set this option to false (0) is if the <b>prvtptr</b> pointer member of the MSTraceSeg structures is being used since libmseed has no knowledge how such data should be merged.</p>
 <h2>RETURN VALUES</h2>
<p><b>mstl_addmsr</b> returns NULL on error and a pointer to the MSTraceSeg structure to which the data coverage was added on success.</p>
 <h2>SEE ALSO</h2>
<p><b>mstl_init(3)</b> and <b>mstl_free(3)</b>.</p>
 <h2>AUTHOR</h2>
<pre>Chad Trabant
IRIS Data Management Center</pre>
