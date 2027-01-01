---
title: "pmFreeHighResEventResult(3)"
name: "pmfreehighreseventresult"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmfreehighreseventresult/"
description: "pmFreeHighResEventResult, pmFreeEventResult – release storage allocated for unpacked event records"
---

<p><b>pmFreeHighResEventResult</b>, <b>pmFreeEventResult</b> - release storage allocated for unpacked event records</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b></p>
<p>void pmFreeHighResEventResult(pmResult **<i>hrset</i>); <br/> void pmFreeEventResult(pmResult_v2 **<i>rset</i>);</p>
<p>cc ... -lpcp</p> <h2>DESCRIPTION</h2>
<p>When processing event records, if <b>pmUnpackHighResEventRecords</b>(3) is used to unpack event records from a metric within a <i>pmResult</i> structure with a value of type <b>PM_TYPE_HIGHRES_EVENT</b> then the structure returned from <b>pmUnpackHighResEventRecords</b>(3) is a NULL pointer terminated array of pointers to <i>pmResult</i> structures, one for each event record.</p>
<p><b>pmFreeHighResEventResult</b> is a convenience method that frees all of the <i>pmResult</i> structures and the array of pointers (<i>hrset</i>).</p>
<p>Similarly, <b>pmFreeEventResult</b> may be used to free the <i>pmResult_v2</i> structures and array returned from the <b>pmUnpackEventRecords</b> routine when using <b>PM_TYPE_EVENT</b> metrics.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3) and <b><a href="/docs/linux/man/3-pmunpackeventrecords/">pmUnpackEventRecords</a></b>(3).</p>
