---
title: "pmaddprofile(3)"
name: "pmaddprofile"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmaddprofile/"
description: "pmAddProfile – add instance(s) to the current PMAPI instance profile"
---

<p><b>pmAddProfile</b> - add instance(s) to the current PMAPI instance profile</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b></p>
<p>int pmAddProfile(pmInDom <i>indom</i>, <br/> int <i>numinst</i>, int *<i>instlist</i>); <br/>
</p>
<p>cc ... -lpcp</p> <h2>DESCRIPTION</h2>
<p>The set of instances for performance metrics returned from a <b><a href="/docs/linux/man/3-pmfetch/">pmFetch</a></b>(3) call may be filtered or restricted using an instance profile. There is one instance profile for each context the application creates at the Performance Metrics Application Programming Interface (<b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3)), and each instance profile may include instances from one or more instance domains (see <b><a href="/docs/linux/man/3-pmlookupdesc/">pmLookupDesc</a></b>(3)).</p>
<p><b>pmAddProfile</b> may be used to add new instance specifications to the instance profile of the current PMAPI context.</p>
<p>In the simplest variant, the list of instances identified by the <i>instlist</i> argument for the <i>indom</i> instance domain are added to the instance profile. The list of instance identifiers contains <i>numinst</i> values.</p>
<p>The <i>indom</i> value would normally be extracted from a call to <b><a href="/docs/linux/man/3-pmlookupdesc/">pmLookupDesc</a></b>(3) for a particular performance metric, and the instances in <i>instlist</i> would typically be determined by calls to <b><a href="/docs/linux/man/3-pmgetindom/">pmGetInDom</a></b>(3) or <b><a href="/docs/linux/man/3-pmlookupindom/">pmLookupInDom</a></b>(3).</p>
<p>To select all instances in all instance domains, use</p>

<pre>pmAddProfile(PM_INDOM_NULL, 0, (int *)0)
</pre><p>This is the only case where <i>indom</i> may be equal to <b>PM_INDOM_NULL</b>. If <i>numinst</i> is zero, or <i>instlist</i> is NULL, then all instances in <i>indom</i> are selected.</p> <h2>CAVEAT</h2>
<p>It is possible to add non-existent instance domains and non-existent instances to an instance profile. None of the routines that use the instance profile will ever issue an error if you do this. The cost of checking, when checking is possible, outweighs any benefits.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>PM_ERR_PROFILESPEC</b></dt> 
<dd><i>indom</i> was <b>PM_INDOM_NULL</b> and <i>instlist</i> was not empty</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmdelprofile/">pmDelProfile</a></b>(3), <b><a href="/docs/linux/man/3-pmfetch/">pmFetch</a></b>(3), <b><a href="/docs/linux/man/3-pmgetindom/">pmGetInDom</a></b>(3), <b><a href="/docs/linux/man/3-pmlookupdesc/">pmLookupDesc</a></b>(3), <b><a href="/docs/linux/man/3-pmlookupindom/">pmLookupInDom</a></b>(3), <b><a href="/docs/linux/man/3-pmnewcontext/">pmNewContext</a></b>(3), <b><a href="/docs/linux/man/3-pmusecontext/">pmUseContext</a></b>(3) and <b><a href="/docs/linux/man/3-pmwhichcontext/">pmWhichContext</a></b>(3).</p>
