---
title: "pmMergeLabelSets(3)"
name: "pmmergelabelsets"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmmergelabelsets/"
description: "pmMergeLabels, pmMergeLabelSets – merge sets of performance metric labels"
---

<p><b>pmMergeLabels</b>, <b>pmMergeLabelSets</b> - merge sets of performance metric labels</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b></p>
<p>int pmMergeLabels(char **<i>sets</i>, <br/> int <i>nsets</i>, char *<i>buffer</i>, int <i>length</i>); <br/>
</p>
<p>int pmMergeLabelSets(pmLabelSet **<i>sets</i>, <br/> int <i>nsets</i>, char *<i>buffer</i>, int <i>length</i>, int (*<i>filter</i>) (const pmLabel *, const char *, void *), void *<i>arg</i>); <br/>
</p>
<p>cc ... -lpcp</p> <h2>PYTHON SYNOPSIS</h2>
<p><b>from pcp import pmapi</b></p>
<p><i>buffer</i> = pmapi.pmContext().pmMergeLabels(<i>sets</i>) <br/> <i>buffer</i> = pmapi.pmContext().pmMergeLabelSets(<i>sets</i>, <i>filter</i>)</p> <h2>DESCRIPTION</h2>
<p><b>pmMergeLabels</b> takes multiple (<i>nsets</i>) performance metric label <i>sets</i> and merges them into a single result <i>buffer</i> of <i>length</i> bytes. Both the input <i>sets</i> and the result <i>buffer</i> are <i>name</i>:<i>value</i> pairs in the &quot;JSONB&quot; format described on <b>pmLookupLabels</b>(3).</p>
<p>The <b>pmMergeLabelSets</b> interface serves the same purpose, but allows for indexed <i>sets</i> of labels to be merged. The format of the <i>pmLabelSet</i> data structure is described in detail in <b>pmLookupLabels</b>(3).</p>
<p>Although names may repeat across the provided label <i>sets</i>, duplicate names are not allowed in the final <i>buffer</i>. Any label names occurring in more than one of the input label <i>sets</i> are reduced to one using the rules described in the &quot;PRECEDENCE&quot; section of <b>pmLookupLabels</b>. The position of each element in the <i>sets</i> array is significant in terms of the precedence rules - earlier positions are taken to be of lower precedence to later positions.</p>
<p>Values must be primitive JSON entities (e.g. numbers, strings), one-dimensional arrays or maps (i.e. simple associative arrays).</p>
<p>In addition to using indexed label <i>sets</i> the <b>pmMergeLabelSets</b> interface provides an optional <i>filter</i> callback function. If non-NULL, this function will be called for each label that would be added to the output <i>buffer</i>, allowing finer-grained control over the final merged set. This mechanism can be used to <i>filter</i> individual labels based on their name, value, and/or flags. If the <i>filter</i> function returns zero (false), then the given label is filtered from the resulting set. Any non-zero return value indicates that the label should be included in the <i>buffer</i>.</p> <h2>PYTHON EXAMPLE</h2>
<pre>import sys
import json
from pcp import pmapi
import cpmapi as c_api
def merge_callback(label, jsondata, data=None):
    d = json.loads(jsondata)
    labelsD.update(d)
    return 0
ctx = pmapi.pmContext()
for metric in sys.argv[1:]:
    pmid = ctx.pmLookupName(metric)[0]
    lset = ctx.pmLookupLabels(pmid)
    labelsD = {}
    ctx.pmMergeLabelSets(lset, merge_callback)
    print(&quot;== %s ===&quot; % metric)
    for n,v in labelsD.items():
        print(&quot;    %s = %s&quot; % (n,v))
    ctx.pmFreeLabelSets(lset)
</pre> <h2>DIAGNOSTICS</h2>
<p>On success, both <b>pmMergeLabels</b> and <b>pmMergeLabelSets</b> returns the number of bytes written into the supplied <i>buffer</i>.</p>
<p>Failure to parse the input strings, failure to allocate memory, or any internal inconsistencies found will result in a negative return code.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pminfo/">pminfo</a></b>(1), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3) and <b>pmLookupLabels</b>(3).</p>
