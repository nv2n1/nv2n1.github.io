---
title: "pmPrintLabelSets(3)"
name: "pmprintlabelsets"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmprintlabelsets/"
description: "pmPrintLabelSets – print an array of label sets"
---

<p><b>pmPrintLabelSets</b> - print an array of label sets</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b></p>
<p>void pmPrintLabelSets(FILE *<i>f</i>, <br/> int <i>ident</i>, int <i>type</i>, pmLabelSet *<i>sets</i>, int <i>nsets</i>); <br/>
</p>
<p>cc ... -lpcp</p> <h2>DESCRIPTION</h2>
<p>Display all elements of the Performance Metrics LabelSet <i>sets</i> associated with identifier <i>ident</i> of hierarchy level <i>type</i>. on the output stream <i>f</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3) and <b>pmLookupLabels</b>(3).</p>
