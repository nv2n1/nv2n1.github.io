---
title: "pmGetDerivedControl(3)"
name: "pmgetderivedcontrol"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmgetderivedcontrol/"
description: "pmGetDerivedControl, pmSetDerivedControl – get and set controls for derived metrics"
---

<p><b>pmGetDerivedControl</b>, <b>pmSetDerivedControl</b> - get and set controls for derived metrics</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b></p>
<p>int pmGetDerivedControl(int <i>what</i>, int *<i>valuep</i>); <br/> int pmSetDerivedControl(int <i>what</i>, int <i>value</i>);</p>
<p>cc ... -lpcp</p> <h2>DESCRIPTION</h2>
<p>These routines may be used to influence the behaviour of the derived metric services that are activated for global derived metrics using <b><a href="/docs/linux/man/3-pmregisterderived/">pmRegisterDerived</a></b>(3), <b>pmRegisterDerivedMetric</b>(3) and <b><a href="/docs/linux/man/3-pmloadderivedconfig/">pmLoadDerivedConfig</a></b>(3), or per-context derived metrics using <b>pmAddDerived</b>(3) and <b>pmAddDerivedMetric</b>(3).</p>
<p>The <i>what</i> argument selects a control or option, the <i>value</i> argument provides a value for <b>pmSetDerivedControl</b> and the <i>valuep</i> argument is used to return the value for <b>pmGetDerivedControl</b>.</p>
<p>The <i>what</i> argument has one of the following values:</p>
<dl> 
<dt><b>PCP_DERIVED_GLOBAL_LIMIT</b></dt> 
<dd>The maximum number of global derived metrics that may be defined. The <i>value</i> should be greater than zero, or -1 (for no limit). The initial value is -1.</dd> 
<dt><b>PCP_DERIVED_CONTEXT_LIMIT</b></dt> 
<dd>The maximum number of per-context derived metrics that may be defined. The <i>value</i> should be greater than zero, or -1 (for no limit). The initial value is -1.</dd> 
<dt><b>PCP_DERIVED_DEBUG_SYNTAX</b></dt> 
<dd>Debug diagnostics during parsing of derived metric expression. The <i>value</i> 1 enables the diagnostics, 0 disables them. The initial value is 0.</dd> 
<dt><b>PCP_DERIVED_DEBUG_SEMANTICS</b></dt> 
<dd>Debug diagnostics for semantic checks during the binding of metrics in the derived metric expression to the available metrics in a new PMAPI context. The <i>value</i> 1 enables the diagnostics, 0 disables them. The initial value is 0.</dd> 
<dt><b>PCP_DERIVED_DEBUG_EVAL</b></dt> 
<dd>Debug diagnostics when derived metrics are used in PMAPI operations like <b><a href="/docs/linux/man/3-pmfetch/">pmFetch</a></b>(3), <b><a href="/docs/linux/man/3-pmgetchildren/">pmGetChildren</a></b>(3), <b><a href="/docs/linux/man/3-pmgetchildrenstatus/">pmGetChildrenStatus</a></b>(3), <b><a href="/docs/linux/man/3-pmlookupdesc/">pmLookupDesc</a></b>(3), <b><a href="/docs/linux/man/3-pmlookupname/">pmLookupName</a></b>(3), <b><a href="/docs/linux/man/3-pmnameall/">pmNameAll</a></b>(3), <b><a href="/docs/linux/man/3-pmnameid/">pmNameID</a></b>(3) and <b><a href="/docs/linux/man/3-pmtraversepmns/">pmTraversePMNS</a></b>(3). The <i>value</i> 1 enables the diagnostics, 0 disables them. The initial value is 0.</dd> 
<dt><b>PCP_DERIVED_OPTION_NOVALUE</b></dt> 
<dd>When a performance metric (used as an operand in a derived metric expression) is no available (e.g. missing from a PCP archive context or not provided by any PMDA for a host context), then the default behaviour is to mark the derived metric as undefined. If this option is set to 1 (the default is 0), then any metric that is not available is mapped to the <b>novalue</b>() constructor (refer to <b><a href="/docs/linux/man/3-pmregisterderived/">pmRegisterDerived</a></b>(3) for details), which in essence means the metric is defined, but attempts to retrieve values via <b><a href="/docs/linux/man/3-pmfetch/">pmFetch</a></b>(3) will return <b>PM_ERR_VALUE</b> (Missing metric value(s)).</dd>
</dl> <h2>RETURN VALUES</h2>
<p>Both routines return 0 on success, else a value less than 0 that can be decoded using <b><a href="/docs/linux/man/3-pmerrstr/">pmErrStr</a></b>(3).</p>
<p>Some overloading of error codes is needed to accommodate the unusual semantics of these routines, as described below.</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="text-align: center; border-right-style: solid;">Error</td> <td style="text-align: center;">Meaning</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">PM_ERR_NAME</td> <td>what is not one of the expected values</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">PM_ERR_ARG</td> <td>the value provided to pmSetDerivedControl is not within the acceptable range</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">PM_ERR_NOCONTEXT</td> <td>getting or setting PCP_DERIVED_CONTEXT_LIMIT only makes sense when there is a current PMAPI context</td> </tr> <tr> <td style="border-right-style: solid;">PM_ERR_AGAIN</td> <td>pmSetDerivedControl request would violate precedence rules (see below)</td> </tr>
</table> <h2>OTHER OPTIONS</h2>
<p>All of the controls and options that are exposed by <b>pmSetDerivedControl</b> can also be set in two other ways.</p>
<dl> 
<dt>1.</dt> 
<dd>Setting the <b>PCP_DERIVED_CONTROL</b> environment variable to a value of the form <i>name</i>=<i>integer</i> where <i>name</i> is one of the <i>what</i> macros described above, stripped of the <b>PCP_DERIVED_</b> prefix, e.g. <i>novalue=1</i>. <i>name</i> is case insensitive and multiple specifications are allowed, separated by commas. No whitespace is allowed.</dd> 
<dt>2.</dt> 
<dd>Use of a <b>#control</b> line in a derived metric configuration file, where the text following the <b>#control</b> follows exactly the same rules as for the <b>PCP_DERIVED_CONTROL</b> environment variable described above.</dd>
</dl>
<p>Given these options can be specified in multiple ways, possibly with different values, the precedence rules are if <b>PCP_DERIVED_CONTROL</b> is set, then that value is honoured, else the most recently set value from <b>#control</b> or <b>pmSetDerivedControl</b> is used.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b>pmAddDerived</b>(3), <b>pmAddDerivedMetric</b>(3), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmerrstr/">pmErrStr</a></b>(3), <b><a href="/docs/linux/man/3-pmloadderivedconfig/">pmLoadDerivedConfig</a></b>(3), <b><a href="/docs/linux/man/3-pmregisterderived/">pmRegisterDerived</a></b>(3), <b>pmRegisterDerivedMetric</b>(3) and <b><a href="/docs/linux/man/5-pmns/">PMNS</a></b>(5).</p>
