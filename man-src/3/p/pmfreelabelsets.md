---
title: "pmFreeLabelSets(3)"
name: "pmfreelabelsets"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmfreelabelsets/"
description: "pmFreeLabelSets – release storage allocated for performance metric labels"
---

<p><b>pmFreeLabelSets</b> - release storage allocated for performance metric labels</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b></p>
<p>void pmFreeLabelSets(pmLabelSet *<i>sets</i>, int <i>nsets</i>);</p>
<p>cc ... -lpcp</p> <h2>DESCRIPTION</h2>
<p>The array of label <i>sets</i> returned by <b>pmLookupLabels</b>(3) and related APIs are allocated below the Performance Metrics Application Programming Interface (PMAPI) using a variety of calls to the system's dynamic memory allocation (i.e. <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3)) interfaces.</p>
<p>Applications should call <b>pmFreeLabelSets</b> to release the storage previously allocated for the label <i>sets</i> array when access to the structure is no longer needed. The return value from <b>pmLookupLabels</b> indicates the number of elements in the label <i>sets</i> array, and this should be passed in using the <i>nsets</i> parameter.</p>
<p>Under <b>no</b> circumstances should an application use <i>free(labelset)</i> to release storage previously allocated for a <i>pmLabelSet</i> by <b>pmLookupLabels</b>(3) or related APIs.</p>
<p>To simplify error handling, if <i>sets</i> is <b>NULL</b> then <i>pmFreeLabelSets</i> simply returns without freeing any storage.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3) and <b>pmLookupLabels</b>(3).</p>
