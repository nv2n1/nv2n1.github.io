---
title: "pmGetInstancesLabels(3)"
name: "pmgetinstanceslabels"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmgetinstanceslabels/"
description: "pmLookupLabels, pmGetInstancesLabels, pmGetItemLabels, pmGetClusterLabels, pmGetInDomLabels, pmGetDomainLabels, pmGetContextLabels – retrieve labels associated with performance metric values"
---

<p><b>pmLookupLabels</b>, <b>pmGetInstancesLabels</b>, <b>pmGetItemLabels</b>, <b>pmGetClusterLabels</b>, <b>pmGetInDomLabels</b>, <b>pmGetDomainLabels</b>, <b>pmGetContextLabels</b> - retrieve labels associated with performance metric values</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b></p>
<p>int pmLookupLabels(pmID <i>pmid</i>, pmLabelSet **<i>labelsets</i>);</p>
<p>int pmGetInstancesLabels(pmInDom <i>indom</i>, pmLabelSet **<i>labelsets</i>); <br/> int pmGetItemLabels(pmID <i>pmid</i>, pmLabelSet **<i>labelsets</i>); <br/> int pmGetClusterLabels(pmID <i>pmid</i>, pmLabelSet **<i>labelsets</i>); <br/> int pmGetInDomLabels(pmInDom <i>indom</i>, pmLabelSet **<i>labelsets</i>); <br/> int pmGetDomainLabels(int <i>domain</i>, pmLabelSet **<i>labelsets</i>); <br/> int pmGetContextLabels(pmLabelSet **<i>labelsets</i>);</p>
<p>cc ... -lpcp</p> <h2>PYTHON SYNOPSIS</h2>
<p><b>from pcp import pmapi</b></p>
<p><i>labelsets</i> = pmapi.pmContext().pmLookupLabels(<i>pmid</i>)</p>
<p><i>labelsets</i> = pmapi.pmContext().pmGetInstancesLabels(<i>indom</i>) <br/> <i>labelsets</i> = pmapi.pmContext().pmGetItemLabels(<i>pmid</i>) <br/> <i>labelsets</i> = pmapi.pmContext().pmGetClusterLabels(<i>pmid</i>) <br/> <i>labelsets</i> = pmapi.pmContext().pmGetInDomLabels(<i>indom</i>) <br/> <i>labelsets</i> = pmapi.pmContext().pmGetDomainLabels(<i>domain</i>) <br/> <i>labelsets</i> = pmapi.pmContext().pmGetContextLabels()</p> <h2>DESCRIPTION</h2>
<p>Labels are <i>name</i>:<i>value</i> pairs associated with performance metric values for the purpose of attaching additional metric metadata to values. This metadata is less structured and exists separately to the metric descriptor available for every PCP metric from <b><a href="/docs/linux/man/3-pmlookupdesc/">pmLookupDesc</a></b>(3).</p>
<p>Much like the metric descriptor metadata, labels are an integral part of the identity of each metric, and should rarely, if ever, change.</p>
<p>The <b>pmLookupLabels</b> routine is a convenience interface providing retrieval for all labels associated with a single performance metric identifier, <i>pmid</i>, <b>except</b> labels at the instances level. Labels at the instances level must be retrieved separately with a call to <b>pmGetInstancesLabels</b> because different metric instances may have labels with the same label name. The <b>pmLookupLabels</b> function performs no caching of labels internally.</p>
<p>For efficiency in communication and storage within the various components of the PMCS (Performance Metrics Collection System), labels are maintained using a hierarchy. The set of labels associated with any individual metric value consists of the union of labels from each of these sets of labels:</p>
<dl> 
<dt>1. Global labels (apply to all metric values from a host or archive context)</dt> 
 
<dt><b>pmGetContextLabels</b></dt> 
<dd>provides the <i>labelsets</i> associated with all metric values from a given source (PMAPI context).</dd> 
<dt>2. Domain labels (apply to every metric within a PMDA)</dt> 
 
<dt><b>pmGetDomainLabels</b></dt> 
<dd>provides the <i>labelsets</i> associated with the <i>domain</i> identifier.</dd> 
<dt>3. Instance Domain labels (apply to all metrics sharing that indom)</dt> 
 
<dt><b>pmGetInDomLabels</b></dt> 
<dd>provides the <i>labelsets</i> associated with the instance domain identifier <i>indom</i>.</dd> 
<dt>4. Cluster labels (apply to a group of metrics within one domain)</dt> 
 
