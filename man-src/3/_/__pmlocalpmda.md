---
title: "__pmLocalPMDA(3)"
name: "__pmlocalpmda"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__pmlocalpmda/"
description: "__pmLocalPMDA – change the table of DSO PMDAs for PM_CONTEXT_LOCAL contexts"
---

<p><b>__pmLocalPMDA</b> - change the table of DSO PMDAs for PM_CONTEXT_LOCAL contexts</p> <h2>C SYNOPSIS</h2>
<p><b>#include &quot;pmapi.h&quot;</b> <br/> #include &quot;libpcp.h&quot;</p>
<p>int __pmLocalPMDA(int <i>op</i>, <br/> int <i>domain</i>, const char *<i>name</i>, const char *<i>init</i>); <br/>
</p>
<p>cc ... -lpcp</p> <h2>CAVEAT</h2>
<p>This documentation is intended for internal Performance Co-Pilot (PCP) developer use.</p>
<p>These interfaces are not part of the PCP APIs that are guaranteed to remain fixed across releases, and they may not work, or may provide different semantics at some point in the future.</p> <h2>DESCRIPTION</h2>
<p>PCP contexts of type <b>PM_CONTEXT_LOCAL</b> are used by clients that wish to fetch metrics directly from one or more PMDAs on the local host without involving <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1). A PMDA that is to be used in this way must have been built as a Dynamic Shared Object (DSO).</p>
<p>Historically the table of PMDAs available for use with <b>PM_CONTEXT_LOCAL</b> was hardcoded to the following:</p>
<ul> <li>The PMDA (or PMDAs) that export the operating system performance data and data about process activity.</li> <li>The <b>mmv</b> PMDA.</li> <li>The <b>sample</b> PMDA provided <b>$PCP_LITE_SAMPLE</b> or <b>$PMDA_LOCAL_SAMPLE</b> is set in the environment - used mostly for QA and testing.</li>
</ul>
<p>The initial table of PMDAs available for use with <b>PM_CONTEXT_LOCAL</b> is now generated dynamically from all those PMDAs that have been installed as DSOs on the local host. The one exception is the ``pmcd'' PMDA which only operates correctly in the address space of a running <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) process and so is not available to an application using a <b>PM_CONTEXT_LOCAL</b> context.</p>
<p><b>__pmLocalPMDA</b> provides a number of services to amend the table of PMDAs available for use with <b>PM_CONTEXT_LOCAL</b>.</p>
<p>The <i>op</i> argument specifies the what should be done and takes one of the following values and actions:</p>
<dl> 
<dt>PM_LOCAL_ADD</dt> 
<dd>Append an entry to the table for the PMDA with a Performance Metrics Domain (PMD) of <i>domain</i>, the path to the DSO PMDA is given by <i>path</i> and the PMDA's initialization routine is <i>init</i>.</dd> 
<dt>PM_LOCAL_DEL</dt> 
<dd>Removes all entries in the table where the <i>domain</i> matches, or the <i>path</i> matches. Setting the arguments <i>domain</i> to -1 or <i>path</i> to <b>NULL</b> to force matching on the <i>other</i> argument. The <i>init</i> argument is ignored.</dd> 
<dt>PM_LOCAL_CLEAR</dt> 
<dd>Remove all entries from the table. All the other arguments are ignored in this case.</dd>
</dl>
<p>The <i>domain</i>, <i>name</i> and <i>init</i> arguments have similar syntax and semantics to the associated fields in the <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) configuration file. The one difference is the <i>path</i> argument which is used by <b>__pmLocalPMDA</b> to find a likely looking DSO by searching in this order: <b>$PCP_PMDAS_DIR</b>/<i>path</i>, <i>path</i>, <b>$PCP_PMDAS_DIR</b>/<i>path</i>.<i>dso-suffix</i> and finally <i>path</i>.<i>dso-suffix</i> (<i>dso-suffix</i> is the local platform specific default file name suffix for a DSO, e.g. <b>so</b> for Linux, <b>dylib</b> for macOS, <b>dll</b> for Windows, etc.).</p> <h2>RETURN VALUE</h2>
<p>In most cases, <b>__pmLocalPMDA</b> returns 0 to indicate success. If <i>op</i> is invalid, then the return value is <b>PM_ERR_CONV</b> else if there is no matching table entry found for a <b>PM_LOCAL_DEL</b> operation, PM_ERR_INDOM is returned.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmnewcontext/">pmNewContext</a></b>(3) and <b>pmSpecLocalPMDA</b>(3).</p>
