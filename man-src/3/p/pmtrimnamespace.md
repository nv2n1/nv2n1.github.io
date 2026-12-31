---
title: "pmtrimnamespace(3)"
name: "pmtrimnamespace"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmtrimnamespace/"
description: "pmTrimNameSpace – prune a performance metrics name space"
---

<p><b>pmTrimNameSpace</b> - prune a performance metrics name space</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b></p>
<p>int pmTrimNameSpace(void);</p>
<p>cc ... -lpcp</p> <h2>DESCRIPTION</h2>
<p>In some (rare) cases it is helpful to prune the Performance Metrics Name Space (PMNS) to match the available metrics.</p>
<p>The default PMNS that is accessible to a Performance Metrics Application Programming Interface (PMAPI) client is provided by the current PMAPI context:</p>
<ul> <li>for a PMAPI context of type <b>PM_CONTEXT_HOST</b> the PMNS is provided by <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) on the associated host and no pruning is required</li> <li>for a PMAPI context of type <b>PM_CONTEXT_ARCHIVE</b> the PMNS is stored within the associated Performance Co-Pilot (PCP) archive and no pruning is required</li> <li>for a PMAPI context of type <b>PM_CONTEXT_LOCAL</b> at the first PMAPI call requiring access to the PMNS it is loaded from the default local location <b>$PCP_VAR_DIR/pmns/root</b> (or <b>$PMNS_DEFAULT</b>) and no pruning is required.</li>
</ul>
<p>If the default PMNS is in effect then calling <b>pmTrimNameSpace</b> is a no-op and returns zero with no change to the PMNS.</p>
<p>PMAPI clients also have the option of over-riding the default PMNS by loading a <i>local</i> PMNS from a file (see <b><a href="/docs/linux/man/5-pmns/">PMNS</a></b>(5) for the format) by calling <b><a href="/docs/linux/man/3-pmloadasciinamespace/">pmLoadASCIINameSpace</a></b>(3) or <b><a href="/docs/linux/man/3-pmloadnamespace/">pmLoadNameSpace</a></b>(3) and this is when some PMNS pruning <i>may</i> be useful.</p>
<p>If a <i>local</i> PMNS is in effect when <b>pmTrimNameSpace</b> is called then the first action is to restore the PMNS to the state as of the completion of the last <b><a href="/docs/linux/man/3-pmloadasciinamespace/">pmLoadASCIINameSpace</a></b>(3) or <b><a href="/docs/linux/man/3-pmloadnamespace/">pmLoadNameSpace</a></b>(3), so that the effects of consecutive calls to <b>pmTrimNameSpace</b> are <b>not</b> additive.</p>
<p>The subsequent actions of <b>pmTrimNameSpace</b> depend on the type of the current PMAPI context.</p>
<ul> <li>For a context of type <b>PM_CONTEXT_ARCHIVE</b> the <i>local</i> PMNS is trimmed to exclude metrics for which no description can be found in the PCP archive. The PMNS is further trimmed to remove empty subtrees that do not contain any performance metric. Since PCP archives usually contain some subset of all metrics named in a PMNS, <b>pmTrimNameSpace</b> effectively prunes the application's PMNS to contain only the names of the metrics in the archive.</li> <li>For a context of type <b>PM_CONTEXT_HOST</b> or <b>PM_CONTEXT_LOCAL</b> no further action is required.</li>
</ul>
<p>On success, <b>pmTrimNameSpace</b> returns zero.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>PM_ERR_NOPMNS</b></dt> 
<dd>there has been some earlier problem with establishing the relevant PMNS</dd> 
<dt><b>PM_ERR_NOCONTEXT</b></dt> 
<dd>the current PMAPI context is invalid</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmloadasciinamespace/">pmLoadASCIINameSpace</a></b>(3), <b><a href="/docs/linux/man/3-pmloadnamespace/">pmLoadNameSpace</a></b>(3), <b><a href="/docs/linux/man/3-pmnewcontext/">pmNewContext</a></b>(3) and <b><a href="/docs/linux/man/5-pmns/">PMNS</a></b>(5).</p>
