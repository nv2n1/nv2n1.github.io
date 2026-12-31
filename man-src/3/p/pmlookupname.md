---
title: "pmlookupname(3)"
name: "pmlookupname"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmlookupname/"
description: "pmLookupName – translate performance metric names into PMIDs"
---

<p><b>pmLookupName</b> - translate performance metric names into PMIDs</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b></p>
<p>int pmLookupName(int <i>numpmid</i>, <br/> const char **<i>namelist</i>, pmID *<i>pmidlist</i>); <br/>
</p>
<p>cc ... -lpcp</p> <h2>DESCRIPTION</h2>
<p>Given a list in <i>namelist</i> containing <i>numpmid</i> full pathnames for performance metrics from a Performance Metrics Name Space (PMNS), <b>pmLookupName</b> returns the list of associated Performance Metric Identifiers (PMIDs) via <i>pmidlist</i>.</p>
<p>The result from <b>pmLookupName</b> depends on the presence of any lookup failures, their severity and the number of metrics being looked up.</p>
<dl> 
<dt>1.</dt> 
<dd>If there are no lookup failures, the return value will be <i>numpmid</i>.</dd> 
<dt>2.</dt> 
<dd>If a fatal error is encountered, the return value will be less than 0. For example <b>PM_ERR_TOOSMALL</b>, <b>PM_ERR_NOPMNS</b> or <b>PM_ERR_IPC</b>.</dd> 
<dt>3.</dt> 
<dd>If <i>numpmid</i> is greater than one and non-fatal error(s) are encountered, the return value is the number of metric names that have successfully been looked up (greater than or equal to zero and less than or equal to <i>numpmid</i>).</dd> 
<dt>4.</dt> 
<dd>If <i>numpmid</i> is one and a non-fatal error is encountered, the return value is the error code (less than zero).</dd>
</dl>
<p>When errors are encountered, any metrics that cannot be looked up result in the corresponding element of <i>pmidlist</i> being set to <b>PM_ID_NULL</b>.</p>
<p>The slightly convoluted error protocol allows bulk lookups, then probing for more error details in the case of a specific failure, as shown in the <b>EXAMPLES</b> section below.</p>
<p>Note that the error protocol guarantees there is a 1:1 relationship between the elements of <i>namelist</i> and <i>pmidlist</i>, hence both lists contain exactly <i>numpmid</i> elements. For this reason, the caller is expected to have preallocated a suitably sized array for <i>pmidlist</i>.</p> <h2>EXAMPLE</h2>
<pre>#include &lt;pcp/pmapi.h&gt;
#define NUMPMID (sizeof(names)/sizeof(const char *))
const char *names[] = {
		     &quot;sample.bin&quot;,
		     &quot;sample&quot;,
		     &quot;sample.bog&quot;,
		     &quot;sample.secret.bar&quot;,
		     &quot;sample.secret.bar.bad&quot;
		   };
pmID pmids[NUMPMID];
int
main(int argc, char **argv)
{
    int	sts;
    int	numpmid = NUMPMID;
    pmNewContext(PM_CONTEXT_HOST, &quot;local:&quot;);
    sts = pmLookupName(numpmid, names, pmids);
    if (sts &lt; 0) {
	fprintf(stderr, &quot;pmLookupName failed: %s0, pmErrStr(sts));
	exit(1);
    }
    if (sts != numpmid) {
	/*
	 * some of the lookups failed ... report the reason(s)
	 */
	int	i;
	for (i = 0; i &lt; numpmid; i++) {
	    if (pmids[i] != PM_ID_NULL) continue;
	    /* this one failed */
	    sts = pmLookupName(1, &amp;names[i], &amp;pmids[i]);
	    fprintf(stderr, &quot;%s: lookup failed: %s0, names[i], pmErrStr(sts));
	}
	exit(1);
    }
    /* all good ... */
    ...
}
</pre> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>PM_ERR_TOOSMALL</b></dt> 
<dd><i>numpmid</i> must be at least 1</dd> 
<dt><b>PM_ERR_NOPMNS</b></dt> 
<dd>Failed to access a PMNS for operation. Note that if the application hasn't a priori called <b><a href="/docs/linux/man/3-pmloadnamespace/">pmLoadNameSpace</a></b>(3) and wants to use the distributed PMNS, then a call to <b>pmLookupName</b> must be made after the creation of a context (see <b><a href="/docs/linux/man/3-pmnewcontext/">pmNewContext</a></b>(3)).</dd> 
<dt><b>PM_ERR_NAME</b></dt> 
<dd><i>namelist[0]</i> does not correspond to a valid metric name in the PMNS.</dd> 
<dt><b>PM_ERR_NONLEAF</b></dt> 
<dd><i>namelist[0]</i> refers to a node in the PMNS but it was not a leaf node.</dd> 
<dt><b>PM_ERR_*</b></dt> 
<dd>Other diagnostics are for protocol failures when accessing the distributed PMNS.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmgetchildren/">pmGetChildren</a></b>(3), <b><a href="/docs/linux/man/3-pmgetchildrenstatus/">pmGetChildrenStatus</a></b>(3), <b><a href="/docs/linux/man/3-pmgetconfig/">pmGetConfig</a></b>(3), <b><a href="/docs/linux/man/3-pmloadnamespace/">pmLoadNameSpace</a></b>(3), <b><a href="/docs/linux/man/3-pmnameid/">pmNameID</a></b>(3), <b><a href="/docs/linux/man/3-pmnewcontext/">pmNewContext</a></b>(3), <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5) and <b><a href="/docs/linux/man/5-pcp-env/">pcp.env</a></b>(5).</p>
