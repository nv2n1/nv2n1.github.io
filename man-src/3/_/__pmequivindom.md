---
title: "__pmEquivInDom(3)"
name: "__pmequivindom"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__pmequivindom/"
description: "__pmEquivInDom – check if two instance domains are equivalent"
---

<p><b>__pmEquivInDom</b> - check if two instance domains are equivalent</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b> <br/> #include &lt;pcp/libpcp.h&gt;</p>
<p>int __pmEquivInDom(pmInDom <i>a</i>, pmInDom <i>b</i>)</p>
<p>cc ... -lpcp</p> <h2>CAVEAT</h2>
<p>This documentation is intended for internal Performance Co-Pilot (PCP) developer use.</p>
<p>These interfaces are not part of the PCP APIs that are guaranteed to remain fixed across releases, and at some point in the future they may not work or may provide different semantics.</p> <h2>DESCRIPTION</h2>
<p>Within the Performance Co-Pilot (PCP) each instance domain is assigned a unique Instance Domain Identifier (pmInDom). Internally a pmInDom is constructed from 2 fields: the domain number (of the associated Performance Metrics Domain Agent, or PMDA) and the serial number (assigned by the PMDA).</p>
<p>In some unusual circumstances different PMDAs may support independent Instance Domains that are semantically equivalent, e.g. per CPU or per process identifier. <b>__pmEquivInDom</b> provides a mechanism to determine if Instance Domain <i>a</i> is equivalent to Instance Domain <i>b</i>.</p>
<p>The ``equivalence'' of Instance Domains is defined by an external configuration file, identified by the environment variable <b>$PCP_INDOM_CONFIG</b> or <b>$PCP_ETC_DIR/pcp/indom.config</b> by default. The format for the configuration file is defined in the CONFIGURATION FILE section below.</p>
<p>If <b>$PCP_INDOM_CONFIG</b> is an empty string, no equivalence mapping is loaded.</p> <h2>CONFIGURATION FILE</h2>
<p>An Instance Domain equivalence mapping file conforms to the following syntax:</p>
<dl> 
<dt>1.</dt> 
<dd>Lines beginning with optional white space, followed by ``#'' are considered comments.</dd> 
<dt>2.</dt> 
<dd>Blank lines are ignored.</dd> 
<dt>3.</dt> 
<dd>Each remaining line defines one `equivalence map'' with a list of white-space separated instance domains, each consisting of a number (the domain number), a period ``.'' and a number (the serial number). As a special case to ``match all serial numbers'', the serial number part can be ``*''.</dd>
</dl>
<p>The format of a <i>pmInDom</i> demands that a domain number is in the range 0 to 511, and a numeric serial number is in the range 0 to 4194303.</p> <h2>DIAGNOSTICS AND RETURN VALUES</h2>
<p>The return value is 1 if the Instance Domains are equivalent, else 0 if they are not. In rare cases a return value of -1 is used to indicate some problem (reported on standard error) in opening or parsing the configuration file.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pmlookupindom/">pmLookupInDom</a></b>(3) and <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3).</p>
