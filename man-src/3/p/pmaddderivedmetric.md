---
title: "pmAddDerivedMetric(3)"
name: "pmaddderivedmetric"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmaddderivedmetric/"
description: "pmAddDerived, pmAddDerivedMetric – register a per-context derived metric name and definition"
---

<p><b>pmAddDerived</b>, <b>pmAddDerivedMetric</b> - register a per-context derived metric name and definition</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b></p>
<p>char *pmAddDerived(char *<i>name</i>, char *<i>expr</i>); <br/> int pmAddDerivedMetric(char *<i>name</i>, <br/> char *<i>expr</i>, char **<i>errmsg</i>); <br/>
</p>
<p>cc ... -lpcp</p> <h2>DESCRIPTION</h2>
<p>Derived metrics provide a way of extending the Performance Metrics Name Space (PMNS) with new metrics defined at the PCP client-side using expressions over the existing performance metrics.</p>
<p>The <b>pmAddDerived</b> and <b>pmAddDerivedMetric</b> routines may be used to create per-context derived metrics, and can only be used after the current PMAPI context has been created with <b><a href="/docs/linux/man/3-pmnewcontext/">pmNewContext</a></b>(3).</p>
<p>Per-context derived metrics are similar in all aspects except scope to global derived metrics. The latter are defined across all PMAPI contexts and are created with the associated <b><a href="/docs/linux/man/3-pmregisterderived/">pmRegisterDerived</a></b>(3), <b>pmRegisterDerivedMetric</b>(3) and <b><a href="/docs/linux/man/3-pmloadderivedconfig/">pmLoadDerivedConfig</a></b>(3) routines.</p>
<p>The arguments to <b>pmAddDerived</b> are the <i>name</i> of the new derived metric and <i>expr</i> is an expression defining how the values of <i>name</i> should be computed.</p>
<p><b>pmAddDerivedMetric</b> is the exact functional equivalent to <b>pmAddDerived</b> except that it provides a simplified model of error handling, where a formatted message is returned via the <i>errmsg</i> parameter.</p>
<p>Refer to the <b><a href="/docs/linux/man/3-pmregisterderived/">pmRegisterDerived</a></b>(3) man page for a complete description of the syntactic rules for <i>name</i>, the syntactic and semantic rules for <i>expr</i>, return values and the associated error reporting mechanisms, and the expression evaluation rules.</p>
<p>Note that for per-context derived metrics, all syntactic and semantic checks are performed at the time <b>pmAddDerived</b> or <b>pmAddDerivedMetric</b> is called. This is different to global derived metrics where the semantic checks are delayed until the metric is used in a specific PMAPI context.</p>
<p>Once registered a per-context derived metric persists for the life of the PMAPI context, but it is destroyed as a side-effect of <b><a href="/docs/linux/man/3-pmdestroycontext/">pmDestroyContext</a></b>(3).</p>
<p>To undefine a derived metric by name, refer to <b>pmUnregisterDerived</b>(3) which removes all instances of the derived metric in all contexts, irrespective of how the derived metric was defined.</p> <h2>DIAGNOSTICS</h2>
<p>On success, <b>pmAddDerived</b> returns NULL.</p>
<p>If a syntactic error is found at the time of calling, the value returned by <b>pmAddDerived</b> is a pointer into <i>expr</i> indicating <b>where</b> the error was found. To identify <b>what</b> the error was, the application should call <b><a href="/docs/linux/man/3-pmderivederrstr/">pmDerivedErrStr</a></b>(3) to retrieve the corresponding parser error message.</p>
<p><b>pmAddDerivedMetric</b> returns 0 and <i>errmsg</i> is undefined if the parsing is successful.</p>
<p>If the given <i>expr</i> does not conform to the required syntax <b>pmAddDerivedMetric</b> returns -1 and a dynamically allocated error message string in <i>errmsg</i>. The error message is terminated with a newline and includes both the input <i>name</i> and <i>expr</i>, along with an indicator of the position at which the error was detected. e.g. <br/> <br/> Error: pmAddDerivedMetric(&quot;my.disk.rates&quot;, ...) syntax error <br/> <i>4rat(disk.dev.read)</i> <br/> <i> ^</i> <br/>
</p>
<p>The position indicator line may be followed by an additional diagnostic line describing the nature of the error, when available.</p>
<p>In the case of an error, the caller is responsible for calling <b><a href="/docs/linux/man/3-free/">free</a></b>(3) to release the space allocated for <i>errmsg</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmderivederrstr/">pmDerivedErrStr</a></b>(3), <b><a href="/docs/linux/man/3-pmdestroycontext/">pmDestroyContext</a></b>(3), <b><a href="/docs/linux/man/3-pmloadderivedconfig/">pmLoadDerivedConfig</a></b>(3), <b><a href="/docs/linux/man/3-pmnewcontext/">pmNewContext</a></b>(3), <b><a href="/docs/linux/man/3-pmregisterderived/">pmRegisterDerived</a></b>(3), <b>pmRegisterDerivedMetric</b>(3), <b>pmUnregisterDerived</b>(3) and <b><a href="/docs/linux/man/5-pmns/">PMNS</a></b>(5).</p>
