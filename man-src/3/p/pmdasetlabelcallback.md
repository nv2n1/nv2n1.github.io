---
title: "pmdaSetLabelCallBack(3)"
name: "pmdasetlabelcallback"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmdasetlabelcallback/"
description: "pmdaLabel, pmdaSetLabelCallBack – fill pmLabelSet structures with metric labels"
---

<p><b>pmdaLabel</b>, <b>pmdaSetLabelCallBack</b> - fill pmLabelSet structures with metric labels</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b> <br/> #include &lt;pcp/pmda.h&gt;</p>
<p>int pmdaLabel(int <i>ident</i>, <br/> int <i>type</i>, pmLabelSet **<i>sets</i>, pmdaExt *<i>pmda</i>); <br/> <br/> int pmdaSetLabelCallBack(pmdaInterface *<i>dispatch</i>, <br/> pmdaLabelCallBack <i>callback</i>); <br/>
</p>
<p>cc ... -lpcp_pmda -lpcp</p> <h2>DESCRIPTION</h2>
<p>As part of the Performance Metrics Domain Agent (PMDA) API (see <b><a href="/docs/linux/man/3-pmda/">PMDA</a></b>(3)), <b>pmdaLabel</b> uses the standard <b><a href="/docs/linux/man/3-pmda/">PMDA</a></b>(3) data structures to return the labels for performance domain, instance domain, metric or individual instances in &quot;JSONB&quot; format in the given <i>sets</i> data structure.</p>
<p>The <i>type</i> argument determines the interpretation of <i>ident</i> and the requested form of label, as follows:</p>
<dl> 
<dt><b>PM_LABEL_DOMAIN</b></dt> 
<dd>when <i>ident</i> is a PMDA domain identifier,</dd> 
<dt><b>PM_LABEL_CLUSTER</b></dt> 
<dd>when <i>ident</i> is a metric identifier and labels for the cluster containing that metric are being requested.</dd> 
<dt><b>PM_LABEL_ITEM</b></dt> 
<dd>when <i>ident</i> is a metric identifier,</dd> 
<dt><b>PM_LABEL_INDOM</b></dt> 
<dd>when <i>ident</i> is an instance domain identifier, or</dd> 
<dt><b>PM_LABEL_INSTANCES</b></dt> 
<dd>when <i>ident</i> is a metric identifier and labels for all instances of that metric are being requested.</dd>
</dl>
<p>The label <i>sets</i> pointer must be initialised to NULL before calling <b>pmdaLabel</b> and space is only to be allocated when labels are present and returned. In this case, the return code must indicate the number of label <i>sets</i> that have been allocated. This will only ever be greater than one in the <b>PM_LABEL_INSTANCES</b> case.</p>
<p>This is one of the few generic callbacks in <i>libpcp_pmda</i> (see <b><a href="/docs/linux/man/3-pmda/">PMDA</a></b>(3)) that is incomplete, requiring a further <b>pmdaLabelCallBack</b> method of its own. The additional callback should be registered using <b>pmdaSetLabelCallBack</b> and the <b>pmdaLabelCallBack</b> method has the following prototype:</p>
<pre>int func(pmInDom <i>indom</i>, unsigned int <i>inst</i>, pmLabelSet **<i>set</i>)
</pre>
<p>The purpose of the <b>pmdaLabelCallBack</b> routine is to return the label(s) for an individual instance <i>inst</i> of a given instance domain, <i>indom</i>. Its successful return code differs significantly to <b>pmdaLabel</b>, as described below.</p> <h2>CAVEAT</h2>
<p>The PMDA must be using <b>PMDA_INTERFACE_7</b> or later, as specified in the call to <b><a href="/docs/linux/man/3-pmdadso/">pmdaDSO</a></b>(3) or <b><a href="/docs/linux/man/3-pmdadaemon/">pmdaDaemon</a></b>(3).</p> <h2>DIAGNOSTICS</h2>
<p>On success <b>pmdaLabel</b> returns the number of label <i>sets</i> created. This is usually zero or one, except in the case of <b>PM_LABEL_INSTANCES</b> where more than one label <i>sets</i> will often be returned, one for each instance of the requested metric.</p>
<p>By contrast, on success of the <b>pmdaLabelCallBack</b> routine the number of labels successfully added to the provided labelset pointer must be returned (and not the total number of label <i>sets</i>).</p>
<p>If labels for the requested entity could not be obtained due to a catastrophic failure, such as an out of memory condition, these routines will return a negative error code.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pminfo/">pminfo</a></b>(1), <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmda/">PMDA</a></b>(3), <b><a href="/docs/linux/man/3-pmdadaemon/">pmdaDaemon</a></b>(3), <b><a href="/docs/linux/man/3-pmdadso/">pmdaDSO</a></b>(3), <b><a href="/docs/linux/man/3-pmdainit/">pmdaInit</a></b>(3) and <b>pmLookupLabels</b>(3).</p>
