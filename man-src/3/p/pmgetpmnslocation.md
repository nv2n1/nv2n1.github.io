---
title: "pmgetpmnslocation(3)"
name: "pmgetpmnslocation"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmgetpmnslocation/"
description: "pmGetPMNSLocation – determine the location of the currently used PMNS"
---

<p><b>pmGetPMNSLocation</b> - determine the location of the currently used PMNS</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b></p>
<p>int pmGetPMNSLocation(void);</p>
<p>cc ... -lpcp</p> <h2>DESCRIPTION</h2>
<p>If an application needs to know where the Performance Metrics Name Space (PMNS) is coming from then <b>pmGetPMNSLocation</b> will return whether it is from an archive, <b>PMNS_ARCHIVE</b>, or from a local PMNS file, <b>PMNS_LOCAL</b>, or from a remote pmcd, <b>PMNS_REMOTE</b>.</p>
<p>This information may be useful in determining an appropriate error message depending on the PMNS' location.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>PM_ERR_NOPMNS</b></dt> 
<dd>If is not possible to determine where the location of the PMNS is. This could be due to problems with the current context or being unable to load a local PMNS.</dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5). Values for these variables may be obtained programmatically using the <b><a href="/docs/linux/man/3-pmgetconfig/">pmGetConfig</a></b>(3) function.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmgetconfig/">pmGetConfig</a></b>(3), <b><a href="/docs/linux/man/3-pmloadasciinamespace/">pmLoadASCIINameSpace</a></b>(3), <b><a href="/docs/linux/man/3-pmloadnamespace/">pmLoadNameSpace</a></b>(3), <b><a href="/docs/linux/man/3-pmtrimnamespace/">pmTrimNameSpace</a></b>(3), <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5), <b><a href="/docs/linux/man/5-pcp-env/">pcp.env</a></b>(5) and <b><a href="/docs/linux/man/5-pmns/">PMNS</a></b>(5).</p>
