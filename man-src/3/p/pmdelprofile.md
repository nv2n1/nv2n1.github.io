---
title: "pmdelprofile(3)"
name: "pmdelprofile"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmdelprofile/"
description: "pmDelProfile – delete instance(s) from the current PMAPI instance profile"
---

<p><b>pmDelProfile</b> - delete instance(s) from the current PMAPI instance profile</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b></p>
<p>int pmDelProfile(pmInDom <i>indom</i>, int <i>numinst</i>, int *<i>instlist</i>);</p>
<p>cc ... -lpcp</p> <h2>DESCRIPTION</h2>
<p>The set of instances for performance metrics returned from a <b><a href="/docs/linux/man/3-pmfetch/">pmFetch</a></b>(3) call may be filtered or restricted using an instance profile. There is one instance profile for each context the application creates at the Performance Metrics Application Programming Interface (PMAPI), and each instance profile may include instances from one or more instance domains (see <b><a href="/docs/linux/man/3-pmlookupdesc/">pmLookupDesc</a></b>(3)).</p>
<p><b>pmDelProfile</b> may be used to delete instance specifications from the instance profile of the current PMAPI context.</p>
<p>In the simplest variant, the list of instances identified by the <i>instlist</i> argument for the <i>indom</i> instance domain are removed from the instance profile. The list of instance identifiers contains <i>numinst</i> values.</p>
<p>The <i>indom</i> value would normally be extracted from a call to <b><a href="/docs/linux/man/3-pmlookupdesc/">pmLookupDesc</a></b>(3) for a particular performance metric, and the instances in <i>instlist</i> would typically be determined by calls to <b><a href="/docs/linux/man/3-pmgetindom/">pmGetInDom</a></b>(3) or <b><a href="/docs/linux/man/3-pmlookupindom/">pmLookupInDom</a></b>(3).</p>
<p>If <i>indom</i> equals <b>PM_INDOM_NULL</b> and <i>numinst</i> is zero, then all instance domains are selected for deletion. If <i>instlist</i> is <i>NULL</i>, then all instances in the selected domain(s) are removed from the profile.</p>
<p>To disable all available instances in all domains, use <i>pmDelProfile(PM_INDOM_NULL, 0, NULL)</i>. This is the only situation in which <i>indom</i> may be <b>PM_INDOM_NULL</b>.</p> <h2>CAVEAT</h2>
<p>It is possible to delete non-existent instance domains and non-existent instances from an instance profile. None of the routines that use the instance profile will ever issue an error if you do this. The cost of checking, when checking is possible, outweighs any benefits.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>PM_ERR_PROFILESPEC</b></dt> 
<dd><i>indom</i> was <b>PM_INDOM_NULL</b> and <i>instlist</i> was not empty</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pmaddprofile/">pmAddProfile</a></b>(3), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmfetch/">pmFetch</a></b>(3), <b><a href="/docs/linux/man/3-pmgetindom/">pmGetInDom</a></b>(3), <b><a href="/docs/linux/man/3-pmlookupdesc/">pmLookupDesc</a></b>(3), <b><a href="/docs/linux/man/3-pmlookupindom/">pmLookupInDom</a></b>(3), <b><a href="/docs/linux/man/3-pmnewcontext/">pmNewContext</a></b>(3), <b><a href="/docs/linux/man/3-pmusecontext/">pmUseContext</a></b>(3) and <b><a href="/docs/linux/man/3-pmwhichcontext/">pmWhichContext</a></b>(3).</p>