<dt><b>pmGetClusterLabels</b></dt> 
<dd>provides the <i>labelsets</i> associated with the metric cluster (domain,cluster) identified by <i>pmid</i>.</dd> 
<dt>5. Item labels (apply to an individual performance metric)</dt> 
 
<dt><b>pmGetItemLabels</b></dt> 
<dd>provides the <i>labelsets</i> associated with the metric item (domain,cluster,item) identified by <i>pmid</i>.</dd> 
<dt>6. Instance labels (apply to individual instances of a metric)</dt> 
 
<dt><b>pmGetInstancesLabels</b></dt> 
<dd>provides the set of instance identifiers and labels in <i>labelsets</i> for each instance associated with the instance domain identifier <i>indom</i>. The return value indicates the number of elements in the result - one <i>labelsets</i> for each instance.</dd>
</dl>
<p>These independent <i>labelsets</i> can be merged using <b>pmMergeLabelSets</b>(3) to form the complete set of all labels associated with a given value. Note that the label sets returned by <b>pmGetInstancesLabels</b> can be traversed but should not be merged because the label names are unlikely to be unique for different instances of the given <i>indom</i>.</p> <h2>LABEL SYNTAX</h2>
<p>Labels are stored and communicated within PCP using JSONB format. This format is a restricted form of JSON suitable for indexing and other operations. In JSONB form, insignificant whitespace is discarded, and the order of label names is not preserved. Within the PMCS a lexicographically sorted key space is always maintained, however. Duplicate label names are not permitted. The label with highest precedence is the only one presented. If duplicate names are presented at the same hierarchy level, only one will be preserved (exactly which one wins is arbitrary, so do not rely on this).</p>
<p>All <i>name</i>:<i>value</i> pair(s) present will be converted to JSONB form and merged with the existing set of labels for the requested entity (context, domain, indom, metric or instance).</p>
<p>The label names are further constrained to the same set of rules defined for <b>PMNS</b> subtree names.</p>
<p>Each component in a label <i>name</i> must be composed of one or more characters drawn from the alphabetics, the digits and the underscore (``_'') character. For alphabetic characters in a <i>name</i>, upper and lower case are distinguished.</p>
<p>The <i>value</i> of a label offers significantly more freedom, and may be any valid value as defined by the JSON (<i>https://www.json.org</i>) specification. Redundant whitespace is always removed within the PMCS.</p> <h2>PRECEDENCE</h2>
<p>The complete set of labels associated with any metric value is built from several sources and duplicate label names may exist at any point in the source hierarchy. However, when evaluating the label set (merging labels from the different sources) the JSONB concept of only presenting unique labels is used. It is therefore important to define precedence rules in order that a deterministic set of uniquely named labels can be defined.</p>
<p>As a rule of thumb, the labels closest to PMNS leaf nodes and metric values take precedence:</p>
<dl> 
<dt>1. Global context labels</dt> 
<dd>(as reported by the <i>pmcd.labels</i> metric) are the lowest precedence.</dd> 
<dt>2. Domain labels</dt> 
<dd>(for all metrics and instances from a PMDA) are the next highest precedence.</dd> 
<dt>3. Instance Domain labels</dt> 
<dd>associated with an InDom are the next highest precedence.</dd> 
<dt>4. Metric cluster labels</dt> 
<dd>associated with a PMID cluster are the next highest precedence.</dd> 
<dt>5. Metric item labels</dt> 
<dd>associated with an individual PMID are the next highest precedence.</dd> 
<dt>6. Instance labels</dt> 
<dd>associated with a metric instance identifier have highest precedence.</dd>
</dl> <h2>DATA STRUCTURES</h2>
<p>The primary output from <b>pmLookupLabels</b> is returned in the argument <i>labelsets</i> as an array, using the following component data structures;</p>

<pre>struct {
    uint     name : 16;      /* label name offset in JSONB string */
    uint     namelen : 8;    /* length of name excluding the null */
    uint     flags : 8;      /* information about this label */
    uint     value : 16;     /* offset of the label value */
    uint     valuelen : 16;  /* length of value in bytes */
} pmLabel;
struct {
    uint     inst;           /* PM_IN_NULL or the instance ID */
    int      nlabels;        /* count of labels or error code */
    char     *json;          /* JSON formatted labels string */
    uint     jsonlen : 16;   /* JSON string length byte count */
    uint     padding : 16;   /* zero, reserved for future use */
    pmLabel  *labels;        /* indexing into the JSON string */
} pmLabelSet;
</pre>
<p>The <i>pmLabel</i> provides information about an individual label. This includes the offsets to the start of its <i>name</i> and <i>value</i> in the <i>json</i> string of a <i>pmLabelSet</i>, their respective lengths, and also any informative flags associated with the label (describing where it lies in the hierarchy of labels, and whether it is an intrinsic or extrinsic label).</p>
<p>Building on this, the <i>pmLabelSet</i> provides information about the set of labels associated with an entity (context, domain, indom, metric cluster, item or instance). The entity will be from any one level of the label hierarchy. If at the lowest hierarchy level (which happens to be highest precedence - PM_LABEL_INSTANCES) then the <i>inst</i> field will contain an actual instance identifier instead of PM_IN_NULL.</p>
<p>The <i>nlabels</i> field describes the number of labels (name:value pairs) that can be found in both the accompanying <i>json</i> string (which is JSONB format - no unnecessary whitespace and with no duplicate label names) and the accompanying <i>labels</i> array (which has <i>nlabels</i> elements).</p> <h2>EXAMPLES</h2>
<p>Consider a deployment with global labels (assume $PCP_SYSCONF_DIR is set to its usual location of <i>/etc/pcp</i>) as follows:</p>

<pre><b>$ cat /etc/pcp/labels/*</b>
{
  &quot;tier&quot;: &quot;production&quot;,
  &quot;datacenter&quot;: &quot;hkg&quot;,
  &quot;services&quot;: [&quot;indexer&quot;,&quot;database&quot;]
}</pre>
<p>Use <b>pminfo</b> to form the merged <i>labelsets</i> for several <b><a href="/docs/linux/man/1-pmdasample/">pmdasample</a></b>(1) metrics as follows:</p>

<pre><b>$ pminfo -m -f --labels sample.rapid sample.colour sample.mirage</b></pre>
<pre>sample.rapid PMID: 30.0.64
value 800000000
labels {&quot;agent&quot;:&quot;sample&quot;,&quot;datacenter&quot;:&quot;sydney&quot;,&quot;hostname&quot;:&quot;acme.com&quot;,&quot;measure&quot;:&quot;speed&quot;,&quot;role&quot;:&quot;testing&quot;,&quot;services&quot;:[&quot;indexer&quot;,&quot;database&quot;],&quot;tier&quot;:&quot;production&quot;,&quot;units&quot;:&quot;metres per second&quot;,&quot;unitsystem&quot;:&quot;SI&quot;}
</pre>

<pre>sample.colour PMID: 30.0.5
inst [0 or &quot;red&quot;] value 101
inst [1 or &quot;green&quot;] value 202
inst [2 or &quot;blue&quot;] value 303
inst [0 or &quot;red&quot;] labels {&quot;agent&quot;:&quot;sample&quot;,&quot;datacenter&quot;:&quot;syd&quot;,&quot;hostname&quot;:&quot;acme.com&quot;,&quot;model&quot;:&quot;RGB&quot;,&quot;role&quot;:&quot;testing&quot;,&quot;services&quot;:[&quot;indexer&quot;,&quot;database&quot;],&quot;tier&quot;:&quot;production&quot;}
inst [1 or &quot;green&quot;] labels {&quot;agent&quot;:&quot;sample&quot;,&quot;datacenter&quot;:&quot;syd&quot;,&quot;hostname&quot;:&quot;acme.com&quot;,&quot;model&quot;:&quot;RGB&quot;,&quot;role&quot;:&quot;testing&quot;,&quot;services&quot;:[&quot;indexer&quot;,&quot;database&quot;],&quot;tier&quot;:&quot;production&quot;}
inst [2 or &quot;blue&quot;] labels {&quot;agent&quot;:&quot;sample&quot;,&quot;datacenter&quot;:&quot;syd&quot;,&quot;hostname&quot;:&quot;acme.com&quot;,&quot;model&quot;:&quot;RGB&quot;,&quot;role&quot;:&quot;testing&quot;,&quot;services&quot;:[&quot;indexer&quot;,&quot;database&quot;],&quot;tier&quot;:&quot;production&quot;}
</pre>

<pre>sample.mirage PMID: 29.0.37
inst [0 or &quot;m-00&quot;] value 99
inst [0 or &quot;m-00&quot;] labels {&quot;agent&quot;:&quot;sample&quot;,&quot;datacenter&quot;:&quot;sydney&quot;,&quot;hostname&quot;:&quot;acme.com&quot;,&quot;role&quot;:&quot;testing&quot;,&quot;services&quot;:[&quot;indexer&quot;,&quot;database&quot;],&quot;tier&quot;:&quot;production&quot;,&quot;transient&quot;:false}
</pre>
<p>Here, <b>pminfo</b> has merged the separate sets of labels returned from <b>pmGetContextLabels</b> (<i>name</i>s: datacenter, hostname, services, tier), <b>pmGetDomainLabels</b> (<i>name</i>s: role, agent), <b>pmGetInDomLabels</b> (<i>name</i>s: model), <b>pmGetItemLabels</b> (<i>name</i>s: units, unitsystem) and <b>pmGetInstancesLabels</b> (<i>name</i>s: transient) to form the complete set for each of the metrics.</p> <h2>PYTHON EXAMPLE</h2>
<pre>#!/usr/bin/env pmpython
import sys
from pcp import pmapi
import cpmapi as c_api
ctx = pmapi.pmContext(c_api.PM_CONTEXT_HOST, &quot;local:&quot;)
for metric in sys.argv[1:]:
    pmid = ctx.pmLookupName(metric)[0]
    desc = ctx.pmLookupDescs(pmid)[0]
    print(&quot;== label sets for %s ==&quot; % metric)
    labelSetList = ctx.pmLookupLabels(pmid)
    # class pmLabelSet has a __str__ handler
    for labelSet in labelSetList:
        print(&quot;%s&quot; % labelSet)
    ctx.pmFreeLabelSets(labelSetList)
    if desc.contents.indom != c_api.PM_INDOM_NULL:
        print(&quot;== instances label sets for %s ==&quot; % metric)
        labelSetList = ctx.pmGetInstancesLabels(desc.contents.indom)
        for labelSet in labelSetList:
            print(&quot;%s&quot; % labelSet)
        ctx.pmFreeLabelSets(labelSetList)
</pre> <h2>DIAGNOSTICS</h2>
<p>On success these interfaces all return the number of elements in the <i>labelsets</i> array. associated with performance metrics. The memory associated with <i>labelsets</i> should be released using <b>pmFreeLabelSets</b>(3) when no longer needed.</p>
<p>Only in the case of <b>pmLookupLabels</b> will the resulting <i>labelsets</i> be a merged set of labels from all hierarchy levels (except at the instances level, as described above).</p>
<p>For the other routines, except for <b>pmGetInstancesLabels</b>, if no labels exist at all for the requested hierarchy level the return code will be zero and no space will have been allocated.</p>
<p>In the case of <b>pmGetInstancesLabels</b>, which can return multiple elements in its <i>labelsets</i> result (one set of labels for each instance), the <i>nlabels</i> field may be either zero indicating no labels for that instance, or a positive count of labels, or a negative PMAPI error code.</p>
<p>Note that it is mandatory for a call to <b>pmGetInstancesLabels</b> to be preceded by a call to <b><a href="/docs/linux/man/3-pmgetindom/">pmGetInDom</a></b>(3) to ensure the instances have been resolved within the PMDA.</p>
<p>If no result can be obtained, e.g. due to IPC failure using the current PMAPI context then <b>pmGetInstancesLabels</b> will return a negative error code which may be examined using</p>
<p>A successful return from the Python API always provides the <i>labelsets</i> result in the form of a list, for all labels functions. On error a <b>pmErr</b> exception is raised containing the error code and diagnostic. <b><a href="/docs/linux/man/3-pmerrstr/">pmErrStr</a></b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmfetch/">pmFetch</a></b>(3), <b><a href="/docs/linux/man/3-pmgetindom/">pmGetInDom</a></b>(3), <b><a href="/docs/linux/man/3-pmlookupdesc/">pmLookupDesc</a></b>(3), <b><a href="/docs/linux/man/3-pmlookupname/">pmLookupName</a></b>(3), <b>pmFreeLabelSets</b>(3), <b>pmMergeLabelSets</b>(3), <b><a href="/docs/linux/man/3-pmnewcontext/">pmNewContext</a></b>(3) and <b>labels.conf</b>(5).</p>
